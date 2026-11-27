# Entanglement-Aware Unlearning for Dense Detectors (`EAU`)

**Multi-Institutional Site, Class, and Sample Unlearning on Panoramic Dental Radiographs (`OPG`) and Co-Occurring Natural-Scene Benchmarks**

- **Research Leads:** Akhtaruzzaman Anik (`232-15-252`) & Mahajub Al Shabah (`232-15-900`)
- **Supervisors:** Ms Faiza Feroz (Principal Supervisor & Protocol Author) & Israt Jahan (Co-Supervisor)
- **Institution:** Department of Computer Science and Engineering (CSE), Daffodil International University (DIU), Dhaka, Bangladesh
- **Status:** Stage `S01` Completed (`Steps 1–6` Verified Baseline) — Ready for Stage `S02` Execution

---

## Authoritative Governance & Execution Documents

1. **[`EAU_RESEARCH_OPERATING_SYSTEM.md`](file:///E:/OPG_Unlearning/EAU_RESEARCH_OPERATING_SYSTEM.md)** (`DOC-EAU-ROS-001 v1.0.1`): Supreme Q1 scientific, mathematical, statistical, and pre-registration constitution (`PF01`–`PF25`, `Rules 1–5`, `EAU` mathematical derivations, `DP1`–`DP5` engineering design points, `H1`–`H5` mechanical rules in `stats.py`, `Friedman + Nemenyi` protocol, and `DEC-U01`–`DEC-U16`).
2. **[`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md)** (`DOC-EAU-PEB-001 v1.0.1`): Sequential `30`-step, `7`-stage, `6`-gate execution manual (`STEP-U01`–`STEP-U30`, `18` operational fields per step).
3. **[`00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf)**: Frozen 11-page pre-registered protocol authored by Ms Faiza Feroz (`2026-11-23`).
4. **[`00_Protocol/deviation_log.md`](file:///E:/OPG_Unlearning/00_Protocol/deviation_log.md)**: Complete audit trail of every code/config change relative to `odunlearn_original_snapshot.zip` (`DEV-0001` logged).
5. **[`01_Project_Management/dashboard.md`](file:///E:/OPG_Unlearning/01_Project_Management/dashboard.md)**: Live step, gate (`GATE0`–`GATE5`), decision (`DEC-U01`–`DEC-U16`), and compute tracking board.

---

## Verified Data & Code Custody Summary (`Steps 1–5` Audit = `PASS`)

| Verification Item | Verified Value / Checksum | Audit Artifact |
| :--- | :--- | :--- |
| **Canonical Pooled OPGs** | **`7,457` radiographs** across **`7,451` unique `GroupID`s** (`5,106` train / `1,091` val / `1,082` test / `178` external) | [`03_Data_Custody/harmonise_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/harmonise_audit.json) |
| **Cross-Split Leakage** | **`0` straddling `GroupID`s**, `0` missing files, `0` invalid boxes | [`03_Data_Custody/harmonise_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/harmonise_audit.json) |
| **Frozen Class Map (`classes.csv`)** | `SHA-256: c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af` (**`34/34` `EXACT_MATCH`** with `harmonise_opg.yaml`) | [`03_Data_Custody/classes.csv`](file:///E:/OPG_Unlearning/03_Data_Custody/classes.csv) |
| **Harmonised `HC01`–`HC05` Boxes** | **`21,167` boxes** (`HC02=7,890`, `HC01=7,703`, `HC04=2,302`, `HC03=2,266`, `HC05=1,006`) from `41,103` source boxes | [`03_Data_Custody/harmonise_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/harmonise_audit.json) |
| **Real Unlearning Requests** | **`9/9` verified** (`site-A..F`, `class-HC05_Implant`, `class-HC01_Caries`, `sample-0.1-s0`) | [`03_Data_Custody/real_requests_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/real_requests_audit.json) |
| **Portable Kaggle Zip Bundle** | `data/odunlearn_opg_canonical_7457.zip` (`6.014 GB`, `SHA-256: caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194`) | [`03_Data_Custody/kaggle_bundle_manifest.json`](file:///E:/OPG_Unlearning/03_Data_Custody/kaggle_bundle_manifest.json) |
| **Unit Test & Git Custody Suite** | **`12/12` `pytest` passed** (`ultralytics==8.4.216`) · **`0` forbidden tracked files** | [`scripts_opg/check_git_custody.py`](file:///E:/OPG_Unlearning/scripts_opg/check_git_custody.py) |

---

## Local Verification Quickstart (PowerShell)

```powershell
# 1. Run all 12 core unit tests (run from odunlearn/ directory so relative config tests execute)
Push-Location E:\OPG_Unlearning\odunlearn; E:\OPG_Unlearning\.venv\Scripts\pytest.exe -v tests; Pop-Location

# 2. Verify zero raw images, weights, pickles, or zips are tracked in Git
E:\OPG_Unlearning\.venv\Scripts\python.exe E:\OPG_Unlearning\scripts_opg\check_git_custody.py

# 3. Validate full repository structure, governance CSV schemas, and custody hashes
E:\OPG_Unlearning\.venv\Scripts\python.exe E:\OPG_Unlearning\scripts_opg\validate_eau_repo.py
```

---

## Strict Data Licensing & Custody Notice

Raw radiographs (`data/`), model checkpoints (`*.pt`), prediction pickles (`*.pkl`), and dataset bundles (`*.zip`) are **strictly excluded from Git** (`.gitignore`). Cohorts `DS0002` (Site B, `CC-BY-NC-SA-4.0`) and `DS0004` (Site D, `CC-BY-NC-4.0`) carry non-commercial restrictions; qualitative manuscript figures must draw exclusively from `CC-BY-4.0` cohorts (`DS0001`, `DS0003`, `DS0005`, `DS0006` per `DEC-U16`).
