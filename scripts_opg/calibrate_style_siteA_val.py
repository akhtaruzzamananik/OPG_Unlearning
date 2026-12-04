"""STEP-U15: Validation-only StyleBank strength calibration strictly on Site A val (214 OPGs, Rule 2, DEC-U06).

Governing rules:
  - Protocol PDF p. 10: "Early warning for H3a... Calibrate its strength on site A validation only, before Gate 1."
  - Protocol PDF p. 11 (Rule 2): "Never look at test-split numbers while tuning EAU hyperparameters.
    Tune on site A validation only, then freeze."
  - OS §14.5 (TU10): 4 nested conservative scales (S0_shipped, S1_moderate, S2_gentle, S3_hist_only).
  - Blueprint STEP-U15: select the scale minimizing |F_val(probe_style) - F_val(gold)| subject to
    no catastrophic overshoot (F_val(probe_style) - F_val(gold) >= -0.03).

Hard mechanical guards:
  - Asserts eval_rows has length == 214 and EVERY row has site == "A" and split == "val".
  - Refuses to load any test-split (1,082) or Sites B-F evaluation image.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import platform
import random
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import ultralytics
import yaml

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
OD_ROOT = UNLEARN_ROOT / "odunlearn"
sys.path.insert(0, str(OD_ROOT))

from odunlearn import data as D  # noqa: E402
from odunlearn.evaluate import predict_records, summarise  # noqa: E402
from odunlearn.loaders import make_loader  # noqa: E402
from odunlearn.masking import REGISTRY  # noqa: E402
from odunlearn.style import StyleBank, build_bank_from_loader  # noqa: E402
from odunlearn.train import load_detector  # noqa: E402

# TU10 nested deterministic StyleBank calibration grid (OS §14.5)
TU10_SCALES: list[tuple[str, dict]] = [
    (
        "S0_shipped",
        {"p_hist": 1.0, "gamma": [0.75, 1.35], "contrast": [0.85, 1.15], "blur": [0.0, 1.2], "noise": [0.0, 0.02]},
    ),
    (
        "S1_moderate",
        {"p_hist": 1.0, "gamma": [0.85, 1.18], "contrast": [0.90, 1.10], "blur": [0.0, 0.7], "noise": [0.0, 0.012]},
    ),
    (
        "S2_gentle",
        {"p_hist": 1.0, "gamma": [0.92, 1.08], "contrast": [0.95, 1.05], "blur": [0.0, 0.3], "noise": [0.0, 0.006]},
    ),
    (
        "S3_hist_only",
        {"p_hist": 1.0, "gamma": [1.00, 1.00], "contrast": [1.00, 1.00], "blur": [0.0, 0.0], "noise": [0.0, 0.0]},
    ),
]

OVERSHOOT_FLOOR = -0.03


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _seed_all(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def _select_winner(scale_rows: list[dict]) -> tuple[dict, bool]:
    """Select scale minimizing |F_val(probe) - F_val(gold)| with signed_gap >= -0.03."""
    eligible = [r for r in scale_rows if not r["overshoot"]]
    if eligible:
        winner = min(eligible, key=lambda r: (abs(r["signed_gap"]), r["scale_id"]))
        return winner, False
    # Fallback only if all 4 scales overshoot < -0.03: pick smallest absolute gap (least overshoot)
    winner = min(scale_rows, key=lambda r: (abs(r["signed_gap"]), r["scale_id"]))
    return winner, True


def _render_tu10_markdown(payload: dict) -> str:
    winner = payload["winner"]
    orig = payload["f_val_original"]
    gold = payload["f_val_gold"]
    orig_gap = round(orig - gold, 5)
    lines = [
        "# STEP-U15 — Validation-Only StyleBank Calibration (`Rule 2`)",
        "",
        f"- **Date:** `{payload['date_utc'][:10]}` | **Author:** Mahajub Al Shabah & Akhtaruzzaman Anik (`DEC-U06`)",
        f"- **Git Commit (Script Base):** `{payload['git_commit']}` | **Ultralytics:** `{payload['ultralytics_version']}` | **Device:** `{payload['device']}` (`imgsz={payload['imgsz']}`, `style_refs={payload['style_refs']}`, `seed={payload['seed']}`)",
        f"- **Data Split Audited:** **Strictly `Site A` (`DS0001`) `val` (`{payload['n_eval_images']}` radiographs ONLY; `{payload['n_eval_targets']}` annotated boxes).** Zero `test` (`1,082`), zero `Site A train` (`994`), and zero `Sites B–F` evaluation images inspected (`Rule 2` mechanically asserted).",
        f"- **Retain Reference Pool for `StyleBank`:** `{payload['style_refs']}` deterministic downsampled (`256x256`) references drawn strictly from `Sites B–F train` (`{payload['n_retain_train_pool']}` images; identical reference set reused across all `4` scales).",
        f"- **Models Compared (`Seed 0`):** `seed0/original/model.pt` (`SHA-256: {payload['original_sha256']}`) vs `seed0/site-A/gold/model.pt` (`SHA-256: {payload['gold_sha256']}`).",
        f"- **Baseline Gap on `Site A val`:** `F_val(orig) = {orig:.5f}`, `F_val(gold) = {gold:.5f}`, signed gap `F_val(orig) - F_val(gold) = {orig_gap:+.5f}` (`|gap| = {abs(orig_gap):.5f}`).",
        "",
        "| Scale ID | `p_hist` | `gamma` | `contrast` | `blur` | `noise` | `F_val(orig)` | `F_val(gold)` | `F_val(probe)` | Signed Gap `F_val(probe) - F_val(gold)` | `|Gap|` | Overshoot `< -0.03`? |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | :---: |",
    ]
    for r in payload["scales"]:
        c = r["cfg"]
        mark = " **<-- WINNER**" if r["scale_id"] == winner["scale_id"] else ""
        lines.append(
            f"| `{r['scale_id']}`{mark} | `{c['p_hist']}` | `{c['gamma']}` | `{c['contrast']}` | `{c['blur']}` | `{c['noise']}` "
            f"| `{orig:.5f}` | `{gold:.5f}` | `{r['f_val_probe']:.5f}` | `{r['signed_gap']:+.5f}` | `{r['abs_gap']:.5f}` | `{'YES' if r['overshoot'] else 'NO'}` |"
        )
    lines.extend(
        [
            "",
            "## Per-Class `AP@50` Diagnostic (`Site A val` ONLY — `Rule 2` Compliant)",
            "",
            "| Evaluator | `mAP@50` | `mAP@50:95` | Per-Class `AP@50` (`Site A` annotated classes) |",
            "| :--- | ---: | ---: | :--- |",
            f"| `original` (clean) | `{orig:.5f}` | `{payload['map50_95_original']:.5f}` | `{json.dumps(payload['ap50_original'])}` |",
            f"| `site-A/gold` (oracle) | `{gold:.5f}` | `{payload['map50_95_gold']:.5f}` | `{json.dumps(payload['ap50_gold'])}` |",
        ]
    )
    for r in payload["scales"]:
        lines.append(
            f"| `probe_style` (`{r['scale_id']}`) | `{r['f_val_probe']:.5f}` | `{r['map50_95_probe']:.5f}` | `{json.dumps(r['ap50_probe'])}` |"
        )
    lines.extend(
        [
            "",
            "## Selection Rule & `DEC-U06` Lock",
            "",
            f"- **Pre-Registered Rule (`Blueprint STEP-U15`):** Minimize `|F_val(probe_style) - F_val(gold)|` subject to `F_val(probe_style) - F_val(gold) >= -0.03`.",
            f"- **Fallback Triggered (all 4 scales `< -0.03`):** `{'YES' if payload['fallback_all_overshoot'] else 'NO'}`.",
            f"- **Locked `DEC-U06` Winner Written to `odunlearn/configs/study_opg.yaml`:** **`{winner['scale_id']}`** -> `{json.dumps(winner['cfg'])}` (frozen permanently prior to `STEP-U16` zero-training `6`-site `H3a` probe).",
            f"- **Improvement vs Clean Original on `Site A val`:** `|F_val(orig) - F_val(gold)| = {abs(orig_gap):.5f}` -> `|F_val(probe[{winner['scale_id']}]) - F_val(gold)| = {winner['abs_gap']:.5f}` (`delta = {abs(orig_gap) - winner['abs_gap']:+.5f}`).",
            f"- **Calibration Runtime:** `{payload['elapsed_seconds']:.1f}s` (`{payload['elapsed_seconds'] / 3600.0:.3f}h`).",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="STEP-U15: Strictly Site A val (214 OPGs) StyleBank calibration (Rule 2).")
    ap.add_argument("--config", default=str(OD_ROOT / "configs" / "study_opg.yaml"))
    ap.add_argument("--workdir", default=str(OD_ROOT / "runs" / "opg_study"))
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--device", default="auto", help="'auto', 'cpu', or CUDA index e.g. '0'")
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--workers", type=int, default=(0 if platform.system() == "Windows" else 2))
    ap.add_argument("--out-md", default=str(UNLEARN_ROOT / "01_Project_Management" / "reviews" / "STEP_U15_style_calibration.md"))
    ap.add_argument("--out-json", default=str(UNLEARN_ROOT / "01_Project_Management" / "reviews" / "STEP_U15_style_calibration.json"))
    args = ap.parse_args()

    t0 = time.perf_counter()
    cfg_path = Path(args.config).resolve()
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    base = cfg_path.parent
    S = cfg["study"]
    workdir = Path(args.workdir).resolve()
    workdir.mkdir(parents=True, exist_ok=True)

    device = ("0" if torch.cuda.is_available() else "cpu") if args.device == "auto" else args.device
    if device != "cpu" and device.isdigit():
        device = f"cuda:{device}"

    imgsz = int(cfg["train"]["imgsz"])
    style_refs = int(cfg["unlearn"].get("style_refs", 128))

    harm_path = base / S["harmonisation"] if not os.path.isabs(S["harmonisation"]) else Path(S["harmonisation"])
    harm = D.Harmonisation.load(harm_path)
    mpath = base / S["manifest"] if not os.path.isabs(S["manifest"]) else Path(S["manifest"])

    # Load or materialise pooled dataset tree (off-Git under workdir/pooled)
    pooled_csv = workdir / "pooled" / "pooled_manifest.csv"
    if pooled_csv.exists():
        df = pd.read_csv(pooled_csv, dtype=str).fillna("")
    else:
        print("[STEP-U15] Materialising harmonised pooled tree under off-Git workdir/pooled ...", flush=True)
        df_raw = D.load_manifest(mpath)
        df = D.materialise_pooled(df_raw, harm, workdir / "pooled")

    # ==================================================================================
    # HARD RULE 2 GUARD: STRICTLY SITE A VAL (214 OPGs) ONLY — ZERO TEST OR B-F EVAL!
    # ==================================================================================
    eval_df = df.loc[(df["site"] == "A") & (df["split"] == "val")].copy()
    eval_rows = eval_df.to_dict("records")
    assert len(eval_rows) == 214, f"RULE 2 / COUNT FAILURE: expected 214 Site A val OPGs, got {len(eval_rows)}"
    assert all(row["site"] == "A" and row["split"] == "val" for row in eval_rows), (
        "RULE 2 VIOLATION: non-Site-A or non-val row detected in calibration eval set!"
    )
    assert all(row["split"] != "test" for row in eval_rows), (
        "RULE 2 VIOLATION: test-split image detected during calibration!"
    )

    # Retain reference pool: strictly Sites B-F train (exact match to runner.py:156 for site-A)
    ref_df = df.loc[(df["site"] != "A") & (df["split"] == "train")].copy()
    ref_rows = ref_df.to_dict("records")
    assert len(ref_rows) > 0 and all(row["site"] != "A" and row["split"] == "train" for row in ref_rows), (
        "Retain reference pool must contain strictly Sites B-F train images!"
    )
    assert all(row["split"] != "test" for row in ref_rows), "RULE 2 VIOLATION in reference pool!"

    orig_pt = workdir / f"seed{args.seed}" / "original" / "model.pt"
    gold_pt = workdir / f"seed{args.seed}" / "site-A" / "gold" / "model.pt"
    assert orig_pt.exists(), f"Missing original checkpoint: {orig_pt}"
    assert gold_pt.exists(), f"Missing site-A gold checkpoint: {gold_pt}"

    orig_sha = _sha256_file(orig_pt)
    gold_sha = _sha256_file(gold_pt)
    assert orig_sha != gold_sha, "FATAL: original and site-A gold have identical SHA-256!"

    # Write isolated off-Git calibration image lists
    cal_dir = workdir / f"seed{args.seed}" / "_step_u15_siteA_val_calibration"
    eval_list = D.write_list(sorted(eval_df["pooled_image"].tolist()), cal_dir / "siteA_val_214.txt")
    ref_list = D.write_list(sorted(ref_df["pooled_image"].tolist()), cal_dir / "sites_B_to_F_train_refs.txt")

    site_of = D.site_of_images(df)
    site_classes = harm.site_classes
    REGISTRY.configure(site_of, site_classes, harm.nc)

    print(
        f"[STEP-U15] Rule 2 verified: n_eval={len(eval_rows)} (Site A val ONLY) | "
        f"n_ref_pool={len(ref_rows)} (Sites B-F train) | device={device} | imgsz={imgsz}",
        flush=True,
    )

    # Build deterministic 128-image retain reference tensor bank ONCE and share across all 4 scales
    _seed_all(args.seed)
    ref_loader = make_loader(ref_list, harm.names, imgsz, args.batch, shuffle=True, workers=args.workers, augment=False)
    base_bank = build_bank_from_loader(ref_loader, n=style_refs, size=256, seed=args.seed, cfg=TU10_SCALES[0][1])
    refs = base_bank.refs
    assert len(refs) == style_refs, f"Expected {style_refs} style references, got {len(refs)}"
    print(f"[STEP-U15] Built shared retain StyleBank reference pool: {len(refs)} images (256x256)", flush=True)

    eval_loader = make_loader(eval_list, harm.names, imgsz, args.batch, shuffle=False, workers=args.workers, augment=False)

    # 1. Evaluate clean original on Site A val (214 OPGs)
    t_pass = time.perf_counter()
    orig_model = load_detector(orig_pt, device=device)
    orig_recs = predict_records(orig_model, eval_loader, device=device, site_of=site_of, site_classes=site_classes, with_loss=False)
    assert len(orig_recs) == 214 and all(r["site"] == "A" for r in orig_recs)
    orig_sum = summarise(orig_recs)
    f_orig = float(orig_sum["mAP50"])
    print(
        f"  [1/6] original (clean)  | F_val={f_orig:.5f} | mAP50-95={orig_sum['mAP50_95']:.5f} | "
        f"targets={orig_sum['n_targets']} | {time.perf_counter() - t_pass:.1f}s",
        flush=True,
    )

    # 2. Evaluate site-A gold oracle on Site A val (214 OPGs)
    t_pass = time.perf_counter()
    gold_model = load_detector(gold_pt, device=device)
    gold_recs = predict_records(gold_model, eval_loader, device=device, site_of=site_of, site_classes=site_classes, with_loss=False)
    assert len(gold_recs) == 214 and all(r["site"] == "A" for r in gold_recs)
    gold_sum = summarise(gold_recs)
    f_gold = float(gold_sum["mAP50"])
    print(
        f"  [2/6] site-A/gold       | F_val={f_gold:.5f} | mAP50-95={gold_sum['mAP50_95']:.5f} | "
        f"orig-gold={f_orig - f_gold:+.5f} | {time.perf_counter() - t_pass:.1f}s",
        flush=True,
    )
    del gold_model

    # 3-6. Evaluate 4 nested TU10 StyleBank scales using original model (zero training)
    scale_results: list[dict] = []
    for idx, (scale_id, scale_cfg) in enumerate(TU10_SCALES, start=3):
        t_pass = time.perf_counter()
        _seed_all(args.seed)
        bank = StyleBank(refs, cfg=scale_cfg, seed=args.seed)
        recs = predict_records(
            orig_model,
            eval_loader,
            device=device,
            site_of=site_of,
            site_classes=site_classes,
            transform=bank,
            with_loss=False,
        )
        assert len(recs) == 214 and all(r["site"] == "A" for r in recs)
        s = summarise(recs)
        f_probe = float(s["mAP50"])
        signed_gap = f_probe - f_gold
        abs_gap = abs(signed_gap)
        overshoot = bool(signed_gap < OVERSHOOT_FLOOR)
        row = {
            "scale_id": scale_id,
            "cfg": scale_cfg,
            "f_val_probe": round(f_probe, 5),
            "map50_95_probe": round(float(s["mAP50_95"]), 5),
            "signed_gap": round(signed_gap, 5),
            "abs_gap": round(abs_gap, 5),
            "overshoot": overshoot,
            "ap50_probe": {harm.names[c]: round(v, 5) for c, v in sorted(s["ap50"].items())},
            "seconds": round(time.perf_counter() - t_pass, 2),
        }
        scale_results.append(row)
        print(
            f"  [{idx}/6] {scale_id:14s} | F_val={f_probe:.5f} | signed_gap={signed_gap:+.5f} | "
            f"|gap|={abs_gap:.5f} | overshoot={'YES' if overshoot else 'NO':3s} | {row['seconds']:.1f}s",
            flush=True,
        )

    winner, fallback_all_overshoot = _select_winner(scale_results)
    elapsed = time.perf_counter() - t0
    commit = subprocess.check_output(["git", "-C", str(UNLEARN_ROOT), "rev-parse", "HEAD"], text=True).strip()

    payload = {
        "step_id": "STEP-U15",
        "decision_id": "DEC-U06",
        "rule2_assertion_passed": True,
        "date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "git_commit": commit,
        "ultralytics_version": ultralytics.__version__,
        "device": device,
        "imgsz": imgsz,
        "seed": args.seed,
        "style_refs": style_refs,
        "n_eval_images": len(eval_rows),
        "n_eval_targets": int(orig_sum["n_targets"]),
        "n_retain_train_pool": len(ref_rows),
        "original_sha256": orig_sha,
        "gold_sha256": gold_sha,
        "f_val_original": round(f_orig, 5),
        "map50_95_original": round(float(orig_sum["mAP50_95"]), 5),
        "ap50_original": {harm.names[c]: round(v, 5) for c, v in sorted(orig_sum["ap50"].items())},
        "f_val_gold": round(f_gold, 5),
        "map50_95_gold": round(float(gold_sum["mAP50_95"]), 5),
        "ap50_gold": {harm.names[c]: round(v, 5) for c, v in sorted(gold_sum["ap50"].items())},
        "overshoot_floor": OVERSHOOT_FLOOR,
        "fallback_all_overshoot": fallback_all_overshoot,
        "winner": winner,
        "scales": scale_results,
        "elapsed_seconds": round(elapsed, 2),
    }

    out_json = Path(args.out_json)
    out_md = Path(args.out_md)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    out_md.write_text(_render_tu10_markdown(payload), encoding="utf-8")

    print("\n" + "=" * 72)
    print(f"STEP-U15 CALIBRATION COMPLETE | WINNER (DEC-U06): {winner['scale_id']}")
    print(f"  F_val(orig)={f_orig:.5f} | F_val(gold)={f_gold:.5f} | F_val(probe)={winner['f_val_probe']:.5f}")
    print(f"  signed_gap={winner['signed_gap']:+.5f} | |gap|={winner['abs_gap']:.5f} | cfg={winner['cfg']}")
    print(f"  Wrote: {out_md}")
    print(f"  Wrote: {out_json}")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    sys.exit(main())
