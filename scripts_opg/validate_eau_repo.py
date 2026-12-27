"""Comprehensive v2.0.0 repository, custody, pre-registration, 42-step/20-field, and link validator for E:\\OPG_Unlearning."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
import urllib.parse
import zipfile
from pathlib import Path


EXPECTED_CLASSES_SHA256 = "c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af"
EXPECTED_HARMONISE_SHA256 = "89dfe4b3f516deb67bc3fd29bdeda4f588d701b4e592320b778717b9b3abb16a"
EXPECTED_BUNDLE_SHA256 = "caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194"

TOTAL_STEPS = 42
COMPLETED_BASELINE_STEPS = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20}

REQUIRED_20_STEP_FIELDS = [
    "**Objective:**",
    "**Why this step exists:**",
    "**Governing section references:**",
    "**Prerequisites:**",
    "**Estimated difficulty, wall-time, and GPU budget (provisional):**",
    "**Parallelizable and ownership:**",
    "**Inputs:**",
    "**Expected outputs:**",
    "**Repository/file changes:**",
    "**Execution procedure:**",
    "**Planning/review prompt:**",
    "**Implementation prompt:**",
    "**Human-only actions and decisions:**",
    "**Version-control and off-Git custody expectations:**",
    "**Documentation and registry updates:**",
    "**Verification checklist:**",
    "**Common mistakes:**",
    "**Recovery procedure:**",
    "**Definition of Done:**",
    "**Next step:**",
]

CSV_SCHEMAS: dict[str, tuple[list[str], int | None]] = {
    "01_Project_Management/gates.csv": (
        ["GateID", "GateName", "Stage", "BlockingFor", "TargetStep", "Status", "AssessedDate", "ReviewArtifact", "SignOffBy", "Notes"],
        6,
    ),
    "01_Project_Management/decisions.csv": (
        ["DecisionID", "Title", "Category", "RecommendedOption", "ChosenOption", "Owner", "BlockingGate", "Status", "LockedDate", "EvidenceArtifact"],
        16,
    ),
    "01_Project_Management/risk_register.csv": (
        ["RiskID", "Category", "Description", "Likelihood", "Impact", "TriggerStep", "Mitigation", "Fallback", "Owner", "Status"],
        15,
    ),
    "01_Project_Management/compute_ledger.csv": (
        ["SessionID", "DateUTC", "Executor", "Platform", "GPUModel", "StepID", "Workdir", "ModelOrRunTag", "ImgSz", "AMP", "EpochsRun", "WallClockHours", "CheckpointSHA256", "ResultsSynced", "Notes"],
        None,
    ),
    "02_Literature/unlearning_systematic_search/papers.csv": (
        ["PaperID", "FirstAuthor", "Year", "Title", "Venue", "DOI_or_ArXiv", "QuerySource", "TaskDomain", "UnlearningGranularity", "ScreeningStatus", "SummaryFile"],
        43,
    ),
    "02_Literature/unlearning_systematic_search/screening.csv": (
        ["PaperID", "Reviewer1", "Reviewer2", "Stage1Decision", "Stage2Decision", "ExclusionCode", "ConsensusNotes"],
        43,
    ),
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_normalized_text(data: bytes) -> str:
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def github_heading_slug(heading_text: str) -> str:
    cleaned = re.sub(r"[`*_~]", "", heading_text.strip().lower())
    cleaned = re.sub(r"[^\w\s-]", "", cleaned)
    cleaned = re.sub(r"\s+", "-", cleaned)
    return cleaned


def collect_markdown_anchors(text: str) -> set[str]:
    anchors: set[str] = set()
    for m in re.finditer(r'<a\s+id="([^"]+)"\s*></a>', text):
        anchors.add(m.group(1))
    for line in text.splitlines():
        m = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if m:
            anchors.add(github_heading_slug(m.group(1)))
    return anchors


def check_markdown_links(md_path: Path, errors: list[str]) -> tuple[int, int]:
    text = md_path.read_text(encoding="utf-8")
    file_pattern = re.compile(r"\]\((file:///[^)#\s]+)(?:#[^)\s]+)?\)")
    anchor_pattern = re.compile(r"\]\(#([^)\s]+)\)")
    anchors = collect_markdown_anchors(text)

    checked_files = 0
    for match in file_pattern.finditer(text):
        uri = match.group(1)
        raw_path = urllib.parse.unquote(uri.removeprefix("file:///"))
        target = Path(raw_path)
        checked_files += 1
        if not target.exists():
            errors.append(f"Broken file link in {md_path.name}: {uri} -> {target}")

    checked_anchors = 0
    for match in anchor_pattern.finditer(text):
        frag = match.group(1)
        checked_anchors += 1
        if frag not in anchors:
            errors.append(f"Broken internal anchor in {md_path.name}: #{frag}")

    return checked_files, checked_anchors


def validate_blueprint_steps(bp_text: str, errors: list[str]) -> None:
    heading_positions: list[tuple[int, int]] = []
    for idx in range(1, TOTAL_STEPS + 1):
        anchor = f'<a id="step-u{idx:02d}"></a>'
        heading_prefix = f"## STEP-U{idx:02d} — "
        if anchor not in bp_text:
            errors.append(f"Missing HTML anchor in Blueprint: {anchor}")
        pos = bp_text.find(heading_prefix)
        if pos == -1:
            errors.append(f"Missing step heading in Blueprint: {heading_prefix}")
        else:
            heading_positions.append((idx, pos))

    if len(heading_positions) != TOTAL_STEPS:
        return

    # Ensure strictly ascending step order and all 20 fields per step
    end_marker = bp_text.find('<a id="appendix-bp-a"></a>')
    if end_marker == -1:
        end_marker = len(bp_text)

    for i, (step_num, start_pos) in enumerate(heading_positions):
        next_pos = heading_positions[i + 1][1] if i + 1 < len(heading_positions) else end_marker
        if next_pos <= start_pos:
            errors.append(f"Out-of-order step heading at STEP-U{step_num:02d}")
            continue
        block = bp_text[start_pos:next_pos]
        last_field_pos = -1
        for field in REQUIRED_20_STEP_FIELDS:
            fpos = block.find(field)
            if fpos == -1:
                errors.append(f"STEP-U{step_num:02d} missing required field: {field}")
            elif fpos < last_field_pos:
                errors.append(f"STEP-U{step_num:02d} has out-of-order field: {field}")
            else:
                last_field_pos = fpos

        # Verify pre-execution discipline: COMPLETED_BASELINE_STEPS [x]; remaining steps strictly [ ]
        if step_num in COMPLETED_BASELINE_STEPS:
            if "- [ ]" in block or "- [x]" not in block:
                errors.append(f"Baseline completed STEP-U{step_num:02d} must have all [x] checkboxes")
        else:
            if "- [x]" in block or "- [ ]" not in block:
                errors.append(f"Pre-execution violation: future STEP-U{step_num:02d} must remain strictly [ ] unchecked!")


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors: list[str] = []

    if root.name != "OPG_Unlearning":
        errors.append(f"Workspace isolation violation: expected root 'OPG_Unlearning', got '{root.name}'")

    # 1. Core documents & minimum v2.0.0 depth checks
    required_docs = {
        "README.md": 45,
        "EAU_RESEARCH_OPERATING_SYSTEM.md": 1400,
        "EAU_PROJECT_EXECUTION_BLUEPRINT.md": 2500,
        "00_Protocol/deviation_log.md": 20,
        "01_Project_Management/team_roles.md": 28,
        "01_Project_Management/dashboard.md": 35,
        "02_Literature/unlearning_systematic_search/search_protocol.md": 120,
        "02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md": 90,
        "01_Project_Management/reviews/STEP_U25_gslora_spec.md": 110,
        "01_Project_Management/reviews/STEP_U11_kaggle_parity_log.md": 40,
        "01_Project_Management/reviews/GATE0_review.md": 60,
        "01_Project_Management/reviews/STEP_U15_style_calibration.md": 25,
        "01_Project_Management/reviews/GATE1_review.md": 60,
        "01_Project_Management/reviews/STEP_U19_seed0_full_summary.md": 45,
        "01_Project_Management/reviews/STEP_U20_durability_and_h5_audit.md": 50,
        "01_Project_Management/reviews/DEV_0006_seed0_dev_selection.md": 80,
        "odunlearn/configs/study_opg_durability_diag.yaml": 40,
        "odunlearn/configs/study_opg_dev.yaml": 40,
        "odunlearn/configs/study_opg_confirm.yaml": 40,
        "odunlearn/configs/study_opg_v8s.yaml": 40,
        "scripts_opg/kaggle_session_setup.sh": 40,
        "scripts_opg/run_real_t4_smoke.py": 150,
        "scripts_opg/train_models_batch.py": 120,
        "scripts_opg/run_kaggle_dual_t4.py": 150,
        "scripts_opg/audit_model_checkpoints.py": 100,
        "scripts_opg/calibrate_style_siteA_val.py": 180,
        "scripts_opg/h3a_control_decision.py": 100,
        "scripts_opg/run_step_u16_h3a_probe.py": 150,
        "scripts_opg/lock_gate1_config.py": 100,
        "scripts_opg/merge_and_audit_results.py": 150,
        "scripts_opg/sync_offgit_to_tracked.py": 30,
        "scripts_opg/run_step_u19_unlearn_dual_t4.py": 200,
        "scripts_opg/audit_h1_h3_ci_stratified.py": 200,
        "scripts_opg/archive_seed0_unseeded.py": 40,
        "scripts_opg/confirm_decisions.py": 40,
    }
    line_counts: dict[str, int] = {}
    for rel, min_lines in required_docs.items():
        p = root / rel
        if not p.exists():
            errors.append(f"Missing required document: {rel}")
        else:
            lines = len(p.read_text(encoding="utf-8").splitlines())
            line_counts[rel] = lines
            if lines < min_lines:
                errors.append(f"Document too shallow ({lines} < {min_lines} lines): {rel}")

    # Verify OS has all 14 chapter anchors (#os-01..#os-14) + Appendices A..F
    os_path = root / "EAU_RESEARCH_OPERATING_SYSTEM.md"
    if os_path.exists():
        os_text = os_path.read_text(encoding="utf-8")
        for ch in range(1, 15):
            tag = f'<a id="os-{ch:02d}"></a>'
            if tag not in os_text:
                errors.append(f"Missing OS chapter anchor: {tag}")
        for app in ("a", "b", "c", "d", "e", "f"):
            tag = f'<a id="appendix-{app}"></a>'
            if tag not in os_text:
                errors.append(f"Missing OS appendix anchor: {tag}")

    # Verify all 42 steps & 20 fields/step in Blueprint
    bp_path = root / "EAU_PROJECT_EXECUTION_BLUEPRINT.md"
    if bp_path.exists():
        validate_blueprint_steps(bp_path.read_text(encoding="utf-8"), errors)

    # 2. Protocol PDF & Snapshot Zip checks
    proto_pdf = root / "00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf"
    snap_zip = root / "00_Protocol/odunlearn_original_snapshot.zip"
    if not proto_pdf.exists():
        errors.append("Missing 00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf")
    if not snap_zip.exists():
        errors.append("Missing 00_Protocol/odunlearn_original_snapshot.zip")
    else:
        # Rule 4: Verify stats.py is 100% unmodified relative to snapshot zip
        live_stats = root / "odunlearn/odunlearn/stats.py"
        with zipfile.ZipFile(snap_zip, "r") as zf:
            snap_candidates = [n for n in zf.namelist() if n.endswith("odunlearn/stats.py")]
            if not snap_candidates:
                errors.append("Could not locate odunlearn/stats.py inside odunlearn_original_snapshot.zip")
            elif live_stats.exists():
                snap_hash = sha256_normalized_text(zf.read(snap_candidates[0]))
                live_hash = sha256_normalized_text(live_stats.read_bytes())
                if snap_hash != live_hash:
                    errors.append("RULE 4 VIOLATION: odunlearn/odunlearn/stats.py differs from original snapshot!")

    # 3. Rule 1: Enforce mandatory gate1_config_freeze.json hash lock (STEP-U17+)
    gate1_freeze = root / "00_Protocol/gate1_config_freeze.json"
    if not gate1_freeze.exists():
        errors.append("RULE 1 VIOLATION: Missing required 00_Protocol/gate1_config_freeze.json (STEP-U17+)!")
    else:
        freeze_data = json.loads(gate1_freeze.read_text(encoding="utf-8"))
        live_study_hash = sha256_file(root / "odunlearn/configs/study_opg.yaml")
        if live_study_hash != freeze_data.get("study_opg_yaml_sha256"):
            errors.append("RULE 1 VIOLATION: study_opg.yaml hash diverges from 00_Protocol/gate1_config_freeze.json!")
        if freeze_data.get("dec_u07_h3a_gate1_outcome") != "GO_H3":
            errors.append(f"Unexpected dec_u07_h3a_gate1_outcome in gate1_config_freeze.json: {freeze_data.get('dec_u07_h3a_gate1_outcome')}")

    # 4. CSV Registry Schema & Row Count Validation
    for rel, (expected_cols, expected_rows) in CSV_SCHEMAS.items():
        p = root / rel
        if not p.exists():
            errors.append(f"Missing CSV registry: {rel}")
            continue
        with p.open("r", encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            rows = list(reader)
        if not rows:
            errors.append(f"Empty CSV file (missing header): {rel}")
            continue
        if rows[0] != expected_cols:
            errors.append(f"Header mismatch in {rel}: got {rows[0]}, expected {expected_cols}")
        data_rows = rows[1:]
        if expected_rows is not None and len(data_rows) != expected_rows:
            errors.append(f"Row count mismatch in {rel}: got {len(data_rows)}, expected {expected_rows}")

    # 5. Cryptographic Data Custody & Audit JSON Checks
    classes_csv = root / "03_Data_Custody/classes.csv"
    harm_yaml = root / "odunlearn/configs/harmonise_opg.yaml"
    if not classes_csv.exists() or sha256_file(classes_csv) != EXPECTED_CLASSES_SHA256:
        errors.append("classes.csv missing or SHA-256 mismatch!")
    if not harm_yaml.exists() or sha256_file(harm_yaml) != EXPECTED_HARMONISE_SHA256:
        errors.append("harmonise_opg.yaml missing or SHA-256 mismatch!")

    harm_audit_path = root / "03_Data_Custody/harmonise_audit.json"
    if not harm_audit_path.exists():
        errors.append("Missing 03_Data_Custody/harmonise_audit.json")
    else:
        ha = json.loads(harm_audit_path.read_text(encoding="utf-8"))
        if ha.get("status") != "PASS" or ha.get("verified_class_indices") != "34/34" or ha.get("total_canonical_images") != 7457:
            errors.append("harmonise_audit.json failed expected PASS / 34/34 / 7457 invariants!")

    req_audit_path = root / "03_Data_Custody/real_requests_audit.json"
    if not req_audit_path.exists():
        errors.append("Missing 03_Data_Custody/real_requests_audit.json")
    else:
        ra = json.loads(req_audit_path.read_text(encoding="utf-8"))
        if len(ra) != 9:
            errors.append(f"Expected 9 requests in real_requests_audit.json, got {len(ra)}")

    bundle_manifest_path = root / "03_Data_Custody/kaggle_bundle_manifest.json"
    if not bundle_manifest_path.exists():
        errors.append("Missing 03_Data_Custody/kaggle_bundle_manifest.json")
    else:
        bm = json.loads(bundle_manifest_path.read_text(encoding="utf-8"))
        if bm.get("sha256") != EXPECTED_BUNDLE_SHA256 or bm.get("canonical_images") != 7457:
            errors.append("kaggle_bundle_manifest.json SHA-256 or image count mismatch!")

    smoke_summary_path = root / "01_Project_Management/reviews/smoke_benchmark_summary.json"
    if not smoke_summary_path.exists():
        errors.append("Missing 01_Project_Management/reviews/smoke_benchmark_summary.json")
    else:
        sm = json.loads(smoke_summary_path.read_text(encoding="utf-8"))
        eau640 = sm.get("eau_1ep_smoke_640px", {})
        if sm.get("overall_smoke_verdict") != "PASS_AT_640PX_AMP_TRUE" or eau640.get("site-F", {}).get("status") != "PASS" or eau640.get("class-HC05_Implant", {}).get("status") != "PASS":
            errors.append("smoke_benchmark_summary.json failed PASS_AT_640PX_AMP_TRUE invariants!")

    pilot_manifest_path = root / "01_Project_Management/reviews/seed0_site_models_manifest.json"
    if not pilot_manifest_path.exists():
        errors.append("Missing 01_Project_Management/reviews/seed0_site_models_manifest.json")
    else:
        pm = json.loads(pilot_manifest_path.read_text(encoding="utf-8"))
        models = pm.get("models", [])
        if (
            pm.get("manifest_tag") != "seed0_pilot"
            or pm.get("expected_nc") != 5
            or pm.get("total_models") != 7
            or pm.get("unique_sha256_count") != 7
            or len(models) != 7
            or any(m.get("nc") != 5 or int(m.get("best_epoch", -1)) < 10 for m in models)
        ):
            errors.append("seed0_site_models_manifest.json failed 7/7 unique SHA-256 / nc==5 / best_epoch>=10 invariants!")

    all10_manifest_path = root / "01_Project_Management/reviews/seed0_all_10_models_manifest.json"
    if not all10_manifest_path.exists():
        errors.append("Missing 01_Project_Management/reviews/seed0_all_10_models_manifest.json")
    else:
        am = json.loads(all10_manifest_path.read_text(encoding="utf-8"))
        am_models = am.get("models", [])
        expected_10_slots = {
            "original",
            "site-A",
            "site-B",
            "site-C",
            "site-D",
            "site-E",
            "site-F",
            "class-HC05_Implant",
            "class-HC01_Caries",
            "sample-0.1-s0",
        }
        got_10_slots = {m.get("slot") for m in am_models}
        if (
            am.get("manifest_tag") != "seed0_all_10"
            or am.get("expected_nc") != 5
            or am.get("total_models") != 10
            or am.get("unique_sha256_count") != 10
            or len(am_models) != 10
            or got_10_slots != expected_10_slots
            or any(m.get("nc") != 5 or int(m.get("best_epoch", -1)) < 10 for m in am_models)
        ):
            errors.append("seed0_all_10_models_manifest.json failed 10/10 unique SHA-256 / slot / nc==5 / best_epoch>=10 invariants!")

    cal_json_path = root / "01_Project_Management/reviews/STEP_U15_style_calibration.json"
    if not cal_json_path.exists():
        errors.append("Missing 01_Project_Management/reviews/STEP_U15_style_calibration.json")
    else:
        cal = json.loads(cal_json_path.read_text(encoding="utf-8"))
        if (
            cal.get("rule2_assertion_passed") is not True
            or cal.get("n_eval_images") != 214
            or len(cal.get("scales", [])) != 4
            or cal.get("winner", {}).get("scale_id") != "S0_shipped"
        ):
            errors.append("STEP_U15_style_calibration.json failed Rule 2 (214 Site A val / 4 scales / S0_shipped winner) invariants!")

    u16_dir = root / "04_Analysis_Figures/reports_tracked/seed0_h3a_probe"
    u16_files = [
        u16_dir / "results_flat.csv",
        u16_dir / "endpoints.csv",
        u16_dir / "hypotheses.json",
        u16_dir / "step_u16_run_meta.json",
        u16_dir / "h3a_control/h3a_control_decision.json",
        u16_dir / "h3a_control/convention_table.csv",
    ]
    missing_u16 = [str(p.relative_to(root)) for p in u16_files if not p.exists()]
    if missing_u16:
        errors.append(f"Missing STEP-U16 tracked report files: {missing_u16}")
    else:
        with (u16_dir / "results_flat.csv").open("r", encoding="utf-8", newline="") as f:
            u16_flat = list(csv.DictReader(f))
        with (u16_dir / "endpoints.csv").open("r", encoding="utf-8", newline="") as f:
            u16_ep = list(csv.DictReader(f))
        u16_ctrl = json.loads((u16_dir / "h3a_control/h3a_control_decision.json").read_text(encoding="utf-8"))
        if (
            len(u16_flat) != 24
            or len(u16_ep) != 18
            or u16_ctrl.get("h3a") != "SUPPORTED"
            or u16_ctrl.get("counts", {}).get("PASS") != 4
            or u16_ctrl.get("counts", {}).get("FAIL") != 0
        ):
            errors.append("STEP-U16 seed0_h3a_probe reports failed 24/18 row or DEV-0003 SUPPORTED (4/5 PASS, 0 FAIL) invariants!")

    u19_dir = root / "04_Analysis_Figures/reports_tracked/seed0"
    u19_files = [
        u19_dir / "results_flat.csv",
        u19_dir / "endpoints.csv",
        u19_dir / "hypotheses.json",
        u19_dir / "seed0_merge_manifest.json",
        u19_dir / "h1_h3_ci_stratified/h1_h3_ci_stratified.json",
        u19_dir / "h1_h3_ci_stratified/h1_h3_ci_stratified.md",
        u19_dir / "h1_h3_ci_stratified/h1_h3_site_table.csv",
        u19_dir / "h3a_control/h3a_control_decision.json",
        u19_dir / "h3a_control/convention_table.csv",
    ]
    missing_u19 = [str(p.relative_to(root)) for p in u19_files if not p.exists()]
    if missing_u19:
        errors.append(f"Missing STEP-U19 tracked report files: {missing_u19}")
    else:
        with (u19_dir / "results_flat.csv").open("r", encoding="utf-8", newline="") as f:
            u19_flat = list(csv.DictReader(f))
        with (u19_dir / "endpoints.csv").open("r", encoding="utf-8", newline="") as f:
            u19_ep = list(csv.DictReader(f))
        u19_meta = json.loads((u19_dir / "seed0_merge_manifest.json").read_text(encoding="utf-8"))
        u19_ci = json.loads((u19_dir / "h1_h3_ci_stratified/h1_h3_ci_stratified.json").read_text(encoding="utf-8"))
        if (
            len(u19_flat) != 140
            or len(u19_ep) != 131
            or u19_meta.get("duplicate_rows_collapsed") != 0
            or u19_meta.get("relearn_curves_verified") != 65
            or u19_ci.get("summary", {}).get("all_sites_ABCDEF", {}).get("H1", {}).get("PASS") != 6
        ):
            errors.append("STEP-U19 seed0 reports failed 140/131 row, 65 relearn curves, or DEV-0003 H1=6/6 invariants!")

    u20_dir = root / "04_Analysis_Figures/reports_tracked/seed0_durability_diag"
    u20_files = [
        u20_dir / "results_flat.csv",
        u20_dir / "endpoints.csv",
        u20_dir / "hypotheses.json",
        u20_dir / "durability_diag_manifest.json",
    ]
    missing_u20 = [str(p.relative_to(root)) for p in u20_files if not p.exists()]
    if missing_u20:
        errors.append(f"Missing STEP-U20 tracked diagnostic files: {missing_u20}")
    else:
        with (u20_dir / "results_flat.csv").open("r", encoding="utf-8", newline="") as f:
            u20_flat = list(csv.DictReader(f))
        with (u20_dir / "endpoints.csv").open("r", encoding="utf-8", newline="") as f:
            u20_ep = list(csv.DictReader(f))
        u20_meta = json.loads((u20_dir / "durability_diag_manifest.json").read_text(encoding="utf-8"))
        if len(u20_flat) != 21 or len(u20_ep) != 18 or u20_meta.get("relearn_curves_verified") != 21:
            errors.append("STEP-U20 seed0_durability_diag failed 21/18 row or 21 relearn curve invariants!")

    dec_rows = list(csv.DictReader((root / "01_Project_Management/decisions.csv").open("r", encoding="utf-8", newline="")))
    dec_map = {r["DecisionID"]: r["Status"] for r in dec_rows}
    if dec_map.get("DEC-U08") != "LOCKED":
        errors.append(f"STEP-U20 invariant failed: DEC-U08 status must be LOCKED, got {dec_map.get('DEC-U08')}")

    # DEV-0005 / DEV-0006 seeded Seed 0 development grid & confirmatory YAML placeholder clearance
    dev05_dir = root / "04_Analysis_Figures/reports_tracked/seed0_dev"
    dev05_files = [
        dev05_dir / "results_flat.csv",
        dev05_dir / "endpoints.csv",
        dev05_dir / "hypotheses.json",
        dev05_dir / "seed0_dev_merge_manifest.json",
        dev05_dir / "frozen_140_seeded/results_flat.csv",
        dev05_dir / "frozen_140_seeded/endpoints.csv",
        dev05_dir / "frozen_140_seeded/hypotheses.json",
        dev05_dir / "h1_h3_ci_stratified/h1_h3_ci_stratified.json",
        dev05_dir / "h1_h3_ci_stratified/h1_h3_ci_stratified.md",
        dev05_dir / "h1_h3_ci_stratified/h1_h3_site_table.csv",
    ]
    missing_dev05 = [str(p.relative_to(root)) for p in dev05_files if not p.exists()]
    if missing_dev05:
        errors.append(f"Missing DEV-0005/DEV-0006 tracked report files: {missing_dev05}")
    else:
        with (dev05_dir / "results_flat.csv").open("r", encoding="utf-8", newline="") as f:
            d05_flat = list(csv.DictReader(f))
        with (dev05_dir / "endpoints.csv").open("r", encoding="utf-8", newline="") as f:
            d05_ep = list(csv.DictReader(f))
        with (dev05_dir / "frozen_140_seeded/results_flat.csv").open("r", encoding="utf-8", newline="") as f:
            d05_f140 = list(csv.DictReader(f))
        with (dev05_dir / "frozen_140_seeded/endpoints.csv").open("r", encoding="utf-8", newline="") as f:
            d05_e140 = list(csv.DictReader(f))
        d05_meta = json.loads((dev05_dir / "seed0_dev_merge_manifest.json").read_text(encoding="utf-8"))
        d05_ci = json.loads((dev05_dir / "h1_h3_ci_stratified/h1_h3_ci_stratified.json").read_text(encoding="utf-8"))
        if (
            len(d05_flat) != 225
            or len(d05_ep) != 216
            or len(d05_f140) != 140
            or len(d05_e140) != 131
            or d05_meta.get("duplicate_rows_collapsed") != 0
            or d05_meta.get("relearn_curves_verified") != 65
            or d05_ci.get("summary", {}).get("all_sites_ABCDEF", {}).get("H1", {}).get("PASS") != 6
        ):
            errors.append("DEV-0005/DEV-0006 seed0_dev reports failed 225/216, 140/131, 65 relearn, or H1=6/6 invariants!")

    for cfg_rel in ("odunlearn/configs/study_opg_confirm.yaml", "odunlearn/configs/study_opg_v8s.yaml"):
        cfg_p = root / cfg_rel
        if cfg_p.exists() and "SET_BY_DEV0006" in cfg_p.read_text(encoding="utf-8"):
            errors.append(f"DEV-0006 invariant failed: unresolved SET_BY_DEV0006 placeholder remains in {cfg_rel}")

    # 6. Clickable file:/// and #anchor Link Verification
    total_file_links = 0
    total_anchor_links = 0
    for doc_rel in (
        "README.md",
        "EAU_RESEARCH_OPERATING_SYSTEM.md",
        "EAU_PROJECT_EXECUTION_BLUEPRINT.md",
        "00_Protocol/deviation_log.md",
        "02_Literature/unlearning_systematic_search/search_protocol.md",
        "02_Literature/unlearning_systematic_search/search_log.md",
        "02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md",
        "01_Project_Management/reviews/STEP_U25_gslora_spec.md",
        "01_Project_Management/reviews/STEP_U11_kaggle_parity_log.md",
        "01_Project_Management/reviews/GATE0_review.md",
        "01_Project_Management/reviews/STEP_U15_style_calibration.md",
        "01_Project_Management/reviews/GATE1_review.md",
        "01_Project_Management/reviews/STEP_U19_seed0_full_summary.md",
        "01_Project_Management/reviews/STEP_U20_durability_and_h5_audit.md",
        "01_Project_Management/reviews/DEV_0006_seed0_dev_selection.md",
    ):
        doc_p = root / doc_rel
        if doc_p.exists():
            f_cnt, a_cnt = check_markdown_links(doc_p, errors)
            total_file_links += f_cnt
            total_anchor_links += a_cnt

    if errors:
        print("EAU REPO VALIDATION = FAIL")
        for err in errors:
            print(f"  [ERROR] {err}")
        return 1

    print("EAU REPO VALIDATION = PASS")
    for rel, cnt in line_counts.items():
        print(f"  [OK] {rel}: {cnt} lines")
    print(f"  [OK] All 14 OS chapters + 6 appendices and all {TOTAL_STEPS} Blueprint steps (x 20 fields) verified")
    max_done = max(COMPLETED_BASELINE_STEPS)
    print(f"  [OK] Pre-execution guard verified: STEP-U01..U{max_done:02d} [x], STEP-U{max_done + 1:02d}..U{TOTAL_STEPS:02d} strictly [ ]")
    print("  [OK] Rule 4 verified: odunlearn/stats.py matches original snapshot 100%")
    print("  [OK] Custody hashes verified: classes.csv (34/34), 7,457 OPGs, 9/9 requests, Kaggle zip (caf2f463...)")
    print(f"  [OK] {total_file_links} file:/// links and {total_anchor_links} #anchor links verified intact")
    return 0


if __name__ == "__main__":
    sys.exit(main())
