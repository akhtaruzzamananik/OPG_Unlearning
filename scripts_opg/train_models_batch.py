"""Bounded, resumable base/gold detector batch trainer for Kaggle T4 / T4 x2 sessions (STEP-U14, U18, U21, U22, U27).

Calls the exact unmodified `Study.pooled()`, `Study.lists_for()`, `Study.original()`, and `Study.gold()`
methods from `odunlearn.runner` without editing `study_opg.yaml` or running premature `probe_style` /
`relearn` evaluations prior to STEP-U15 calibration.

Supports:
  - `--prepare-only`: materialise `pooled/` once cleanly before launching parallel GPU 0 & GPU 1 workers.
  - `--seed <k>` + `--slots original site-A site-B ...`: exact per-GPU slot partitioning (`CUDA_VISIBLE_DEVICES`
    or `--device 0/1`) so Kaggle `T4 x2` trains 2 independent single-GPU (`batch=8`) models concurrently!
  - `--prune-scratch`: removes redundant Ultralytics `weights/{best,last}.pt` after `<out>/model.pt` and
    `<out>/train_info.json` are verified on disk (~19 MB per finished model).
  - `--export-tar <path.tar.gz>`: archives all finished `{model.pt, train_info.json, results.csv}` under
    `seed<k>/...` into one compact downloadable tarball for Tier-2/Tier-3 off-Git backup (Rule 3).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import shutil
import sys
import tarfile
import time
from pathlib import Path

import torch
import ultralytics

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
OD_ROOT = UNLEARN_ROOT / "odunlearn"
sys.path.insert(0, str(OD_ROOT))

from odunlearn import data as D  # noqa: E402
from odunlearn.runner import Study  # noqa: E402


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _clean_incomplete_slot(out_dir: Path) -> None:
    """If a previous session timed out before writing both model.pt & train_info.json, clean leaf dir."""
    model_pt = out_dir / "model.pt"
    info_json = out_dir / "train_info.json"
    if model_pt.exists() and info_json.exists():
        return
    if out_dir.exists():
        print(f"[{_utc_now()}] Cleaning incomplete slot directory before training: {out_dir}", flush=True)
        shutil.rmtree(out_dir)


def _prune_ultralytics_scratch(out_dir: Path) -> None:
    """Keep model.pt, train_info.json, results.csv, args.yaml; remove duplicate weights/best.pt & last.pt."""
    if not ((out_dir / "model.pt").exists() and (out_dir / "train_info.json").exists()):
        return
    wdir = out_dir / "weights"
    if wdir.exists():
        shutil.rmtree(wdir)


def _export_slots_tarball(work_dir: Path, seed: int, slots: list[str], tar_path: Path) -> dict:
    tar_path.parent.mkdir(parents=True, exist_ok=True)
    archived: list[str] = []
    with tarfile.open(tar_path, "w:gz") as tf:
        for slot in slots:
            sdir = work_dir / f"seed{seed}" / ("original" if slot == "original" else f"{slot}/gold")
            for fname in ("model.pt", "train_info.json", "results.csv", "args.yaml"):
                fpath = sdir / fname
                if fpath.exists():
                    arc = fpath.relative_to(work_dir).as_posix()
                    tf.add(fpath, arcname=arc)
                    archived.append(arc)
    return {
        "tarball": str(tar_path),
        "size_mib": round(tar_path.stat().st_size / (1024 ** 2), 2),
        "sha256": _sha256_file(tar_path),
        "files_archived": len(archived),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Bounded, resumable EAU base/gold detector batch trainer.")
    ap.add_argument("--config", default=str(OD_ROOT / "configs" / "study_opg.yaml"), help="Path to study YAML.")
    ap.add_argument("--workdir", default=None, help="Optional isolated workdir override (prevents .cache collision on dual-GPU).")
    ap.add_argument("--seed", type=int, default=0, help="Seed index to train (default: 0).")
    ap.add_argument("--slots", nargs="*", default=[], help="Slots to train, e.g. original site-A site-B.")
    ap.add_argument("--device", type=int, default=0, help="CUDA GPU index for this process (default: 0).")
    ap.add_argument("--workers", type=int, default=None, help="Override dataloader workers (use 2 for dual-GPU T4 x2).")
    ap.add_argument("--prepare-only", action="store_true", help="Materialise pooled/ and request lists only, then exit.")
    ap.add_argument("--prune-scratch", action="store_true", help="Remove redundant Ultralytics weights/ after model.pt is saved.")
    ap.add_argument("--export-tar", default=None, help="Optional .tar.gz path exporting completed seed<k> slot artifacts.")
    ap.add_argument("--verbose", action="store_true", help="Enable Ultralytics epoch progress bars.")
    args = ap.parse_args()

    assert ultralytics.__version__ == "8.4.216", f"FATAL: expected ultralytics==8.4.216, got {ultralytics.__version__}"

    study = Study(args.config)
    if args.workdir:
        study.work = Path(args.workdir).resolve()
        study.work.mkdir(parents=True, exist_ok=True)
        study.results = study.work / "results.jsonl"
    study.cfg["train"]["device"] = args.device
    if args.workers is not None:
        study.cfg["train"]["workers"] = int(args.workers)
    if args.verbose:
        study.cfg["train"]["verbose"] = True

    print("========================================================================", flush=True)
    print(f"EAU Batch Trainer | UTC={_utc_now()} | seed={args.seed} | device={args.device} | slots={args.slots}", flush=True)
    print(f"Workdir: {study.work} | imgsz={study.cfg['train']['imgsz']} | amp={study.cfg['train'].get('amp', False)} | batch={study.cfg['train']['batch']} | workers={study.cfg['train'].get('workers')}", flush=True)
    print("========================================================================", flush=True)

    df = study.pooled()
    reqs = [D.build_request(df, study.harm, q["kind"], q["target"], seed=args.seed) for q in study.cfg["requests"]]
    req_by_id = {r.rid: r for r in reqs}
    for r in reqs:
        study.lists_for(r)

    if args.prepare_only:
        print(f"[{_utc_now()}] Prepared pooled/ ({len(df)} OPGs) and {len(reqs)} request lists under {study.work}.", flush=True)
        return 0

    assert torch.cuda.is_available(), "FATAL: CUDA GPU is not available!"
    assert args.slots, "Pass at least one slot via --slots (e.g. --slots original site-A site-B), or use --prepare-only."

    any_lists = study.lists_for(reqs[0])
    t_batch0 = time.time()
    receipts: list[dict] = []

    for slot in args.slots:
        t_slot0 = time.time()
        if slot == "original":
            out_dir = study.work / f"seed{args.seed}" / "original"
            already_done = (out_dir / "model.pt").exists() and (out_dir / "train_info.json").exists()
            _clean_incomplete_slot(out_dir)
            info = study.original(args.seed, df, any_lists)
        else:
            if slot not in req_by_id:
                raise ValueError(f"Unknown slot '{slot}'. Valid request IDs: {sorted(req_by_id)}")
            req = req_by_id[slot]
            out_dir = study.work / f"seed{args.seed}" / req.rid / "gold"
            already_done = (out_dir / "model.pt").exists() and (out_dir / "train_info.json").exists()
            _clean_incomplete_slot(out_dir)
            lists = study.lists_for(req)
            info = study.gold(args.seed, req, df, lists)

        model_pt = out_dir / "model.pt"
        info_json = out_dir / "train_info.json"
        assert model_pt.exists() and info_json.exists(), f"Missing model.pt or train_info.json after training {slot}!"

        if args.prune_scratch:
            _prune_ultralytics_scratch(out_dir)

        rec = {
            "seed": args.seed,
            "slot": slot,
            "relpath": model_pt.relative_to(study.work).as_posix(),
            "resumed_existing": already_done,
            "model_sha256": _sha256_file(model_pt),
            "size_bytes": model_pt.stat().st_size,
            "best_epoch": int(info.get("best_epoch", -1)),
            "train_seconds": round(float(info.get("seconds", 0.0)), 2),
            "wall_seconds_this_run": round(time.time() - t_slot0, 2),
        }
        receipts.append(rec)
        print(f"[{_utc_now()}] FINISHED {slot}: sha256={rec['model_sha256'][:16]}... best_epoch={rec['best_epoch']} train_sec={rec['train_seconds']}s", flush=True)

    summary = {
        "timestamp_utc": _utc_now(),
        "seed": args.seed,
        "device": args.device,
        "imgsz": int(study.cfg["train"]["imgsz"]),
        "amp": bool(study.cfg["train"].get("amp", False)),
        "batch": int(study.cfg["train"]["batch"]),
        "total_wall_seconds": round(time.time() - t_batch0, 2),
        "total_wall_hours": round((time.time() - t_batch0) / 3600.0, 3),
        "models": receipts,
    }
    if args.export_tar:
        summary["archive"] = _export_slots_tarball(study.work, args.seed, args.slots, Path(args.export_tar))

    print("\n================ EAU BATCH TRAINING RECEIPT ================", flush=True)
    print(json.dumps(summary, indent=2), flush=True)
    print("============================================================", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
