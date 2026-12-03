"""Collision-free dual-GPU (Kaggle T4 x2) launcher for EAU base/gold detector training batches.

Key engineering guarantees:
  1. Pre-downloads `yolo11s.pt` / `yolov8s.pt` once in the parent process (0 concurrent download race).
  2. Assigns each GPU worker its own isolated symlink workdir (`<work>_gpu0`, `<work>_gpu1`) so Ultralytics
     `labels/*/train.cache` files NEVER collide across simultaneous GPU processes!
  3. Isolates each process via `CUDA_VISIBLE_DEVICES=0` vs `CUDA_VISIBLE_DEVICES=1` with single-GPU
     `batch=8, deterministic=True` training (`2x` throughput per Kaggle quota hour, 0 DDP batch distortion).
  4. Emits a live 60-second heartbeat showing each GPU's current slot & latest epoch from `results.csv`.
  5. Copies all finished `{model.pt, train_info.json, results.csv, args.yaml}` into canonical `<work>/seed<k>/`
     and exports one compact downloadable `.tar.gz` tarball for Tier-2/Tier-3 off-Git custody (Rule 3).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path

import torch
import ultralytics
import yaml

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
OD_ROOT = UNLEARN_ROOT / "odunlearn"


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _latest_progress(workdir: Path, seed: int, slots: list[str]) -> str:
    parts = []
    for slot in slots:
        sdir = workdir / f"seed{seed}" / ("original" if slot == "original" else f"{slot}/gold")
        if (sdir / "model.pt").exists() and (sdir / "train_info.json").exists():
            parts.append(f"{slot}=DONE")
        elif (sdir / "results.csv").exists():
            try:
                with (sdir / "results.csv").open("r", encoding="utf-8", newline="") as f:
                    rows = list(csv.DictReader(f))
                if rows:
                    last = {k.strip(): v.strip() for k, v in rows[-1].items()}
                    ep = last.get("epoch", str(len(rows)))
                    mp = last.get("metrics/mAP50(B)", "?")
                    parts.append(f"{slot}=ep{ep}(mAP50={mp})")
                else:
                    parts.append(f"{slot}=starting")
            except OSError:
                parts.append(f"{slot}=running")
        elif sdir.exists():
            parts.append(f"{slot}=init")
        else:
            parts.append(f"{slot}=queued")
    return ", ".join(parts)


def _merge_and_archive(
    canonical_work: Path,
    worker_dirs: list[tuple[Path, list[str]]],
    seed: int,
    tar_path: Path | None,
) -> tuple[list[dict], dict | None]:
    models: list[dict] = []
    all_slots: list[str] = []
    for wdir, slots in worker_dirs:
        for slot in slots:
            rel_leaf = Path(f"seed{seed}") / ("original" if slot == "original" else f"{slot}/gold")
            src = wdir / rel_leaf
            dst = canonical_work / rel_leaf
            dst.mkdir(parents=True, exist_ok=True)
            for fname in ("model.pt", "train_info.json", "results.csv", "args.yaml"):
                sf = src / fname
                if sf.exists():
                    shutil.copy2(sf, dst / fname)
            model_pt = dst / "model.pt"
            info_json = dst / "train_info.json"
            assert model_pt.exists() and info_json.exists(), f"Missing trained artifacts for seed{seed}/{slot}!"
            info = json.loads(info_json.read_text(encoding="utf-8"))
            models.append({
                "seed": seed,
                "slot": slot,
                "relpath": model_pt.relative_to(canonical_work).as_posix(),
                "model_sha256": _sha256_file(model_pt),
                "size_bytes": model_pt.stat().st_size,
                "best_epoch": int(info.get("best_epoch", -1)),
                "train_seconds": round(float(info.get("seconds", 0.0)), 2),
                "train_hours": round(float(info.get("seconds", 0.0)) / 3600.0, 3),
            })
            all_slots.append(slot)

    archive_info = None
    if tar_path is not None:
        tar_path.parent.mkdir(parents=True, exist_ok=True)
        n_files = 0
        with tarfile.open(tar_path, "w:gz") as tf:
            for slot in all_slots:
                rel_leaf = Path(f"seed{seed}") / ("original" if slot == "original" else f"{slot}/gold")
                sdir = canonical_work / rel_leaf
                for fname in ("model.pt", "train_info.json", "results.csv", "args.yaml"):
                    fpath = sdir / fname
                    if fpath.exists():
                        tf.add(fpath, arcname=fpath.relative_to(canonical_work).as_posix())
                        n_files += 1
        archive_info = {
            "tarball": str(tar_path),
            "size_mib": round(tar_path.stat().st_size / (1024 ** 2), 2),
            "sha256": _sha256_file(tar_path),
            "files_archived": n_files,
        }
    return models, archive_info


def main() -> int:
    ap = argparse.ArgumentParser(description="Collision-free Kaggle T4 x2 dual-GPU batch trainer.")
    ap.add_argument("--config", default=str(OD_ROOT / "configs" / "study_opg.yaml"), help="Path to study YAML.")
    ap.add_argument("--seed", type=int, default=0, help="Seed to train (default: 0).")
    ap.add_argument("--gpu0", nargs="*", default=[], help="Slots assigned sequentially to GPU 0.")
    ap.add_argument("--gpu1", nargs="*", default=[], help="Slots assigned sequentially to GPU 1 (optional).")
    ap.add_argument("--workers", type=int, default=2, help="Dataloader workers per GPU process (default: 2).")
    ap.add_argument("--heartbeat", type=int, default=60, help="Heartbeat interval in seconds (default: 60).")
    ap.add_argument("--export-tar", default=None, help="Output .tar.gz path bundling all finished checkpoints.")
    args = ap.parse_args()

    assert ultralytics.__version__ == "8.4.216", f"FATAL: expected ultralytics==8.4.216, got {ultralytics.__version__}"
    assert torch.cuda.is_available(), "FATAL: CUDA GPU required!"
    assert args.gpu0 or args.gpu1, "Assign at least one slot via --gpu0 and/or --gpu1!"

    n_gpus = torch.cuda.device_count()
    if args.gpu1 and n_gpus < 2:
        raise RuntimeError(f"--gpu1 requested ({args.gpu1}), but only {n_gpus} CUDA GPU detected! Switch Accelerator to GPU T4 x2.")

    cfg_path = Path(args.config).resolve()
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    raw_work = cfg["study"]["workdir"]
    canonical_work = Path(raw_work) if os.path.isabs(raw_work) else (cfg_path.parent / raw_work).resolve()
    canonical_work.mkdir(parents=True, exist_ok=True)

    # Pre-download pretrained weights ONCE directly into OD_ROOT so GPU 0 & GPU 1 workers (cwd=OD_ROOT) never race
    weights_name = cfg["study"]["weights"]
    weights_path = OD_ROOT / weights_name
    if not weights_path.exists():
        print(f"[{_utc_now()}] Pre-fetching pretrained weights '{weights_path}' once before spawning GPU workers...", flush=True)
        from ultralytics import YOLO
        YOLO(str(weights_path))

    log_dir = canonical_work / "dual_gpu_logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    batch_script = UNLEARN_ROOT / "scripts_opg" / "train_models_batch.py"

    t0 = time.time()
    procs: list[tuple[int, Path, list[str], subprocess.Popen, Path, object]] = []
    assignments = [(0, args.gpu0), (1, args.gpu1)]

    print("========================================================================", flush=True)
    print(f"EAU Dual-T4 Batch Launcher | UTC={_utc_now()} | seed={args.seed}", flush=True)
    print(f"  GPU 0 slots : {args.gpu0}", flush=True)
    print(f"  GPU 1 slots : {args.gpu1}", flush=True)
    print(f"  Export tar  : {args.export_tar}", flush=True)
    print("========================================================================", flush=True)

    for gpu_idx, slots in assignments:
        if not slots:
            continue
        wdir = canonical_work.parent / f"{canonical_work.name}_gpu{gpu_idx}"
        # Copy any pre-existing completed checkpoints from canonical_work to enable seamless resume
        for slot in slots:
            rel_leaf = Path(f"seed{args.seed}") / ("original" if slot == "original" else f"{slot}/gold")
            c_dir = canonical_work / rel_leaf
            w_leaf = wdir / rel_leaf
            if (c_dir / "model.pt").exists() and (c_dir / "train_info.json").exists() and not (w_leaf / "model.pt").exists():
                w_leaf.mkdir(parents=True, exist_ok=True)
                for fn in ("model.pt", "train_info.json", "results.csv", "args.yaml"):
                    if (c_dir / fn).exists():
                        shutil.copy2(c_dir / fn, w_leaf / fn)

        log_path = log_dir / f"seed{args.seed}_gpu{gpu_idx}.log"
        lf = log_path.open("w", encoding="utf-8")
        env = os.environ.copy()
        env["CUDA_VISIBLE_DEVICES"] = str(gpu_idx)
        cmd = [
            sys.executable, str(batch_script),
            "--config", str(cfg_path),
            "--workdir", str(wdir),
            "--seed", str(args.seed),
            "--device", "0",  # always logical GPU 0 inside CUDA_VISIBLE_DEVICES=gpu_idx
            "--workers", str(args.workers),
            "--prune-scratch",
            "--slots", *slots,
        ]
        p = subprocess.Popen(cmd, stdout=lf, stderr=subprocess.STDOUT, env=env, cwd=str(OD_ROOT))
        procs.append((gpu_idx, wdir, slots, p, log_path, lf))
        print(f"[{_utc_now()}] Spawned GPU {gpu_idx} worker (pid={p.pid}, log={log_path})", flush=True)

    # Live heartbeat loop until all workers finish
    while any(p.poll() is None for _, _, _, p, _, _ in procs):
        time.sleep(args.heartbeat)
        elapsed_min = (time.time() - t0) / 60.0
        status_bits = []
        for gpu_idx, wdir, slots, p, _, _ in procs:
            state = "RUNNING" if p.poll() is None else f"EXIT({p.returncode})"
            prog = _latest_progress(wdir, args.seed, slots)
            status_bits.append(f"GPU{gpu_idx}[{state}: {prog}]")
        print(f"[{_utc_now()} | +{elapsed_min:5.1f}m] " + " | ".join(status_bits), flush=True)

    failed = []
    for gpu_idx, _, _, p, log_path, lf in procs:
        lf.close()
        if p.returncode != 0:
            failed.append((gpu_idx, p.returncode, log_path))
            print(f"\n[ERROR] GPU {gpu_idx} worker failed with exit code {p.returncode}! Tail of {log_path}:", flush=True)
            lines = log_path.read_text(encoding="utf-8", errors="replace").splitlines()
            print("\n".join(lines[-40:]), flush=True)

    if failed:
        return 1

    worker_dirs = [(wdir, slots) for _, wdir, slots, _, _, _ in procs]
    models, archive_info = _merge_and_archive(
        canonical_work, worker_dirs, args.seed, Path(args.export_tar) if args.export_tar else None
    )

    total_wall = round(time.time() - t0, 2)
    receipt = {
        "timestamp_utc": _utc_now(),
        "seed": args.seed,
        "total_wall_seconds": total_wall,
        "total_wall_hours": round(total_wall / 3600.0, 3),
        "models_completed": len(models),
        "models": models,
        "archive": archive_info,
    }
    print("\n================ STEP-U14 DUAL-T4 BATCH RECEIPT ================", flush=True)
    print(json.dumps(receipt, indent=2), flush=True)
    print("================================================================", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
