# Entanglement-Aware Unlearning for Dense Detectors (`EAU`)

**Multi-Institutional Site, Class, and Sample Removal on Panoramic Dental Radiographs (`OPG`) and Co-Occurring Natural-Scene Benchmarks**

- **Research Leads:** Akhtaruzzaman Anik (`232-15-252`) & Mahajub Al Shabah (`232-15-900`)
- **Supervisors:** Ms Faiza Feroz (Principal Supervisor & Protocol Author) & Israt Jahan (Co-Supervisor)
- **Institution:** Department of Computer Science and Engineering (CSE), Daffodil International University (DIU), Dhaka, Bangladesh
- **Status:** Stages `S01`–`S05` (`STEP-U01`–`STEP-U20`) + **`DEV-0005` / `DEV-0006` Seeded Seed `0` Development Grid (`225/225` Rows)** `100%` Completed · **`GATE0` & `GATE1 = PASS`** (`v0.2.0-gate1-config-frozen`, **`Rule 1` Frozen**, **`R2` Achieved**) · **`DEV-0006` Fixed Selection Rule Applied (`DROP eau_v2`, Analysis Paper Only)** · Awaiting Ms Faiza Feroz's `DEV-0006` Sign-Off -> Step 5 (`Stage S06`: Confirmatory `Seeds 1 & 2` + `YOLOv8s`) · `GATE2`–`GATE5` `NOT ASSESSED`

---

## Authoritative Governance & Execution Documents (`v2.0.0`)

1. **[`EAU_RESEARCH_OPERATING_SYSTEM.md`](file:///E:/OPG_Unlearning/EAU_RESEARCH_OPERATING_SYSTEM.md)** (`DOC-EAU-ROS-001 v2.0.0`): `14`-chapter + `6`-appendix Q1 scientific, mathematical, statistical, and pre-registration handbook (`PF01`–`PF30`, `Rules 1–5`, Base/Gold Detector Training OS, `EAU` + `DP1`–`DP5` + `GS-LoRA` derivations, unmodified `stats.py` `H1`–`H5` rules, `N=9` `Friedman + Nemenyi` protocol, `TU01`–`TU20` copy-ready templates, and page-by-page Protocol PDF coverage).
2. **[`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md)** (`DOC-EAU-PEB-001 v2.0.0`): Sequential `12`-stage (`S01`–`S12`), `42`-step (`STEP-U01`–`STEP-U42`), `6`-gate (`GATE0`–`GATE5`) execution manual with `20` standalone operational fields per step—strictly enforcing Ms Faiza Feroz's 11-page protocol with zero unauthorized scope creep.
3. **[`00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf)**: Frozen 11-page pre-registered protocol authored by Ms Faiza Feroz (`2026-11-23`, local Tier-2 off-Git custody).
4. **[`00_Protocol/deviation_log.md`](file:///E:/OPG_Unlearning/00_Protocol/deviation_log.md)**: Chronological audit trail of every code/config change relative to `odunlearn_original_snapshot.zip` (`DEV-0001`–`DEV-0006` logged; `DEV-0006` awaiting supervisor confirmation prior to Step 5).
5. **[`01_Project_Management/dashboard.md`](file:///E:/OPG_Unlearning/01_Project_Management/dashboard.md)**: Live `12`-stage / `42`-step progress, `GATE0`–`GATE5`, `DEC-U01`–`DEC-U16`, and compute tracking board.

---

## Verified Data, Literature, Kaggle T4, `GATE0`, `GATE1` & Complete Seed `0` Custody (`STEP-U01`–`STEP-U20` = `PASS`, `R2`)

| Verification Item | Verified Value / Checksum | Audit Artifact |
| :--- | :--- | :--- |
| **Canonical Pooled OPGs** | **`7,457` radiographs** across **`7,451` unique `GroupID`s** (`5,106` train / `1,091` val / `1,082` test / `178` external) | [`03_Data_Custody/harmonise_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/harmonise_audit.json) |
| **Cross-Split Leakage** | **`0` straddling `GroupID`s**, `0` missing files, `0` invalid boxes | [`03_Data_Custody/harmonise_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/harmonise_audit.json) |
| **Frozen Class Map (`classes.csv`)** | `SHA-256: c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af` (**`34/34` `EXACT_MATCH`** with `harmonise_opg.yaml`) | [`03_Data_Custody/classes.csv`](file:///E:/OPG_Unlearning/03_Data_Custody/classes.csv) |
| **Harmonised `HC01`–`HC05` Boxes** | **`21,167` boxes** (`HC02=7,890`, `HC01=7,703`, `HC04=2,302`, `HC03=2,266`, `HC05=1,006`) from `41,103` source boxes | [`03_Data_Custody/harmonise_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/harmonise_audit.json) |
| **Real Unlearning Requests** | **`9/9` verified** (`site-A..F`, `class-HC05_Implant`, `class-HC01_Caries`, `sample-0.1-s0`) | [`03_Data_Custody/real_requests_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/real_requests_audit.json) |
| **Portable Kaggle Zip Bundle** | `data/odunlearn_opg_canonical_7457.zip` (`6.014 GB`, `SHA-256: caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194`) | [`03_Data_Custody/kaggle_bundle_manifest.json`](file:///E:/OPG_Unlearning/03_Data_Custody/kaggle_bundle_manifest.json) |
| **Seed 0 Pilot Detectors (`STEP-U14`)** | **`7/7` `YOLO11s`** (`original` + `site-A..F`, `640px`, `amp=true`, `nc=5`, **`7/7` unique `SHA-256`**, `29.52` GPU-h) | [`01_Project_Management/reviews/seed0_site_models_manifest.json`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/seed0_site_models_manifest.json) |
| **`StyleBank` Calibration (`STEP-U15`)** | **`DEC-U06 = LOCKED`** (`S0_shipped`, strictly `Site A val = 214` OPGs, `Rule 2`): `|gap|` `0.22807 -> 0.07075` (`0` overshoot) | [`01_Project_Management/reviews/STEP_U15_style_calibration.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/STEP_U15_style_calibration.md) |
| **`H1` & `DEV-0003 H3a` Probe (`STEP-U16`)** | **`H1 = 6/6`**, **`H3a (stats.py) = 6/6`**, **`DEV-0003 (B–F) = 4/5 PASS, 0 FAIL, 1 UNDECIDED -> SUPPORTED`** (`A_orig = 0.564–0.673`) | [`04_Analysis_Figures/reports_tracked/seed0_h3a_probe/h3a_control/h3a_control_decision.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_h3a_probe/h3a_control/h3a_control_decision.json) |
| **`GATE1` `Rule 1` Freeze (`STEP-U17`)** | **`GATE1 = PASS`** (`2026-12-08`, **`DEC-U07 = GO_H3`**) · `study_opg.yaml` locked (`SHA-256: fff4f31f...`) · **`R2` Achieved** | [`00_Protocol/gate1_config_freeze.json`](file:///E:/OPG_Unlearning/00_Protocol/gate1_config_freeze.json) |
| **Seed 0 Complete Gold Suite (`STEP-U18`)** | **`10/10` `YOLO11s`** (`original` + `site-A..F` + `HC05_Implant` + `HC01_Caries` + `sample-0.1-s0`; **`10/10` unique `SHA-256`**, `nc=5`, `41.98` GPU-h) | [`01_Project_Management/reviews/seed0_all_10_models_manifest.json`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/seed0_all_10_models_manifest.json) |
| **Seed 0 Full `140`-Row Unlearning (`STEP-U19`)** | **`140/140` rows** (`131` endpoints, `65/65` `relearn` curves, `0` NaN): `H1=6/6`, `H3a=6/6`, `H5=SUPPORTED`, `H2=1/2`, `H3b=1/6`, `H4 d_relearn=+0.119` (`DEV-0003` CI `0` UNDECIDED) | [`01_Project_Management/reviews/STEP_U19_seed0_full_summary.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/STEP_U19_seed0_full_summary.md) |
| **`H4` Durability Diagnostic (`STEP-U20` / `DEV-0004`)** | **`21/21` rows** (`0..79`-layer `proj_head: true` Pareto sweep, **`DEC-U08 = LOCKED`**): `d_relearn` invariant (`+0.456..+0.484` Implant, `+0.196..+0.224` Caries, `+0.098..+0.108` site-B); `Rule 1` intact | [`01_Project_Management/reviews/STEP_U20_durability_and_h5_audit.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/STEP_U20_durability_and_h5_audit.md) |
| **Seeded Seed `0` Dev Grid & Selection (`DEV-0005` / `DEV-0006`)** | **`225/225` rows** (`216` endpoints, `65/65` relearn, `0` dupes, `22.73h` Dual-T4; unseeded `119` rows archived): fixed rule -> **`DROP eau_v2`** (`0/7` arms `< grad_ascent 0.04201`; `eau_v2@kd50_proj = 0.04812`, `site-C` `SD_dF=0.2051` flagged); `Rule 1` & `Rule 4` intact | [`01_Project_Management/reviews/DEV_0006_seed0_dev_selection.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/DEV_0006_seed0_dev_selection.md) |
| **Unit Test & Git Custody Suite** | **`13/13` `pytest` passed** (`ultralytics==8.4.216`) · **`0` forbidden tracked files** · **`Rule 4` `stats.py` 100% intact** | [`scripts_opg/validate_eau_repo.py`](file:///E:/OPG_Unlearning/scripts_opg/validate_eau_repo.py) |

---

## Local Verification Quickstart (PowerShell)

```powershell
# 1. Run all 13 core unit tests (run from odunlearn/ directory so relative config tests execute)
Push-Location E:\OPG_Unlearning\odunlearn; E:\OPG_Unlearning\.venv\Scripts\pytest.exe -v tests; Pop-Location

# 2. Verify zero raw images, weights, pickles, PDFs, or zips are tracked in Git
E:\OPG_Unlearning\.venv\Scripts\python.exe E:\OPG_Unlearning\scripts_opg\check_git_custody.py

# 3. Validate v2.0.0 42-step Blueprint, 14-chapter OS, CSV registries, Rule 4 stats.py hash, and links
E:\OPG_Unlearning\.venv\Scripts\python.exe E:\OPG_Unlearning\scripts_opg\validate_eau_repo.py
```

---

## Strict Data Licensing & Custody Notice

Raw radiographs (`data/`), model checkpoints (`*.pt`), prediction pickles (`*.pkl`), off-Git run outputs (`odunlearn/runs/`, `runs/`), and dataset bundles (`*.zip`) are **strictly excluded from Git** (`.gitignore`, `Protocol Rule 3`). Cohorts `DS0002` (Site B, `CC-BY-NC-SA-4.0`) and `DS0004` (Site D, `CC-BY-NC-4.0`) carry non-commercial restrictions; qualitative commercial manuscript figures prioritize pure `CC-BY-4.0` cohorts (`DS0001`, `DS0005`, `DS0006`; `DS0003` carries Mendeley `CC-BY-4.0` with *Data in Brief* text `NC` duality noted in `OS §11.3`).
