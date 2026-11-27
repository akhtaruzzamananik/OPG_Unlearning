"""Comprehensive repository, custody, pre-registration, and link validator for E:\\OPG_Unlearning."""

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
        None,
    ),
    "02_Literature/unlearning_systematic_search/screening.csv": (
        ["PaperID", "Reviewer1", "Reviewer2", "Stage1Decision", "Stage2Decision", "ExclusionCode", "ConsensusNotes"],
        None,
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


def check_markdown_file_links(md_path: Path, errors: list[str]) -> int:
    text = md_path.read_text(encoding="utf-8")
    pattern = re.compile(r"\]\((file:///[^)#\s]+)(?:#[^)\s]+)?\)")
    checked = 0
    for match in pattern.finditer(text):
        uri = match.group(1)
        raw_path = urllib.parse.unquote(uri.removeprefix("file:///"))
        target = Path(raw_path)
        checked += 1
        if not target.exists():
            errors.append(f"Broken file link in {md_path.name}: {uri} -> {target}")
    return checked


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors: list[str] = []

    if root.name != "OPG_Unlearning":
        errors.append(f"Workspace isolation violation: expected root 'OPG_Unlearning', got '{root.name}'")

    # 1. Core documents & minimum depth checks
    required_docs = {
        "README.md": 40,
        "EAU_RESEARCH_OPERATING_SYSTEM.md": 600,
        "EAU_PROJECT_EXECUTION_BLUEPRINT.md": 900,
        "00_Protocol/deviation_log.md": 20,
        "01_Project_Management/team_roles.md": 25,
        "01_Project_Management/dashboard.md": 25,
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

    # Verify all 30 steps exist in Blueprint
    bp_path = root / "EAU_PROJECT_EXECUTION_BLUEPRINT.md"
    if bp_path.exists():
        bp_text = bp_path.read_text(encoding="utf-8")
        for idx in range(1, 31):
            tag = f"### `STEP-U{idx:02d}`"
            if tag not in bp_text:
                errors.append(f"Missing step heading in Blueprint: {tag}")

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

    # 3. Rule 1: If gate1_config_freeze.json exists, enforce study_opg.yaml hash lock
    gate1_freeze = root / "00_Protocol/gate1_config_freeze.json"
    if gate1_freeze.exists():
        freeze_data = json.loads(gate1_freeze.read_text(encoding="utf-8"))
        live_study_hash = sha256_file(root / "odunlearn/configs/study_opg.yaml")
        if live_study_hash != freeze_data.get("study_opg_yaml_sha256"):
            errors.append("RULE 1 VIOLATION: study_opg.yaml hash diverges from 00_Protocol/gate1_config_freeze.json!")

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

    # 6. Clickable Markdown Link Verification
    total_links = 0
    for doc_rel in ("README.md", "EAU_RESEARCH_OPERATING_SYSTEM.md", "EAU_PROJECT_EXECUTION_BLUEPRINT.md", "00_Protocol/deviation_log.md"):
        doc_p = root / doc_rel
        if doc_p.exists():
            total_links += check_markdown_file_links(doc_p, errors)

    if errors:
        print("EAU REPO VALIDATION = FAIL")
        for err in errors:
            print(f"  [ERROR] {err}")
        return 1

    print("EAU REPO VALIDATION = PASS")
    for rel, cnt in line_counts.items():
        print(f"  [OK] {rel}: {cnt} lines")
    print("  [OK] All 30 steps (STEP-U01..STEP-U30) verified in Blueprint")
    print("  [OK] Rule 4 verified: odunlearn/stats.py matches original snapshot 100%")
    print("  [OK] Custody hashes verified: classes.csv (34/34), 7,457 OPGs, 9/9 requests, Kaggle zip (caf2f463...)")
    print(f"  [OK] {total_links} file:/// links verified intact")
    return 0


if __name__ == "__main__":
    sys.exit(main())
