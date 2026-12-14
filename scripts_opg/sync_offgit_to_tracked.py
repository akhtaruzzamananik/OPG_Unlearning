"""Thin Blueprint-compatible CLI wrapper around `merge_and_audit_results.py` (STEP-U19 / STEP-U23).

Syncs off-Git JSONL result shards to `04_Analysis_Figures/reports_tracked/<tag>/` via unmodified
`odunlearn/scripts/summarise.py` while strictly enforcing:
  - Rule 1: `study_opg.yaml` cryptographic freeze against `00_Protocol/gate1_config_freeze.json`
  - Rule 3: raw `results*.jsonl` and `run_provenance.json` remain strictly off-Git
  - Rule 4: `odunlearn/odunlearn/stats.py` 100% unmodified relative to `odunlearn_original_snapshot.zip`
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
sys.path.insert(0, str(Path(__file__).resolve().parent))

import merge_and_audit_results as merger  # noqa: E402


def verify_rule1_freeze() -> None:
    freeze_path = UNLEARN_ROOT / "00_Protocol" / "gate1_config_freeze.json"
    assert freeze_path.exists(), f"RULE 1 VIOLATION: missing {freeze_path}"
    freeze = json.loads(freeze_path.read_text(encoding="utf-8"))
    cfg_path = UNLEARN_ROOT / "odunlearn" / "configs" / "study_opg.yaml"
    h = hashlib.sha256(cfg_path.read_bytes()).hexdigest()
    assert h == freeze["study_opg_yaml_sha256"], (
        f"RULE 1 VIOLATION: study_opg.yaml hash {h} != frozen {freeze['study_opg_yaml_sha256']}"
    )


def main() -> int:
    verify_rule1_freeze()
    return merger.main()


if __name__ == "__main__":
    sys.exit(main())
