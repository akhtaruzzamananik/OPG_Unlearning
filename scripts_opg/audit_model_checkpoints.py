"""Audit trained off-Git YOLO detector checkpoints and emit Template TU12 SHA-256 provenance manifest (STEP-U14+).

Verifies for every expected `(seed, slot)` checkpoint under `--workdir`:
  1. Both `model.pt` and `train_info.json` exist on disk.
  2. `load_detector(model.pt, device='cpu')` loads cleanly as stock `DetectionModel` (NOT `MaskedDetectionModel`).
  3. `Detect` head has `nc == --expected-nc` (default: 5) and 100% finite parameter tensors (0 NaN / 0 Inf).
  4. `train_info.json` has `best_epoch >= --min-best-epoch` and finite positive `seconds`.
  5. All audited checkpoints have 100% pairwise unique `SHA-256` digests (0 accidental duplicate copies).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import torch
import ultralytics
from ultralytics.nn.tasks import DetectionModel

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
OD_ROOT = UNLEARN_ROOT / "odunlearn"
sys.path.insert(0, str(OD_ROOT))

from odunlearn.train import load_detector  # noqa: E402


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _best_val_map50(results_csv: Path) -> float | None:
    if not results_csv.exists():
        return None
    best = None
    with results_csv.open("r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            for k, v in r.items():
                if k.strip() == "metrics/mAP50(B)":
                    try:
                        val = float(v.strip())
                        if best is None or val > best:
                            best = val
                    except ValueError:
                        pass
    return round(best, 5) if best is not None else None


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit EAU off-Git detector checkpoints and write TU12 manifest JSON.")
    ap.add_argument("--workdir", default=str(OD_ROOT / "runs" / "opg_study"), help="Study workdir containing seed<k>/.")
    ap.add_argument("--seeds", type=int, nargs="+", default=[0], help="Seeds to audit (e.g. 0 or 0 1 2).")
    ap.add_argument(
        "--slots",
        nargs="+",
        default=["original", "site-A", "site-B", "site-C", "site-D", "site-E", "site-F"],
        help="Slots per seed ('original' or request rid; use 'sample-0.1' to auto-expand to sample-0.1-s<k>).",
    )
    ap.add_argument("--manifest-tag", default="seed0_pilot", help="TU12 manifest_tag (e.g. seed0_pilot, all_30_yolo11s).")
    ap.add_argument("--expected-nc", type=int, default=5, help="Expected number of classes in Detect head (default: 5).")
    ap.add_argument("--min-best-epoch", type=int, default=10, help="Minimum expected best_epoch (default: 10).")
    ap.add_argument(
        "--out",
        default=str(UNLEARN_ROOT / "01_Project_Management" / "reviews" / "seed0_site_models_manifest.json"),
        help="Output JSON path (TU12).",
    )
    args = ap.parse_args()

    workdir = Path(args.workdir).resolve()
    errors: list[str] = []
    entries: list[dict] = []
    seen_hashes: dict[str, str] = {}

    for seed in args.seeds:
        for raw_slot in args.slots:
            slot = f"sample-0.1-s{seed}" if raw_slot == "sample-0.1" else raw_slot
            sdir = workdir / f"seed{seed}" / ("original" if slot == "original" else f"{slot}/gold")
            model_pt = sdir / "model.pt"
            info_json = sdir / "train_info.json"
            tag = f"seed{seed}/{slot}"

            if not model_pt.exists():
                errors.append(f"Missing model.pt for {tag}: {model_pt}")
                continue
            if not info_json.exists():
                errors.append(f"Missing train_info.json for {tag}: {info_json}")
                continue

            info = json.loads(info_json.read_text(encoding="utf-8"))
            digest = _sha256_file(model_pt)
            if digest in seen_hashes:
                errors.append(f"DUPLICATE SHA-256: {tag} matches {seen_hashes[digest]} ({digest[:16]}...)")
            seen_hashes[digest] = tag

            model = load_detector(model_pt, device="cpu")
            if type(model) is not DetectionModel:
                errors.append(f"{tag}: expected stock DetectionModel, got {type(model).__name__}")
            nc = int(getattr(model.model[-1], "nc", -1))
            if nc != args.expected_nc:
                errors.append(f"{tag}: expected nc=={args.expected_nc}, got {nc}")
            if not all(torch.isfinite(p).all() for p in model.parameters()):
                errors.append(f"{tag}: non-finite (NaN/Inf) weights detected!")

            best_ep = int(info.get("best_epoch", -1))
            secs = float(info.get("seconds", -1.0))
            if best_ep < args.min_best_epoch:
                errors.append(f"{tag}: best_epoch={best_ep} < min_best_epoch={args.min_best_epoch}")
            if secs <= 0:
                errors.append(f"{tag}: invalid train_seconds={secs}")

            entry = {
                "seed": seed,
                "slot": slot,
                "relpath": model_pt.relative_to(workdir).as_posix(),
                "model_sha256": digest,
                "size_bytes": model_pt.stat().st_size,
                "nc": nc,
                "best_epoch": best_ep,
                "train_seconds": round(secs, 2),
                "train_hours": round(secs / 3600.0, 3),
            }
            best_map = _best_val_map50(sdir / "results.csv")
            if best_map is not None:
                entry["best_val_mAP50"] = best_map
            entries.append(entry)
            print(f"  [OK] {tag:24s} | nc={nc} | ep={best_ep:3d} | {entry['train_hours']:5.2f}h | sha256={digest[:16]}...")

    if errors:
        print("\nCHECKPOINT AUDIT = FAIL")
        for err in errors:
            print(f"  [ERROR] {err}")
        return 1

    commit = subprocess.check_output(["git", "-C", str(UNLEARN_ROOT), "rev-parse", "HEAD"], text=True).strip()
    manifest = {
        "manifest_tag": args.manifest_tag,
        "generated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "git_commit": commit,
        "ultralytics_version": ultralytics.__version__,
        "expected_nc": args.expected_nc,
        "total_models": len(entries),
        "unique_sha256_count": len(seen_hashes),
        "total_train_hours": round(sum(e["train_hours"] for e in entries), 3),
        "models": entries,
    }
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"\nCHECKPOINT AUDIT = PASS ({len(entries)}/{len(entries)} unique SHA-256, nc=={args.expected_nc})")
    print(f"Wrote manifest: {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
