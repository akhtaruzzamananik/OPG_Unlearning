"""Aggregate results.jsonl into endpoint tables and pre-registered hypothesis decisions.

Primary endpoints (all read as distance to gold, never 'lower is better'):
  site    F  = mAP50 on forget-site training images (members)
          N  = mAP50 on forget-site held-out images (non-members)
          R  = mAP50 on retained-site test images (utility)
          A  = membership AUC (uncalibrated) forget vs non-member
  class   Fc = forget-class AP50 on held-out images containing it
          Fr = retained-class mAP50 on forget images (entanglement endpoint)
          R  = retained-class mAP50 on all test images
  sample  A  = membership AUC; R = test mAP50
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

BASELINES = ["finetune", "grad_ascent", "random_relabel", "salun", "scrub", "bn_recal", "suppress"]


def _g(m, key, field="mAP50"):
    v = (m or {}).get(key, {})
    return v.get(field, np.nan) if isinstance(v, dict) else np.nan


def flatten(results_path: str | Path) -> pd.DataFrame:
    rows = []
    for line in Path(results_path).read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        m, kind = r["metrics"], r["kind"]
        row = {"seed": r["seed"], "request": r["request"], "kind": kind, "method": r["method"], "seconds": r["seconds"]}
        if kind == "class":
            row.update(Fc=_g(m, "test_forget/forget_cls"), Fc_member=_g(m, "forget/forget_cls"),
                       Fr=_g(m, "forget/retain_cls"), R=_g(m, "test_retain/retain_cls"))
        else:
            row.update(F=_g(m, "forget/all"), N=_g(m, "nonmember/all"), R=_g(m, "test_retain/all"),
                       TF=_g(m, "test_forget/all"))
        mia = r.get("mia") or {}
        row["A"] = (mia.get("uncal") or {}).get("auc", np.nan)
        row["A_goldcal"] = (mia.get("gold_cal") or {}).get("auc", np.nan)
        row["tpr1"] = (mia.get("uncal") or {}).get("tpr@1%", np.nan)
        row["KL_forget"] = (r.get("divergence") or {}).get("forget", np.nan)
        cur = r.get("relearn")
        row["relearn_final"] = cur[-1] if cur else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def add_gaps(df: pd.DataFrame) -> pd.DataFrame:
    """Signed difference to the gold model of the same seed and request."""
    df = df.copy()
    cols = [c for c in ["F", "N", "R", "TF", "Fc", "Fc_member", "Fr", "A"] if c in df]
    gold = df[df.method == "gold"].set_index(["seed", "request"])[cols]
    for c in cols:
        df[f"d{c}"] = [getattr(row, c) - gold.loc[(row.seed, row.request), c] if (row.seed, row.request) in gold.index else np.nan
                       for row in df.itertuples()]
    gR = df[df.method == "gold"].set_index(["seed", "request"])["relearn_final"]
    df["d_relearn"] = [row.relearn_final - gR.get((row.seed, row.request), np.nan) for row in df.itertuples()]
    return df


def endpoint_table(df: pd.DataFrame) -> pd.DataFrame:
    """Mean and sd over seeds of absolute gaps to gold, per request and method."""
    keep = [c for c in ["dF", "dN", "dR", "dFc", "dFr", "dA", "d_relearn", "A_goldcal", "KL_forget", "seconds"] if c in df]
    d = df[df.method != "gold"].copy()
    for c in keep:
        if c.startswith("d"):
            d[c] = d[c].abs()
    agg = d.groupby(["kind", "request", "method"])[keep].agg(["mean", "std"])
    agg.columns = [f"{a}|{b}" for a, b in agg.columns]
    return agg.reset_index()


def _score(row, kind):
    """Scalar 'distance to gold' used for ranking (equal weights on the primary endpoints)."""
    if kind == "site":
        parts = [row.get("dF"), row.get("dN"), row.get("dA")]
    elif kind == "class":
        parts = [row.get("dFc"), row.get("dFr")]
    else:
        parts = [row.get("dA"), row.get("dF")]
    parts = [abs(p) for p in parts if p is not None and np.isfinite(p)]
    return float(np.mean(parts)) if parts else np.nan


def hypotheses(df: pd.DataFrame, ours: str = "eau", util_tol: float = 0.03, class_tol: float = 0.05,
               relearn_tol: float = 0.05) -> list[dict]:
    """Decision rules fixed in the protocol (section 'Pre-registered hypotheses')."""
    out = []
    d = df.copy()
    d["score"] = [_score(r._asdict(), r.kind) for r in d.itertuples()]
    # H1 measurability of site forgetting through task metrics
    site = d[(d.kind == "site")]
    if not site.empty:
        res = []
        for req, g in site.groupby("request"):
            orig = g[g.method == "original"]["dF"].abs()
            gold_sd = df[(df.request == req) & (df.method == "gold")]["F"].std()
            thr = max(2 * (gold_sd if np.isfinite(gold_sd) else 0), 0.02)
            res.append(bool(orig.mean() > thr) if len(orig) else None)
        n_ok = sum(1 for x in res if x)
        out.append({"H": "H1 site forgetting is measurable (|F_orig-F_gold| > max(2 sd_gold, 0.02))",
                    "evidence": f"{n_ok}/{len(res)} sites", "decision": "supported" if n_ok >= max(1, int(np.ceil(2 * len(res) / 3))) else "not supported"})
        # H3a probe
        pr = site[site.method == "probe_style"].groupby("request")["dF"].apply(lambda s: s.abs().mean())
        orr = site[site.method == "original"].groupby("request")["dF"].apply(lambda s: s.abs().mean())
        common = pr.index.intersection(orr.index)
        if len(common):
            wins = int((pr[common] < orr[common]).sum())
            out.append({"H": "H3a style-marginalised original predicts gold better than clean original on forget site",
                        "evidence": f"{wins}/{len(common)} sites", "decision": "supported" if wins >= int(np.ceil(2 * len(common) / 3)) else "not supported"})
        # H3 method comparison
        wins, total = 0, 0
        for req, g in site.groupby("request"):
            sc = g.groupby("method")["score"].mean()
            if ours not in sc:
                continue
            base = sc[[b for b in BASELINES if b in sc]]
            util_ok = (g[g.method == ours]["dR"].abs().mean() <= util_tol)
            total += 1
            wins += int(len(base) > 0 and sc[ours] < base.min() and util_ok)
        if total:
            out.append({"H": f"H3 {ours} is closest to gold on site requests (and |dR|<={util_tol})",
                        "evidence": f"{wins}/{total} sites", "decision": "supported" if wins >= int(np.ceil(2 * total / 3)) else "not supported"})
    cls = d[d.kind == "class"]
    if not cls.empty:
        wins, total = 0, 0
        for req, g in cls.groupby("request"):
            sc = g.groupby("method")[["dFr", "dFc"]].apply(lambda x: x.abs().mean())
            if ours not in sc.index:
                continue
            base = sc.loc[[b for b in ["grad_ascent", "random_relabel", "salun", "scrub"] if b in sc.index]]
            total += 1
            wins += int(len(base) > 0 and sc.loc[ours, "dFr"] < base["dFr"].min() and sc.loc[ours, "dFc"] <= class_tol)
        out.append({"H": f"H2 spatial decoupling protects co-occurring retained objects (|dFr| lowest, |dFc|<={class_tol})",
                    "evidence": f"{wins}/{total} class requests", "decision": "supported" if total and wins == total else "not supported"})
    smp = d[d.kind == "sample"]
    if not smp.empty and ours in set(smp.method) and "finetune" in set(smp.method):
        worse = []
        for col in ["dF", "dR", "dA"]:
            if col in smp:
                a = smp[smp.method == ours][col].abs().mean()
                b = smp[smp.method == "finetune"][col].abs().mean()
                worse.append(bool(np.isfinite(a) and np.isfinite(b) and a - b > util_tol))
        out.append({"H": f"H5 negative control: on sample requests {ours} is never worse than finetune by > {util_tol}",
                    "evidence": f"{sum(worse)} endpoint(s) worse", "decision": "supported" if not any(worse) else "not supported"})
    ours_rl = d[d.method == ours]["d_relearn"].dropna()
    if len(ours_rl):
        ok = float(ours_rl.mean()) <= relearn_tol
        out.append({"H": f"H4 relearning recovery of {ours} within {relearn_tol} of gold",
                    "evidence": f"mean d_relearn={ours_rl.mean():.3f}", "decision": "supported" if ok else "not supported"})
    return out


def report(results_path: str | Path, out_dir: str | Path) -> dict:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    df = add_gaps(flatten(results_path))
    df.to_csv(out_dir / "results_flat.csv", index=False)
    tab = endpoint_table(df)
    tab.to_csv(out_dir / "endpoints.csv", index=False)
    hyp = hypotheses(df)
    (out_dir / "hypotheses.json").write_text(json.dumps(hyp, indent=1))
    return {"flat": df, "endpoints": tab, "hypotheses": hyp}
