"""STEP-U16: Zero-training 6-site H1 & H3a probe runner (seed 0, Protocol PDF pp. 2, 3, 9, 11).

Mounts the 7 pre-trained Seed 0 YOLO11s checkpoints (either already in --workdir or discovered
under --ckpt-root / /kaggle/input), runs unmodified `Study.run()` on Seed 0 ONLY for:
  --requests site-A site-B site-C site-D site-E site-F
  --methods  probe_style original
and then invokes unmodified `odunlearn/scripts/summarise.py` (`Rule 4`: stats.py untouched).

Verifies:
  - 18 rows in results_flat.csv (6 sites x {probe_style, original, gold})
  - 12 rows in endpoints.csv (6 sites x {probe_style, original})
  - 0 NaNs on F, N, R, dF, dN, dR
and emits a compact bundle + verbatim stdout summary for GATE1 (STEP-U17).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path

import pandas as pd
import torch
import ultralytics

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
OD_ROOT = UNLEARN_ROOT / "odunlearn"
sys.path.insert(0, str(OD_ROOT))

from odunlearn.runner import Study  # noqa: E402

SITE_REQUESTS = ["site-A", "site-B", "site-C", "site-D", "site-E", "site-F"]
REQUIRED_SLOTS = ["original"] + SITE_REQUESTS


def _discover_seed0_root(ckpt_root: str | None) -> Path | None:
    """Locate directory containing seed0/original/model.pt."""
    candidates: list[Path] = []
    if ckpt_root:
        candidates.append(Path(ckpt_root))
    kaggle_in = Path("/kaggle/input")
    if kaggle_in.exists():
        for p in kaggle_in.rglob("model.pt"):
            if p.parent.name == "original" and p.parent.parent.name == "seed0":
                candidates.append(p.parent.parent.parent)
                break
    for base in candidates:
        if (base / "seed0" / "original" / "model.pt").exists():
            return base
        if (base / "original" / "model.pt").exists() and base.name == "seed0":
            return base.parent
    return None


def _stage_seed0_checkpoints(src_root: Path, workdir: Path) -> None:
    """Stage read-only checkpoints into writable slot dirs so runner.py can write records_*.pkl and relearn.json."""
    for slot in REQUIRED_SLOTS:
        rel = Path("seed0") / ("original" if slot == "original" else Path(slot) / "gold")
        src_dir = src_root / rel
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


def _assert_all_7_ready(workdir: Path) -> None:
    missing = []
    for slot in REQUIRED_SLOTS:
        rel = Path("seed0") / ("original" if slot == "original" else Path(slot) / "gold")
        for fname in ("model.pt", "train_info.json"):
            p = workdir / rel / fname
            if not p.exists():
                missing.append(str(p))
    if missing:
        raise FileNotFoundError(
            "STEP-U16 requires all 7 Seed 0 checkpoints pre-trained (refusing to retrain):\n  "
            + "\n  ".join(missing)
        )


def main() -> int:
    ap = argparse.ArgumentParser(description="STEP-U16: Execute zero-training 6-site H1 & H3a probe on Seed 0.")
    ap.add_argument("--config", default=str(OD_ROOT / "configs" / "study_opg.yaml"))
    ap.add_argument("--ckpt-root", default=None, help="Directory containing seed0/ checkpoints (auto-discovered under /kaggle/input).")
    ap.add_argument("--out-dir", default=str(UNLEARN_ROOT / "04_Analysis_Figures" / "reports_tracked" / "seed0_h3a_probe"))
    ap.add_argument("--bundle-out", default="/kaggle/working/step_u16_h3a_probe.tar.gz", help="Optional tar.gz export path if parent exists.")
    ap.add_argument("--device", default=None, help="Override study.device (e.g. '0' or 'cpu').")
    args = ap.parse_args()

    t0 = time.perf_counter()
    assert ultralytics.__version__ == "8.4.216", f"Expected ultralytics==8.4.216, got {ultralytics.__version__}"

    study = Study(args.config)
    study.seeds = [0]  # Seed 0 Pilot ONLY (without mutating study_opg.yaml)
    if args.device is not None:
        study.device = args.device
    elif not torch.cuda.is_available():
        study.device = "cpu"

    # Stage checkpoints from mounted Kaggle dataset if not already present in study.work
    if not (study.work / "seed0" / "original" / "model.pt").exists():
        src_root = _discover_seed0_root(args.ckpt_root)
        if src_root is None:
            raise FileNotFoundError(
                "Could not find seed0/original/model.pt in workdir or /kaggle/input. "
                "Attach Private Kaggle Dataset 'eau-yolo11s-checkpoints-v1' or pass --ckpt-root."
            )
        print(f"[STEP-U16] Staging 7 Seed 0 checkpoints from {src_root} -> {study.work}", flush=True)
        _stage_seed0_checkpoints(src_root, study.work)

    _assert_all_7_ready(study.work)
    print(
        f"[STEP-U16] Verified 7/7 Seed 0 checkpoints | device={study.device} | "
        f"style={study.cfg['unlearn']['style']} | style_refs={study.cfg['unlearn']['style_refs']}",
        flush=True,
    )

    # Execute Protocol PDF p. 9 #4: 6 sites x {probe_style, original} (+ gold reference emitted by runner.py)
    study.run(only_requests=SITE_REQUESTS, only_methods=["probe_style", "original"])

    # Execute Protocol PDF p. 9 #6 via unmodified scripts/summarise.py (Rule 4)
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, str(OD_ROOT / "scripts" / "summarise.py"), str(study.results), "--out", str(out_dir)]
    print(f"[STEP-U16] Running unmodified summarise.py: {' '.join(cmd)}", flush=True)
    subprocess.run(cmd, cwd=str(OD_ROOT), check=True)

    # Strict DoD verification on outputs
    flat_csv = out_dir / "results_flat.csv"
    ep_csv = out_dir / "endpoints.csv"
    hyp_json = out_dir / "hypotheses.json"
    flat = pd.read_csv(flat_csv)
    ep = pd.read_csv(ep_csv)
    hyp = json.loads(hyp_json.read_text(encoding="utf-8"))

    # DEV-0003: 6 sites x {probe_style, probe_selfstyle, original, gold}
    assert len(flat) == 24, f"Expected 24 rows in results_flat.csv, got {len(flat)}"
    assert len(ep) == 18, f"Expected 18 rows in endpoints.csv, got {len(ep)}"

    # DEV-0003: pre-registered H3a decision (sites B-F, degradation control, GroupID bootstrap)
    ctrl_dir = out_dir / "h3a_control"
    cmd2 = [sys.executable, str(UNLEARN_ROOT / "scripts_opg" / "h3a_control_decision.py"),
            "--workdir", str(study.work), "--seed", "0", "--B", "1000", "--out", str(ctrl_dir)]
    print(f"[STEP-U16] Running DEV-0003 H3a control decision: {' '.join(cmd2)}", flush=True)
    subprocess.run(cmd2, cwd=str(UNLEARN_ROOT), check=True)
    ctrl_json = ctrl_dir / "h3a_control_decision.json"
    conv_csv = ctrl_dir / "convention_table.csv"
    h3a_ctrl = json.loads(ctrl_json.read_text(encoding="utf-8"))
    for col in ("F", "N", "R", "dF", "dN", "dR"):
        n_nan = int(flat[col].isna().sum())
        assert n_nan == 0, f"Unexpected NaN in results_flat.csv column {col}: {n_nan}"

    elapsed = round(time.perf_counter() - t0, 2)
    meta = {
        "step_id": "STEP-U16",
        "completed_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "ultralytics_version": ultralytics.__version__,
        "device": str(study.device),
        "gpu_name": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU",
        "elapsed_seconds": elapsed,
        "elapsed_hours": round(elapsed / 3600.0, 3),
        "results_flat_rows": len(flat),
        "endpoints_rows": len(ep),
        "hypotheses": hyp,
        "h3a_dev0003": {"decision": h3a_ctrl["h3a"], "counts": h3a_ctrl["counts"]},
    }
    meta_path = out_dir / "step_u16_run_meta.json"
    meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

    # Export compact bundle if target parent exists (e.g. /kaggle/working)
    bundle = Path(args.bundle_out)
    if args.bundle_out and bundle.parent.exists():
        with tarfile.open(bundle, "w:gz") as tf:
            for p in (flat_csv, ep_csv, hyp_json, meta_path, study.results, ctrl_json, conv_csv):
                if p.exists():
                    tf.add(p, arcname=p.name)
        print(f"[STEP-U16] Exported compact bundle: {bundle} ({bundle.stat().st_size / 1024:.1f} KiB)", flush=True)

    # Print verbatim machine-readable payload so results can be verified directly from Kaggle logs
    print("\n" + "=" * 76)
    print("STEP_U16_VERBATIM_BUNDLE_START")
    print(json.dumps(
        {
            "meta": meta,
            "hypotheses": hyp,
            "results_flat_csv": flat_csv.read_text(encoding="utf-8"),
            "endpoints_csv": ep_csv.read_text(encoding="utf-8"),
            "h3a_control_decision": h3a_ctrl,
            "convention_table_csv": conv_csv.read_text(encoding="utf-8"),
        },
        indent=2,
    ))
    print("STEP_U16_VERBATIM_BUNDLE_END")
    print("=" * 76)
    return 0


if __name__ == "__main__":
    sys.exit(main())
