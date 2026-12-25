"""Collision-free Dual-T4 (Kaggle T4 x2) parallel unlearning launcher for STEP-U19 & STEP-U23.

Key engineering guarantees:
  1. Auto-discovers ALL pre-trained `seed<k>` checkpoints (`original` + requested `gold` models) across
     `--ckpt-roots` and `/kaggle/input` (supports 1 combined dataset OR multiple mounted checkpoint datasets!).
  2. Stages read-only checkpoints into per-GPU isolated workdirs (`<work>_unlearn_gpu0`, `<work>_unlearn_gpu1`)
     using writable slot folders with symlinked `{model.pt, train_info.json}` -> ZERO `.cache` collision!
  3. Hard safety guard: refuses to call `Study.run()` unless EVERY required `original` & `gold` `model.pt` +
     `train_info.json` exists on disk (ZERO accidental retraining!).
  4. Runs GPU 0 (`--gpu0-requests`) and GPU 1 (`--gpu1-requests`) concurrently via `CUDA_VISIBLE_DEVICES=0/1`
     with a 60-second live heartbeat reading completed rows from each worker's `results.jsonl`.
  5. Merges both GPU shards cleanly (0 duplicate keys) and exports ONE compact downloadable `.tar.gz`
     containing `results_shard.jsonl` + all `result.json`, `relearn.json`, and `records_*.pkl` (skipping
     bulky unlearned `model.pt` files by default so the archive stays ~15-40 MiB instead of >2 GiB!).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import pickle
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
sys.path.insert(0, str(OD_ROOT))

from odunlearn.runner import Study  # noqa: E402
from odunlearn.train import load_detector  # noqa: E402


def _normalize_device(dev: str | int) -> str:
    """Convert numeric GPU index (int or str like '0') into valid PyTorch device string ('cuda:0')."""
    if isinstance(dev, int):
        return f"cuda:{dev}"
    s = str(dev).strip()
    if s.isdigit():
        return f"cuda:{s}"
    return s


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _discover_slot_dirs(seed: int, slots: list[str], search_roots: list[Path]) -> dict[str, Path]:
    """Locate source directory containing model.pt + train_info.json for every requested slot."""
    found: dict[str, Path] = {}
    remaining = set(slots)
    seed_tag = f"seed{seed}"

    # Direct fast probe first
    for root in search_roots:
        if not root.exists():
            continue
        for slot in list(remaining):
            rel = Path(seed_tag) / ("original" if slot == "original" else Path(slot) / "gold")
            cand = root / rel
            if (cand / "model.pt").exists() and (cand / "train_info.json").exists():
                found[slot] = cand
                remaining.remove(slot)
        if not remaining:
            return found

    # Recursive fallback for nested Kaggle dataset directories (e.g. /kaggle/input/datasets/...)
    for root in search_roots:
        if not root.exists() or not remaining:
            continue
        for pt in root.rglob("model.pt"):
            try:
                if pt.stat().st_size < 1_000_000:
                    continue
            except OSError:
                continue
            sdir = pt.parent
            if not (sdir / "train_info.json").exists():
                continue
            parts = sdir.parts
            if len(parts) >= 2 and parts[-1] == "original" and parts[-2] == seed_tag and "original" in remaining:
                found["original"] = sdir
                remaining.remove("original")
            elif len(parts) >= 3 and parts[-1] == "gold" and parts[-3] == seed_tag and parts[-2] in remaining:
                found[parts[-2]] = sdir
                remaining.remove(parts[-2])
            if not remaining:
                return found

    if remaining:
        raise FileNotFoundError(
            f"Missing pre-trained seed{seed} checkpoints (refusing to retrain): {sorted(remaining)}\n"
            f"Searched roots: {[str(r) for r in search_roots]}"
        )
    return found


def _stage_checkpoints(slot_sources: dict[str, Path], seed: int, workdir: Path) -> None:
    """Create writable slot directories with symlinked/copied read-only checkpoints."""
    for slot, src_dir in slot_sources.items():
        rel = Path(f"seed{seed}") / ("original" if slot == "original" else Path(slot) / "gold")
        dst_dir = workdir / rel
        dst_dir.mkdir(parents=True, exist_ok=True)
        for fname in ("model.pt", "train_info.json", "results.csv", "args.yaml"):
            sf = src_dir / fname
            df = dst_dir / fname
            if sf.exists() and not df.exists():
                try:
                    os.symlink(sf.resolve(), df)
                except OSError:
                    shutil.copy2(sf, df)
        assert (dst_dir / "model.pt").exists() and (dst_dir / "train_info.json").exists(), (
            f"Failed staging seed{seed}/{slot} into {dst_dir}"
        )


def _expected_methods_for_request(cfg: dict, req_rid: str, only_methods: list[str] | None = None) -> set[str]:
    """Return exact method names emitted by Study.run() for a single request rid."""
    kind = "site" if req_rid.startswith("site-") else ("class" if req_rid.startswith("class-") else "sample")
    methods = list((cfg.get("methods") or {}).keys())
    mfilter = set(only_methods) if only_methods else None
    out: set[str] = {"gold"}
    if kind == "site" and "probe_style" in methods:
        out.add("probe_style")
    if kind == "site" and "probe_selfstyle" in methods:
        out.add("probe_selfstyle")
    for m in methods:
        if m in ("probe_style", "probe_selfstyle"):
            continue
        if mfilter is not None and m not in mfilter:
            continue
        if m.split("@")[0] == "suppress" and kind != "class":
            continue
        if m.split("@")[0] == "eau_v2" and kind == "class":
            continue
        out.add(m)
    return out


def _is_valid_artifact(path: Path) -> bool:
    """Verify a JSON or pickle file is intact (guards against truncated files after SIGKILL/timeout)."""
    try:
        if path.stat().st_size == 0:
            return False
        if path.suffix == ".json":
            json.loads(path.read_text(encoding="utf-8"))
        elif path.suffix == ".pkl":
            with path.open("rb") as f:
                pickle.load(f)
        return True
    except Exception:
        return False


def _has_all_four_records(mdir: Path) -> bool:
    return all((mdir / f"records_{sp}.pkl").exists() for sp in ("forget", "nonmember", "test_retain", "test_forget"))


def _restore_prior_progress(
    seed: int,
    reqs: list[str],
    cfg: dict,
    resume_roots: list[Path],
    wdir: Path,
    only_methods: list[str] | None = None,
) -> tuple[list[str], dict[str, tuple[int, int]]]:
    """Restore intact result.json, relearn.json, records_*.pkl & results.jsonl rows from prior partial outputs.

    Returns (remaining_requests, per_request_counts={rid: (restored_rows, expected_rows)}).
    """
    req_set = set(reqs)
    seed_tag = f"seed{seed}"
    copied_files = 0
    skipped_corrupt = 0

    # 1. Copy intact per-method .pkl / .json artifacts (never touching model.pt or gold/train_info.json)
    for root in resume_roots:
        if not root.exists():
            continue
        for req in reqs:
            for cand_rdir in root.rglob(req):
                if not cand_rdir.is_dir() or cand_rdir.parent.name != seed_tag:
                    continue
                for mdir in sorted(cand_rdir.iterdir()):
                    if not mdir.is_dir():
                        continue
                    mname = mdir.name
                    # For unlearned methods (non-gold/non-probe), only restore if result.json + all 4 records_*.pkl are intact
                    # so an interrupted method is recomputed atomically with 100% consistent model <-> records <-> result.json.
                    if mname not in ("gold", "probe_style", "probe_selfstyle"):
                        rj = mdir / "result.json"
                        rec_files = [mdir / f"records_{sp}.pkl" for sp in ("forget", "nonmember", "test_retain", "test_forget")]
                        if not (rj.exists() and _is_valid_artifact(rj) and all(rf.exists() and _is_valid_artifact(rf) for rf in rec_files)):
                            skipped_corrupt += 1
                            continue
                    for f in sorted(mdir.iterdir()):
                        if f.is_symlink() or not f.is_file():
                            continue
                        if f.suffix == ".pt":
                            continue
                        if mname == "gold" and f.name in ("train_info.json", "results.csv", "args.yaml", "data.yaml"):
                            continue
                        if f.suffix not in (".pkl", ".json"):
                            continue
                        dst = wdir / seed_tag / req / mname / f.name
                        if dst.exists():
                            continue
                        if not _is_valid_artifact(f):
                            skipped_corrupt += 1
                            continue
                        dst.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(f, dst)
                        copied_files += 1

    # 2. Collect candidate JSONL rows from prior results*.jsonl + restored result.json files
    cand_rows: dict[tuple[int, str, str], dict] = {}
    for root in resume_roots:
        if not root.exists():
            continue
        for jf in sorted(root.rglob("results*.jsonl")):
            if jf.is_symlink() or not jf.is_file():
                continue
            for ln in jf.read_text(encoding="utf-8", errors="replace").splitlines():
                if not ln.strip():
                    continue
                try:
                    row = json.loads(ln)
                except Exception:
                    continue
                if int(row.get("seed", -1)) == seed and str(row.get("request", "")) in req_set:
                    cand_rows[(seed, str(row["request"]), str(row["method"]))] = row

    for req in reqs:
        rdir = wdir / seed_tag / req
        if not rdir.exists():
            continue
        for mdir in sorted(rdir.iterdir()):
            rj = mdir / "result.json"
            if mdir.is_dir() and rj.exists():
                try:
                    data = json.loads(rj.read_text(encoding="utf-8"))
                except Exception:
                    rj.unlink(missing_ok=True)
                    continue
                key = (int(data["seed"]), str(data["request"]), str(data["method"]))
                if key not in cand_rows:
                    row = {k: v for k, v in data.items() if k != "history"}
                    cand_rows[key] = row

    # 3. Verify every restored row has its backing artifacts on disk; drop partial/orphan entries
    relearn_epochs = int((cfg.get("relearn") or {}).get("epochs", 0))
    valid_rows: dict[tuple[int, str, str], dict] = {}
    for key, row in cand_rows.items():
        _, req, method = key
        mdir = wdir / seed_tag / req / method
        if method == "gold":
            relearn_ok = (relearn_epochs == 0) or (mdir / "relearn.json").exists()
            if _has_all_four_records(mdir) and relearn_ok:
                valid_rows[key] = row
        elif method in ("probe_style", "probe_selfstyle"):
            if _has_all_four_records(mdir):
                valid_rows[key] = row
        else:
            if (mdir / "result.json").exists() and _has_all_four_records(mdir):
                valid_rows[key] = row
            elif (mdir / "result.json").exists():
                # Remove result.json if its records_*.pkl are incomplete so Study.run() recomputes cleanly
                (mdir / "result.json").unlink(missing_ok=True)

    if valid_rows:
        ordered = [valid_rows[k] for k in sorted(valid_rows)]
        (wdir / "results.jsonl").write_text(
            "\n".join(json.dumps(r, default=float) for r in ordered) + "\n", encoding="utf-8"
        )

    # 4. Determine which requests still have unfinished rows
    remaining: list[str] = []
    counts: dict[str, tuple[int, int]] = {}
    for req in reqs:
        exp = _expected_methods_for_request(cfg, req, only_methods)
        got = {m for (_, r, m) in valid_rows if r == req} & exp
        counts[req] = (len(got), len(exp))
        if len(got) < len(exp):
            remaining.append(req)

    print(
        f"[RESUME] {wdir.name}: copied {copied_files} intact artifacts "
        f"(skipped {skipped_corrupt} corrupt/partial) | restored {len(valid_rows)} verified rows",
        flush=True,
    )
    for req in reqs:
        g, e = counts[req]
        status = "COMPLETE (SKIP)" if g == e else f"{e - g} method(s) remaining"
        print(f"  [RESUME] {req:22s}: {g:2d}/{e:2d} rows -> {status}", flush=True)
    return remaining, counts


def _prune_request_unlearned_pt(wdir: Path, seed: int, req: str) -> None:
    rdir = wdir / f"seed{seed}" / req
    if not rdir.exists():
        return
    for mdir in rdir.iterdir():
        if not mdir.is_dir() or mdir.name == "gold":
            continue
        pt = mdir / "model.pt"
        if pt.exists() and (mdir / "result.json").exists():
            pt.unlink()


def _worker_progress(workdir: Path) -> str:
    res = workdir / "results.jsonl"
    if not res.exists():
        return "0 rows (init/pooled)"
    lines = [ln for ln in res.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        return "0 rows"
    last = json.loads(lines[-1])
    return f"{len(lines)} rows (last={last['request']}/{last['method']})"


def _run_worker(args: argparse.Namespace) -> int:
    study = Study(args.config)
    study.seeds = [args.seed]
    study.work = Path(args.workdir).resolve()
    study.work.mkdir(parents=True, exist_ok=True)
    study.results = study.work / "results.jsonl"
    study.device = "cpu" if args.cpu else _normalize_device(args.device)
    if args.workers is not None:
        study.cfg.setdefault("eval", {})["workers"] = int(args.workers)
        study.cfg.setdefault("train", {})["workers"] = int(args.workers)

    # Assert all requested original + gold models exist BEFORE calling Study.run()
    required_slots = ["original"] + list(args.requests)
    for slot in required_slots:
        rel = Path(f"seed{args.seed}") / ("original" if slot == "original" else Path(slot) / "gold")
        for fn in ("model.pt", "train_info.json"):
            p = study.work / rel / fn
            assert p.exists(), f"SAFETY ABORT: missing pre-trained {p}"

    # Fail-fast device + checkpoint load verification (~2s) BEFORE ~8m pooled/ materialisation
    _probe_t = torch.zeros(1, device=study.device)
    del _probe_t
    _probe_m = load_detector(study.work / f"seed{args.seed}" / "original" / "model.pt", study.device)
    del _probe_m
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    only_methods = args.methods if args.methods else None
    print(
        f"[{_utc_now()}] Worker start | seed={args.seed} | device={study.device} | "
        f"requests={args.requests} | methods={only_methods or 'ALL'}",
        flush=True,
    )
    for req in args.requests:
        study.run(only_requests=[req], only_methods=only_methods)
        if args.prune_unlearned_pt:
            _prune_request_unlearned_pt(study.work, args.seed, req)

    print(f"[{_utc_now()}] Worker DONE | {_worker_progress(study.work)}", flush=True)
    return 0


def _merge_and_bundle(
    seed: int,
    worker_specs: list[tuple[Path, list[str]]],
    merged_jsonl: Path,
    tar_path: Path | None,
    include_unlearned_pt: bool,
    allow_shared_refs: bool = False,
) -> tuple[int, dict | None]:
    SHARED_REF_METHODS = {"gold", "probe_style", "probe_selfstyle"}
    merged: dict[tuple[int, str, str], dict] = {}
    for wdir, _ in worker_specs:
        rfile = wdir / "results.jsonl"
        if not rfile.exists():
            raise FileNotFoundError(f"Worker finished without results.jsonl: {rfile}")
        for ln in rfile.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            row = json.loads(ln)
            key = (int(row["seed"]), str(row["request"]), str(row["method"]))
            if key in merged:
                if allow_shared_refs and key[2] in SHARED_REF_METHODS:
                    continue
                raise ValueError(f"Duplicate row key across GPU workers: {key}")
            merged[key] = row

    ordered = [merged[k] for k in sorted(merged)]
    merged_jsonl.parent.mkdir(parents=True, exist_ok=True)
    merged_jsonl.write_text("\n".join(json.dumps(r, default=float) for r in ordered) + "\n", encoding="utf-8")

    archive_info = None
    if tar_path is not None:
        tar_path.parent.mkdir(parents=True, exist_ok=True)
        n_files = 0
        seen_arcs: set[str] = set()
        with tarfile.open(tar_path, "w:gz") as tf:
            tf.add(merged_jsonl, arcname=merged_jsonl.name)
            seen_arcs.add(merged_jsonl.name)
            n_files += 1
            for wdir, reqs in worker_specs:
                for req in reqs:
                    rdir = wdir / f"seed{seed}" / req
                    if not rdir.exists():
                        continue
                    for f in sorted(rdir.rglob("*")):
                        if f.is_symlink() or not f.is_file():
                            continue
                        if f.name.endswith(".pt") and not include_unlearned_pt:
                            continue
                        if f.suffix in (".pkl", ".json") or (include_unlearned_pt and f.suffix == ".pt"):
                            arc = f.relative_to(wdir).as_posix()
                            if arc in seen_arcs:
                                continue
                            seen_arcs.add(arc)
                            tf.add(f, arcname=arc)
                            n_files += 1
        archive_info = {
            "tarball": str(tar_path),
            "size_mib": round(tar_path.stat().st_size / (1024 ** 2), 2),
            "sha256": _sha256_file(tar_path),
            "files_archived": n_files,
        }
    return len(ordered), archive_info


def main() -> int:
    ap = argparse.ArgumentParser(description="Collision-free Dual-T4 parallel unlearning launcher (STEP-U19 / U23).")
    ap.add_argument("--config", default=str(OD_ROOT / "configs" / "study_opg.yaml"))
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--gpu0-requests", nargs="*", default=[], help="Requests assigned to GPU 0 (or CPU worker 0).")
    ap.add_argument("--gpu1-requests", nargs="*", default=[], help="Requests assigned to GPU 1 (optional).")
    ap.add_argument("--methods", nargs="*", default=[], help="Optional method filter (default: all methods in YAML).")
    ap.add_argument("--gpu0-methods", nargs="*", default=[], help="Optional per-GPU method list for GPU 0 (allows splitting one large request across both GPUs).")
    ap.add_argument("--gpu1-methods", nargs="*", default=[], help="Optional per-GPU method list for GPU 1 (must be disjoint from --gpu0-methods when requests overlap).")
    ap.add_argument("--ckpt-roots", nargs="*", default=[], help="Extra directories to search for seed<k> checkpoints.")
    ap.add_argument(
        "--resume-from",
        nargs="*",
        default=[],
        help="One or more directories containing prior partial outputs (restores intact result.json/records_*.pkl/results.jsonl).",
    )
    ap.add_argument("--workdir", default=None, help="Base workdir override (default: study.workdir in YAML).")
    ap.add_argument("--workers", type=int, default=2, help="Dataloader workers per GPU process (default: 2).")
    ap.add_argument("--heartbeat", type=int, default=60, help="Heartbeat interval in seconds.")
    ap.add_argument("--cpu", action="store_true", help="Force CPU execution (for local smoke verification).")
    ap.add_argument("--prune-unlearned-pt", action="store_true", help="Delete unlearned model.pt after result.json saved.")
    ap.add_argument("--include-unlearned-pt", action="store_true", help="Include unlearned model.pt files in export tar.")
    ap.add_argument("--export-tar", default=None, help="Output .tar.gz path bundling shard results.jsonl + records_*.pkl.")
    # Internal worker flags
    ap.add_argument("--_worker", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--_requests", nargs="*", default=[], help=argparse.SUPPRESS)
    ap.add_argument("--_device", default="cuda:0", help=argparse.SUPPRESS)
    args = ap.parse_args()

    assert ultralytics.__version__ == "8.4.216", f"FATAL: expected ultralytics==8.4.216, got {ultralytics.__version__}"

    if args._worker:
        args.requests = args._requests
        args.device = args._device
        return _run_worker(args)

    assert args.gpu0_requests or args.gpu1_requests, "Assign requests via --gpu0-requests and/or --gpu1-requests!"
    overlap = set(args.gpu0_requests) & set(args.gpu1_requests)
    gpu0_m = list(args.gpu0_methods) or list(args.methods)
    gpu1_m = list(args.gpu1_methods) or list(args.methods)
    if overlap:
        assert gpu0_m and gpu1_m, (
            f"Overlapping requests {sorted(overlap)} require disjoint --gpu0-methods and --gpu1-methods!"
        )
        m_overlap = set(gpu0_m) & set(gpu1_m)
        assert not m_overlap, f"Overlapping methods across GPU 0 and GPU 1 for {sorted(overlap)}: {sorted(m_overlap)}"

    if not args.cpu:
        assert torch.cuda.is_available(), "FATAL: CUDA GPU required (or pass --cpu for local smoke testing)!"
        if args.gpu1_requests and torch.cuda.device_count() < 2:
            raise RuntimeError(f"--gpu1-requests set, but only {torch.cuda.device_count()} CUDA GPU detected!")

    cfg_path = Path(args.config).resolve()
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    raw_work = args.workdir or cfg["study"]["workdir"]
    base_work = Path(raw_work) if os.path.isabs(raw_work) else (cfg_path.parent / raw_work).resolve()
    base_work.mkdir(parents=True, exist_ok=True)

    # Locate all required pre-trained checkpoints once in parent
    all_reqs = list(dict.fromkeys(list(args.gpu0_requests) + list(args.gpu1_requests)))
    search_roots = [Path(r).resolve() for r in args.ckpt_roots] + [base_work]
    kaggle_in = Path("/kaggle/input")
    if kaggle_in.exists():
        search_roots.append(kaggle_in)
    slot_sources = _discover_slot_dirs(args.seed, ["original"] + all_reqs, search_roots)

    log_dir = base_work / "unlearn_dual_logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    print("========================================================================", flush=True)
    print(f"EAU Dual-T4 Parallel Unlearning Launcher | UTC={_utc_now()} | seed={args.seed}", flush=True)
    print(f"  GPU 0 requests : {args.gpu0_requests} | methods={gpu0_m or 'ALL'}", flush=True)
    print(f"  GPU 1 requests : {args.gpu1_requests} | methods={gpu1_m or 'ALL'}", flush=True)
    print(f"  Checkpoints OK : {len(slot_sources)} slots staged (0 retraining)", flush=True)
    print("========================================================================", flush=True)

    procs: list[tuple[int, Path, list[str], subprocess.Popen, Path, object]] = []
    all_worker_specs: list[tuple[Path, list[str]]] = []
    resume_roots = [Path(r).resolve() for r in args.resume_from]
    for gpu_idx, reqs, w_methods in ((0, args.gpu0_requests, gpu0_m), (1, args.gpu1_requests, gpu1_m)):
        if not reqs:
            continue
        wdir = base_work.parent / f"{base_work.name}_unlearn_gpu{gpu_idx}"
        wdir.mkdir(parents=True, exist_ok=True)
        # Stage original + assigned gold checkpoints into isolated per-GPU workdir
        sub_sources = {"original": slot_sources["original"], **{r: slot_sources[r] for r in reqs}}
        _stage_checkpoints(sub_sources, args.seed, wdir)
        all_worker_specs.append((wdir, reqs))

        reqs_to_run = list(reqs)
        if resume_roots:
            reqs_to_run, _ = _restore_prior_progress(
                args.seed, reqs, cfg, resume_roots, wdir, w_methods or None
            )
            if not reqs_to_run:
                print(f"[{_utc_now()}] GPU {gpu_idx}: ALL assigned requests already complete via resume — skipping worker!", flush=True)
                continue

        log_path = log_dir / f"seed{args.seed}_unlearn_gpu{gpu_idx}.log"
        lf = log_path.open("w", encoding="utf-8")
        env = os.environ.copy()
        if not args.cpu:
            env["CUDA_VISIBLE_DEVICES"] = str(gpu_idx)
        cmd = [
            sys.executable, str(Path(__file__).resolve()),
            "--_worker",
            "--config", str(cfg_path),
            "--seed", str(args.seed),
            "--workdir", str(wdir),
            "--_device", "cuda:0",
            "--workers", str(args.workers),
            "--_requests", *reqs_to_run,
        ]
        if w_methods:
            cmd += ["--methods", *w_methods]
        if args.cpu:
            cmd.append("--cpu")
        if args.prune_unlearned_pt:
            cmd.append("--prune-unlearned-pt")
        p = subprocess.Popen(cmd, stdout=lf, stderr=subprocess.STDOUT, env=env, cwd=str(OD_ROOT))
        procs.append((gpu_idx, wdir, reqs_to_run, p, log_path, lf))
        print(f"[{_utc_now()}] Spawned worker {gpu_idx} (pid={p.pid}, reqs={reqs_to_run}, log={log_path})", flush=True)

    while any(p.poll() is None for _, _, _, p, _, _ in procs):
        time.sleep(args.heartbeat)
        elapsed_min = (time.time() - t0) / 60.0
        bits = []
        for gpu_idx, wdir, _, p, _, _ in procs:
            state = "RUNNING" if p.poll() is None else f"EXIT({p.returncode})"
            bits.append(f"GPU{gpu_idx}[{state}: {_worker_progress(wdir)}]")
        print(f"[{_utc_now()} | +{elapsed_min:5.1f}m] " + " | ".join(bits), flush=True)

    failed = []
    for gpu_idx, _, _, p, log_path, lf in procs:
        lf.close()
        if p.returncode != 0:
            failed.append((gpu_idx, p.returncode, log_path))
            print(f"\n[ERROR] Worker {gpu_idx} failed (exit={p.returncode})! Tail of {log_path}:", flush=True)
            print("\n".join(log_path.read_text(encoding="utf-8", errors="replace").splitlines()[-40:]), flush=True)
    if failed:
        return 1

    shard_jsonl = base_work / f"results_seed{args.seed}_shard.jsonl"
    n_rows, archive_info = _merge_and_bundle(
        args.seed,
        all_worker_specs,
        shard_jsonl,
        Path(args.export_tar) if args.export_tar else None,
        include_unlearned_pt=args.include_unlearned_pt,
        allow_shared_refs=bool(overlap),
    )

    total_wall = round(time.time() - t0, 2)
    receipt = {
        "timestamp_utc": _utc_now(),
        "seed": args.seed,
        "requests": all_reqs,
        "methods_filter": args.methods or "ALL",
        "rows_written": n_rows,
        "shard_jsonl": str(shard_jsonl),
        "shard_jsonl_sha256": _sha256_file(shard_jsonl),
        "total_wall_seconds": total_wall,
        "total_wall_hours": round(total_wall / 3600.0, 3),
        "archive": archive_info,
    }
    print("\n================ STEP-U19 DUAL-T4 UNLEARN RECEIPT ================", flush=True)
    print(json.dumps(receipt, indent=2), flush=True)
    print("==================================================================", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
