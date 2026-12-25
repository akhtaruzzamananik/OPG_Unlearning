"""DEV-0005 confirmatory decisions that the existing auditors do not cover.

Inputs: one or more `results_flat.csv` files written by unmodified scripts/summarise.py
(seeds 1-2 of runs/opg_study, and seed 0 of runs/opg_study_v8s). Seed 0 of the YOLO11s study is
development data for eau_v2 and is reported, never counted, here.

H6  Gradient-ascent replication (the surprise of seed 0 must replicate before it is claimed):
    per confirmatory run, grad_ascent has |dF| <= 0.10 AND |dR| <= 0.03 on >= 4 of 6 site requests.
    SUPPORTED if this holds in every confirmatory run supplied.

C1  Component table (no decision; secondary): every arm present among grad_ascent and eau_v2 variants:
    mean over site requests of the H3 score (mean of |dF|, |dN|, |dA|) and |dR| for
    grad_ascent (no KD, no projection), eau_v2@no_kd (projection only), eau_v2@no_proj (KD only), eau_v2.

H3' (eau_v2 closest to gold on sites) is decided by the unmodified auditor:
    python scripts_opg/audit_h1_h3_ci_stratified.py --workdir odunlearn/runs/opg_study --seeds 1 2 \
        --ours eau_v2 --out <dir>      (and --workdir odunlearn/runs/opg_study_v8s --seeds 0 for YOLOv8s)
    SUPPORTED as in DEV-0003 item 5: non-majority sites A,B,C,E,F need >= 4 CI-backed PASS; site D separate.

Usage:
  python scripts_opg/confirm_decisions.py --run y11_s1s2=<results_flat.csv> --run v8s_s0=<results_flat.csv> --out <dir>
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

ARMS = ["grad_ascent", "eau_v2@no_kd", "eau_v2@no_proj", "eau_v2"]


def h6_for_seed(site: pd.DataFrame) -> dict:
    ga = site[site.method == "grad_ascent"]
    ok = ((ga.dF.abs() <= 0.10) & (ga.dR.abs() <= 0.03))
    return {"n_sites": int(len(ga)), "n_ok": int(ok.sum()),
            "per_site": {r: bool(o) for r, o in zip(ga.request, ok)}, "pass": bool(ok.sum() >= 4)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="append", required=True, help="LABEL=path/to/results_flat.csv")
    ap.add_argument("--exclude-seed0-of", default="y11", help="label prefix whose seed 0 is development data")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = {"H6": {}, "C1": {}}
    h6_all = []
    for spec in a.run:
        label, path = spec.split("=", 1)
        df = pd.read_csv(path)
        if label.startswith(a.exclude_seed0_of):
            df = df[df.seed != 0]
        site = df[df.kind == "site"]
        for seed, g in site.groupby("seed"):
            key = f"{label}/seed{seed}"
            res = h6_for_seed(g)
            out["H6"][key] = res
            h6_all.append(res["pass"])
            rows = []
            for m in ARMS:
                gm = g[g.method == m]
                if gm.empty:
                    continue
                score = gm[["dF", "dN", "dA"]].abs().mean(axis=1)
                rows.append({"method": m, "mean_site_score": round(float(score.mean()), 4),
                             "mean_abs_dR": round(float(gm.dR.abs().mean()), 4), "n_sites": int(len(gm))})
            out["C1"][key] = rows
    out["H6_decision"] = "SUPPORTED" if h6_all and all(h6_all) else "NOT_SUPPORTED"
    od = Path(a.out)
    od.mkdir(parents=True, exist_ok=True)
    (od / "confirm_decisions.json").write_text(json.dumps(out, indent=1))
    for k, v in out["H6"].items():
        print(f"H6 {k}: {v['n_ok']}/{v['n_sites']} sites  pass={v['pass']}")
    for k, rows in out["C1"].items():
        print(f"C1 {k}:")
        for r in rows:
            print(f"   {r['method']:<16} score={r['mean_site_score']:.4f}  |dR|={r['mean_abs_dR']:.4f}")
    print("H6:", out["H6_decision"])


if __name__ == "__main__":
    main()
