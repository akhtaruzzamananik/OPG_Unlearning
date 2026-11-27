"""Endpoint tables + hypothesis decisions.  python scripts/summarise.py runs/opg_study/results.jsonl --out runs/opg_study/report"""
import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from odunlearn.stats import report  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("results")
ap.add_argument("--out", default=None)
a = ap.parse_args()
out = a.out or str(Path(a.results).parent / "report")
r = report(a.results, out)
pd.set_option("display.width", 220, "display.max_columns", 40, "display.precision", 3)
flat = r["flat"]
cols = [c for c in ["request", "method", "F", "N", "R", "Fc", "Fr", "A", "dF", "dN", "dR", "dFc", "dFr", "dA",
                    "A_goldcal", "KL_forget", "relearn_final", "seconds"] if c in flat]
print(flat[cols].sort_values(["request", "method"]).to_string(index=False))
print("\nHypotheses")
for h in r["hypotheses"]:
    print(f"  [{h['decision']:>13}] {h['H']}  ({h['evidence']})")
print(f"\nwritten to {out}")
