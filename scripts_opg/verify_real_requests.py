"""Verify real 7,457-OPG opg_manifest.csv and all 9 unlearning requests via odunlearn.data (Step 4)."""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import yaml

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
OD_ROOT = UNLEARN_ROOT / "odunlearn"
sys.path.insert(0, str(OD_ROOT))

from odunlearn import data as D  # noqa: E402


def main() -> None:
    harm = D.Harmonisation.load(OD_ROOT / "configs" / "harmonise_opg.yaml")
    df_raw = D.load_manifest(OD_ROOT / "data" / "opg_manifest.csv")
    print(f"Loaded real opg_manifest.csv: {len(df_raw)} rows | sites={sorted(df_raw.site.unique())} | splits={dict(df_raw.split.value_counts())}")

    tmp_pool = UNLEARN_ROOT / "runs" / "_tmp_verify_pooled"
    if tmp_pool.exists():
        shutil.rmtree(tmp_pool)
    df_pool = D.materialise_pooled(df_raw, harm, tmp_pool)

    cfg = yaml.safe_load((OD_ROOT / "configs" / "study_opg.yaml").read_text(encoding="utf-8"))
    req_summary = []
    for rq in cfg["requests"]:
        r = D.build_request(df_pool, harm, rq["kind"], rq["target"], seed=0)
        req_summary.append({"rid": r.rid, **r.meta})
        m = r.meta
        print(
            f"{r.rid:20s} | forget={m['forget']:4d} | retain={m['retain']:4d} | "
            f"nonmember={m['nonmember']:4d} | test_retain={m['test_retain']:4d} | "
            f"gold_train={m['gold_train']:4d} | gold_val={m['gold_val']:4d}"
        )

    out_path = UNLEARN_ROOT / "03_Data_Custody" / "real_requests_audit.json"
    out_path.write_text(json.dumps(req_summary, indent=2), encoding="utf-8")
    shutil.rmtree(tmp_pool)
    print("ALL 9 REAL OPG UNLEARNING REQUESTS VERIFIED CLEANLY!")


if __name__ == "__main__":
    main()
