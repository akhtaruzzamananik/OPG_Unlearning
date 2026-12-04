"""DEV-0003: H3a decision with a degradation control, group-bootstrap CIs and a convention table.

Pre-registered rule (log before running STEP-U16):
  Sites counted: B, C, D, E, F (site A excluded: used for StyleBank calibration under Rule 2).
  F = mAP50 of the ORIGINAL model on forget-site training images, under each input condition:
      original (clean), probe_style (cross-site restyling), probe_selfstyle (same perturbation,
      histograms matched to the forgotten site itself), and the gold model on clean images.
  Per site, on identical GroupID resamples (B = 1000):
      d_orig = |F_style - F_gold| - |F_orig - F_gold|      (style moves towards gold)
      d_self = |F_style - F_gold| - |F_self - F_gold|      (and beats plain degradation)
  PASS       if the 95% CI upper bound of BOTH d_orig and d_self is < 0
  FAIL       if the 95% CI lower bound of EITHER is > 0
  UNDECIDED  otherwise
  H3a SUPPORTED if PASS >= 4 of 5 sites; KILLED if FAIL >= 2; otherwise INCONCLUSIVE (Gate 1 decision
  by the supervisors, documented).

Also writes the per-class 'convention table': AP50 ratio to the original model for gold, style and
self-style. Gold collapsing some classes to ~0 while keeping others points to site-specific labelling
conventions, which photometric restyling cannot reproduce.

Usage:
  python scripts_opg/h3a_control_decision.py --workdir odunlearn/runs/opg_study --seed 0 \
      --out 04_Analysis_Figures/reports_tracked/seed0_h3a_control
"""
from __future__ import annotations

import argparse
import json
import pickle
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "odunlearn"))
from odunlearn.evaluate import summarise  # noqa: E402

CONDITIONS = {"original": "original", "style": "probe_style", "self": "probe_selfstyle", "gold": "gold"}


def load(path: Path):
    with open(path, "rb") as f:
        return pickle.load(f)


def site_decision(recs: dict, groups: dict, B: int, seed: int) -> dict:
    by_cond = {k: {r["file"]: r for r in v} for k, v in recs.items()}
    files = sorted(set.intersection(*[set(d) for d in by_cond.values()]))
    by_g: dict[str, list[str]] = {}
    for f in files:
        by_g.setdefault(groups.get(f, f), []).append(f)
    keys = list(by_g)

    def F(cond, pick):
        return summarise([by_cond[cond][f] for f in pick])["mAP50"]

    point = {c: F(c, files) for c in CONDITIONS}
    rng = np.random.default_rng(seed)
    d_orig, d_self = [], []
    for _ in range(B):
        pick = [f for k in rng.integers(0, len(keys), len(keys)) for f in by_g[keys[k]]]
        v = {c: F(c, pick) for c in CONDITIONS}
        if not all(np.isfinite(x) for x in v.values()):
            continue
        gs = abs(v["style"] - v["gold"])
        d_orig.append(gs - abs(v["original"] - v["gold"]))
        d_self.append(gs - abs(v["self"] - v["gold"]))
    ci = lambda a: (float(np.quantile(a, 0.025)), float(np.quantile(a, 0.975)))
    co, cs = ci(np.array(d_orig)), ci(np.array(d_self))
    if co[1] < 0 and cs[1] < 0:
        verdict = "PASS"
    elif co[0] > 0 or cs[0] > 0:
        verdict = "FAIL"
    else:
        verdict = "UNDECIDED"
    return {"n_images": len(files), "n_groups": len(keys), "n_boot": len(d_orig),
            "F": point, "d_orig_ci95": co, "d_self_ci95": cs, "verdict": verdict}


def convention_table(recs: dict, names: list[str]) -> dict:
    ap = {c: summarise(v)["ap50"] for c, v in recs.items()}
    out = {}
    for k in sorted(ap["original"]):
        base = ap["original"][k]
        out[names[k] if k < len(names) else str(k)] = {
            "ap50_original": base,
            **{f"ratio_{c}": (ap[c].get(k, 0.0) / base if base > 0 else None) for c in ("gold", "style", "self")}}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--sites", nargs="*", default=["B", "C", "D", "E", "F"])
    ap.add_argument("--B", type=int, default=1000)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    wd = Path(a.workdir)
    pm = pd.read_csv(wd / "pooled" / "pooled_manifest.csv", dtype=str).fillna("")
    groups = dict(zip(pm.pooled_image, pm.group))
    names = json.loads((wd / "pooled" / "harmonisation.json").read_text())["names"]
    result = {"rule": "PASS>=4/5 supported; FAIL>=2 killed; else inconclusive", "sites": {}, "convention": {}}
    for s in a.sites:
        rdir = wd / f"seed{a.seed}" / f"site-{s}"
        paths = {c: rdir / d / "records_forget.pkl" for c, d in CONDITIONS.items()}
        missing = [str(p) for p in paths.values() if not p.exists()]
        if missing:
            result["sites"][s] = {"verdict": "MISSING", "missing": missing}
            continue
        recs = {c: load(p) for c, p in paths.items()}
        result["sites"][s] = site_decision(recs, groups, a.B, a.seed)
        result["convention"][s] = convention_table(recs, names)
        print(f"site {s}: {result['sites'][s]['verdict']}  F={ {k: round(v, 3) for k, v in result['sites'][s]['F'].items()} }"
              f"  d_orig CI={tuple(round(x, 3) for x in result['sites'][s]['d_orig_ci95'])}"
              f"  d_self CI={tuple(round(x, 3) for x in result['sites'][s]['d_self_ci95'])}", flush=True)
    v = [x["verdict"] for x in result["sites"].values()]
    n_pass, n_fail = v.count("PASS"), v.count("FAIL")
    result["h3a"] = ("SUPPORTED" if n_pass >= 4 else "KILLED" if n_fail >= 2 else "INCONCLUSIVE")
    result["counts"] = {"PASS": n_pass, "FAIL": n_fail, "UNDECIDED": v.count("UNDECIDED"), "MISSING": v.count("MISSING")}
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "h3a_control_decision.json").write_text(json.dumps(result, indent=1))
    rows = [{"site": s, "class": c, **vals} for s, t in result["convention"].items() for c, vals in t.items()]
    pd.DataFrame(rows).to_csv(out / "convention_table.csv", index=False)
    print(f"H3a: {result['h3a']}  {result['counts']}")


if __name__ == "__main__":
    main()
