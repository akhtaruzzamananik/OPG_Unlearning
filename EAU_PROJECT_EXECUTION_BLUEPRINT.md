# EAU PROJECT EXECUTION BLUEPRINT

**Project Title:** Entanglement-Aware Unlearning for Dense Detectors (`EAU`) — End-to-End 30-Step Q1 Journal Execution Manual
**Document ID:** `DOC-EAU-PEB-001`
**Version:** `1.0.1` (Q1 Sequential Execution Manual — Protocol & Codebase Synchronized)
**Status:** Authoritative Step-by-Step Operational Blueprint (`Step 6` Verified Baseline)
**Effective Date:** `2026-11-27`
**Governing Constitution:** [`EAU_RESEARCH_OPERATING_SYSTEM.md`](file:///E:/OPG_Unlearning/EAU_RESEARCH_OPERATING_SYSTEM.md) (`DOC-EAU-ROS-001 v1.0.1`)
**Pre-Registered Protocol:** [`00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf) (`@Faiza Feroz`, `2026-11-23`)
**Research Leads:** Akhtaruzzaman Anik (`232-15-252`) & Mahajub Al Shabah (`232-15-900`)
**Supervisors:** Ms Faiza Feroz (Principal Supervisor) & Israt Jahan (Co-Supervisor), Dept. of CSE, Daffodil International University (DIU)
**Workspace Root:** `E:\OPG_Unlearning\` (`e:\Thesis Phase 1\` is 100% frozen and untouched)

---

## Version History

| Version | Date | Authors | Summary of Changes | Approved By |
| :--- | :--- | :--- | :--- | :--- |
| `1.0.0` | `2026-11-27` | A. Anik & M. A. Shabah | Initial full 30-step, 7-stage, 6-gate Q1 execution blueprint with 18-field specifications per step, embedding verified hashes & denominators from `STEP-U01`–`STEP-U05` and keeping `STEP-U07`–`STEP-U30` + `GATE0`–`GATE5` strictly pre-execution (`NOT STARTED` / `NOT ASSESSED`). | Pending Supervisor `GATE0` Review |
| `1.0.1` | `2026-11-27` | A. Anik & M. A. Shabah | Synchronized every step & appendix with exact `odunlearn` scripts (`scripts/run_study.py`, `scripts/summarise.py`), checkpoint paths (`seed<k>/.../model.pt` + `train_info.json`), row counts (`134` rows/seed, `402` 3-seed rows), `report/{results_flat.csv, endpoints.csv, hypotheses.json}`, off-Git `runs/` store + tracked `04_Analysis_Figures/reports_tracked/`, `16` Protocol seeds (`Lethe`, `UOD-Bench`, `DELETE`, `SCU`, `GS-LoRA` COCO detection), `unlearn/gslora.py`, `proj_head: true`, `1 site + 1 class` `LiRA`, and Kaggle symlink bridge. | Pending Supervisor `GATE0` Review |

---

## How to Use This Blueprint (Strict Step-by-Step Law)

1. **One Authorized Step at a Time:** Neither human contributor nor AI coding agent may jump ahead or bundle unapproved future stages. Execute strictly the single `STEP-Uxx` authorized by the project lead, verify all checkboxes in **Field 16**, commit tracked outputs, and stop for review before starting `STEP-U(xx+1)`.
2. **Mandatory 18-Field Completeness:** Every step (`STEP-U01`–`STEP-U30`) enforces the identical 18-field operational contract:
   `(1) Objective` · `(2) Why this step exists` · `(3) Governing OS references` · `(4) Prerequisites & blocking gates/decisions` · `(5) Difficulty, wall-time & GPU hours` · `(6) Parallelizable & Owner` · `(7) Inputs` · `(8) Expected outputs` · `(9) Repository/file changes` · `(10) Detailed execution procedure` · `(11) Planning/review prompt` · `(12) Implementation prompt` · `(13) Human-only actions & supervisor sign-offs` · `(14) Version-control & off-Git custody` · `(15) Documentation & registry updates` · `(16) Verification checklist` · `(17) Common Q1 mistakes & pitfalls` · `(18) Recovery, DoD & Next step`.
3. **Hard Gate Locks (`GATE0`–`GATE5`):** When execution reaches a gate step (`STEP-U10`, `STEP-U14`, `STEP-U20`, `STEP-U25`, `STEP-U28`, `STEP-U30`), downstream execution halts until `01_Project_Management/gates.csv` records `PASS` backed by a signed review packet in `01_Project_Management/reviews/`.

---

## Master Stage, Step & Gate Map (`S01`–`S07` | `STEP-U01`–`STEP-U30` | `GATE0`–`GATE5`)

| Stage | Step ID | Step Title | Primary Owner | Est. GPU Hrs | Gate / Lock | Current Status (`2026-11-27`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **`S01`** | `STEP-U01` | Clean Workspace Tree, Protocol Custody & `odunlearn` Unpack | Anik | `0.0` | — | **`COMPLETED` (`Verified`)** |
| **`S01`** | `STEP-U02` | Phase 1 Literature, Splits, Licenses & Metadata Custody Migration | Anik | `0.0` | — | **`COMPLETED` (`Verified`)** |
| **`S01`** | `STEP-U03` | Canonical `7,457`-OPG Export, Hygiene & `34/34` Harmonisation Audit | Anik | `0.0` | — | **`COMPLETED` (`PASS`)** |
| **`S01`** | `STEP-U04` | `.venv` (`ultralytics==8.4.216`), Windows `_link_file` Fix, `12/12` `pytest` & `9/9` Request Audit | Anik | `0.0` | `DEC-U04` | **`COMPLETED` (`PASS`)** |
| **`S01`** | `STEP-U05` | Single `6.014 GB` Kaggle Bundle (`caf2f463...`), `.gitignore` & Git Custody Guard | Anik | `0.0` | `DEC-U05` | **`COMPLETED` (`PASS`)** |
| **`S01`** | `STEP-U06` | Q1 Master Plans (`OS` + `Blueprint`), Governance Registries, Validator & Initial Commit | Both Leads | `0.0` | `DEC-U16` | **`COMPLETED` (`PASS`)** |
| **`S02`** | `STEP-U07` | PRISMA-2020 Multi-Database Unlearning Search, Deduplication & Screening (`Rule 5`) | Shabah | `0.0` | — | `NOT STARTED` |
| **`S02`** | `STEP-U08` | Full-Text Extraction (`>=25` Core Cards), `UGAP01`–`06` Matrix & `GS-LoRA` Equation Lock | Shabah | `0.0` | `DEC-U09` | `NOT STARTED` |
| **`S02`** | `STEP-U09` | Private Kaggle Upload & 2-Epoch Real-OPG T4 Smoke (`amp=False` vs `amp=True` Benchmark) | Anik | `0.4` | `DEC-U01..03` | `NOT STARTED` |
| **`S02`** | `STEP-U10` | **`GATE0` Assessment:** Readiness, Literature Completeness & Compute Spec Sign-Off | Both + Sup. | `0.0` | **`GATE0`** | `NOT ASSESSED` |
| **`S03`** | `STEP-U11` | Seed `0` Pooled `original` + `6` Site Gold Trainings (`site-A`..`site-F`) on T4 | Anik | `10.5`–`15.5` | — | `NOT STARTED` |
| **`S03`** | `STEP-U12` | Validation-Only `StyleBank` Calibration Strictly on Site A `val` (`214` OPGs, `Rule 2`) | Shabah & Anik | `0.4` | `DEC-U06` | `NOT STARTED` |
| **`S03`** | `STEP-U13` | Zero-Training 6-Site Photometric Probe (`probe_style`, `H3a`) Evaluation | Shabah | `0.4` | `DEC-U07` | `NOT STARTED` |
| **`S03`** | `STEP-U14` | **`GATE1` Assessment:** `H3a` Go/No-Go & Cryptographic Freeze of `study_opg.yaml` (`Rule 1`) | **Ms Faiza Feroz** | `0.0` | **`GATE1`** | `NOT ASSESSED` |
| **`S04`** | `STEP-U15` | Seed `0` Class (`HC05_Implant`, `HC01_Caries`) & Sample (`10%`) Gold Trainings | Anik | `5.0`–`7.5` | — | `NOT STARTED` |
| **`S04`** | `STEP-U16` | Seed `0` Full `134`-Row Unlearning, Site-Filtered Eval, Calibrated `MIA` & `3`-Epoch `Relearn` | Shabah | `2.5`–`4.0` | — | `NOT STARTED` |
| **`S04`** | `STEP-U17` | Seed `0` `H4` Relearning (`proj_head: true`) & `H5` / `Suppress` Diagnostic (`DEC-U08`) | Shabah & Anik | `0.8` | `DEC-U08` | `NOT STARTED` |
| **`S05`** | `STEP-U18` | Multi-Seed Scaling: Seeds `1` & `2` Base/Gold Trainings (`20` Models, Dual Kaggle Accounts) | Anik (`s1`), Shabah (`s2`) | `30.0`–`44.0` | — | `NOT STARTED` |
| **`S05`** | `STEP-U19` | Seeds `1` & `2` Unlearning (`402` Total 3-Seed Rows) + Unmodified `summarise.py` (`Rule 4`) | Shabah & Anik | `5.0`–`8.0` | — | `NOT STARTED` |
| **`S05`** | `STEP-U20` | **`GATE2` Assessment:** Unmodified `stats.py` `H1`–`H5` Audit (`Rule 4`) & Q1 Venue Lock | All + Sup. | `0.0` | **`GATE2`**, `DEC-U10..12` | `NOT ASSESSED` |
| **`S06`** | `STEP-U21` | `GS-LoRA` (CVPR 2024 Detection) Adapter (`unlearn/gslora.py`) & CPU Unit Tests | Shabah | `0.0` | — | `NOT STARTED` |
| **`S06`** | `STEP-U22` | `GS-LoRA` 3-Seed OPG Benchmark Execution (`9` Requests x `3` Seeds + `MIA` + `Relearn`) | Shabah | `1.5`–`2.5` | — | `NOT STARTED` |
| **`S06`** | `STEP-U23` | Second Detector Architecture Repeat (`YOLOv8s`) Across OPG Requests & Seeds | Anik & Shabah | `18.0`–`45.0` | — | `NOT STARTED` |
| **`S06`** | `STEP-U24` | Non-Dental Natural-Scene Co-Occurrence Benchmark (`PASCAL VOC 2007+2012`, `3` Seeds) | Anik & Shabah | `7.0`–`10.0` | — | `NOT STARTED` |
| **`S06`** | `STEP-U25` | Optional `8–16` Shadow-Model `LiRA` (`1` Site + `1` Class) & **`GATE3` Generality Sign-Off** | Shabah & Anik | `0.0`–`11.0` | **`GATE3`**, `DEC-U13` | `NOT ASSESSED` |
| **`S07`** | `STEP-U26` | Q1 Statistical Synthesis: `GroupID` Paired CIs, `Friedman + Nemenyi CD` & `TAB-U01`–`U07` | Shabah | `0.0` | — | `NOT STARTED` |
| **`S07`** | `STEP-U27` | Automated Vector Figures (`FIG-U01`–`U08`) & `CC-BY-4.0` Qualitative Radiograph Audit | Shabah & Anik | `0.0` | `DEC-U16` | `NOT STARTED` |
| **`S07`** | `STEP-U28` | **`GATE4` Assessment:** Clean-Room Reproduction (`R4`), Claim Traceability & License Audit | Anik & Shabah | `0.0` | **`GATE4`**, `DEC-U14` | `NOT ASSESSED` |
| **`S07`** | `STEP-U29` | Complete Q1 Manuscript, 5 Design-Point Table (`TAB-U02`), Supplement & `CLAIM-2024` | Both Leads | `0.0` | — | `NOT STARTED` |
| **`S07`** | `STEP-U30` | **`GATE5` Assessment:** Supervisor Sign-Off, Immutable Archive Tag & Q1 Venue Submission | **All Authors** | `0.0` | **`GATE5`**, `DEC-U15` | `NOT ASSESSED` |

---

## Master Execution Dependency DAG

```text
[S01: Foundation & Custody]
  STEP-U01 ─► STEP-U02 ─► STEP-U03 ─► STEP-U04 ─► STEP-U05 ─► STEP-U06 (Plans & Repo Validator)
                                                                 │
                     ┌───────────────────────────────────────────┴───────────────────────────┐
                     ▼ (Shabah: Literature Track)                                            ▼ (Anik: Compute Track)
              STEP-U07 (PRISMA Search & Screen)                                       STEP-U09 (Kaggle Upload + 2-Ep T4 Smoke)
                     │                                                                       │ (Locks DEC-U01, U02, U03)
                     ▼                                                                       │
              STEP-U08 (25+ Cards, UGAP01..06, GS-LoRA Eq)                                   │
                     └───────────────────────────────────────────┬───────────────────────────┘
                                                                 ▼
                                                     ╔═══════════════════════╗
                                                     ║  STEP-U10 : GATE 0    ║ (Readiness & Rule 5 Sign-Off)
                                                     ╚═══════════╤═══════════╝
                                                                 ▼
[S03: Pilot & Calibration]   STEP-U11 (Seed 0 Original + 6 Site Golds) ─► STEP-U12 (Site A Val Style Calib [Rule 2])
                                                                                     │
                                                                                     ▼
                                                     ╔═══════════════════════╗  STEP-U13 (6-Site H3a Probe)
                                                     ║  STEP-U14 : GATE 1    ║◄──────┘
                                                     ║ (Freeze study_opg.yaml║ [Rule 1 Lock + Supervisor Sign-Off]
                                                     ╚═══════════╤═══════════╝
                                                                 ▼
[S04: Full Seed 0]           STEP-U15 (Seed 0 Class & Sample Golds) ─► STEP-U16 (Seed 0 15-Row Unlearn + MIA + Relearn)
                                                                                     │
                                                                                     ▼
                                                                       STEP-U17 (H4 Durability & H5 Diagnostic)
                                                                                     │
                                                                                     ▼
[S05: 3-Seed Scaling]        STEP-U18 (Seeds 1 & 2: 20 Base Models across Anik/Shabah Kaggle) ─► STEP-U19 (Seeds 1 & 2 Unlearn)
                                                                                                         │
                                                                                                         ▼
                                                                                             ╔═══════════════════════╗
                                                                                             ║  STEP-U20 : GATE 2    ║
                                                                                             ║ (stats.py H1-H5 +     ║
                                                                                             ║  Q1 Venue Lock)       ║
                                                                                             ╚═══════════╤═══════════╝
                                                                 ┌───────────────────────────────────────┼───────────────────────┐
                                                                 ▼                                       ▼                       ▼
[S06: Q1 Generality]                                 STEP-U21 ─► STEP-U22                     STEP-U23 (YOLOv8s)       STEP-U24 (PASCAL VOC)
                                                     (GS-LoRA Impl + 3-Seed OPG)                         │                       │
                                                                 └───────────────────────────────────────┼───────────────────────┘
                                                                                                         ▼
                                                                                             ╔═══════════════════════╗
                                                                                             ║  STEP-U25 : GATE 3    ║ (+ Opt. Shadow LiRA)
                                                                                             ╚═══════════╤═══════════╝
                                                                                                         ▼
[S07: Stats & Paper]         STEP-U26 (Friedman/Nemenyi + TAB-U01..07) ─► STEP-U27 (Vector FIG-U01..08) ─► STEP-U28 (GATE 4: R4 Clean-Room)
                                                                                                                         │
                                                                                                                         ▼
                                                                                                           STEP-U29 (Manuscript + CLAIM-2024)
                                                                                                                         │
                                                                                                                         ▼
                                                                                                           ╔═══════════════════════╗
                                                                                                           ║  STEP-U30 : GATE 5    ║ (Q1 Submit)
                                                                                                           ╚═══════════════════════╝
```

---

## Stage `S01` — Workspace Foundation, Phase 1 Migration & Verified Data Custody (`STEP-U01`–`STEP-U06`)

---

### `STEP-U01` — Clean Workspace Tree, Protocol Custody & `odunlearn` Unpack (`COMPLETED`)

1. **Objective:** Create a clean, isolated research workspace at `E:\OPG_Unlearning\`, archive the supervisor's pre-registered PDF protocol and untouched `odunlearn` snapshot inside `00_Protocol\`, and unpack `odunlearn` into `E:\OPG_Unlearning\odunlearn\`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Mixing Phase 2 unlearning files into the frozen Phase 1 defense repository (`e:\Thesis Phase 1\`) would contaminate defense deliverables and blur pre-registration provenance. Storing `odunlearn_original_snapshot.zip` alongside the protocol PDF guarantees line-level auditability of every code edit.
3. **Governing OS references:** `OS §1.1`, `OS §1.5`, `OS §2.1`–`§2.4`.
4. **Prerequisites & blocking gates/decisions:** Frozen Phase 1 push (`commit 2b97d59`); supervisor files `Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf` and `odunlearn.zip` available locally.
5. **Estimated difficulty, wall-time & GPU hours:** Low | `15 min` | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** No (foundational) | **Akhtaruzzaman Anik** (`COMPLETED 2026-11-27`).
7. **Inputs:** Supervisor protocol PDF (`11` pages) and `odunlearn.zip` (`19` files).
8. **Expected outputs:** `E:\OPG_Unlearning\` directory skeleton (`00_Protocol`..`05_Paper_Writing`, `data\canonical_opg`, `runs`, `scripts_opg`), `00_Protocol\Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`, `00_Protocol\odunlearn_original_snapshot.zip`, and unpacked `E:\OPG_Unlearning\odunlearn\`.
9. **Repository / file changes:** Created `14` canonical folders and unpacked `19` `odunlearn` package files.
10. **Detailed numbered execution procedure:**
    1. Verify `e:\Thesis Phase 1\` is clean (`git -C "e:\Thesis Phase 1" status -s`).
    2. Create directory hierarchy under `E:\OPG_Unlearning\`.
    3. Copy protocol PDF and original `odunlearn.zip` (`-> 00_Protocol\odunlearn_original_snapshot.zip`) into `00_Protocol\`.
    4. Extract `odunlearn.zip` into `E:\OPG_Unlearning\odunlearn\` and verify presence of `pyproject.toml`, `configs/`, `odunlearn/`, `scripts/`, and `tests/test_core.py`.
11. **Planning / review prompt:** *"Audit the directory structure of `E:\OPG_Unlearning\` against `OS §2.1` and verify complete physical separation from `e:\Thesis Phase 1\`."*
12. **Implementation prompt:** *"Create the canonical directory tree in `E:\OPG_Unlearning\`, archive the protocol PDF and untouched zip in `00_Protocol\`, and unpack `odunlearn`."*
13. **Human-only actions & supervisor sign-offs:** User confirmed target workspace path `E:\OPG_Unlearning\` (`Approved & Executed`).
14. **Version-control & off-Git custody expectations:** `00_Protocol/odunlearn_original_snapshot.zip` remains local-only (`*.zip` gitignored); PDF protocol is tracked.
15. **Documentation & registry updates:** Logged in `dashboard.md` (`STEP-U01 = COMPLETED`).
16. **Verification checklist:**
    - `[x]` `00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf` exists and matches source bytes.
    - `[x]` `00_Protocol/odunlearn_original_snapshot.zip` archived intact.
    - `[x]` `odunlearn/odunlearn/` (`12` Python modules) and `odunlearn/tests/test_core.py` unpacked cleanly.
    - `[x]` `e:\Thesis Phase 1\` untouched.
17. **Common Q1 mistakes & pitfalls:** Editing `odunlearn` before saving an untouched snapshot zip, making it impossible to prove which lines were pre-registered vs modified.
18. **Recovery procedure, Definition of Done & Next step link:** Re-extract from `00_Protocol/odunlearn_original_snapshot.zip` if corrupted. **Status: `COMPLETED` -> Proceed to `STEP-U02`.**

---

### `STEP-U02` — Phase 1 Literature, Splits, Licenses & Metadata Custody Migration (`COMPLETED`)

1. **Objective:** Copy (never move!) frozen Phase 1 dental radiography literature (`42` PDFs + synthesis CSVs + `Final_Report.md`), patient/component-grouped splits (`SPLIT0001`–`SPLIT0006`), `classes.csv`, `transform_ledger.csv`s, QC reports, licenses, and reference schema/preprocessing scripts into `E:\OPG_Unlearning\`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Guarantees cryptographic continuity of patient-level split boundaries (`0` train-test leakage), license terms (`CC-BY-NC-SA` tracking), and class indices (`c3f91dfc...`) without ever coupling `E:\OPG_Unlearning\` runtime scripts to `e:\Thesis Phase 1\` paths.
3. **Governing OS references:** `OS §1.2 (PF04, PF23)`, `OS §2.2`, `OS §4.1`–`§4.2`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U01` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Low | `15 min` | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** No | **Akhtaruzzaman Anik** (`COMPLETED 2026-11-27`).
7. **Inputs:** Read-only copy from `e:\Thesis Phase 1\02_Literature\`, `Final_Report.md`, `03_Data\`, `04_Annotations\`, and `05_Code\src\opg_thesis\`.
8. **Expected outputs:** `02_Literature\opg_background_phase1\` (`118` files, `185.98 MB`) and `03_Data_Custody\{classes.csv, splits\, metadata\, phase1_ref_code\}` (`7,922` files, `20.08 MB`).
9. **Repository / file changes:** Populated `02_Literature/opg_background_phase1/` and `03_Data_Custody/` metadata subfolders.
10. **Detailed numbered execution procedure:**
    1. Copy Phase 1 `02_Literature\` + `Final_Report.md` (`-> Phase1_Final_Report.md`) into `02_Literature\opg_background_phase1\`.
    2. Copy `SPLIT0001..SPLIT0006` CSVs into `03_Data_Custody\splits\`.
    3. Copy `classes.csv`, `datasets.csv`, `releases.csv`, `licenses\`, `reports\`, `exports\ANNB0001..0006\`, and `REL0001..0006\transform_ledger.csv` into `03_Data_Custody\metadata\`.
    4. Verify `SHA-256` of `03_Data_Custody\classes.csv` equals `c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`.
11. **Planning / review prompt:** *"Verify all Phase 1 custody artifacts needed to export the `7,457` canonical OPGs and audit `harmonise_opg.yaml` are copied without touching `45.7 GB` raw archives."*
12. **Implementation prompt:** *"Copy Phase 1 literature and data-custody metadata into `E:\OPG_Unlearning\` and verify `classes.csv` SHA-256."*
13. **Human-only actions & supervisor sign-offs:** User authorized `Execute Step 2` (`Completed`).
14. **Version-control & off-Git custody expectations:** Migrated literature `.pdf`s inside `02_Literature/` are gitignored (`*.pdf` rule); CSVs, licenses, and `classes.csv` are tracked.
15. **Documentation & registry updates:** Logged in `dashboard.md` (`STEP-U02 = COMPLETED`).
16. **Verification checklist:**
    - `[x]` `03_Data_Custody/classes.csv` SHA-256 == `c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`.
    - `[x]` All `6` split CSVs (`SPLIT0001`–`SPLIT0006`) and `6` `transform_ledger.csv` files present.
    - `[x]` `e:\Thesis Phase 1\` `git status -s` remains empty.
17. **Common Q1 mistakes & pitfalls:** Moving instead of copying files out of Phase 1, or copying `45.7 GB` of raw duplicate/unfiltered dentist archives.
18. **Recovery procedure, Definition of Done & Next step link:** Re-copy read-only from `e:\Thesis Phase 1\` if any CSV missing. **Status: `COMPLETED` -> Proceed to `STEP-U03`.**

---

### `STEP-U03` — Canonical `7,457`-OPG Export, Hygiene & `34/34` Harmonisation Audit (`COMPLETED`)

1. **Objective:** Deterministically export strictly the `7,457` canonical preprocessed radiographs + source-track YOLO `.txt` files into `data\canonical_opg\`, apply Phase 1 pixel hygiene (`DS0003` EXIF/watermark, `DS0006` border autocrop + box rescaling, `RGB` normalization, `27` Site B reviewed empties), emit `opg_manifest.csv`, and run an automated `34/34` class-index & leakage audit (`harmonise_audit.json`).
2. **Why this step exists (Q1 scientific & reviewer defense):** A single off-by-one local class index in `harmonise_opg.yaml` (e.g., after Phase 1 dropped empty `CLS0012` in `TrackA`) or uncropped `66.2%` black borders in `DS0006` would silently corrupt both pooled detector training and `StyleBank` photometric perturbations.
3. **Governing OS references:** `OS §1.2 (PF03–PF05, PF21)`, `OS §4.1`–`§4.3`, `OS §4.6`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U02` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `35 min` CPU I/O | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** No | **Akhtaruzzaman Anik** (`COMPLETED 2026-11-27`).
7. **Inputs:** `03_Data_Custody/{splits, metadata, classes.csv}`, `odunlearn/configs/harmonise_opg.yaml`, and read-only source pixels from Phase 1 releases.
8. **Expected outputs:**
   - `scripts_opg/export_canonical_opg.py` & `scripts_opg/audit_harmonise.py`
   - `data/canonical_opg/` (`7,457` `.jpg/.png` images + `7,457` `.txt` labels = `6.01 GB`)
   - `03_Data_Custody/opg_manifest.csv` & `odunlearn/data/opg_manifest.csv`
   - `03_Data_Custody/export_summary.json` & `03_Data_Custody/harmonise_audit.json` (`status: PASS`)
   - `data/qa_canonical_6site_overlays.jpg` (6-site visual bounding-box verification sheet)
9. **Repository / file changes:** Added `export_canonical_opg.py`, `audit_harmonise.py`, `opg_manifest.csv`, `export_summary.json`, and `harmonise_audit.json`.
10. **Detailed numbered execution procedure:**
    1. Run `python scripts_opg/export_canonical_opg.py` to export all `7,457` canonical images (`A:1594, B:705, C:230, D:3863, E:895, F:170`) applying `DS0003` EXIF/watermark hygiene, `DS0006` autocrop + normalized box transform, and `v60.png` RGBA->RGB conversion.
    2. Run `python scripts_opg/audit_harmonise.py` verifying `34/34` local indices in `harmonise_opg.yaml` against `classes.csv`, checking `0` cross-split `GroupID` leaks, `0` missing files, and `0` invalid boxes.
    3. Visually inspect `data/qa_canonical_6site_overlays.jpg` across all `6` sites (`A`–`F`) to confirm tight anatomical box alignment (especially autocropped `Site F` and OBB->AABB `Site E`).
11. **Planning / review prompt:** *"Check `03_Data_Custody/harmonise_audit.json` line-by-line to confirm `34/34` `EXACT_MATCH` class mappings and zero cross-split `GroupID` leakage."*
12. **Implementation prompt:** *"Run `export_canonical_opg.py` and `audit_harmonise.py`, then inspect `qa_canonical_6site_overlays.jpg`."*
13. **Human-only actions & supervisor sign-offs:** User authorized `Execute Step 3`; visual overlay QA verified (`Completed`).
14. **Version-control & off-Git custody expectations:** `data/canonical_opg/` and `qa_canonical_6site_overlays.jpg` are gitignored; `scripts_opg/*.py`, `opg_manifest.csv`, and `*.json` audits are tracked.
15. **Documentation & registry updates:** Verified counts (`7,457` OPGs, `7,451` `GroupID`s, `21,167` `HC01`–`HC05` boxes) locked into `OS §4`.
16. **Verification checklist:**
    - `[x]` `harmonise_audit.json` -> `"status": "PASS"`, `"verified_class_indices": "34/34"`, `"cross_split_group_leaks": 0`, `"invalid_boxes": 0`.
    - `[x]` Partition counts exact: `train=5,106`, `val=1,091`, `test=1,082`, `external=178` (`total=7,457`).
    - `[x]` Harmonised box counts exact: `HC01=7,703`, `HC02=7,890`, `HC03=2,266`, `HC04=2,302`, `HC05=1,006` (`total=21,167`).
17. **Common Q1 mistakes & pitfalls:** Forgetting to rescale normalized YOLO coordinates after autocropping `DS0006` borders, or dropping `Site B`'s `27` `reviewed_empty` true-negative images.
18. **Recovery procedure, Definition of Done & Next step link:** Re-run deterministic `export_canonical_opg.py` + `audit_harmonise.py`. **Status: `COMPLETED` -> Proceed to `STEP-U04`.**

---

### `STEP-U04` — `.venv` (`ultralytics==8.4.216`), Windows `_link_file` Fix, `12/12` `pytest` & `9/9` Request Audit (`COMPLETED`)

1. **Objective:** Provision isolated virtual environment `E:\OPG_Unlearning\.venv` (`ultralytics==8.4.216`, `pytest`), install `odunlearn` in editable mode, ensure cross-platform Windows/Linux link compatibility (`_link_file`), pass all `12` unit tests in `tests/test_core.py`, and audit all `9` real OPG unlearning request denominators (`real_requests_audit.json`).
2. **Why this step exists (Q1 scientific & reviewer defense):** Verifies that `_MaskedBCE`, `RetainProjector`, `StyleBank`, `bootstrap_ci`, `mia`, `relearn`, and `stats.hypotheses` execute deterministically without silent tensor-shape or OS symlink failures before touching GPU compute.
3. **Governing OS references:** `OS §1.2 (PF16, PF22)`, `OS §1.6 (DEC-U04)`, `OS §4.4`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U03` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `20 min` | `0.0 GPU hrs` (CPU).
6. **Parallelizable & Owner:** No | **Akhtaruzzaman Anik** (`COMPLETED 2026-11-27`).
7. **Inputs:** `odunlearn/` package, `03_Data_Custody/opg_manifest.csv`, and `odunlearn/configs/study_opg.yaml`.
8. **Expected outputs:**
   - `E:\OPG_Unlearning\.venv\` (`ultralytics==8.4.216`, `odunlearn` editable)
   - Non-semantic Windows link fallback `_link_file(src, dst)` in `odunlearn/odunlearn/data.py` (`DEV-0001`)
   - `12 passed` in `pytest -v odunlearn/tests`
   - `scripts_opg/verify_real_requests.py` & `03_Data_Custody/real_requests_audit.json` (`9/9` requests verified)
9. **Repository / file changes:** Minimal OS fallback in `odunlearn/odunlearn/data.py`; added `scripts_opg/verify_real_requests.py` and `03_Data_Custody/real_requests_audit.json`.
10. **Detailed numbered execution procedure:**
    1. Create `.venv` and install `pip install -e ./odunlearn pytest` (pinning `ultralytics==8.4.216`).
    2. Patch `os.symlink` `WinError 1314` in `odunlearn/odunlearn/data.py` with `_link_file` (`os.symlink` -> `os.link` hardlink -> `shutil.copy2`) and record `DEV-0001`.
    3. Run `E:\OPG_Unlearning\.venv\Scripts\pytest.exe -v E:\OPG_Unlearning\odunlearn\tests` -> assert `12 passed`.
    4. Run `E:\OPG_Unlearning\.venv\Scripts\python.exe scripts_opg/verify_real_requests.py` -> emit `03_Data_Custody/real_requests_audit.json` and clean up temporary `odunlearn/data/pooled/` hardlinks afterward.
11. **Planning / review prompt:** *"Inspect `real_requests_audit.json` to verify `forget + retain == 5,106` across all `9` requests and confirm `class_gold_mode: negative` retains all `5,106` images in `gold_train`."*
12. **Implementation prompt:** *"Set up `.venv`, run `pytest -v tests` (`12/12`), and generate `real_requests_audit.json`."*
13. **Human-only actions & supervisor sign-offs:** User authorized `Execute Step 4` (`Completed`; `DEC-U04 = LOCKED`).
14. **Version-control & off-Git custody expectations:** `.venv/` and temporary `odunlearn/data/pooled/` are gitignored; `data.py` fix (`DEV-0001`), `verify_real_requests.py`, and `real_requests_audit.json` are tracked.
15. **Documentation & registry updates:** `DEV-0001` documented in `00_Protocol/deviation_log.md`; `DEC-U04` marked `LOCKED`.
16. **Verification checklist:**
    - `[x]` `pytest -v odunlearn/tests` -> **`12 passed in 16.61s`**, `0 failed`.
    - `[x]` `real_requests_audit.json` verifies all `9` requests (`site-A..F`, `class-HC05_Implant`, `class-HC01_Caries`, `sample-0.1-s0`).
    - `[x]` Exact `ultralytics==8.4.216` version recorded for identical Kaggle pinning (`RISK-U13`).
17. **Common Q1 mistakes & pitfalls:** Upgrading Ultralytics indiscriminately on Kaggle vs local `.venv`, risking subtle `v8DetectionLoss` internal signature changes.
18. **Recovery procedure, Definition of Done & Next step link:** Recreate `.venv` and re-run `pytest` + `verify_real_requests.py`. **Status: `COMPLETED` -> Proceed to `STEP-U05`.**

---

### `STEP-U05` — Single `6.014 GB` Kaggle Bundle (`caf2f463...`), `.gitignore` & Git Custody Guard (`COMPLETED`)

1. **Objective:** Package all `7,457` canonical images, `7,457` `.txt` labels, and a portable root `opg_manifest.csv` into a single verified archive `data\odunlearn_opg_canonical_7457.zip`, initialize local Git (`main`), and enforce zero binary/pixel leakage via `.gitignore` + `scripts_opg/check_git_custody.py`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Uploading `14,915` loose files directly to Kaggle Datasets triggers severe browser/API throttling and risking dropped `.txt` files; a single `SHA-256`-verified zip guarantees both Anik's and Shabah's Kaggle accounts train on bit-identical pixels. Meanwhile, `check_git_custody.py` prevents accidental exposure of `CC-BY-NC-SA` radiographs in Git.
3. **Governing OS references:** `OS §1.2 (PF20, PF25)`, `OS §1.6 (DEC-U05)`, `OS §8.2`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U04` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Low–Medium | `15 min` I/O | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** No | **Akhtaruzzaman Anik** (`COMPLETED 2026-11-27`).
7. **Inputs:** `data/canonical_opg/` (`14,914` image/label files) and `03_Data_Custody/opg_manifest.csv`.
8. **Expected outputs:**
   - `scripts_opg/build_kaggle_bundle.py` & `scripts_opg/check_git_custody.py`
   - `.gitignore` & `.gitattributes`
   - `data/odunlearn_opg_canonical_7457.zip` (`6,457,111,149` bytes = `6.014 GB`, `SHA-256: caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194`)
   - `03_Data_Custody/kaggle_bundle_manifest.json`
   - Initialized `.git` repository on branch `main` (`GIT CUSTODY CHECK = PASS`).
9. **Repository / file changes:** Created `.gitignore`, `.gitattributes`, `build_kaggle_bundle.py`, `check_git_custody.py`, and `kaggle_bundle_manifest.json`.
10. **Detailed numbered execution procedure:**
    1. Author strict `.gitignore` blocking `data/`, `runs/`, `odunlearn/runs/`, `*.jpg`, `*.png`, `*.pdf`, `*.pt`, `*.pkl`, `*.zip`, `.venv/`, and `odunlearn/data/` while keeping code, configs, `03_Data_Custody/` JSON/CSVs, and `04_Analysis_Figures/` tables/reports/SVGs tracked.
    2. Run `python scripts_opg/build_kaggle_bundle.py` writing portable relative paths (`canonical_opg/<site>/...`) into root `opg_manifest.csv` inside `odunlearn_opg_canonical_7457.zip` and recording `SHA-256` in `kaggle_bundle_manifest.json`.
    3. Run `git init -b main` in `E:\OPG_Unlearning\` and execute `python scripts_opg/check_git_custody.py` -> assert `0` forbidden tracked/unignored files.
11. **Planning / review prompt:** *"Verify `kaggle_bundle_manifest.json` and confirm `opg_manifest.csv` inside the zip uses portable forward-slash relative paths compatible with `/kaggle/input/<slug>/opg_manifest.csv`."*
12. **Implementation prompt:** *"Build `odunlearn_opg_canonical_7457.zip`, record its SHA-256, initialize Git on `main`, and verify `check_git_custody.py` passes."*
13. **Human-only actions & supervisor sign-offs:** User asked clarifying question on single-zip rationale and explicitly authorized `Execute Step 5` (`Completed`; `DEC-U05 = LOCKED`).
14. **Version-control & off-Git custody expectations:** `odunlearn_opg_canonical_7457.zip` (`6.014 GB`) is gitignored; `kaggle_bundle_manifest.json` (`10` lines) is tracked.
15. **Documentation & registry updates:** `DEC-U05` marked `LOCKED` (`SHA-256: caf2f463...`).
16. **Verification checklist:**
    - `[x]` `odunlearn_opg_canonical_7457.zip` contains `7,457` images + `7,457` `.txt` labels + `1` root `opg_manifest.csv` (`14,915` zip entries).
    - `[x]` `SHA-256` == `caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194`.
    - `[x]` `check_git_custody.py` -> `PASS` (`0` forbidden violations).
17. **Common Q1 mistakes & pitfalls:** Embedding Windows backslashes (`\`) or `E:\` drive letters inside `opg_manifest.csv` uploaded to Linux Kaggle containers.
18. **Recovery procedure, Definition of Done & Next step link:** Re-run `build_kaggle_bundle.py` from `data/canonical_opg/` and verify `SHA-256`. **Status: `COMPLETED` -> Proceed to `STEP-U06`.**

---

### `STEP-U06` — Q1 Master Plans (`OS` + `Blueprint`), Governance Registries, Validator & Initial Commit (`COMPLETED`)

1. **Objective:** Author the two exhaustive Q1 master planning documents (`EAU_RESEARCH_OPERATING_SYSTEM.md` and `EAU_PROJECT_EXECUTION_BLUEPRINT.md`), populate all governance CSV/MD registries (`gates.csv`, `decisions.csv`, `risk_register.csv`, `compute_ledger.csv`, `deviation_log.md`, `team_roles.md`, `dashboard.md`, literature CSV headers, `README.md`), build automated repository validator `scripts_opg/validate_eau_repo.py`, verify `100%` test & custody pass, and create the clean initial Git commit on `main`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Establishes complete pre-execution governance (`Rules 1–5`), explicit team division of labor (`Anik` vs `Shabah`), formal deviation logging (`DEV-0001`), and mechanical repository validation before a single GPU hour or literature screening decision occurs.
3. **Governing OS references:** All sections of `EAU_RESEARCH_OPERATING_SYSTEM.md` (`§1`–`§10`, `Appendices A–E`).
4. **Prerequisites & blocking gates/decisions:** `STEP-U01`–`STEP-U05` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** High (exhaustive architectural & mathematical synthesis) | `60–90 min` | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** No (gates all subsequent tracks) | **Both Leads** (AI-assisted synthesis under user mandate).
7. **Inputs:** Protocol PDF, `odunlearn/` source code, verified Step 3–5 JSON audits (`harmonise_audit.json`, `real_requests_audit.json`, `kaggle_bundle_manifest.json`), and supervisor directives `Msg 1` & `Msg 2`.
8. **Expected outputs:**
   - `EAU_RESEARCH_OPERATING_SYSTEM.md` & `EAU_PROJECT_EXECUTION_BLUEPRINT.md`
   - `README.md` & `00_Protocol/deviation_log.md` (`DEV-0001` recorded)
   - `01_Project_Management/{gates.csv, decisions.csv, risk_register.csv, compute_ledger.csv, team_roles.md, dashboard.md}`
   - `02_Literature/unlearning_systematic_search/{papers.csv, screening.csv}` (headers initialized)
   - `scripts_opg/validate_eau_repo.py`
   - Clean initial commit on `E:\OPG_Unlearning\` (`main` branch).
9. **Repository / file changes:** Creates master documentation, governance registries, and automated repo validator; commits clean baseline to `main`.
10. **Detailed numbered execution procedure:**
    1. Write `EAU_RESEARCH_OPERATING_SYSTEM.md` (`§1`–`§10` + `Appendices A–E`) and `EAU_PROJECT_EXECUTION_BLUEPRINT.md` (`STEP-U01`–`STEP-U30`, 18 fields each + `Appendices BP-A`–`BP-F`).
    2. Create `00_Protocol/deviation_log.md` logging `DEV-0001` (`_link_file` Windows fallback in `odunlearn/odunlearn/data.py`), `README.md`, and all `01_Project_Management/` + `02_Literature/unlearning_systematic_search/` registries.
    3. Author and run `E:\OPG_Unlearning\.venv\Scripts\python.exe scripts_opg/validate_eau_repo.py` + `scripts_opg/check_git_custody.py` + `pytest -q odunlearn/tests`.
    4. Stage all clean tracked files (`git add -A`), re-verify `git status` shows zero binaries/images/zips, and create initial commit `git commit -m "chore(init): establish Q1 EAU operating system, 30-step blueprint, and verified OPG custody"`.
    5. Verify `git -C "e:\Thesis Phase 1" status --porcelain` is empty.
11. **Planning / review prompt:** *"Audit `EAU_RESEARCH_OPERATING_SYSTEM.md` and `EAU_PROJECT_EXECUTION_BLUEPRINT.md` against Phase 1's plans and Ms Faiza Feroz's protocol to confirm zero missing hypotheses, design points, or Week 8–10 Q1 extensions."*
12. **Implementation prompt:** *"Generate all Step 6 governance files, run `validate_eau_repo.py`, `check_git_custody.py`, and `pytest`, and commit cleanly to `E:\OPG_Unlearning` `main`."*
13. **Human-only actions & supervisor sign-offs:** User reviews completed `Step 6` plans before authorizing `STEP-U07` / `STEP-U09`.
14. **Version-control & off-Git custody expectations:** `tracked_forbidden_count == 0` verified both before and after `git add -A`.
15. **Documentation & registry updates:** `dashboard.md` marks `STEP-U01`–`STEP-U06 = COMPLETED`, `STEP-U07`–`STEP-U30 = NOT STARTED`, `GATE0`–`GATE5 = NOT ASSESSED`.
16. **Verification checklist:**
    - `[x]` `EAU_RESEARCH_OPERATING_SYSTEM.md` & `EAU_PROJECT_EXECUTION_BLUEPRINT.md` present, non-truncated, and cross-linked.
    - `[x]` `validate_eau_repo.py` exits `0` (`PASS`).
    - `[x]` `check_git_custody.py` exits `0` (`0` forbidden tracked files).
    - `[x]` `pytest -q odunlearn/tests` -> `12 passed`.
    - `[x]` Initial Git commit created cleanly on `main`; `e:\Thesis Phase 1\` `git status` empty.
17. **Common Q1 mistakes & pitfalls:** Pre-marking future gates as `PASS` or leaving `DEV-0001` undocumented relative to `odunlearn_original_snapshot.zip`.
18. **Recovery procedure, Definition of Done & Next step link:** If `check_git_custody.py` flags any staged file, run `git reset`, update `.gitignore`, and re-validate before committing. **Next step upon user approval: `STEP-U07` (Shabah literature track) & `STEP-U09` (Anik Kaggle T4 smoke track).**

---

## Stage `S02` — Systematic Unlearning Literature Review (`Rule 5`) & Real-Data T4 Smoke (`STEP-U07`–`STEP-U10`)

---

### `STEP-U07` — PRISMA-2020 Multi-Database Unlearning Search, Deduplication & Screening (`Rule 5`)

1. **Objective:** Execute the formal PRISMA-2020 search strings (`Query-U1`, `Query-U2`, `Query-U3`) across Scopus/IEEE/CVF, PubMed, arXiv (`cs.CV`/`cs.LG`/`cs.CR`), and forward/backward snowballing from `SEED-01`–`SEED-16`, deduplicate hits into `papers.csv`, and complete two-stage screening in `screening.csv`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Enforces **Rule 5** (`PF14`): before making any `"first"` novelty claim or freezing `study_opg.yaml` at `GATE1`, the team must examine all five Protocol p. 1 priority works (`GS-LoRA` CVPR 2024 COCO detection, `UOD-Bench` CVPR 2026, `DELETE` CVPR 2025, `SCU` AAAI 2026, `Lethe` `arXiv:2608.01094`) and map the 2019–2026 detector/medical unlearning landscape.
3. **Governing OS references:** `OS §1.4 (Rule 5)`, `OS §3.1`–`§3.3`, `Template TU03`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U06` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `6–8 hrs` human screening (Weeks 1–2) | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** **Yes** — runs in parallel with `STEP-U09` (Anik's Kaggle T4 smoke) | **Mahajub Al Shabah** (Reviewer 1; Anik Reviewer 2 on tie-breaks).
7. **Inputs:** Boolean query blocks in `OS §3.1`, `16` mandatory seed papers (`OS §3.2`), and initialized `02_Literature/unlearning_systematic_search/{papers.csv, screening.csv}`.
8. **Expected outputs:**
   - `02_Literature/unlearning_systematic_search/search_log.md` (`TU03` exact timestamps & raw hit counts)
   - Populated `02_Literature/unlearning_systematic_search/papers.csv` (`UPAP0001`..`UPAPnnnn`, all `16` seeds confirmed present)
   - Populated `02_Literature/unlearning_systematic_search/screening.csv` (`INC` vs `EXC-LLM`/`EXC-GEN`/`EXC-NONPEER` with consensus notes)
   - Local full-text PDFs saved under `02_Literature/unlearning_systematic_search/papers/` (gitignored).
9. **Repository / file changes:** Updates `search_log.md`, `papers.csv`, and `screening.csv`.
10. **Detailed numbered execution procedure:**
    1. Execute `Query-U1`, `Query-U2`, and `Query-U3` across Scopus/IEEE Xplore, PubMed, and arXiv; export RIS/BibTeX/CSV results and record exact UTC query timestamps and hit counts in `search_log.md`.
    2. Deduplicate records by normalized `DOI` and normalized title similarity (`>= 0.94`), assigning sequential `UPAP0001`..`UPAPnnnn` IDs in `papers.csv`.
    3. Cross-check that all `16` mandatory anchors (`GS-LoRA` CVPR'24, `UOD-Bench` CVPR'26, `DELETE` CVPR'25, `SCU` AAAI'26, `Lethe` `arXiv:2608.01094`, `SCRUB`, `SalUn`, `NegGrad+`, `SISA`, `Eternal Sunshine`, `GPM`, `LiRA`, `Łucki/Relearning`, `AdaBN`, clinical X-ray/MRI unlearning, `Demšar 2006`) are present in `papers.csv`.
    4. Screen titles/abstracts (`Stage 1`) and full texts (`Stage 2`) independently/jointly, logging explicit exclusion codes in `screening.csv` and downloading PDFs for all `Stage2Decision == INC` entries into `papers/`.
11. **Planning / review prompt:** *"Review `search_log.md`, `papers.csv`, and `screening.csv` to verify PRISMA-2020 flow arithmetic (`Raw Hits - Duplicates - Stage1 Excluded - Stage2 Excluded == Included Core Set`) and check all `16` mandatory seeds."*
12. **Implementation prompt:** *"Normalize and deduplicate exported database search records into `papers.csv`, validate PRISMA flow counts in `search_log.md`, and verify zero orphan `PaperID`s in `screening.csv`."*
13. **Human-only actions & supervisor sign-offs:** Shabah & Anik resolve any `Stage 2` screening disagreements; download institutional/open-access PDFs locally.
14. **Version-control & off-Git custody expectations:** `search_log.md`, `papers.csv`, and `screening.csv` are Git-tracked; downloaded `.pdf`s inside `02_Literature/unlearning_systematic_search/papers/` remain untracked (`*.pdf` rule).
15. **Documentation & registry updates:** Update `dashboard.md` (`STEP-U07 = COMPLETED`).
16. **Verification checklist:**
    - `[ ]` PRISMA arithmetic exact: `total_raw - duplicates == nrow(papers.csv)`.
    - `[ ]` Every row in `papers.csv` has a matching `PaperID` row in `screening.csv`.
    - `[ ]` All `16` mandatory seeds (`SEED-01`–`SEED-16`) marked `INC` in `screening.csv`.
    - `[ ]` `check_git_custody.py` == `PASS` (`0` `.pdf`s staged in `02_Literature/`).
17. **Common Q1 mistakes & pitfalls:** Flooding the corpus with 200+ irrelevant LLM token-erasure or Stable Diffusion NSFW prompt-erasure papers while missing 2024–2026 object-detection / regional unlearning papers.
18. **Recovery procedure, Definition of Done & Next step link:** Re-run deduplication script and add snowballed detector papers if `INC` count `< 25`. **Next step: `STEP-U08`.**

---

### `STEP-U08` — Full-Text Extraction (`>=25` Core Cards), `UGAP01`–`06` Matrix & `GS-LoRA` Equation Lock

1. **Objective:** Write structured full-text extraction cards (`summaries/UPAPxxxx_*.md`) for all `>= 25` included core papers, construct the falsifiable gap matrix `gap_synthesis_matrix.md` (`UGAP01`–`UGAP06`, feeding `TAB-U01`), and extract the exact convolution-adapter equations & hyperparameters of `GS-LoRA` (Zhao et al., CVPR 2024) to lock `DEC-U09`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Prevents straw-man baseline implementations (`GS-LoRA` must faithfully follow CVPR 2024 group-sparse rank-selection math!) and equips Manuscript §1–§2 with bulletproof, citation-backed positioning across all six methodological gaps (`UGAP01`–`UGAP06`).
3. **Governing OS references:** `OS §1.6 (DEC-U09)`, `OS §3.3`–`§3.5`, `OS §5.5`, `Templates TU02 & TU09`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U07` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium–High | `8–10 hrs` | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** **Yes** — runs in parallel with `STEP-U09` | **Mahajub Al Shabah**.
7. **Inputs:** Included PDFs in `02_Literature/unlearning_systematic_search/papers/` and `papers.csv`.
8. **Expected outputs:**
   - `>= 25` structured Markdown cards in `02_Literature/unlearning_systematic_search/summaries/UPAPxxxx_<Author>_<Year>.md` (`TU02`)
   - `02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md` (`UGAP01`–`UGAP06` table)
   - `01_Project_Management/reviews/STEP_U21_gslora_spec.md` (`TU09` preliminary mathematical blueprint locking `DEC-U09`).
9. **Repository / file changes:** Adds `summaries/*.md`, `gap_synthesis_matrix.md`, and `STEP_U21_gslora_spec.md`; updates `papers.csv` `SummaryFile` column and `decisions.csv` (`DEC-U09`).
10. **Detailed numbered execution procedure:**
    1. Read each `INC` full-text PDF and author `summaries/UPAPxxxx_<Author>_<Year>.md` using template `TU02` (capturing equations, task granularity, spatial/BN handling, gold retrain presence, MIA type, and relearn audit).
    2. Build `gap_synthesis_matrix.md` scoring every included detector/vision/medical unlearning paper across `UGAP01`–`UGAP06` (`OS §3.4`).
    3. Extract exact group-lasso objective, LoRA rank $r$, scaling $\alpha/r$, and **COCO object-detection class-forgetting adapter rules** from Zhao et al. (CVPR 2024, `GS-LoRA`)—alongside comparative notes on `UOD-Bench` (CVPR 2026), `DELETE` (CVPR 2025), and `SCU` (AAAI 2026)—into `01_Project_Management/reviews/STEP_U21_gslora_spec.md`, confirming compatibility with `YOLO11s`/`YOLOv8s` `Conv2d` neck/head layers under our `5`-epoch equal budget (`DEC-U09`).
11. **Planning / review prompt:** *"Audit `gap_synthesis_matrix.md` and `STEP_U21_gslora_spec.md` to confirm zero uncited claims, strict adherence to `OS §3.5` novelty bounds, and exact equation fidelity for `GS-LoRA`."*
12. **Implementation prompt:** *"Verify every `INC` row in `papers.csv` points to an existing non-empty summary file in `summaries/` and compile `gap_synthesis_matrix.md`."*
13. **Human-only actions & supervisor sign-offs:** Shabah verifies direct PDF equations for `GS-LoRA`, `SCRUB`, `SalUn`, `GPM`, and `LiRA`; shares `gap_synthesis_matrix.md` with Ms Faiza Feroz ahead of `GATE0`.
14. **Version-control & off-Git custody expectations:** All `.md` extraction cards and synthesis matrices are tracked in Git (`0` PDFs staged).
15. **Documentation & registry updates:** Lock `DEC-U09` in `decisions.csv`; mark `STEP-U08 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` `>= 25` complete `TU02` summary cards present in `summaries/` and linked in `papers.csv`.
    - `[ ]` `gap_synthesis_matrix.md` covers `UGAP01`–`UGAP06` with zero forbidden overclaims (`OS §3.5`).
    - `[ ]` `STEP_U21_gslora_spec.md` specifies exact `Conv2d` LoRA shapes, rank $r$, $\lambda_{\text{gs}}$, and equal-step fairness invariants.
17. **Common Q1 mistakes & pitfalls:** Writing narrative summaries that omit *whether* prior papers used calibrated MIA or retrained gold models, losing our strongest tabular differentiation in `TAB-U01`.
18. **Recovery procedure, Definition of Done & Next step link:** Re-extract missing fields directly from primary PDFs before `GATE0`. **Next step: `STEP-U10` (`GATE0`, joining `STEP-U09`).**

---

### `STEP-U09` — Private Kaggle Upload & 2-Epoch Real-OPG T4 Smoke (`amp=False` vs `amp=True` Benchmark)

1. **Objective:** Upload `data/odunlearn_opg_canonical_7457.zip` (`6.014 GB`, `SHA-256: caf2f463...`) as a **Private Kaggle Dataset**, verify `ultralytics==8.4.216` environment parity on NVIDIA `Tesla T4 (16 GB)`, run a `2`-epoch real-OPG training + `1`-epoch `eau` smoke benchmark comparing `amp=False` (FP32) vs `amp=True` (AMP) at `imgsz=1280`, and empirically lock **`DEC-U01` (`1280px` vs `640px`), `DEC-U02` (`amp`), and `DEC-U03` (`fliplr`)**.
2. **Why this step exists (Q1 scientific & reviewer defense):** Launching `30` `100`-epoch models blindly without measuring exact T4 VRAM peak and per-epoch wall-clock time on the real `5,106` `1280px` radiographs risks `CUDA out of memory` (`RISK-U01`) or mid-study precision/resolution changes that would invalidate `original` vs `gold` parity!
3. **Governing OS references:** `OS §1.2 (PF07, PF20)`, `OS §1.6 (DEC-U01, DEC-U02, DEC-U03)`, `OS §8.1`–`§8.2`, `OS §9.2 (RISK-U01, RISK-U13)`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U05` & `STEP-U06` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `45 min` wall-time | `~0.4 GPU hrs` on Kaggle `T4`.
6. **Parallelizable & Owner:** **Yes** — runs in parallel with `STEP-U07`–`STEP-U08` | **Akhtaruzzaman Anik**.
7. **Inputs:** `data/odunlearn_opg_canonical_7457.zip` (`SHA-256: caf2f463...`), `03_Data_Custody/kaggle_bundle_manifest.json`, and `odunlearn/`.
8. **Expected outputs:**
   - Private Kaggle Dataset `opg-canonical-7457` shared solely between Anik & Shabah
   - Reproducible Kaggle runner helper `scripts_opg/kaggle_smoke_t4.py`
   - `01_Project_Management/reviews/smoke_benchmark_summary.json` recording peak VRAM (`GB`), sec/epoch (`amp=False` vs `amp=True`), extrapolated `100`-epoch time, finite `_MaskedBCE` losses, and `1`-epoch `eau` + `mia` sanity check (heavy smoke logs in `runs/smoke_t4/` stay off-Git per `check_git_custody.py`)
   - Locked `DEC-U01`, `DEC-U02`, and `DEC-U03` in `01_Project_Management/decisions.csv` (+ `DEV-0002` in `deviation_log.md` if `amp=True` is locked).
9. **Repository / file changes:** Adds `scripts_opg/kaggle_smoke_t4.py` and `01_Project_Management/reviews/smoke_benchmark_summary.json`; updates `decisions.csv` and `compute_ledger.csv`.
10. **Detailed numbered execution procedure:**
    1. Upload `E:\OPG_Unlearning\data\odunlearn_opg_canonical_7457.zip` to Kaggle Datasets (`Visibility = Private`), add collaborator Mahajub Al Shabah, and verify `/kaggle/input/opg-canonical-7457/opg_manifest.csv` resolves all `7,457` images via the symlink bridge (`Appendix BP-A`).
    2. In a Kaggle `Tesla T4` session, install exact pinned `pip install ultralytics==8.4.216` + `odunlearn/requirements.txt`, and run `pytest -v tests` from `cwd=odunlearn` (`12/12` pass on Linux/CUDA).
    3. Execute `scripts_opg/kaggle_smoke_t4.py` running `2` epochs of pooled `original` (`5,106` train OPGs, `imgsz=1280`, `batch=8`) under **`amp=False`** and **`amp=True`**, logging `torch.cuda.max_memory_allocated()`, wall-clock seconds/epoch, and finite `box_loss, cls_loss, dfl_loss`, followed by a `1`-epoch `eau` (`class-HC05_Implant`) + `mia` pass.
    4. Download `smoke_benchmark_summary.json` into `01_Project_Management/reviews/` (never committing `.pt` smoke weights or `runs/`), compute exact `30`-model T4 budget (`sec_per_ep * ~75 avg_epochs_with_patience20 * 30 / 3600`), and record decisions `DEC-U01`, `DEC-U02`, and `DEC-U03`.
11. **Planning / review prompt:** *"Analyze `01_Project_Management/reviews/smoke_benchmark_summary.json` to decide whether `amp=False` fits safely inside `16 GB` T4 VRAM and our dual-account `60 GPU hr/wk` budget at `1280px` (`DEC-U01`, `DEC-U02`), and confirm `fliplr=0.5` symmetry validity (`DEC-U03`)."*
12. **Implementation prompt:** *"Write `scripts_opg/kaggle_smoke_t4.py` to benchmark `2` epochs of real-OPG pooled `_MaskedBCE` training (`amp=False` vs `amp=True` at `1280px`) plus a `1`-epoch `eau` smoke check, emitting `smoke_benchmark_summary.json`."*
13. **Human-only actions & supervisor sign-offs:** Anik uploads the `6.014 GB` zip to Private Kaggle Dataset (`Visibility: Private` double-checked!) and executes the `20-min` T4 notebook.
14. **Version-control & off-Git custody expectations:** Track `kaggle_smoke_t4.py` and `01_Project_Management/reviews/smoke_benchmark_summary.json`; discard temporary smoke `.pt`/`.pkl` files (`check_git_custody.py == PASS`).
15. **Documentation & registry updates:** Log `0.4 GPU hrs` in `compute_ledger.csv`; update `DEC-U01..U03` in `decisions.csv` (+ `DEV-0002` in `deviation_log.md` if `train.py` `amp` flag is updated before `GATE0`).
16. **Verification checklist:**
    - `[ ]` Kaggle Dataset `Visibility == Private` verified (never Public, protecting `CC-BY-NC-SA` raw redistribution!).
    - `[ ]` `pytest -v odunlearn/tests` == `12 passed` on Kaggle Linux/T4 (`ultralytics==8.4.216`).
    - `[ ]` `smoke_benchmark_summary.json` confirms finite `_MaskedBCE` loss, peak VRAM `< 15.0 GB`, and exact `sec/epoch`.
    - `[ ]` `DEC-U01`, `DEC-U02`, and `DEC-U03` transitioned from `OPEN` to `LOCKED`.
17. **Common Q1 mistakes & pitfalls:** Accidentally publishing the Kaggle Dataset as `Public` (`DS0002`/`DS0004` license violation!) or letting Kaggle use its pre-installed older Ultralytics version instead of `8.4.216`.
18. **Recovery procedure, Definition of Done & Next step link:** If `batch=8, imgsz=1280, amp=False` OOMs on `16 GB` T4, switch cleanly to `amp=True` (`Playbook A`, `OS §9.3`) and re-verify `2`-epoch stability. **Next step: `STEP-U10` (`GATE0`).**

---

### `STEP-U10` — **`GATE0` Assessment:** Readiness, Literature Completeness & Compute Spec Sign-Off

1. **Objective:** Conduct formal **`GATE0`** governance review verifying custody integrity (`Steps 1–6`), systematic literature completeness (`STEP-U07`–`U08`, `Rule 5`), and real-data T4 smoke telemetry (`STEP-U09`, `DEC-U01..03`), producing `01_Project_Management/reviews/GATE0_review.md` for supervisor sign-off before launching `Stage S03` GPU runs.
2. **Why this step exists (Q1 scientific & reviewer defense):** Prevents burning `15+` GPU hours on Seed `0` base trainings before literature gap verification (`Rule 5`) and precision/resolution settings (`DEC-U01..03`) are locked.
3. **Governing OS references:** `OS §1.4 (Rule 5)`, `OS §9.1 (GATE0)`, `Template TU07`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U06`, `STEP-U07`, `STEP-U08`, and `STEP-U09` all `COMPLETED`; `DEC-U01, DEC-U02, DEC-U03, DEC-U09` ready to lock.
5. **Estimated difficulty, wall-time & GPU hours:** Low | `30 min` review + supervisor sync | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** No (hard gate) | **Anik, Shabah & Ms Faiza Feroz**.
7. **Inputs:** `harmonise_audit.json`, `real_requests_audit.json`, `gap_synthesis_matrix.md`, `STEP_U21_gslora_spec.md`, `smoke_benchmark_summary.json`, and `decisions.csv`.
8. **Expected outputs:** `01_Project_Management/reviews/GATE0_review.md` (`TU07`) and `GATE0 = PASS` in `01_Project_Management/gates.csv`.
9. **Repository / file changes:** Adds `GATE0_review.md`; updates `gates.csv` and `dashboard.md`.
10. **Detailed numbered execution procedure:**
    1. Run `python scripts_opg/validate_eau_repo.py` and `python scripts_opg/check_git_custody.py`.
    2. Compile `01_Project_Management/reviews/GATE0_review.md` documenting every `GATE0` criterion (`OS §9.1`), PRISMA summary counts, `GS-LoRA` specification status, T4 VRAM/runtime telemetry, and locked `DEC-U01..05, U09, U16`.
    3. Present `GATE0_review.md` to Ms Faiza Feroz (& Israt Jahan) for review and record `PASS` + sign-off date in `gates.csv`.
11. **Planning / review prompt:** *"Audit all `GATE0` pass criteria in `OS §9.1` against repository artifacts and draft `01_Project_Management/reviews/GATE0_review.md`."*
12. **Implementation prompt:** *"Generate `GATE0_review.md`, verify `validate_eau_repo.py` passes, and update `gates.csv` upon sign-off."*
13. **Human-only actions & supervisor sign-offs:** **Ms Faiza Feroz** approves `GATE0` (`DEC-U01..03` compute spec + literature search completeness).
14. **Version-control & off-Git custody expectations:** Commit `GATE0_review.md` and `gates.csv` cleanly to `main`.
15. **Documentation & registry updates:** `gates.csv` (`GATE0 -> PASS`), `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` `STEP-U07`–`U09` verified `COMPLETED`.
    - `[ ]` `DEC-U01, DEC-U02, DEC-U03, DEC-U04, DEC-U05, DEC-U09, DEC-U16` all `LOCKED` in `decisions.csv`.
    - `[ ]` `GATE0_review.md` signed off and `gates.csv` updated.
17. **Common Q1 mistakes & pitfalls:** Treating `GATE0` as a rubber stamp while leaving `amp` or `1280px` ambiguous between team members' Kaggle notebooks.
18. **Recovery procedure, Definition of Done & Next step link:** Resolve any open `GATE0` action item before starting `STEP-U11`. **Next step: `STEP-U11`.**

---

## Stage `S03` — Pilot Base Training, Validation-Only Style Calibration (`Rule 2`) & `GATE1` Config Freeze (`STEP-U11`–`STEP-U14`)

---

### `STEP-U11` — Seed `0` Pooled `original` + `6` Site Gold Trainings (`site-A`..`site-F`) on T4

1. **Objective:** Train `7` masked `YOLO11s` detectors for `seed = 0` (`seed0/original/model.pt` on all `5,106` train OPGs + `seed0/site-{A..F}/gold/model.pt` on their exact `retain` splits from `OS §4.4`) using identical locked `train` settings (`epochs=100, patience=20, batch=8`), sync checkpoints locally to the off-Git research store (`odunlearn/runs/opg_study/`), and log cryptographic `SHA-256`s.
2. **Why this step exists (Q1 scientific & reviewer defense):** Both `StyleBank` validation calibration (`STEP-U12`) and the Gate-1 `H3a` 6-site zero-training probe (`STEP-U13`) require the trained `seed 0` `original` detector and the `6` exact `seed 0` site-gold oracles (`site-A`..`site-F`).
3. **Governing OS references:** `OS §4.4`, `OS §4.5`, `OS §5.1`, `OS §5.6`, `OS §8.1`–`§8.2`.
4. **Prerequisites & blocking gates/decisions:** **`GATE0 == PASS`** (`STEP-U10`).
5. **Estimated difficulty, wall-time & GPU hours:** Medium (compute-bound) | `2–3` Kaggle T4 sessions (`~3–4` models/session) | `~10.5`–`15.5 GPU hrs` at `1280px`.
6. **Parallelizable & Owner:** **Yes across sessions/accounts** (`Anik`: `original` + `site-A,B,C`; `Shabah` optional assist: `site-D,E,F` using identical pinned config) | Primary Lead: **Akhtaruzzaman Anik**.
7. **Inputs:** Private Kaggle Dataset `opg-canonical-7457`, `odunlearn/configs/study_opg.yaml`, and `harmonise_opg.yaml`.
8. **Expected outputs:**
   - `7` plain Ultralytics checkpoints (`to_plain()` verified) + `train_info.json` (`"seconds"`, `"best_epoch"`) stored locally off-Git under `odunlearn/runs/opg_study/`:
     `seed0/original/model.pt` and `seed0/site-{A,B,C,D,E,F}/gold/model.pt`
   - Tracked checksum & runtime manifest `01_Project_Management/reviews/seed0_site_models_manifest.json` (recording `SHA-256`, `best_epoch`, and exact training `seconds` from `train_info.json` for `Speedup` calculation!)
   - `7` logged rows in `01_Project_Management/compute_ledger.csv`.
9. **Repository / file changes:** Adds tracked `01_Project_Management/reviews/seed0_site_models_manifest.json` and updates `compute_ledger.csv` (`model.pt` weights and `odunlearn/runs/` stay strictly off-Git per `Protocol Rule 3`).
10. **Detailed numbered execution procedure:**
    1. Partition the `7` trainings into safe `<= 8 hr` Kaggle T4 batches via `python odunlearn/scripts/run_study.py odunlearn/configs/study_opg.yaml --requests <subset> --methods original` (using single-seed `seeds: [0]` pre-Gate-1 or helper `scripts_opg/run_train_subset.py` calling `Study` for `seed=0`: `Batch 1`: `original + site-A, site-B`; `Batch 2`: `site-C, site-D`; `Batch 3`: `site-E, site-F`).
    2. Confirm each run invokes `train_detector` (`train.py:24-50`) with `masking.REGISTRY` active, saves stock `DetectionModel` `model.pt` (`train.py:44-45`), and writes `train_info.json` (`seconds`).
    3. Download all `7` `model.pt` + `train_info.json` pairs into `E:\OPG_Unlearning\odunlearn\runs\opg_study\seed0\`, back them up to Tier-3 private storage (`OS §8.3`), and generate `01_Project_Management/reviews/seed0_site_models_manifest.json` verifying clean convergence (`val mAP@50 > 0.45` on pooled `original`).
11. **Planning / review prompt:** *"Check `seed0_site_models_manifest.json` to confirm all `7` `seed 0` checkpoints (`seed0/.../model.pt`) converged cleanly, used identical `imgsz`/`amp`/`ultralytics==8.4.216`, and recorded exact `seconds` in `train_info.json`."*
12. **Implementation prompt:** *"Write a batch launcher & manifest verifier `scripts_opg/run_train_subset.py` that trains specified `(seed, request_id)` gold/original models via `Study` and writes `SHA-256` + `seconds` telemetry to `01_Project_Management/reviews/`."*
13. **Human-only actions & supervisor sign-offs:** Anik (& Shabah if split) triggers the `2–3` Kaggle T4 sessions and downloads/backs up the `~135 MB` of `model.pt` weights.
14. **Version-control & off-Git custody expectations:** `odunlearn/runs/opg_study/**` is `100%` gitignored (`check_git_custody.py == PASS`); `seed0_site_models_manifest.json` and `compute_ledger.csv` are tracked.
15. **Documentation & registry updates:** Append `7` rows to `compute_ledger.csv`; mark `STEP-U11 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` All `7` `model.pt` files load cleanly via `load_detector(path)` without `MaskedDetectionModel` pickle dependency.
    - `[ ]` `seed0/original/model.pt` pooled validation `mAP@50` aligns with Phase 1 multi-site baseline (`~0.55–0.65`).
    - `[ ]` Exact training `seconds` recorded in `train_info.json` for all `6` site golds (required for `Speedup` in `TAB-U03`).
    - `[ ]` Tier-3 backup of all `7` `model.pt` weights confirmed.
17. **Common Q1 mistakes & pitfalls:** Forgetting to export `train_info.json` alongside `model.pt`, which would make `Study.gold()` re-trigger training on resume (`runner.py:93-94`) or lose exact `seconds`!
18. **Recovery procedure, Definition of Done & Next step link:** If a Kaggle session times out mid-model, delete that single unfinished `seed0/<rid>/gold/` directory and re-run (`train_detector` skips any folder where `model.pt` + `train_info.json` already exist). **Next step: `STEP-U12`.**

---

### `STEP-U12` — Validation-Only `StyleBank` Calibration Strictly on Site A `val` (`214` OPGs, `Rule 2`)

1. **Objective:** Execute `scripts_opg/calibrate_style_siteA_val.py` strictly on **Site A `val` (`214` radiographs)** using `seed0/original/model.pt` and `seed0/site-A/gold/model.pt` (`STEP-U11`) to test `4` candidate perturbation scales for `unlearn.style` (`gamma, blur, noise, contrast`), selecting the conservative setting that moves restyled `original` toward `gold` without overshooting, and locking **`DEC-U06` (`Rule 2`)**.
2. **Why this step exists (Q1 scientific & reviewer defense):** Directly resolves the Protocol p. 10 early warning (`PF13`): default synthetic `StyleBank` ranges overshot gold on toy site B (`gap = -0.15` vs `+0.06` clean original). Calibrating **once** on Site A `val` (`214` OPGs) while keeping all `1,082` test OPGs and Sites `B`–`F` `100%` untouched preserves airtight pre-registration integrity (`Rule 2`).
3. **Governing OS references:** `OS §1.2 (PF13)`, `OS §1.4 (Rule 2)`, `OS §1.6 (DEC-U06)`, `OS §5.2`, `Template TU05`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U11` `COMPLETED` (`seed0/original/model.pt` & `seed0/site-A/gold/model.pt` available).
5. **Estimated difficulty, wall-time & GPU hours:** Low–Medium | `25 min` | `~0.4 GPU hrs` (or `~15 min` local CPU/GPU inference on `214` images).
6. **Parallelizable & Owner:** No | **Mahajub Al Shabah & Akhtaruzzaman Anik**.
7. **Inputs:** `seed0/original/model.pt`, `seed0/site-A/gold/model.pt`, `Site A` retain train (`128` `style_refs` from Sites `B..F` train), and **strictly `Site A val` (`214` OPGs)**.
8. **Expected outputs:**
   - `scripts_opg/calibrate_style_siteA_val.py` (with hard programmatic assertion `assert all(r.site == 'A' and r.split == 'val' for r in eval_rows)`!)
   - `01_Project_Management/reviews/STEP_U12_style_calibration.md` (`TU05`) & `01_Project_Management/reviews/siteA_val_style_grid.json`
   - Updated `unlearn.style` block in `odunlearn/configs/study_opg.yaml` (`DEC-U06 = LOCKED`).
9. **Repository / file changes:** Adds `calibrate_style_siteA_val.py`, `STEP_U12_style_calibration.md`, and `siteA_val_style_grid.json`; updates `study_opg.yaml` (pre-Gate-1 calibration allowed strictly once per `Rule 2`) and `decisions.csv`.
10. **Detailed numbered execution procedure:**
    1. Define `4` pre-specified, monotonically nested perturbation scales `S_1.0` (shipped default: `gamma:[0.75,1.35], blur:[0,1.2], noise:[0,0.02], contrast:[0.85,1.15]`), `S_0.65` (`65%` amplitude around identity), `S_0.40` (`40%` amplitude), and `S_hist_only` (empirical retain luminance mean/std matching + minimal jitter `gamma:[0.90,1.10], blur:[0,0.4], noise:[0,0.005], contrast:[0.93,1.07]`).
    2. Fit `StyleBank` on `128` retain training images (`Sites B..F train`, `seed=0`) and evaluate `original`, `gold`, and `probe_style(S_k)` **exclusively on the `214` images of `Site A val`**.
    3. Select the scale $S^*$ minimizing `|mAP_val(probe_style) - mAP_val(gold)|` without overshooting (`d_val >= -0.03`), write `STEP_U12_style_calibration.md`, update `study_opg.yaml`, and lock `DEC-U06`.
11. **Planning / review prompt:** *"Inspect `calibrate_style_siteA_val.py` BEFORE running it to verify it contains a hard assertion blocking any access to `split == 'test'`, `split == 'external'`, or `site != 'A'` validation images (`Rule 2`)."*
12. **Implementation prompt:** *"Write and run `scripts_opg/calibrate_style_siteA_val.py` across the `4` nested `StyleBank` scales strictly on `Site A val` (`214` OPGs), emitting `siteA_val_style_grid.json` and `STEP_U12_style_calibration.md`."*
13. **Human-only actions & supervisor sign-offs:** Both leads inspect the `4`-row `Site A val` table and confirm zero overshoot before running `STEP-U13`.
14. **Version-control & off-Git custody expectations:** Track script, JSON grid, calibration report, and updated `study_opg.yaml`.
15. **Documentation & registry updates:** Lock `DEC-U06` in `decisions.csv`; log in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` Hard code assertion confirms `len(eval_rows) == 214` and `100%` `site == 'A' and split == 'val'`.
    - `[ ]` Zero `test` (`1,082`), `forget` train, or `Sites B..F` images evaluated during calibration (`Rule 2` intact).
    - `[ ]` Chosen scale $S^*$ documented in `STEP_U12_style_calibration.md` and written into `study_opg.yaml`.
17. **Common Q1 mistakes & pitfalls:** Peeking at `Site A test` (`208` OPGs) or tuning separate `StyleBank` parameters per site (`B..F`), which violates `Rule 2` and invalidates `H3a`!
18. **Recovery procedure, Definition of Done & Next step link:** If even `S_hist_only` overshoots on `Site A val`, select identity-damped histogram match tested strictly on `Site A val` and log in `deviation_log.md` prior to `GATE1`. **Next step: `STEP-U13`.**

---

### `STEP-U13` — Zero-Training 6-Site Photometric Probe (`probe_style`, `H3a`) Evaluation

1. **Objective:** Execute the exact Protocol p. 9 Gate-1 command (`python odunlearn/scripts/run_study.py odunlearn/configs/study_opg.yaml --requests site-A site-B site-C site-D site-E site-F --methods probe_style original` on `seed = 0`) against the `STEP-U11` site golds, and run `odunlearn/scripts/summarise.py` to test **`H1`** and **`H3a`** (`>= 4` of `6` sites closer to gold on `|dF|`, `0` training steps).
2. **Why this step exists (Q1 scientific & reviewer defense):** Directly executes Protocol p. 3's mandate (*"Run H3a first. It costs one evaluation pass per site and decides whether the main idea is worth the full run"*): before spending GPU hours on full `H3` unlearning, we test mechanically on `6` real clinical cohorts whether restyling forget-site images moves `original` closer to `gold`.
3. **Governing OS references:** `OS §1.2 (PF12, PF13)`, `OS §1.6 (DEC-U07)`, `OS §6.1`, `OS §6.4 (H1, H3a)`, `OS §9.3 (Playbook B)`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U11` & `STEP-U12` (`DEC-U06` `LOCKED`) `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Low | `25 min` | `~0.4 GPU hrs`.
6. **Parallelizable & Owner:** No | **Mahajub Al Shabah**.
7. **Inputs:** `seed0/original/model.pt`, `seed0/site-{A..F}/gold/model.pt`, and `STEP-U12`-calibrated `study_opg.yaml`.
8. **Expected outputs:**
   - `01_Project_Management/reviews/gate1_h3a_probe_s0.json` (recording per-site `F_orig, F_gold, F_probe, |dF_orig|, |dF_probe|`, `GroupID` `paired_gap_ci`, and mechanical `stats.py:hypotheses` `H1` + `H3a` `wins/6` counts!)
   - Narrative interpretation in `01_Project_Management/reviews/STEP_U13_h3a_probe_analysis.md`.
9. **Repository / file changes:** Adds tracked `gate1_h3a_probe_s0.json` and `STEP_U13_h3a_probe_analysis.md`.
10. **Detailed numbered execution procedure:**
    1. Run `python odunlearn/scripts/run_study.py odunlearn/configs/study_opg.yaml --requests site-A site-B site-C site-D site-E site-F --methods probe_style original` for `seed = 0` (which reuses the `7` trained `model.pt` files, evaluates `forget/nonmember/test_retain/test_forget`, and writes `probe_style`, `original`, and `gold` rows to `results.jsonl`).
    2. Run `python odunlearn/scripts/summarise.py <workdir>/results.jsonl --out <workdir>/report_gate1` to obtain mechanical `H1` and `H3a` counts (`wins/6 sites`) plus `evaluate.paired_gap_ci` (`B = 1,000` `GroupID` resamples).
    3. Export the numerical summary to `01_Project_Management/reviews/gate1_h3a_probe_s0.json` and summarize site-by-site findings (`Romania, Türkiye, Bangladesh, Vietnam, UAE, Iran`) in `STEP_U13_h3a_probe_analysis.md` for `GATE1` (`DEC-U07`).
11. **Planning / review prompt:** *"Examine `gate1_h3a_probe_s0.json` across all `6` clinical scanners: is `H1` supported (`>= 4/6` sites measurable in task mAP vs `Lethe` regime), does `probe_style` win on `>= 4/6` sites (`H3a`), and what does `Playbook B` (`OS §9.3` / `Protocol pp. 2, 11`) prescribe?"*
12. **Implementation prompt:** *"Run the Protocol p. 9 `probe_style original` command across `site-A..F` (`seed 0`), invoke `summarise.py`, compute `GroupID` paired CIs, and emit `01_Project_Management/reviews/gate1_h3a_probe_s0.json`."*
13. **Human-only actions & supervisor sign-offs:** Shabah & Anik review `STEP_U13_h3a_probe_analysis.md` and prepare the `GATE1` briefing for Ms Faiza Feroz.
14. **Version-control & off-Git custody expectations:** Track `gate1_h3a_probe_s0.json` and `.md` analysis in `01_Project_Management/reviews/`; keep `odunlearn/runs/` (`records_*.pkl`) off-Git.
15. **Documentation & registry updates:** Prepare `DEC-U07` recommendation; mark `STEP-U13 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` All `6` sites (`A`–`F`) present in `gate1_h3a_probe_s0.json` with exact `forget` (`994, 493, 163, 2707, 628, 121`) and `nonmember` (`422, 212, 67, 1156, 267, 49`) denominators.
    - `[ ]` Zero edits made to `unlearn.style` *after* inspecting `STEP-U13` results (`Rule 2` strictly obeyed!).
17. **Common Q1 mistakes & pitfalls:** Seeing `probe_style` lose on `Sites B..F` in `STEP-U13` and going back to re-tune `StyleBank`—**strictly forbidden (`Rule 2`)!**
18. **Recovery procedure, Definition of Done & Next step link:** Re-run deterministic evaluation from saved `seed0/.../model.pt` weights if interrupted. **Next step: `STEP-U14` (`GATE1` Freeze).**

---

### `STEP-U14` — **`GATE1` Assessment:** `H3a` Go/No-Go & Cryptographic Freeze of `study_opg.yaml` (`Rule 1`)

1. **Objective:** Convene formal **`GATE1`** review with Principal Supervisor **Ms Faiza Feroz**, decide `DEC-U07` per Protocol pp. 2 & 11 (`>= 4/6` sites -> proceed with `style` target; `< 4/6` sites -> kill `style` target before spending GPU time on `H3` or reframe as detector-unlearning benchmark), generate the immutable cryptographic freeze manifest `00_Protocol/gate1_config_freeze.json` locking `odunlearn/configs/study_opg.yaml` (`Rule 1`), and record `GATE1 = PASS` in `gates.csv`.
2. **Why this step exists (Q1 scientific & reviewer defense):** This is the **primary pre-registration gate (`Protocol p. 11`, `Rule 1`)**. Freezing the exact `SHA-256` of `study_opg.yaml` in Git before running full multi-request unlearning proves zero post-hoc hyperparameter cherry-picking and stops wasted GPU compute if `H3a` is falsified.
3. **Governing OS references:** `OS §1.4 (Rules 1–5)`, `OS §1.6 (DEC-U06, DEC-U07)`, `OS §9.1 (GATE1)`, `OS §9.3 (Playbook B)`, `Templates TU06 & TU07`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U11`, `STEP-U12`, and `STEP-U13` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Low | `30 min` + supervisor sign-off | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** No (hard pre-registration lock) | **Ms Faiza Feroz (Sign-Off), Israt Jahan, Anik & Shabah**.
7. **Inputs:** `odunlearn/configs/study_opg.yaml`, `harmonise_opg.yaml`, `STEP_U12_style_calibration.md`, and `STEP_U13_h3a_probe_analysis.md`.
8. **Expected outputs:**
   - `00_Protocol/gate1_config_freeze.json` (`TU06` recording `SHA-256` of `study_opg.yaml`, `harmonise_opg.yaml`, `classes.csv`, `odunlearn_opg_canonical_7457.zip`, UTC timestamp, and Git commit hash)
   - `01_Project_Management/reviews/GATE1_review.md` (`TU07`)
   - `GATE1 = PASS` in `01_Project_Management/gates.csv` & `DEC-U07 = LOCKED` in `decisions.csv`
   - Git tag `v1.0-gate1-freeze` on local `main`.
9. **Repository / file changes:** Creates `00_Protocol/gate1_config_freeze.json` and `01_Project_Management/reviews/GATE1_review.md`; updates `gates.csv` and `decisions.csv`.
10. **Detailed numbered execution procedure:**
    1. Present `STEP_U12_style_calibration.md` and `STEP_U13_h3a_probe_analysis.md` (`H1` & `H3a` `wins/6`) to Ms Faiza Feroz; co-sign `DEC-U07` (`Opt A` keep `style` if `>= 4/6`; `Opt B` kill `style` target / benchmark reframe per `Protocol pp. 2, 11` if `< 4/6`, logging any supervisor-directed config update prior to freeze).
    2. Ensure `study_opg.yaml` has `seeds: [0, 1, 2]` set, compute its `SHA-256`, and write `00_Protocol/gate1_config_freeze.json` (`validate_eau_repo.py` automatically enforces this hash lock on every subsequent run!).
    3. Finalize `01_Project_Management/reviews/GATE1_review.md`, set `GATE1 = PASS` in `gates.csv`, commit to `main`, and create annotated Git tag `git tag -a v1.0-gate1-freeze -m "Rule 1 pre-registered freeze of study_opg.yaml"`.
11. **Planning / review prompt:** *"Verify all `GATE1` criteria in `OS §9.1` and generate `00_Protocol/gate1_config_freeze.json` + `GATE1_review.md`."*
12. **Implementation prompt:** *"Compute cryptographic hashes for `gate1_config_freeze.json`, verify `validate_eau_repo.py` passes the `Rule 1` hash check, and tag `v1.0-gate1-freeze` after supervisor approval."*
13. **Human-only actions & supervisor sign-offs:** **Mandatory approval from Ms Faiza Feroz (`Rule 1`)** before advancing to `STEP-U15`.
14. **Version-control & off-Git custody expectations:** `gate1_config_freeze.json`, `GATE1_review.md`, and Git tag `v1.0-gate1-freeze` permanently tracked.
15. **Documentation & registry updates:** `gates.csv` (`GATE1 -> PASS`), `decisions.csv` (`DEC-U06, DEC-U07 -> LOCKED`), `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` `00_Protocol/gate1_config_freeze.json` exists and matches live `SHA-256` of `study_opg.yaml`.
    - `[ ]` `validate_eau_repo.py` exits `0` with `gate1_config_freeze.json` active.
    - `[ ]` `GATE1_review.md` co-signed by supervisor; Git tag `v1.0-gate1-freeze` created.
17. **Common Q1 mistakes & pitfalls:** Editing `study_opg.yaml` silently during `Seed 0` or `Seed 1` runs after claiming pre-registration.
18. **Recovery procedure, Definition of Done & Next step link:** Any essential post-Gate-1 change requires a formal `DEV-xxxx` entry in `00_Protocol/deviation_log.md` co-signed by the supervisor. **Next step: `STEP-U15`.**

---

## Stage `S04` — Complete Seed `0` Benchmark Execution & Relearning Durability Audit (`STEP-U15`–`STEP-U17`)

---

### `STEP-U15` — Seed `0` Class (`HC05_Implant`, `HC01_Caries`) & Sample (`10%`) Gold Trainings

1. **Objective:** Train the remaining `3` `seed = 0` gold detectors (`seed0/class-HC05_Implant/gold/model.pt`, `seed0/class-HC01_Caries/gold/model.pt` under `class_gold_mode: negative` across all `5,106` train OPGs, and `seed0/sample-0.1-s0/gold/model.pt` on `4,595` retain OPGs) using the exact `GATE1`-frozen `study_opg.yaml`, completing all `10/10` base checkpoints for `Seed 0`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Provides the exact retrained-from-scratch oracles needed to test **`H2` (spatial co-occurrence decoupling)**, **`H5` (`sample-0.1` non-inferiority negative control vs `finetune`)**, and superficial `suppress` failure on `Seed 0`. Under `class_gold_mode: negative` (`PF08`), class gold models see all `5,106` training radiographs with only `HC05` or `HC01` boxes deleted (`write_class_removed_labels`), proving true sub-image target parity.
3. **Governing OS references:** `OS §1.2 (PF08, PF15, PF16)`, `OS §4.4`, `OS §5.1`, `OS §8.1`.
4. **Prerequisites & blocking gates/decisions:** **`GATE1 == PASS`** (`STEP-U14`, `00_Protocol/gate1_config_freeze.json` locked).
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `1` Kaggle T4 session (`3` models) | `~5.0`–`7.5 GPU hrs` at `1280px`.
6. **Parallelizable & Owner:** Runs in `1` single Kaggle T4 session (`< 8 hrs`) | **Akhtaruzzaman Anik**.
7. **Inputs:** Frozen `odunlearn/configs/study_opg.yaml` (`gate1_config_freeze.json` hash verified) and Private Kaggle Dataset `opg-canonical-7457`.
8. **Expected outputs:**
   - `3` plain Ultralytics checkpoints + `train_info.json` (`seconds`) stored off-Git under `odunlearn/runs/opg_study/`:
     `seed0/class-HC05_Implant/gold/model.pt`, `seed0/class-HC01_Caries/gold/model.pt`, `seed0/sample-0.1-s0/gold/model.pt`
   - Complete `10`-model `Seed 0` inventory `01_Project_Management/reviews/seed0_all_models_manifest.json` (`SHA-256`s + `seconds`)
   - `3` logged rows in `01_Project_Management/compute_ledger.csv`.
9. **Repository / file changes:** Adds tracked `01_Project_Management/reviews/seed0_all_models_manifest.json`; updates `compute_ledger.csv` and `dashboard.md`.
10. **Detailed numbered execution procedure:**
    1. Verify `SHA-256(study_opg.yaml)` equals `gate1_config_freeze.json` before launching the Kaggle notebook (`Rule 1`).
    2. Train `class-HC05_Implant`, `class-HC01_Caries`, and `sample-0.1-s0` golds (`seed = 0` via `scripts_opg/run_train_subset.py` or `run_study.py --requests class-HC05_Implant class-HC01_Caries sample-0.1-s0 --methods original`), recording exact `seconds` in `train_info.json`.
    3. Download `model.pt` + `train_info.json` files locally into `odunlearn/runs/opg_study/seed0/`, verify `test_forget/forget_cls` `mAP50 <= 0.005` on both class golds, and back up all `10` `Seed 0` checkpoints (`~190 MB`) to Tier-3 private storage.
11. **Planning / review prompt:** *"Verify `seed0_all_models_manifest.json` confirms all `10` `Seed 0` models (`1 original + 6 site + 2 class + 1 sample`) exist with verified `SHA-256`s and identical `GATE1`-frozen training settings."*
12. **Implementation prompt:** *"Run `scripts_opg/run_train_subset.py` for `seed=0` class and sample gold requests after asserting `gate1_config_freeze.json` hash parity, then emit `01_Project_Management/reviews/seed0_all_models_manifest.json`."*
13. **Human-only actions & supervisor sign-offs:** Anik runs the single T4 batch, downloads the `3` `model.pt` + `train_info.json` pairs, and updates the Tier-3 private checkpoint archive.
14. **Version-control & off-Git custody expectations:** `model.pt` weights stay strictly off-Git; `seed0_all_models_manifest.json` and `compute_ledger.csv` tracked.
15. **Documentation & registry updates:** Append `3` rows to `compute_ledger.csv`; mark `STEP-U15 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` `gate1_config_freeze.json` hash check passed prior to run.
    - `[ ]` All `10/10` `Seed 0` base checkpoints (`seed0/original/model.pt` + `9` `seed0/<rid>/gold/model.pt`) verified on local disk + Tier-3 backup.
    - `[ ]` Target-class `AP@50` on `class-*` golds verified `<= 0.005` while retained `mAP@50` remains strong (`> 0.55`).
17. **Common Q1 mistakes & pitfalls:** Dropping forget-class images instead of using `class_gold_mode: negative` (`write_class_removed_labels`), which would discard `1,549` Caries radiographs (`30.3%` of training data!) and confound sub-image class unlearning with whole-image deletion.
18. **Recovery procedure, Definition of Done & Next step link:** Re-run any interrupted gold directory cleanly via idempotent `train_detector`. **Next step: `STEP-U16`.**

---

### `STEP-U16` — Seed `0` Full `134`-Row Unlearning, Site-Filtered Eval, Calibrated `MIA` & `3`-Epoch `Relearn`

1. **Objective:** Execute the complete `Seed 0` unlearning matrix across all `9` real OPG requests (`site-A..F`, `class-HC05_Implant`, `class-HC01_Caries`, `sample-0.1-s0`) for every method/ablation in `study_opg.yaml` (**`134` `(seed=0, request, method)` rows**: `6x15` site + `2x15` class + `1x14` sample), computing site-filtered `AP@50` (`F, N, R, Fc, Fr`), `KL_forget`, uncalibrated & gold-calibrated `MIA` (`auc, tpr@1%, tpr@5%`), and `3`-epoch `relearn` curves (`[ep0, ep1, ep2, ep3]`), followed by `odunlearn/scripts/summarise.py`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Produces the first complete end-to-end real-radiograph empirical dataset testing all four `EAU` components (`C1` voting decoupling, `C2` style teacher, `C3` covariance GPM, `C4` pre-BN recalibration) and all five design points (`DP1`–`DP5`) under exact `5`-epoch equal-step fairness invariants (`OS §5.4`).
3. **Governing OS references:** `OS §5.2`–`§5.6`, `OS §6.1`–`§6.4`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U14` (`GATE1 == PASS`) and `STEP-U15` (`10/10` `Seed 0` checkpoints ready) `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `1` Kaggle T4 session (`~3` hrs) | `~2.5`–`4.0 GPU hrs`.
6. **Parallelizable & Owner:** Runs in a single `~3 hr` T4 session (or split `site-A..F` vs `class + sample` via `--requests`) | **Mahajub Al Shabah** (supported by Anik on checkpoint mounting).
7. **Inputs:** All `10` `Seed 0` `model.pt` + `train_info.json` checkpoints, Private Kaggle Dataset `opg-canonical-7457`, and frozen `study_opg.yaml`.
8. **Expected outputs:**
   - Off-Git `Seed 0` results ledger `odunlearn/runs/opg_study/results_s0.jsonl` (**`134` rows**, `0` `NaN` primary endpoints) + saved `seed0/<rid>/<method>/{model.pt, records_*.pkl, result.json}` backed up to Tier-3 store (`Protocol Rule 3`)
   - Tracked `Seed 0` flat mechanical report mirrored to `04_Analysis_Figures/reports_tracked/seed0/{results_flat.csv, endpoints.csv, hypotheses.json}` via unmodified `odunlearn/scripts/summarise.py` (`Rule 4`).
9. **Repository / file changes:** Adds tracked `04_Analysis_Figures/reports_tracked/seed0/{results_flat.csv, endpoints.csv, hypotheses.json}` (`odunlearn/runs/` stays strictly off-Git).
10. **Detailed numbered execution procedure:**
    1. Mount `opg-canonical-7457` (via `Appendix BP-A` symlink bridge) and `seed0/` base/gold checkpoints in Kaggle T4; assert `SHA-256(study_opg.yaml)` matches `gate1_config_freeze.json`.
    2. Invoke `Study` for `seed = 0` (`scripts_opg/run_seed_slice.py --config odunlearn/configs/study_opg.yaml --seed 0`, which sets `st.seeds = [0]` in memory without modifying `study_opg.yaml` on disk, skips training because all `10` `seed0/.../model.pt` files exist, and executes `unlearn -> eval_model -> attack -> output_divergence -> relearn` across all `9` requests!).
    3. Run `python odunlearn/scripts/summarise.py odunlearn/runs/opg_study/results.jsonl --out 04_Analysis_Figures/reports_tracked/seed0` (`Rule 4`).
    4. Verify exact `Seed 0` row count (`6` site x `15` + `2` class x `15` + `1` sample x `14` = **`134` rows**!) and sync `results_s0.jsonl` + unlearned checkpoints to local Tier-2 & private Tier-3 storage.
11. **Planning / review prompt:** *"Verify the exact `(request, method)` applicability rules in `odunlearn/odunlearn/runner.py:160-170` (`probe_style` skipped on non-site; `suppress` skipped on non-class -> `134` rows/seed) so every expected cell is accounted for."*
12. **Implementation prompt:** *"Write `scripts_opg/run_seed_slice.py` (calling `Study(cfg)` with in-memory `st.seeds = [seed]` while asserting `gate1_config_freeze.json` hash lock), execute `Seed 0`, validate all `134` rows, and run `odunlearn/scripts/summarise.py` into `04_Analysis_Figures/reports_tracked/seed0`."*
13. **Human-only actions & supervisor sign-offs:** Shabah executes the T4 notebook, syncs `results_s0.jsonl` to off-Git Tier-2/Tier-3 storage, and commits tracked `reports_tracked/seed0/` CSV/JSON files.
14. **Version-control & off-Git custody expectations:** `04_Analysis_Figures/reports_tracked/seed0/*` is Git-tracked; `odunlearn/runs/**` (`model.pt`, `records_*.pkl`, `results.jsonl`) stays off-Git (`check_git_custody.py == PASS`).
15. **Documentation & registry updates:** Log GPU hours in `compute_ledger.csv`; mark `STEP-U16 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` Exactly `134` `(seed=0, request, method)` rows present in `results_s0.jsonl` and `results_flat.csv` with finite `F/Fc, N, R, Fr, A, A_goldcal, KL_forget, seconds`.
    - `[ ]` `relearn` trajectories (`[F_ep0, F_ep1, F_ep2, F_ep3]`, length `4`) populated for `[original, gold, eau, finetune, grad_ascent, scrub, salun, suppress]`.
    - `[ ]` `Speedup = gold_seconds / eau_seconds` verified `> 10x`.
17. **Common Q1 mistakes & pitfalls:** Deleting `seed0/<rid>/gold/records_*.pkl` or `gold/model.pt` before unlearning methods run, which would prevent `runner.py:185-188` from computing `gold_cal` MIA and `KL_forget`!
18. **Recovery procedure, Definition of Done & Next step link:** Quarantine any incomplete `seed0/<rid>/<method>/` folder lacking `result.json` (`OS §5.6`) and re-run idempotently. **Next step: `STEP-U17`.**

---

### `STEP-U17` — Seed `0` `H4` Relearning (`proj_head: true`) & `H5` / `Suppress` Diagnostic (`DEC-U08`)

1. **Objective:** Analyze `Seed 0` relearning curves (`H4`: `d_relearn <= 0.05`), sample-level non-inferiority (`H5`: `eau` within `0.03` of `finetune` on `sample-0.1-s0`), and superficial `suppress` (`bias = -50.0`) failure from `STEP-U16`; if `Seed 0` confirms the Protocol p. 10 early warning that `EAU` (`proj_head: false`) rebounds rapidly in `1` epoch (`PF13`), execute the Protocol p. 10 diagnostic (`proj_head: true` in `methods.py:320` and/or `proj_from` / feature-forget sweep in a separate `study_opg_durability_diag.yaml`) to lock **`DEC-U08`** **without touching frozen `study_opg.yaml` (`Rule 1`)**.
2. **Why this step exists (Q1 scientific & reviewer defense):** Directly honors Protocol pp. 2 & 10 (*"If it holds on real data, test `proj_head: true` or a feature-level forget term before claiming durability; otherwise report fragility, do not claim durable erasure"*), turning `H4` into a rigorous Q1 Utility–Durability Pareto analysis (`FIG-U05`).
3. **Governing OS references:** `OS §1.2 (PF12, PF13)`, `OS §1.4 (Rules 1, 3, 4)`, `OS §1.6 (DEC-U08)`, `OS §6.3`–`§6.4`, `OS §9.3 (Playbook D)`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U16` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `45 min` analysis + optional `0.8 GPU hr` diagnostic run | `~0.8 GPU hrs`.
6. **Parallelizable & Owner:** Runs while Anik launches `STEP-U18` (`Seed 1` base trainings) | **Mahajub Al Shabah & Akhtaruzzaman Anik**.
7. **Inputs:** `odunlearn/runs/opg_study/results_s0.jsonl` and `04_Analysis_Figures/reports_tracked/seed0/{results_flat.csv, hypotheses.json}`.
8. **Expected outputs:**
   - `01_Project_Management/reviews/STEP_U17_durability_and_h5_audit.md` (tabulating `Seed 0` `[ep0, ep1, ep2, ep3]` recovery + `d_relearn` (`H4`), `sample-0.1-s0` `eau` vs `finetune` gaps (`H5`), and `suppress` MIA/KL/relearn exposure)
   - Locked `DEC-U08` in `decisions.csv` (+ separate `odunlearn/configs/study_opg_durability_diag.yaml` & `04_Analysis_Figures/reports_tracked/durability_pareto_s0.csv` if `Playbook D` is triggered, logged in `00_Protocol/deviation_log.md`).
9. **Repository / file changes:** Adds `STEP_U17_durability_and_h5_audit.md` (+ optional `study_opg_durability_diag.yaml` & `durability_pareto_s0.csv`); updates `decisions.csv`.
10. **Detailed numbered execution procedure:**
    1. Inspect `Seed 0` `hypotheses.json` (`H4` & `H5` verdicts) and `relearn` 4-point curves across all `9` requests.
    2. Verify `H5` (`sample-0.1-s0`): check `|dF(eau)| - |dF(finetune)| <= 0.03`, `|dR|`, and `|dA|`; also tabulate `suppress` on `HC05_Implant` & `HC01_Caries` (`Fc = 0.0` at `ep0` vs immediate `ep1` recovery / `KL_forget` / `A_goldcal`).
    3. Execute `Playbook D` (`OS §9.3` / `Protocol p. 10`) if `mean(d_relearn(eau)) > 0.05`: evaluate built-in `proj_head: true` (`methods.py:320`) and `proj_from in {2, 6, 11}` on `class-HC01_Caries`, `class-HC05_Implant`, and `site-A` (`seed = 0`) using separate `study_opg_durability_diag.yaml`, writing `04_Analysis_Figures/reports_tracked/durability_pareto_s0.csv` and locking `DEC-U08`.
11. **Planning / review prompt:** *"Analyze `Seed 0` `H4`, `H5`, and `suppress` telemetry in `reports_tracked/seed0/` and formulate the `proj_head: true` / depth Pareto diagnostic (`Protocol p. 10`) without violating `Rule 1`."*
12. **Implementation prompt:** *"Write `scripts_opg/analyze_h4_h5_seed0.py` to generate `STEP_U17_durability_and_h5_audit.md` and optional `durability_pareto_s0.csv`, asserting `study_opg.yaml` hash remains identical to `gate1_config_freeze.json`."*
13. **Human-only actions & supervisor sign-offs:** Share `STEP_U17_durability_and_h5_audit.md` with Ms Faiza Feroz in the weekly sync (`TU17`) to confirm `DEC-U08`.
14. **Version-control & off-Git custody expectations:** Track `.md` report and `.csv` Pareto table; verify `gate1_config_freeze.json` hash lock remains `PASS`.
15. **Documentation & registry updates:** Lock `DEC-U08` in `decisions.csv`; update `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` `SHA-256(study_opg.yaml)` **unchanged** (`gate1_config_freeze.json` intact — `Rule 1`).
    - `[ ]` Both `H4` (`d_relearn <= 0.05`), `H5` (`sample-0.1` vs `finetune`), and `suppress` behavior documented quantitatively (`Rule 4`).
    - `[ ]` `DEC-U08` transitioned to `LOCKED`.
17. **Common Q1 mistakes & pitfalls:** Confusing `H5` (`sample-0.1` vs `finetune` in `stats.py:142-151`) with `suppress` (`class` head bias surgery), or editing `study_opg.yaml` after seeing `Seed 0` `H4` fragility.
18. **Recovery procedure, Definition of Done & Next step link:** Re-verify `validate_eau_repo.py` confirms `gate1_config_freeze.json` hash match. **Next step: `STEP-U18`.**

---

## Stage `S05` — Multi-Seed Scaling (`Seeds 1 & 2`) & `GATE2` Framing/Venue Lock (`STEP-U18`–`STEP-U20`)

---

### `STEP-U18` — Multi-Seed Scaling: Seeds `1` & `2` Base/Gold Trainings (`20` Models, Dual Kaggle Accounts)

1. **Objective:** Train all `20` remaining `YOLO11s` base/gold models across **`seed = 1` (`10` models: `seed1/original/model.pt` + `9` `seed1/<rid>/gold/model.pt`)** and **`seed = 2` (`10` models: `seed2/original/model.pt` + `9` `seed2/<rid>/gold/model.pt`)** in parallel across Anik's and Shabah's Kaggle accounts under the exact `GATE1`-frozen `study_opg.yaml`, completing all **`30/30` primary OPG base/gold detectors**.
2. **Why this step exists (Q1 scientific & reviewer defense):** Single-seed unlearning papers cannot separate algorithmic gains from stochastic SGD variance. Completing `3` independent random seeds (`30` exact `100`-epoch retrained detectors!) unlocks `sd_seed(F_gold)` for **`H1`** (`stats.py:103`) and `27` `(request x seed)` blocks for `Friedman + Nemenyi` statistical testing (`STEP-U26`).
3. **Governing OS references:** `OS §1.2 (PF15)`, `OS §5.6`, `OS §8.1`–`§8.3`, `OS §9.2 (RISK-U07, RISK-U08)`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U14` (`GATE1 == PASS`) and `STEP-U15` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium–High (largest GPU compute block) | `3–4` Kaggle sessions per student (`Weeks 5–6`) | `~30.0`–`44.0 GPU hrs` combined (`~15–22 hrs` on Anik's quota + `~15–22 hrs` on Shabah's quota).
6. **Parallelizable & Owner:** **100% Parallelizable by Seed!**
   - **Akhtaruzzaman Anik:** Exclusively runs **`seed = 1`** (`10` models: `seed1/original` + `9` `seed1/<rid>/gold`)
   - **Mahajub Al Shabah:** Exclusively runs **`seed = 2`** (`10` models: `seed2/original` + `9` `seed2/<rid>/gold`).
7. **Inputs:** Frozen `odunlearn/configs/study_opg.yaml` (`gate1_config_freeze.json` verified on both accounts) and Private Kaggle Dataset `opg-canonical-7457` (`SHA-256: caf2f463...`).
8. **Expected outputs:**
   - `20` plain Ultralytics `model.pt` + `train_info.json` pairs synced to off-Git `E:\OPG_Unlearning\odunlearn\runs\opg_study\seed{1,2}\` (`total = 30/30` models across `seeds 0, 1, 2`, `~570 MB`)
   - Tracked master 30-model checksum & runtime manifest `01_Project_Management/reviews/all_30_base_models_manifest.json`
   - `20` logged sessions/models in `01_Project_Management/compute_ledger.csv` + Tier-3 cloud backup.
9. **Repository / file changes:** Adds tracked `01_Project_Management/reviews/all_30_base_models_manifest.json`; updates `compute_ledger.csv` and `dashboard.md`.
10. **Detailed numbered execution procedure:**
    1. Both Anik (`seed=1`) and Shabah (`seed=2`) run the identical setup assertion checking `ultralytics==8.4.216` and `SHA-256(study_opg.yaml) == gate1_config_freeze.json`.
    2. Execute `3`–`4` models per Kaggle T4 session via `scripts_opg/run_train_subset.py --seed <1|2>` (`Batch A`: `original, site-A, site-B`; `Batch B`: `site-C, site-D, site-E`; `Batch C`: `site-F, class-HC05_Implant, class-HC01_Caries, sample-0.1-s<seed>`).
    3. Sync all `20` `model.pt` + `train_info.json` pairs (`seconds`) to `odunlearn/runs/opg_study/`, run `scripts_opg/verify_base_models.py` checking all `30/30` checkpoints load cleanly via `load_detector` and have distinct cross-seed weights (`SHA-256(s0) != SHA-256(s1) != SHA-256(s2)`!), and upload the complete `30`-model archive (`~570 MB`) to Tier-3 private backup.
11. **Planning / review prompt:** *"Verify the seed-partitioning plan between Anik (`seed 1`) and Shabah (`seed 2`) guarantees zero path collisions (`seed1/` vs `seed2/`, `RISK-U08`) and fits safely inside `< 8 hr` Kaggle T4 batches."*
12. **Implementation prompt:** *"Write `scripts_opg/verify_base_models.py` to audit all `30` `YOLO11s` checkpoints (`seed{0,1,2}`), verifying loadability, distinct cross-seed hashes, and recorded `seconds` in `train_info.json`."*
13. **Human-only actions & supervisor sign-offs:** Anik runs `Seed 1` notebooks; Shabah runs `Seed 2` notebooks; Anik consolidates all `30` `model.pt` files into local Tier-2 + private Tier-3 backup.
14. **Version-control & off-Git custody expectations:** All `30` `model.pt` checkpoints (`~570 MB`) remain `100%` gitignored (`check_git_custody.py == PASS`); `all_30_base_models_manifest.json` is tracked.
15. **Documentation & registry updates:** Append `20` entries to `compute_ledger.csv`; mark `STEP-U18 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` Exactly `30/30` `model.pt` + `train_info.json` pairs verified by `verify_base_models.py`.
    - `[ ]` Cross-seed `SHA-256`s confirmed distinct (`s0 != s1 != s2` — proving seed variation!).
    - `[ ]` Every gold model has `seconds > 0` recorded in `train_info.json`.
    - `[ ]` Tier-3 off-machine backup of all `30` `model.pt` files verified.
17. **Common Q1 mistakes & pitfalls:** Forgetting that sample request IDs include the seed (`sample-0.1-s0`, `sample-0.1-s1`, `sample-0.1-s2`) when scripting file checks!
18. **Recovery procedure, Definition of Done & Next step link:** Re-run any missing or timeout-interrupted `(seed, rid)` cleanly. **Next step: `STEP-U19`.**

---

### `STEP-U19` — Seeds `1` & `2` Unlearning (`402` Total 3-Seed Rows) + Unmodified `summarise.py` (`Rule 4`)

1. **Objective:** Execute the complete `134`-row/seed unlearning + site-filtered evaluation + gold-calibrated `MIA` + `3`-epoch `relearn` pipeline for **`seed = 1`** and **`seed = 2`**, merge `results_s0.jsonl`, `results_s1.jsonl`, and `results_s2.jsonl` deterministically into `odunlearn/runs/opg_study/results.jsonl` (**`402` total `(seed, request, method)` rows**!), and run **unmodified** `odunlearn/scripts/summarise.py` (`Rule 4`) into tracked `04_Analysis_Figures/reports_tracked/opg_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Completes the entire pre-registered 3-seed primary OPG experimental matrix (`9 requests x 3 seeds = 27 blocks`, `402` rows) with zero missing cells, enabling exact multi-seed evaluation of `H1` (`2 * sd_gold` across 3 seeds!), `H3a`, `H3`, `H2`, `H5`, and `H4`.
3. **Governing OS references:** `OS §1.4 (Rules 1, 3, 4)`, `OS §5.4`–`§5.6`, `OS §6.1`–`§6.5`, `OS §9.2 (RISK-U08)`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U16` (`Seed 0` results) and `STEP-U18` (`30/30` base checkpoints) `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `1` T4 session for `Seed 1` + `1` T4 session for `Seed 2` (`~3–4 hrs` each) | `~5.0`–`8.0 GPU hrs` total.
6. **Parallelizable & Owner:** **100% Parallelizable** (`Anik` runs `seed=1` -> `results_s1.jsonl`; `Shabah` runs `seed=2` -> `results_s2.jsonl`; `Shabah` merges & runs `scripts/summarise.py`).
7. **Inputs:** All `30` `seed{0,1,2}/.../model.pt` checkpoints, frozen `study_opg.yaml`, and `opg-canonical-7457`.
8. **Expected outputs:**
   - Off-Git `results_s1.jsonl`, `results_s2.jsonl`, and unified, sorted, duplicate-free `odunlearn/runs/opg_study/results.jsonl` (`3 seeds x 134 rows/seed = 402 rows`) archived in Tier-2 & Tier-3 research stores (`Protocol Rule 3`)
   - Authoritative tracked mechanical outputs `04_Analysis_Figures/reports_tracked/opg_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}` generated by **unmodified `odunlearn/odunlearn/stats.py` (`Rule 4`)**.
9. **Repository / file changes:** Adds tracked `04_Analysis_Figures/reports_tracked/opg_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}` (`odunlearn/runs/` stays off-Git).
10. **Detailed numbered execution procedure:**
    1. Run `scripts_opg/run_seed_slice.py --config odunlearn/configs/study_opg.yaml --seed 1` (`-> results_s1.jsonl`) and `--seed 2` (`-> results_s2.jsonl`).
    2. Merge `results_s0.jsonl + results_s1.jsonl + results_s2.jsonl` via deterministic sort by `(seed, request, method)` into `odunlearn/runs/opg_study/results.jsonl`, asserting `len(rows) == 402` (`134` per seed), `0` duplicate keys, and `0` `NaN`/`null` primary endpoints.
    3. Verify `validate_eau_repo.py` confirms `odunlearn/odunlearn/stats.py` matches `00_Protocol/odunlearn_original_snapshot.zip` **`100%` (`Rule 4`!)**, then run `python odunlearn/scripts/summarise.py odunlearn/runs/opg_study/results.jsonl --out 04_Analysis_Figures/reports_tracked/opg_yolo11s`.
11. **Planning / review prompt:** *"Audit merged `results.jsonl` (`402` rows) for exact `(request, method)` symmetry across seeds `0, 1, 2` and verify `odunlearn/odunlearn/stats.py` is 100% unmodified prior to generating `hypotheses.json`."*
12. **Implementation prompt:** *"Write `scripts_opg/merge_and_audit_results.py` to merge per-seed JSONLs (`402` rows), check schema/completeness invariants, assert `stats.py` snapshot hash parity, and invoke `odunlearn/scripts/summarise.py` into `04_Analysis_Figures/reports_tracked/opg_yolo11s`."*
13. **Human-only actions & supervisor sign-offs:** Anik & Shabah execute `Seed 1` & `Seed 2` T4 runs, archive `results.jsonl` to Tier-3 vault (`Rule 3`), and inspect `hypotheses.json` + `endpoints.csv` ahead of `GATE2`.
14. **Version-control & off-Git custody expectations:** Track `04_Analysis_Figures/reports_tracked/opg_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}` in Git; keep `odunlearn/runs/**` off-Git (`check_git_custody.py == PASS`).
15. **Documentation & registry updates:** Update `compute_ledger.csv` and `dashboard.md` (`STEP-U19 = COMPLETED`).
16. **Verification checklist:**
    - `[ ]` `results.jsonl` & `results_flat.csv` contain all `402` rows (`134` per seed across `seeds 0, 1, 2`, `0` duplicates, `0` `NaN`s on primary endpoints).
    - `[ ]` `SHA-256(odunlearn/odunlearn/stats.py)` matches `00_Protocol/odunlearn_original_snapshot.zip` (`Rule 4` verified!).
    - `[ ]` `04_Analysis_Figures/reports_tracked/opg_yolo11s/hypotheses.json` contains all `6` mechanical decisions (`H1, H3a, H3, H2, H5, H4`).
17. **Common Q1 mistakes & pitfalls:** Manually concatenating JSONL files with duplicate interrupted runs (`merge_and_audit_results.py` prevents this mechanically).
18. **Recovery procedure, Definition of Done & Next step link:** Re-run any single missing `(seed, request, method)` cell via `run_study.py --requests <rid> --methods <m>` and re-merge cleanly. **Next step: `STEP-U20` (`GATE2`).**

---

### `STEP-U20` — **`GATE2` Assessment:** Unmodified `stats.py` `H1`–`H5` Audit (`Rule 4`) & Q1 Venue Lock

1. **Objective:** Conduct formal **`GATE2`** review of the 3-seed OPG `hypotheses.json` & `endpoints.csv` (`H1, H3a, H3, H2, H5, H4` verdicts) with Supervisors **Ms Faiza Feroz & Israt Jahan**, lock the honest paper framing per Protocol p. 11 (*if `H3` unsupported on sites while `H2` supported on classes, lead the paper with class-level spatial entanglement*), and lock **`DEC-U10` (`YOLOv8s` scope), `DEC-U11` (`PASCAL VOC` configuration), and `DEC-U12` (Primary & Backup Q1 Target Journal)**.
2. **Why this step exists (Q1 scientific & reviewer defense):** Aligns the Weeks 8–9 generality budget (`YOLOv8s`, `VOC`, `GS-LoRA`, `LiRA`) and manuscript structure directly with our empirical `GATE2` evidence and chosen flagship Q1 venue (*Medical Image Analysis*, *IEEE TMI*, or *Pattern Recognition*, `OS §7.2`, `Playbook C`).
3. **Governing OS references:** `OS §1.4 (Rules 3 & 4)`, `OS §1.6 (DEC-U10, DEC-U11, DEC-U12)`, `OS §7.2`, `OS §9.1 (GATE2)`, `OS §9.3 (Playbook C)`, `Template TU07`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U17` and `STEP-U19` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Low–Medium | `45 min` synthesis + supervisor meeting | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** No (hard strategic gate) | **Ms Faiza Feroz, Israt Jahan, Anik & Shabah**.
7. **Inputs:** `04_Analysis_Figures/reports_tracked/opg_yolo11s/{endpoints.csv, hypotheses.json}`, `STEP_U17_durability_and_h5_audit.md`, cumulative `compute_ledger.csv` GPU-hour balance, and `OS §7.2` Q1 Journal Matrix.
8. **Expected outputs:**
   - `01_Project_Management/reviews/GATE2_review.md` (`TU07` documenting exact 3-seed `H1`–`H5` verdicts, Protocol p. 11 framing branch, remaining GPU-hour budget, and target journal formatting specs)
   - `GATE2 = PASS` in `01_Project_Management/gates.csv`
   - `DEC-U10`, `DEC-U11`, and `DEC-U12` marked `LOCKED` in `01_Project_Management/decisions.csv`.
9. **Repository / file changes:** Adds `GATE2_review.md`; updates `gates.csv`, `decisions.csv`, and `dashboard.md`.
10. **Detailed numbered execution procedure:**
    1. Tabulate exact 3-seed `hypotheses.json` decisions (`H1, H3a, H3, H2, H5, H4`) alongside `Speedup` and `endpoints.csv` `mean ± sd` gold gaps in `GATE2_review.md`.
    2. Apply Protocol p. 11 framing rule (`if H3 unsupported & H2 supported -> lead narrative with class-level entanglement`), audit remaining GPU quota (`compute_ledger.csv`), and lock `DEC-U10` (`YOLOv8s` scope) and `DEC-U11` (`5`-class `PASCAL VOC` + `3` synthetic domain sites).
    3. Select Primary & Backup Q1 Journal (`DEC-U12`) with Ms Faiza Feroz & Israt Jahan so LaTeX/Markdown templates and figure column widths (`88 mm` / `180 mm`) are fixed ahead of Stage `S07`.
11. **Planning / review prompt:** *"Synthesize `reports_tracked/opg_yolo11s/{endpoints.csv, hypotheses.json}` into `GATE2_review.md`, checking every `GATE2` requirement in `OS §9.1` and recommending optimal choices for `DEC-U10`, `DEC-U11`, and `DEC-U12`."*
12. **Implementation prompt:** *"Generate `01_Project_Management/reviews/GATE2_review.md` directly from `hypotheses.json` + `endpoints.csv` and update `gates.csv` + `decisions.csv` once approved."*
13. **Human-only actions & supervisor sign-offs:** **Ms Faiza Feroz & Israt Jahan** review 3-seed `H1`–`H5` results and co-sign `DEC-U12` target Q1 journal selection.
14. **Version-control & off-Git custody expectations:** Commit `GATE2_review.md`, `gates.csv`, and `decisions.csv` to `main`.
15. **Documentation & registry updates:** `gates.csv` (`GATE2 -> PASS`), `decisions.csv` (`DEC-U10..12 -> LOCKED`), `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` All `6` pre-registered hypothesis tests (`H1, H2, H3a, H3, H4, H5`) reported verbatim in `GATE2_review.md` (`Rule 3` & `Rule 4`).
    - `[ ]` `DEC-U10, DEC-U11, DEC-U12` all `LOCKED`.
    - `[ ]` Supervisor sign-off recorded in `gates.csv`.
17. **Common Q1 mistakes & pitfalls:** Picking a journal only after all figures are drawn, forcing painful last-minute layout/font-size redraws.
18. **Recovery procedure, Definition of Done & Next step link:** Complete any requested supervisor sensitivity check before advancing. **Next steps (parallelizable in Stage `S06`!): `STEP-U21`, `STEP-U23`, and `STEP-U24`.**

---

## Stage `S06` — Q1 Generality & Extended SOTA Suite: Weeks 8–9 (`STEP-U21`–`STEP-U25`)

---

### `STEP-U21` — `GS-LoRA` (CVPR 2024 Detection) Adapter (`unlearn/gslora.py`) & CPU Unit Tests

1. **Objective:** Implement the parameter-efficient **Group-Sparse LoRA (`GS-LoRA`, Zhao et al., CVPR 2024 — following its published COCO object-detection class-forgetting adapter formulation)** in `odunlearn/odunlearn/unlearn/gslora.py`, register `"gslora"` cleanly inside `odunlearn/odunlearn/unlearn/methods.py`, and author deterministic CPU unit tests in `odunlearn/tests/test_gslora.py` proving `masking.REGISTRY` compatibility, base-weight freezing, group-lasso penalty differentiability, plain-weight merging on return, and exact `5`-epoch step-budget parity.
2. **Why this step exists (Q1 scientific & reviewer defense):** Per Protocol pp. 1, 6, 11 (`PF17`), `GS-LoRA` (CVPR 2024) already defines class forgetting on COCO detection and is explicitly designated by the protocol as a student implementation task. Adapting `GS-LoRA` cleanly to YOLO `Conv2d` neck/head blocks (`idx >= 11`) under the **exact same `5`-epoch forget step budget (`OS §5.4`)** provides a modern detector-unlearning comparator.
3. **Governing OS references:** `OS §1.2 (PF17)`, `OS §1.6 (DEC-U09)`, `OS §5.4`–`§5.5`, `OS §7.1`, `OS §9.2 (RISK-U09)`, `Template TU09`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U08` (`STEP_U21_gslora_spec.md` mathematical lock) and **`GATE2 == PASS`** (`STEP-U20`).
5. **Estimated difficulty, wall-time & GPU hours:** Medium–High (clean PyTorch module engineering) | `2–3 hrs` | `0.0 GPU hrs` (CPU unit-tested).
6. **Parallelizable & Owner:** **Yes** — runs in parallel with `STEP-U23` (`YOLOv8s` base trainings) and `STEP-U24` (`PASCAL VOC` prep) | **Mahajub Al Shabah** (code review by Anik).
7. **Inputs:** `01_Project_Management/reviews/STEP_U21_gslora_spec.md`, `odunlearn/odunlearn/unlearn/methods.py`, and `odunlearn/tests/test_core.py`.
8. **Expected outputs:**
   - `odunlearn/odunlearn/unlearn/gslora.py` (implementing `ConvLoRALayer`, `inject_gslora(model, from_layer=11, rank=8, alpha=16.0)`, `group_lasso_penalty(model)`, and `merge_and_strip_gslora(model)` so returned models save as stock Ultralytics `DetectionModel`!)
   - `"gslora": m_gslora` dispatcher entry in `odunlearn/odunlearn/unlearn/methods.py` + `odunlearn/configs/study_opg_gslora.yaml`
   - `odunlearn/tests/test_gslora.py` (`>= 4` unit tests passing alongside existing `12` core tests -> `>= 16 passed`).
9. **Repository / file changes:** Adds `odunlearn/odunlearn/unlearn/gslora.py`, `odunlearn/tests/test_gslora.py`, and `odunlearn/configs/study_opg_gslora.yaml`; registers `"gslora"` in `odunlearn/odunlearn/unlearn/methods.py`; logs additive extension `DEV-000X` in `00_Protocol/deviation_log.md` (`stats.py` and frozen `study_opg.yaml` remain `100%` untouched!).
10. **Detailed numbered execution procedure:**
    1. Implement `ConvLoRALayer` wrapping `nn.Conv2d` ($C_{\text{out}} \times C_{\text{in}} \times k_h \times k_w$) via frozen base weight $W_0$ (`requires_grad=False`) plus trainable low-rank factors $A \in \mathbb{R}^{r \times (C_{\text{in}} k_h k_w)}$ (Kaiming uniform init) and $B \in \mathbb{R}^{C_{\text{out}} \times r}$ (zero init so $\Delta W = 0$ at step `0`!).
    2. Group adapters by neck/head structural block $g$ (`model.11`..`Detect`) and optimize bounded forget-divergence + `task_loss` (`_MaskedBCE`) retain loss + $\lambda_{\text{gs}} \sum_g \|B_g\|_F$ (`lambda_gs = 1e-3`, `AdamW lr=1e-4`, `steps = 5 * ceil(|D_f|/8)`, `set_bn_eval` active).
    3. Implement `merge_and_strip_gslora(model)` folding $W_0 \leftarrow W_0 + \frac{\alpha}{r}\text{reshape}(BA)$ back into standard `nn.Conv2d` before `m_gslora` returns `(student, hist)` so `save_detector`, `evaluate.py`, `mia.py`, and `relearn.py` run with zero adapter overhead or custom-class serialization!
    4. Run `pytest -v tests` (from `cwd=odunlearn`) verifying base weights stay bitwise frozen during steps, `merge_and_strip_gslora` preserves exact forward logits (`max |z_merged - z_lora| < 1e-5`), and step count equals `EAU`'s exact step count.
11. **Planning / review prompt:** *"Review `unlearn/gslora.py` against `STEP_U21_gslora_spec.md` (CVPR 2024 COCO detection formulation) and `OS §5.4` fairness invariants to confirm zero base-weight leakage, exact `merge_and_strip` equivalence, and equal `5`-epoch step budget."*
12. **Implementation prompt:** *"Implement `odunlearn/odunlearn/unlearn/gslora.py` and `odunlearn/tests/test_gslora.py`, register `gslora` in `unlearn/methods.py` without touching `study_opg.yaml` or `stats.py`, and pass `pytest -v tests`."*
13. **Human-only actions & supervisor sign-offs:** Anik peer-reviews `unlearn/gslora.py` diff and confirms all unit tests pass in `.venv`.
14. **Version-control & off-Git custody expectations:** Track `unlearn/gslora.py`, `test_gslora.py`, `study_opg_gslora.yaml`, and additive `deviation_log.md` note.
15. **Documentation & registry updates:** Log `DEV-000X` (additive `gslora` module) in `00_Protocol/deviation_log.md`; mark `STEP-U21 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` `pytest -v tests` (`cwd=odunlearn`) -> `>= 16 passed`, `0 failed` in `< 30s` on CPU.
    - `[ ]` Forward equivalence test passes: `torch.allclose(out_before_merge, out_after_merge, atol=1e-5)`.
    - `[ ]` `SHA-256(study_opg.yaml)` and `SHA-256(stats.py)` remain `100%` unchanged (`Rules 1 & 4`).
17. **Common Q1 mistakes & pitfalls:** Leaving `LoRA` wrapper classes inside saved `model.pt` checkpoints, breaking Ultralytics `relearn.py` or `mia.py` reloads (`merge_and_strip_gslora` eliminates this completely!).
18. **Recovery procedure, Definition of Done & Next step link:** Fix any unit-test discrepancy before touching GPU. **Next step: `STEP-U22`.**

---

### `STEP-U22` — `GS-LoRA` 3-Seed OPG Benchmark Execution (`9` Requests x `3` Seeds + `MIA` + `Relearn`)

1. **Objective:** Run `"gslora"` across all **`9` OPG unlearning requests x `3` seeds (`27` blocks)** reusing the exact `30` `YOLO11s` base/gold checkpoints (`odunlearn/runs/opg_study/seed{0,1,2}/`), computing full site-filtered `AP@50` (`F, N, R, Fc, Fr`), `KL_forget`, gold-calibrated `MIA` (`auc, tpr@1%, tpr@5%`), and `3`-epoch `relearn` curves.
2. **Why this step exists (Q1 scientific & reviewer defense):** Because all `30` `original`/`gold` checkpoints and `gold` `records_*.pkl` files already exist, benchmarking `GS-LoRA` across the entire 27-block OPG matrix costs **`< 2.5 GPU hours` total** while enabling head-to-head paired bootstrap and `Friedman + Nemenyi` rank comparisons against `EAU`, `SCRUB`, and `SalUn` in `TAB-U03` and `FIG-U07`.
3. **Governing OS references:** `OS §5.5`, `OS §6.6`, `OS §7.1`, `OS §8.1`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U18` (`30` `YOLO11s` checkpoints) and `STEP-U21` (`unlearn/gslora.py` unit-tested) `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Low–Medium | `1` single Kaggle T4 session | `~1.5`–`2.5 GPU hrs`.
6. **Parallelizable & Owner:** **Yes** — runs in parallel with `STEP-U23` (`Anik`) | **Mahajub Al Shabah**.
7. **Inputs:** `30` `YOLO11s` base/gold checkpoints in `odunlearn/runs/opg_study/`, `odunlearn/configs/study_opg_gslora.yaml`, and `opg-canonical-7457`.
8. **Expected outputs:**
   - Off-Git `odunlearn/runs/opg_study/results_with_gslora.jsonl` (`402` primary rows + `27` `"gslora"` rows = `429` rows; keeping primary `402`-row `results.jsonl` archived intact!)
   - Tracked extended report `04_Analysis_Figures/reports_tracked/opg_with_gslora/{results_flat.csv, endpoints.csv, hypotheses.json}` via `odunlearn/scripts/summarise.py` (keeping primary `reports_tracked/opg_yolo11s/` untouched!).
9. **Repository / file changes:** Adds tracked `04_Analysis_Figures/reports_tracked/opg_with_gslora/{results_flat.csv, endpoints.csv, hypotheses.json}`.
10. **Detailed numbered execution procedure:**
    1. Mount the `30` `YOLO11s` `seed{0,1,2}/.../model.pt` weights and `opg-canonical-7457` on Kaggle T4 (`ultralytics==8.4.216`).
    2. Execute `python odunlearn/scripts/run_study.py odunlearn/configs/study_opg_gslora.yaml --methods gslora` (pointing `workdir` to the existing `opg_study` tree after backing up primary `results.jsonl`, so `Study.run()` reuses all `30` trained `original`/`gold` models and evaluates strictly `"gslora"` + `relearn` across `seeds [0, 1, 2]`).
    3. Audit all `27` `"gslora"` rows (`0` `NaN`s), save `results_with_gslora.jsonl` (`429` rows) to Tier-2/Tier-3 storage, and run `python odunlearn/scripts/summarise.py odunlearn/runs/opg_study/results_with_gslora.jsonl --out 04_Analysis_Figures/reports_tracked/opg_with_gslora`.
11. **Planning / review prompt:** *"Verify `study_opg_gslora.yaml` (`relearn.methods` includes `gslora`) reuses the exact `30` `YOLO11s` checkpoints without retraining any `original` or `gold` model and matches `EAU`'s exact evaluation/MIA/relearn settings."*
12. **Implementation prompt:** *"Run `GS-LoRA` via `scripts/run_study.py --methods gslora` across all `9` requests x `3` seeds, validate the `27` new rows (`429` combined), and run `scripts/summarise.py` into `04_Analysis_Figures/reports_tracked/opg_with_gslora` while keeping primary `opg_yolo11s/` untouched."*
13. **Human-only actions & supervisor sign-offs:** Shabah executes the `~2 hr` T4 run, archives `results_with_gslora.jsonl` off-Git, and commits tracked `opg_with_gslora/` CSV/JSON reports.
14. **Version-control & off-Git custody expectations:** Track `04_Analysis_Figures/reports_tracked/opg_with_gslora/*`; keep `odunlearn/runs/**` off-Git (`check_git_custody.py == PASS`).
15. **Documentation & registry updates:** Log GPU hours in `compute_ledger.csv`; mark `STEP-U22 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` Exactly `27` `(seed, request, "gslora")` rows present with finite `F/Fc, R, Fr, A_goldcal, KL_forget, relearn_final`.
    - `[ ]` Primary `04_Analysis_Figures/reports_tracked/opg_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}` remain byte-identical (`Rule 1` & `Rule 4`).
17. **Common Q1 mistakes & pitfalls:** Forgetting to include `"gslora"` inside `relearn.methods` in `study_opg_gslora.yaml`, which would leave `relearn` `null` on `GS-LoRA`!
18. **Recovery procedure, Definition of Done & Next step link:** Re-run any missing `(seed, request)` cell idempotently via `--requests <rid> --methods gslora`. **Next step: `STEP-U25` (`GATE3`, joining `STEP-U23` & `STEP-U24`).**

---

### `STEP-U23` — Second Detector Architecture Repeat (`YOLOv8s`) Across OPG Requests & Seeds

1. **Objective:** Execute the second-architecture generality benchmark (`odunlearn/configs/study_opg_yolov8s.yaml` with `study.weights: yolov8s.pt`, `workdir: ../runs/opg_yolov8s`, per `DEC-U10` scope locked at `GATE2`) across `seeds [0, 1, 2]` via `odunlearn/scripts/run_study.py`, comparing `original`, `gold`, `finetune`, `grad_ascent`, `scrub`, `salun`, `suppress`, `gslora`, and `eau`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Proves that `EAU` is **not overfitted to `YOLO11s`'s `C3k2` + `C2PSA` spatial-attention neck**: `YOLOv8s` uses pure convolutional `C2f` CSP blocks without `C2PSA` attention, testing whether `RetainProjector` (`proj_from = 11`), `raw_outputs`, `voting_mask`, and `StyleBank` transfer unchanged across distinct dense detector backbones (`RQ5`).
3. **Governing OS references:** `OS §1.2 (PF17)`, `OS §1.3 (RQ5)`, `OS §1.6 (DEC-U10)`, `OS §7.1`, `OS §8.1`.
4. **Prerequisites & blocking gates/decisions:** **`GATE2 == PASS`** (`STEP-U20`, `DEC-U10` `LOCKED`) and `STEP-U21` (`unlearn/gslora.py` ready).
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `2–4` Kaggle sessions across dual accounts | `~18.0`–`45.0 GPU hrs` (depending on `DEC-U10` Opt B `12` base models vs Opt A `30` base models).
6. **Parallelizable & Owner:** **Yes** — Anik (`seeds 0, 1` base trainings) & Shabah (`seed 2` base trainings + unlearning runs) | Joint Leads: **Akhtaruzzaman Anik & Mahajub Al Shabah**.
7. **Inputs:** `yolov8s.pt` pretrained initialization, `odunlearn/configs/study_opg_yolov8s.yaml` (identical hyperparameters to `gate1_config_freeze.json` except `weights: yolov8s.pt` and `workdir: ../runs/opg_yolov8s`), and `opg-canonical-7457`.
8. **Expected outputs:**
   - `odunlearn/configs/study_opg_yolov8s.yaml`
   - `YOLOv8s` base/gold checkpoints off-Git in `odunlearn/runs/opg_yolov8s/seed{0,1,2}/` + tracked manifest `01_Project_Management/reviews/yolov8s_models_manifest.json`
   - Tracked `04_Analysis_Figures/reports_tracked/opg_yolov8s/{results_flat.csv, endpoints.csv, hypotheses.json}` via `odunlearn/scripts/summarise.py` (`TAB-U07` & `FIG-U08` source).
9. **Repository / file changes:** Adds tracked `study_opg_yolov8s.yaml`, `01_Project_Management/reviews/yolov8s_models_manifest.json`, and `04_Analysis_Figures/reports_tracked/opg_yolov8s/*`.
10. **Detailed numbered execution procedure:**
    1. Create `study_opg_yolov8s.yaml` copying frozen `study_opg.yaml` settings verbatim while switching `weights: yolov8s.pt` and `workdir: ../runs/opg_yolov8s`; run a 1-minute CPU forward/projection layer-index check confirming `YOLOv8s` neck starts cleanly at `idx >= 11` (`Detect` head at `model.22`, skipped cleanly by `i == n - 1 and not include_head` in `projection.py:23`!).
    2. Train `YOLOv8s` `original` + `gold` models across `seeds [0, 1, 2]` per `DEC-U10` across Anik & Shabah's Kaggle T4 accounts.
    3. Run `odunlearn/scripts/run_study.py` + `odunlearn/scripts/summarise.py` into `04_Analysis_Figures/reports_tracked/opg_yolov8s/`, and archive `results.jsonl` + `model.pt` checkpoints to Tier-3 private storage.
11. **Planning / review prompt:** *"Verify `YOLOv8s` module indices (`model.0`..`model.22`) with `RetainProjector(from_layer=11, include_head=False)` before launching GPU runs to ensure neck convolutions (`model.12, 15, 16, 18, 19, 21`) are projected identically to `YOLO11s`."*
12. **Implementation prompt:** *"Create `study_opg_yolov8s.yaml`, verify `YOLOv8s` layer-index compatibility in a CPU test, execute the 3-seed `YOLOv8s` training + unlearning benchmark via `scripts/run_study.py`, and generate `reports_tracked/opg_yolov8s/` via `scripts/summarise.py`."*
13. **Human-only actions & supervisor sign-offs:** Anik & Shabah coordinate Kaggle T4 sessions and sync checkpoints + reports.
14. **Version-control & off-Git custody expectations:** Track `.yaml`, manifest `.json`, and `04_Analysis_Figures/reports_tracked/opg_yolov8s/*`; `odunlearn/runs/opg_yolov8s/**` stays strictly off-Git (`check_git_custody.py == PASS`).
15. **Documentation & registry updates:** Update `compute_ledger.csv` and `dashboard.md` (`STEP-U23 = COMPLETED`).
16. **Verification checklist:**
    - `[ ]` CPU test verifies `RetainProjector` hooks `YOLOv8s` neck modules cleanly without touching final `Detect` (`model.22`).
    - `[ ]` `04_Analysis_Figures/reports_tracked/opg_yolov8s/{results_flat.csv, endpoints.csv, hypotheses.json}` complete across all `3` seeds (`0` `NaN`s).
    - `[ ]` `check_git_custody.py == PASS`.
17. **Common Q1 mistakes & pitfalls:** Retuning `EAU` hyperparameters specifically for `YOLOv8s`—**never retune!** Using the exact `YOLO11s`-frozen hyperparameters unchanged on `YOLOv8s` is what proves genuine cross-architecture generality.
18. **Recovery procedure, Definition of Done & Next step link:** Resume any interrupted model via idempotent `train_detector`. **Next step: `STEP-U25` (`GATE3`).**

---

### `STEP-U24` — Non-Dental Natural-Scene Co-Occurrence Benchmark (`PASCAL VOC 2007+2012`, `3` Seeds)

1. **Objective:** Build the deterministic `5`-class high-co-occurrence natural-scene benchmark from public **`PASCAL VOC 2007+2012`** (`person, chair, diningtable, bottle, pottedplant` across `3` synthetic camera/photometric domain sites with partial-label masks, per `DEC-U11`), audit its co-occurrence & leakage invariants (`03_Data_Custody/voc_manifest_audit.json`), and execute a `3`-seed `YOLO11s` (`imgsz=640`) unlearning benchmark (`site-VOC_B`, `class-person`, `class-bottle`, `sample-0.1`) via `odunlearn/scripts/run_study.py`.
2. **Why this step exists (Q1 scientific & reviewer defense):** Directly neutralizes the classic Q1 CV/medical reviewer critique (*"Does anchor-decoupled unlearning work outside grayscale panoramic radiographs?"*). Indoor `PASCAL VOC` scenes exhibit extreme RGB multi-scale spatial overlap (a `person` bounding box frequently overlaps `bottle`, `chair`, and `diningtable` boxes!), providing an unmistakable natural-image test of **`H2` (`Fc` vs `Fr`)** in `< 10 GPU hours`!
3. **Governing OS references:** `OS §1.2 (PF17)`, `OS §1.3 (RQ5)`, `OS §1.6 (DEC-U11)`, `OS §7.1`, `Template TU10`.
4. **Prerequisites & blocking gates/decisions:** **`GATE2 == PASS`** (`STEP-U20`, `DEC-U11` `LOCKED`) and `STEP-U21` (`unlearn/gslora.py` ready).
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `1–2` Kaggle T4 sessions (`imgsz=640` trains fast!) | `~7.0`–`10.0 GPU hrs`.
6. **Parallelizable & Owner:** **Yes** — runs in parallel with `STEP-U22` / `STEP-U23` | **Akhtaruzzaman Anik** (dataset script & base trainings) & **Mahajub Al Shabah** (unlearning & stats).
7. **Inputs:** Standard public `PASCAL VOC 2007` (`trainval` + `test`) & `VOC 2012` (`trainval`), `DEC-U11` spec, and frozen `EAU` hyperparameters.
8. **Expected outputs:**
   - `scripts_opg/prepare_voc_cooccur.py`, `odunlearn/configs/harmonise_voc.yaml`, and `odunlearn/configs/study_voc.yaml`
   - `03_Data_Custody/voc_manifest_audit.json` (`TU10` recording exact image/box counts, `> 60%` multi-class co-occurrence rate on `person` images, `3` deterministic domain splits `VOC_A`, `VOC_B`, `VOC_C`, and `0` cross-split leaks)
   - Tracked `04_Analysis_Figures/reports_tracked/voc_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}` via `odunlearn/scripts/summarise.py` (`TAB-U07` & `FIG-U08` source).
9. **Repository / file changes:** Adds tracked `prepare_voc_cooccur.py`, `harmonise_voc.yaml`, `study_voc.yaml`, `voc_manifest_audit.json`, and `04_Analysis_Figures/reports_tracked/voc_yolo11s/*` (`data/voc_cooccur/` and `odunlearn/runs/voc_yolo11s/` gitignored).
10. **Detailed numbered execution procedure:**
    1. Write `scripts_opg/prepare_voc_cooccur.py` filtering `VOC2007+2012` images containing at least one of `{person, chair, diningtable, bottle, pottedplant}`, partitioning deterministically (`seed=0`) into `3` acquisition sites (`VOC_A`: clean RGB, `5/5` classes annotated; `VOC_B`: warm gamma `1.25` + JPEG/sensor noise, `4/5` classes annotated; `VOC_C`: cool high-contrast `1.15` + slight blur, `3/5` classes annotated) and emitting `voc_manifest_audit.json`.
    2. Train `YOLO11s` (`imgsz=640, epochs=60, patience=15`) `original` + `gold` models across `seeds [0, 1, 2]` for `site-VOC_B`, `class-person` (massive box overlap!), `class-bottle` (small object co-occurring with person/table!), and `sample-0.1`.
    3. Run `odunlearn/scripts/run_study.py odunlearn/configs/study_voc.yaml` (`original, probe_style, finetune, grad_ascent, scrub, salun, suppress, gslora, eau, eau@no_decouple`) **without changing a single `EAU` hyperparameter (`forget_weight=4.0, vote_iou=0.30, proj_from=11`)**, and invoke `odunlearn/scripts/summarise.py` into `04_Analysis_Figures/reports_tracked/voc_yolo11s/`.
11. **Planning / review prompt:** *"Inspect `voc_manifest_audit.json` to confirm `person` images have high co-occurrence (`>= 60%`) with retained `{chair, diningtable, bottle, pottedplant}` boxes so `Fc` vs `Fr` (`H2`) is stringently tested on RGB natural images."*
12. **Implementation prompt:** *"Build `scripts_opg/prepare_voc_cooccur.py`, `harmonise_voc.yaml`, and `study_voc.yaml`, audit `voc_manifest_audit.json`, and run the 3-seed `VOC` training + unlearning benchmark via `scripts/run_study.py` + `scripts/summarise.py`."*
13. **Human-only actions & supervisor sign-offs:** Anik & Shabah execute the fast `640px` T4 session(s), archive `results.jsonl` to Tier-3 store, and commit tracked `reports_tracked/voc_yolo11s/*`.
14. **Version-control & off-Git custody expectations:** `data/voc_cooccur/` and `odunlearn/runs/voc_yolo11s/**` gitignored; configs, audit JSON, and `reports_tracked/voc_yolo11s/*` tracked (`check_git_custody.py == PASS`).
15. **Documentation & registry updates:** Log GPU hours in `compute_ledger.csv`; mark `STEP-U24 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` `voc_manifest_audit.json` confirms `0` train/val/test leakage and `>= 60%` co-occurring retained objects on `class-person` forget images.
    - `[ ]` `EAU` runs with **zero hyperparameter retuning** from `study_opg.yaml`.
    - `[ ]` `04_Analysis_Figures/reports_tracked/voc_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}` verified complete across `3` seeds.
17. **Common Q1 mistakes & pitfalls:** Picking non-overlapping classes (e.g., `aeroplane` vs `sheep` which rarely share an image!), which would fail to test sub-image spatial entanglement (`H2`). Indoor `{person, chair, diningtable, bottle, pottedplant}` guarantees dense box overlap!
18. **Recovery procedure, Definition of Done & Next step link:** Regenerate deterministic `voc_cooccur` split via `prepare_voc_cooccur.py` if needed. **Next step: `STEP-U25` (`GATE3`).**

---

### `STEP-U25` — Optional `8–16` Shadow-Model `LiRA` (`1` Site + `1` Class) & **`GATE3` Generality Sign-Off**

1. **Objective:** Evaluate remaining GPU budget (`DEC-U13`): if `>= 10 GPU hrs` remain, follow Protocol p. 7 verbatim (*"Full LiRA with 8 to 16 shadow detectors is an optional extension on one site and one class request only, because of cost"*) by training `8`–`16` lightweight `640px` shadow detectors (`scripts_opg/run_shadow_lira.py`) for **`site-B`** and **`class-HC05_Implant`** (`seed = 0`) to verify multi-shadow `LiRA` (`Carlini et al., 2022`) correlation with single-reference `gold_cal` (`mia.py`); then conduct formal **`GATE3`** sign-off across all Stage `S06` generality deliverables.
2. **Why this step exists (Q1 scientific & reviewer defense):** Directly addresses Protocol p. 10's stated limitation (*"Membership inference uses one reference model; full LiRA is not implemented"*) and pre-empts security/privacy peer reviewers (`RISK-U15`) across **both** site and class granularities, while freezing 100% of GPU data collection at **`GATE3`**.
3. **Governing OS references:** `OS §1.6 (DEC-U13)`, `OS §6.2`, `OS §7.1`, `OS §9.1 (GATE3)`, `OS §9.2 (RISK-U15)`, `Templates TU07 & TU11`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U22`, `STEP-U23`, and `STEP-U24` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `0.5 hr` gate review (+ `~6.0`–`11.0 GPU hrs` if `DEC-U13 = Opt A` executed) | `0.0`–`11.0 GPU hrs`.
6. **Parallelizable & Owner:** Shadow models parallelizable `4`–`8` per Kaggle account | **Mahajub Al Shabah & Akhtaruzzaman Anik**.
7. **Inputs:** Tracked `04_Analysis_Figures/reports_tracked/{opg_with_gslora, opg_yolov8s, voc_yolo11s}/`, off-Git `results*.jsonl` archives, and `compute_ledger.csv`.
8. **Expected outputs:**
   - Lock of `DEC-U13` in `decisions.csv` + (if `Opt A`) `scripts_opg/run_shadow_lira.py` & tracked `04_Analysis_Figures/reports_tracked/lira_vs_goldcal_summary.json` (`TU11` recording Gaussian `LiRA` `AUC`, `tpr@1%`, and Spearman $\rho$ vs `gold_cal` on `site-B` and `class-HC05_Implant`)
   - `01_Project_Management/reviews/GATE3_review.md` (`TU07` freezing **100% of GPU experimental collection** across the entire project!)
   - `GATE3 = PASS` in `01_Project_Management/gates.csv`.
9. **Repository / file changes:** Adds `GATE3_review.md` (+ `run_shadow_lira.py` and `04_Analysis_Figures/reports_tracked/lira_vs_goldcal_summary.json` if `Opt A`); updates `gates.csv`, `decisions.csv`, and `dashboard.md`.
10. **Detailed numbered execution procedure:**
    1. Check cumulative GPU hours in `compute_ledger.csv`; execute `scripts_opg/run_shadow_lira.py` (`8`–`16` `IN`/`OUT` `640px` shadow detectors covering `site-B` and `class-HC05_Implant`, `Protocol p. 7`) if headroom permits (`DEC-U13 = Opt A`), computing per-image $\mu_{\text{in}}(x), \sigma_{\text{in}}(x), \mu_{\text{out}}(x), \sigma_{\text{out}}(x)$, parametric `LiRA` `AUC` / `tpr@1%`, and Spearman rank correlation with `s_cal(x)`.
    2. Audit all four tracked report directories (`opg_yolo11s`, `opg_with_gslora`, `opg_yolov8s`, `voc_yolo11s`) for schema completeness, zero `NaN`s, and Tier-3 `results.jsonl` + `model.pt` backup parity.
    3. Compile `01_Project_Management/reviews/GATE3_review.md` and mark `GATE3 = PASS` in `gates.csv`. **No further GPU training or model tweaking occurs after `GATE3`!**
11. **Planning / review prompt:** *"Audit all Stage `S06` report tables in `04_Analysis_Figures/reports_tracked/` against `GATE3` criteria (`OS §9.1`) and verify `lira_vs_goldcal_summary.json` covers `1` site + `1` class request per `Protocol p. 7`."*
12. **Implementation prompt:** *"Implement `scripts_opg/run_shadow_lira.py` (`TU11`), verify all Stage `S06` tracked reports, and generate `01_Project_Management/reviews/GATE3_review.md`."*
13. **Human-only actions & supervisor sign-offs:** Both leads sign off `GATE3_review.md` and share summary telemetry with Ms Faiza Feroz & Israt Jahan.
14. **Version-control & off-Git custody expectations:** Track `04_Analysis_Figures/reports_tracked/lira_vs_goldcal_summary.json` and `GATE3_review.md`; keep shadow `model.pt` weights in off-Git `runs/lira_shadow/` (`check_git_custody.py == PASS`).
15. **Documentation & registry updates:** `gates.csv` (`GATE3 -> PASS`), `decisions.csv` (`DEC-U13 -> LOCKED`), `compute_ledger.csv`, `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` `reports_tracked/{opg_yolo11s, opg_with_gslora, opg_yolov8s, voc_yolo11s}/` all `100%` complete and validated.
    - `[ ]` `DEC-U13` locked and documented (`lira_vs_goldcal_summary.json` verified on `1` site + `1` class if `Opt A`).
    - `[ ]` `GATE3 = PASS` logged in `gates.csv`.
17. **Common Q1 mistakes & pitfalls:** Computing `LiRA` Gaussian statistics on log-loss without stabilizing variance ($\sigma + 10^{-6}$) when `N_shadows = 8` (`Carlini et al., 2022` global/per-image variance floor prevents division-by-zero!).
18. **Recovery procedure, Definition of Done & Next step link:** Re-compute `LiRA` likelihood scores deterministically from saved per-shadow loss CSVs if needed. **Next step: `STEP-U26`.**

---

## Stage `S07` — Q1 Statistical Synthesis, Publication Assets, Reproducibility (`R4`) & Submission: Weeks 10–12 (`STEP-U26`–`STEP-U30`)

---

### `STEP-U26` — Q1 Statistical Synthesis: `GroupID` Paired CIs, `Friedman + Nemenyi CD` & `TAB-U01`–`U07`

1. **Objective:** Build and execute `scripts_opg/run_friedman_nemenyi.py` and `scripts_opg/build_publication_tables.py` across the locked JSONL ledgers (`opg_yolo11s` + `gslora`, `opg_yolov8s`, `voc_yolo11s`, `lira_shadow`) to generate Iman–Davenport `Friedman` omnibus $F_F$ tests, post-hoc `Nemenyi` critical-difference (`CD`) rankings, Holm–Bonferroni-adjusted pairwise Wilcoxon signed-rank tests, `B = 1,000` `GroupID`-clustered paired bootstrap intervals, and publication-ready Markdown/CSV/LaTeX tables **`TAB-U01` through `TAB-U07`**.
2. **Why this step exists (Q1 scientific & reviewer defense):** Satisfies both **Rule 4** (preserving unmodified `stats.py` verdicts in `TAB-U05`) and Supervisor Directive `Msg 2` / Demšar (2006) non-parametric multi-problem statistical testing (`PF17`) while ensuring zero manual copy-paste transcription errors between `results.jsonl` and LaTeX tables.
3. **Governing OS references:** `OS §1.4 (Rule 4)`, `OS §5.3 (DP1–DP5)`, `OS §6.4`–`§6.6`, `OS §7.4 (TAB-U01–U07)`, `Template TU12`.
4. **Prerequisites & blocking gates/decisions:** **`GATE3 == PASS`** (`STEP-U25`).
5. **Estimated difficulty, wall-time & GPU hours:** Medium–High | `2–3 hrs` deterministic CPU scripting | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** Runs ahead of or alongside `STEP-U27` | **Mahajub Al Shabah** (verified by Anik).
7. **Inputs:** Tracked `04_Analysis_Figures/reports_tracked/{opg_yolo11s, opg_with_gslora, opg_yolov8s, voc_yolo11s}/{results_flat.csv, endpoints.csv, hypotheses.json}`, `02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md`, and `01_Project_Management/reviews/all_30_base_models_manifest.json` (`seconds`).
8. **Expected outputs:**
   - `scripts_opg/run_friedman_nemenyi.py` & `scripts_opg/build_publication_tables.py`
   - `04_Analysis_Figures/tables/friedman_nemenyi_report.json` (`TU12`)
   - Complete `.csv`, `.md`, and `.tex` versions of **`TAB-U01`–`TAB-U07`** in `04_Analysis_Figures/tables/`:
     - `TAB-U01` (Systematic Literature Gap Matrix `UGAP01`–`UGAP06` incl. `GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, `Lethe`)
     - `TAB-U02` (**Five Smoke-Discovered Engineering Design Points `DP1`–`DP5`** + empirical ablation deltas)
     - `TAB-U03` (Main 3-Seed OPG Benchmark: `Site`, `Class`, `Sample` with both `0–1` & `%` values, `tpr@1%`, `KL_forget`, `Speedup`)
     - `TAB-U04` (Granular Per-Site `A`–`F` incl. `site-D` majority analysis, `Fc`/`Fr` Co-Occurrence & Component Ablation Study)
     - `TAB-U05` (Mechanical `stats.py:hypotheses` `H1, H3a, H3, H2, H5, H4` Verdicts + `Friedman` $F_F$, Nemenyi `CD`, Wilcoxon–Holm $p$-values)
     - `TAB-U06` (Adversarial Relearning `[ep0..ep3]`, `d_relearn`, `Suppress` Superficial Control & `1 Site + 1 Class` Shadow `LiRA` Calibration)
     - `TAB-U07` (Cross-Architecture `YOLOv8s` & Natural-Scene `PASCAL VOC` Generality).
9. **Repository / file changes:** Adds `run_friedman_nemenyi.py`, `build_publication_tables.py`, `friedman_nemenyi_report.json`, and `04_Analysis_Figures/tables/TAB-U01..U07.{csv,md,tex}`.
10. **Detailed numbered execution procedure:**
    1. Implement `run_friedman_nemenyi.py` reading `04_Analysis_Figures/reports_tracked/opg_with_gslora/results_flat.csv` across all $N_{\text{blk}} = 27$ OPG `(request x seed)` blocks (and extended `OPG + VOC + YOLOv8s` blocks), computing average ranks $R_j$, Iman–Davenport $F_F$, $\text{CD}_{0.05}$, and Holm–Bonferroni Wilcoxon $p$-values (`OS §6.6`).
    2. Implement `build_publication_tables.py` reading `reports_tracked/**/{results_flat.csv, endpoints.csv, hypotheses.json}` and `all_30_base_models_manifest.json` (`seconds`) directly to emit `TAB-U01`–`TAB-U07` in synchronized `.csv`, `.md`, and booktabs `.tex` formats.
    3. Cross-check that `TAB-U05`'s `H1`–`H5` decisions (`"supported"` / `"not supported"`) match unmodified `04_Analysis_Figures/reports_tracked/opg_yolo11s/hypotheses.json` character-for-character (`Rule 4`).
11. **Planning / review prompt:** *"Verify the Iman–Davenport `Friedman`, Nemenyi `CD`, and Holm–Bonferroni equations in `run_friedman_nemenyi.py` against `OS §6.6` and Demšar (2006), including exact average-rank tie handling."*
12. **Implementation prompt:** *"Write and run `scripts_opg/run_friedman_nemenyi.py` and `scripts_opg/build_publication_tables.py` reading strictly tracked `04_Analysis_Figures/reports_tracked/` inputs to generate `friedman_nemenyi_report.json` and `TAB-U01`–`TAB-U07`."*
13. **Human-only actions & supervisor sign-offs:** Both leads inspect rendered `.md` tables for readability, precision consistency, and clinical clarity.
14. **Version-control & off-Git custody expectations:** All scripts, JSON reports, and `TAB-U01`–`U07` files (`csv/md/tex`) are `100%` Git-tracked.
15. **Documentation & registry updates:** Mark `STEP-U26 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` Rank tie-handling unit check passes (`sum of ranks == k*(k+1)/2` on every single block).
    - `[ ]` `TAB-U02` explicitly documents all `5` engineering design points (`DP1`–`DP5`, `PF11`).
    - `[ ]` `TAB-U05` matches `reports_tracked/opg_yolo11s/hypotheses.json` `100%` (`Rule 4`).
    - `[ ]` Zero hardcoded magic numbers inside `build_publication_tables.py`.
17. **Common Q1 mistakes & pitfalls:** Running uncorrected per-cell $t$-tests (`Protocol p. 7`: *"do not run per-cell t-tests; use a Friedman test with Nemenyi post-hoc"*).
18. **Recovery procedure, Definition of Done & Next step link:** Re-run deterministic table scripts in `< 10s`. **Next step: `STEP-U27`.**

---

### `STEP-U27` — Automated Vector Figures (`FIG-U01`–`FIG-U08`) & `CC-BY-4.0` Qualitative Radiograph Audit

1. **Objective:** Author and execute `scripts_opg/build_publication_figures.py` to programmatically generate publication-grade vector figures **`FIG-U01` through `FIG-U08`** (tracked `.svg` in `04_Analysis_Figures/figures/` + journal-ready `.pdf` exports in off-Git `runs/figures_pdf/`, colorblind-safe Okabe–Ito palette, journal column widths `88 mm` / `180 mm`), enforcing the mandatory **`CC-BY-4.0` pixel whitelist (`{DS0001, DS0003, DS0005, DS0006}`) (`DEC-U16`)** via `04_Analysis_Figures/figures/figure_license_audit.json`.
2. **Why this step exists (Q1 scientific & reviewer defense):** High-impact Q1 venues (*MedIA*, *IEEE TMI*, *Pattern Recognition*) judge submissions heavily on visual clarity—vector typography, crisp Demšar `CD` diagrams (`FIG-U07`), surgical sub-image co-occurrence overlays (`FIG-U06`), and zero copyright encumbrances (`PF23`).
3. **Governing OS references:** `OS §1.2 (PF23)`, `OS §1.6 (DEC-U16)`, `OS §6.7`, `OS §7.4 (FIG-U01–U08)`, `OS §9.2 (RISK-U10)`, `Template TU13`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U26` `COMPLETED` (`friedman_nemenyi_report.json` and tables ready).
5. **Estimated difficulty, wall-time & GPU hours:** Medium–High | `3–4 hrs` design & matplotlib/SVG automation | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** Joint (`Shabah`: quantitative plots `FIG-U02..05, 07, 08`; `Anik`: architectural `FIG-U01` & qualitative `CC-BY-4.0` overlays `FIG-U06`).
7. **Inputs:** `04_Analysis_Figures/reports_tracked/**`, `friedman_nemenyi_report.json`, and `CC-BY-4.0` radiographs from `data/canonical_opg/{A,C,E,F}/`.
8. **Expected outputs:**
   - `scripts_opg/build_publication_figures.py`
   - Tracked vector `.svg` files `04_Analysis_Figures/figures/FIG-U01_architecture_entanglement.svg` through `FIG-U08_generality_arch_voc.svg` (plus `.pdf` print copies in off-Git `runs/figures_pdf/` so `check_git_custody.py` `.pdf` rule remains `100%` satisfied!)
   - `04_Analysis_Figures/figures/figure_license_audit.json` (`TU13` asserting `0` `DS0002` or `DS0004` images used!).
9. **Repository / file changes:** Adds `build_publication_figures.py`, `04_Analysis_Figures/figures/FIG-U01..U08.svg`, and `figure_license_audit.json`.
10. **Detailed numbered execution procedure:**
    1. Programmatically assert `dataset_id in {"DS0001", "DS0003", "DS0005", "DS0006"}` and `license == "CC-BY-4.0"` before reading any image pixel for `FIG-U01` or `FIG-U06`, writing `figure_license_audit.json`.
    2. Render `FIG-U01` (entanglement modes + `EAU` pipeline), `FIG-U02` (Forget–Retain–Speedup Pareto), `FIG-U03` (`H2` `Fc` vs `Fr` co-occurrence surgery), `FIG-U04` (`H1`/`H3a`/`H3` site gaps + BN + `MIA`), `FIG-U05` (`H4` 4-point `[ep0..ep3]` relearn + `Suppress` + `proj_head: true` Pareto), `FIG-U06` (`CC-BY-4.0` multi-method bounding-box overlays illustrating `ERR-U1`–`ERR-U4`), `FIG-U07` (Demšar `Friedman + Nemenyi CD` diagram), and `FIG-U08` (`YOLOv8s` + `PASCAL VOC` generality).
    3. Visually inspect every rendered `.svg` (and off-Git `.pdf`) at `100%` journal print scale to verify zero overlapping text labels, readable `>= 8 pt` fonts, and Okabe–Ito deuteranopia-safe contrast.
11. **Planning / review prompt:** *"Review the `8`-figure layout specification against `OS §7.4` and the target Q1 journal's author guidelines (`DEC-U12`), verifying `DEC-U16` license safety and `check_git_custody.py` `.svg`-only Git tracking."*
12. **Implementation prompt:** *"Write and execute `scripts_opg/build_publication_figures.py` generating tracked vector `.svg` assets `FIG-U01`–`FIG-U08` (with `.pdf` exports in off-Git `runs/figures_pdf/`) and `figure_license_audit.json`, then inspect every figure visually."*
13. **Human-only actions & supervisor sign-offs:** Both leads & supervisors inspect all `8` figures for visual storytelling clarity and typographical polish.
14. **Version-control & off-Git custody expectations:** Vector `.svg` files and `figure_license_audit.json` are tracked; `.pdf` exports live in off-Git `runs/figures_pdf/` (`check_git_custody.py == PASS`).
15. **Documentation & registry updates:** Mark `STEP-U27 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` All `8` vector figures (`FIG-U01`–`FIG-U08.svg`) exist in `04_Analysis_Figures/figures/` and are non-empty.
    - `[ ]` `figure_license_audit.json` confirms **`100%` `CC-BY-4.0` provenance (`0` `DS0002`, `0` `DS0004`)**.
    - `[ ]` `check_git_custody.py == PASS` (`0` `.pdf` or `.jpg` violations in Git).
17. **Common Q1 mistakes & pitfalls:** Rendering raster `72 DPI` PNG screenshots or accidentally picking a `DENTEX` (`DS0002`, `CC-BY-NC-SA`) radiograph for a commercial Elsevier/IEEE qualitative panel!
18. **Recovery procedure, Definition of Done & Next step link:** Adjust matplotlib/SVG layout coordinates in `build_publication_figures.py` and re-render deterministically. **Next step: `STEP-U28` (`GATE4`).**

---

### `STEP-U28` — **`GATE4` Assessment:** Clean-Room Reproduction (`R4`), Claim Traceability & License Audit

1. **Objective:** Execute a full **Level `R4` Clean-Room Reproducibility Audit** (`scripts_opg/reproduce_tables_and_figures.ps1`), lock public release licensing (`DEC-U14`), verify `0` numerical discrepancies across regenerated `friedman_nemenyi_report.json`, `TAB-U01`–`U07`, and quantitative `FIG-U02..05, 07, 08.svg` directly from tracked `04_Analysis_Figures/reports_tracked/`, and pass **`GATE4`**.
2. **Why this step exists (Q1 scientific & reviewer defense):** Guarantees that an external peer reviewer or future researcher cloning our repository can regenerate every statistical test, table, and quantitative figure from tracked CSV/JSON reports in `< 2 minutes` on CPU with bit-exact numerical agreement.
3. **Governing OS references:** `OS §1.6 (DEC-U14)`, `OS §7.3 (R4)`, `OS §9.1 (GATE4)`, `Templates TU07 & TU18`.
4. **Prerequisites & blocking gates/decisions:** `STEP-U26` and `STEP-U27` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Medium | `45 min` clean-room test | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** No (hard verification gate) | **Akhtaruzzaman Anik & Mahajub Al Shabah**.
7. **Inputs:** All tracked code, configs, `04_Analysis_Figures/reports_tracked/**`, `build_publication_tables.py`, and `build_publication_figures.py`.
8. **Expected outputs:**
   - `scripts_opg/reproduce_tables_and_figures.ps1` (and `.sh` Linux equivalent, `TU18`)
   - `01_Project_Management/reviews/GATE4_review.md` (`TU07` documenting `0`-diff table regeneration, `pytest` pass count, `gate1_config_freeze.json` integrity, `stats.py` snapshot parity, and `figure_license_audit.json == PASS`)
   - `GATE4 = PASS` in `01_Project_Management/gates.csv` & `DEC-U14 = LOCKED` in `decisions.csv`.
9. **Repository / file changes:** Adds `reproduce_tables_and_figures.{ps1,sh}` and `GATE4_review.md`; updates `gates.csv` and `decisions.csv`.
10. **Detailed numbered execution procedure:**
    1. Hash all existing files in `04_Analysis_Figures/tables/*.csv` and `friedman_nemenyi_report.json`.
    2. Run `reproduce_tables_and_figures.ps1` into a clean temporary output directory and verify **`0` numerical diffs** across every regenerated CSV/JSON artifact.
    3. Run `pytest -v tests` (`cwd=odunlearn`), `python scripts_opg/check_git_custody.py`, and `python scripts_opg/validate_eau_repo.py`.
    4. Lock `DEC-U14` (code/reports `MIT` license + `NC-SA` weight custody rule), write `GATE4_review.md`, and mark `GATE4 = PASS` in `gates.csv`.
11. **Planning / review prompt:** *"Audit `reproduce_tables_and_figures.ps1` to ensure it depends strictly on tracked files in `04_Analysis_Figures/reports_tracked/` (requiring zero `6 GB` image archives or off-Git `runs/` weights/pickles to regenerate tables and quantitative charts)."*
12. **Implementation prompt:** *"Create `scripts_opg/reproduce_tables_and_figures.{ps1,sh}`, verify zero-diff clean-room regeneration of all tables and stats reports, and generate `GATE4_review.md`."*
13. **Human-only actions & supervisor sign-offs:** Anik & Shabah co-sign `GATE4_review.md`; Ms Faiza Feroz confirms `DEC-U14` open-science release policy.
14. **Version-control & off-Git custody expectations:** Commit reproduction scripts, `GATE4_review.md`, `gates.csv`, and `decisions.csv`.
15. **Documentation & registry updates:** `gates.csv` (`GATE4 -> PASS`), `decisions.csv` (`DEC-U14 -> LOCKED`), `dashboard.md` (`Maturity -> R4`).
16. **Verification checklist:**
    - `[ ]` Clean-room regeneration produces `0` CSV/JSON diffs in `< 2 minutes`.
    - `[ ]` `pytest`, `check_git_custody.py`, and `validate_eau_repo.py` all exit `0`.
    - `[ ]` `figure_license_audit.json` verified `100%` `CC-BY-4.0`.
17. **Common Q1 mistakes & pitfalls:** Making table/plot scripts silently depend on untracked `records_*.pkl` files in `odunlearn/runs/` instead of reading tracked `04_Analysis_Figures/reports_tracked/`.
18. **Recovery procedure, Definition of Done & Next step link:** Refactor any untracked dependency into tracked summary CSV/JSONs and re-verify `0`-diff clean-room run. **Next step: `STEP-U29`.**

---

### `STEP-U29` — Complete Q1 Manuscript, 5 Design-Point Table (`TAB-U02`), Supplement & `CLAIM-2024`

1. **Objective:** Draft and cross-verify the complete Q1 journal manuscript (`05_Paper_Writing/manuscript/`), Electronic Supplementary Material (`05_Paper_Writing/supplement/`), Claim-to-Artifact Traceability Matrix (`claim_traceability.csv`, `TU14`), **CLAIM-2024 Checklist** (`TU15`), and **ML Reproducibility Checklist** (`TU16`), formatted precisely to the `GATE2`-selected Q1 journal (`DEC-U12`).
2. **Why this step exists (Q1 scientific & reviewer defense):** Synthesizes our entire mathematical, clinical, and empirical work into a cohesive, transparent, peer-review-ready Q1 article featuring the **Three-Pillar Clinical Motivation (`OS §1.3`)**, **Five Smoke-Discovered Engineering Design Points (`TAB-U02`, `PF11`)**, honest pre-registered `H1`–`H5` reporting (`Rules 1–4`), and multi-architecture / natural-scene generality (`RQ5`).
3. **Governing OS references:** `OS §1.3`–`§1.5`, `OS §3.4`–`§3.5`, `OS §5.2`–`§5.3`, `OS §7.2`–`§7.5`, `Templates TU14–TU16`.
4. **Prerequisites & blocking gates/decisions:** **`GATE4 == PASS`** (`STEP-U28`).
5. **Estimated difficulty, wall-time & GPU hours:** High (scholarly writing & claim-by-claim precision) | `12–16 hrs` (`Weeks 11–12`) | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** Section-parallelized across **Akhtaruzzaman Anik & Mahajub Al Shabah** (`OS §7.5` `CRediT` split) with iterative feedback from **Ms Faiza Feroz & Israt Jahan**.
7. **Inputs:** Locked `TAB-U01`–`U07`, `FIG-U01`–`U08`, `gap_synthesis_matrix.md`, `04_Analysis_Figures/reports_tracked/**`, `friedman_nemenyi_report.json`, and `00_Protocol/deviation_log.md`.
8. **Expected outputs:**
   - Complete Q1 Manuscript (`05_Paper_Writing/manuscript/main.tex` + synchronized `Manuscript_Master.md` + `references.bib`):
     `Abstract` · `§1 Introduction (3 Pillars + Contributions)` · `§2 Related Work (UGAP01–06 & TAB-U01)` · `§3 Problem Formulation & EAU Methodology (_MaskedBCE, Voting Mask, StyleBank, Covariance GPM, DP1–DP5 TAB-U02)` · `§4 Experimental Setup (6 OPG Cohorts, Taxonomic Disclosure, Fairness Invariants, Pre-Registered Rules)` · `§5 Empirical Results (H1–H5, Suppress, GS-LoRA, Per-Site/Class, Relearn Durability, YOLOv8s & PASCAL VOC, Friedman CD)` · `§6 Discussion, Limitations (Approximate vs Certified, Channel-Space GPM, Single-Ref vs Shadow LiRA, H4 Fragility, Partial-Label Heterogeneity) & Conclusion`
   - Electronic Supplement (`05_Paper_Writing/supplement/supplement.md` / `.tex`)
   - `05_Paper_Writing/checklists/{claim_traceability.csv, CLAIM_2024_checklist.md, ML_repro_checklist.md}`
   - `05_Paper_Writing/cover_letter_and_highlights/{cover_letter.md, highlights.md, declarations.md}`.
9. **Repository / file changes:** Populates `05_Paper_Writing/{manuscript, supplement, checklists, cover_letter_and_highlights}/` (compiled manuscript `.pdf` proofs exported to off-Git `runs/manuscript_pdf/` so `check_git_custody.py` stays `PASS`).
10. **Detailed numbered execution procedure:**
    1. Draft each section strictly against `TAB-U01`–`U07` and `FIG-U01`–`U08`, adhering to `OS §3.5` forbidden-overclaim rules and Protocol p. 10 code-limitation disclosures (`channel-space projection approximation`, `class_gold_mode: negative`, `HC01` lesion-vs-tooth heterogeneity).
    2. Build `claim_traceability.csv` (`TU14`) verifying via script `scripts_opg/audit_manuscript_numbers.py` that every single numerical figure in `Abstract`, `§5`, and `§6` matches `endpoints.csv` / `hypotheses.json` / `TAB-U01..07` down to the exact decimal!
    3. Complete all items of `CLAIM_2024_checklist.md` (`TU15`), `ML_repro_checklist.md` (`TU16`), Ethics/License statement (`PF23`), Data & Code Availability statement, and Journal Highlights (`3`–`5` bullets, `<= 85` chars each for Elsevier).
11. **Planning / review prompt:** *"Audit the manuscript outline and `claim_traceability.csv` against `OS §3.5` (novelty discipline), `PF11` (`DP1`–`DP5` table), `Rule 4` (honest negative/nuanced results), and `PF23` (`CC-BY-NC-SA` license disclosures)."*
12. **Implementation prompt:** *"Draft the complete Q1 manuscript, supplement, `CLAIM-2024` checklist, and `claim_traceability.csv`, then run `scripts_opg/audit_manuscript_numbers.py` to assert `0` prose-vs-table discrepancies."*
13. **Human-only actions & supervisor sign-offs:** Both leads compile the PDF into off-Git `runs/manuscript_pdf/`, read end-to-end, and submit to **Ms Faiza Feroz & Israt Jahan** for scholarly review and revision.
14. **Version-control & off-Git custody expectations:** All `.tex`, `.md`, `.bib`, and `.csv` manuscript files tracked cleanly in Git (`0` `.pdf` files staged).
15. **Documentation & registry updates:** Mark `STEP-U29 = COMPLETED` in `dashboard.md`.
16. **Verification checklist:**
    - `[ ]` `audit_manuscript_numbers.py` confirms `100%` exact match between prose numbers and `TAB-U01`–`U07`.
    - `[ ]` `TAB-U02` (`5` Smoke-Discovered Design Points) and `00_Protocol/deviation_log.md` disclosures included transparently.
    - `[ ]` Zero uncited `[?]` references in `references.bib`; all `6` OPG dataset source papers cited.
    - `[ ]` `CLAIM_2024_checklist.md` and `ML_repro_checklist.md` `100%` populated.
17. **Common Q1 mistakes & pitfalls:** Updating a table script in `STEP-U26` and forgetting to update a rounded percentage in the `Abstract` (`audit_manuscript_numbers.py` eliminates this bug!).
18. **Recovery procedure, Definition of Done & Next step link:** Re-run `audit_manuscript_numbers.py` after every supervisor prose edit. **Next step: `STEP-U30` (`GATE5`).**

---

### `STEP-U30` — **`GATE5` Assessment:** Supervisor Sign-Off, Immutable Archive Tag & Q1 Venue Submission

1. **Objective:** Incorporate final edits from **Ms Faiza Feroz & Israt Jahan**, lock **`DEC-U15` (Authorship Order & `CRediT` Roles)**, pass final **`GATE5`** validation (`validate_eau_repo.py`, `check_git_custody.py`, `pytest`), tag immutable submission release `v1.0.0-q1-submission`, and package the clean submission archive for the target Q1 journal (`DEC-U12`).
2. **Why this step exists (Q1 scientific & reviewer defense):** Ensures unanimous co-author approval, permanent cryptographic reproducibility between the submitted PDF and repository commit `v1.0.0-q1-submission`, and zero accidental leakage of restricted files at submission time.
3. **Governing OS references:** `OS §1.6 (DEC-U15)`, `OS §7.5`, `OS §9.1 (GATE5)`, `Template TU07`.
4. **Prerequisites & blocking gates/decisions:** **`GATE4 == PASS`** (`STEP-U28`) and `STEP-U29` `COMPLETED`.
5. **Estimated difficulty, wall-time & GPU hours:** Low–Medium | `1–2 hrs` final packaging + supervisor sign-off | `0.0 GPU hrs`.
6. **Parallelizable & Owner:** No (final submission gate) | **Ms Faiza Feroz, Israt Jahan, Akhtaruzzaman Anik & Mahajub Al Shabah**.
7. **Inputs:** Supervisor-reviewed `05_Paper_Writing/` package, `04_Analysis_Figures/`, and all governance registries.
8. **Expected outputs:**
   - `01_Project_Management/reviews/GATE5_review.md` (`TU07` signed by all authors)
   - `GATE5 = PASS` in `01_Project_Management/gates.csv` & all `16/16` decisions `DEC-U01`–`DEC-U16` `LOCKED` in `decisions.csv`
   - Annotated Git tag `v1.0.0-q1-submission` on `E:\OPG_Unlearning\` `main`
   - Journal submission bundle (stored off-Git in Tier-2/Tier-3 archive) + confirmed frozen `e:\Thesis Phase 1\` integrity (`0` changes across the entire project!).
9. **Repository / file changes:** Adds `GATE5_review.md`; finalizes `gates.csv`, `decisions.csv`, and `dashboard.md`; tags `v1.0.0-q1-submission`.
10. **Detailed numbered execution procedure:**
    1. Apply every scholarly revision requested by Ms Faiza Feroz and Israt Jahan; re-run `audit_manuscript_numbers.py` and `reproduce_tables_and_figures.ps1`.
    2. Finalize `declarations.md` confirming exact author order, affiliations (`Dept. of CSE, Daffodil International University`), `CRediT` statement (`DEC-U15`), conflict-of-interest (`None`), and funding/compute acknowledgments.
    3. Run full final suite: `pytest -v odunlearn/tests`, `python scripts_opg/check_git_custody.py`, and `python scripts_opg/validate_eau_repo.py`; verify `git -C "e:\Thesis Phase 1" status --porcelain` is empty.
    4. Record `GATE5 = PASS` in `gates.csv`, commit cleanly to `main`, create annotated tag `git tag -a v1.0.0-q1-submission -m "Q1 journal submission release"`, and submit via the target journal portal (`Editorial Manager` / `ScholarOne`).
11. **Planning / review prompt:** *"Perform final `GATE5` pre-submission audit across `gates.csv` (`GATE0`–`GATE5 == PASS`), `decisions.csv` (`16/16 LOCKED`), `claim_traceability.csv`, and `check_git_custody.py`."*
12. **Implementation prompt:** *"Run final validation suite, generate `GATE5_review.md`, lock `DEC-U15`, commit final submission state, and tag `v1.0.0-q1-submission`."*
13. **Human-only actions & supervisor sign-offs:** **Corresponding Author (Ms Faiza Feroz) & Co-Authors** approve final PDF proof in Editorial Manager / ScholarOne and complete portal submission.
14. **Version-control & off-Git custody expectations:** `tracked_forbidden_count == 0`; tag `v1.0.0-q1-submission` archived alongside Tier-3 private checkpoint vault (`~1.2 GB`) for instant peer-review rebuttal agility!
15. **Documentation & registry updates:** `gates.csv` (`GATE0`–`GATE5` all `PASS`), `decisions.csv` (`16/16 LOCKED`), `dashboard.md` (`PROJECT COMPLETE — UNDER Q1 PEER REVIEW`).
16. **Verification checklist:**
    - `[ ]` All `6` gates (`GATE0`–`GATE5`) == `PASS` in `gates.csv`.
    - `[ ]` All `16` decisions (`DEC-U01`–`DEC-U16`) == `LOCKED` in `decisions.csv`.
    - `[ ]` `validate_eau_repo.py`, `check_git_custody.py`, and `pytest` all exit `0`.
    - `[ ]` Annotated tag `v1.0.0-q1-submission` created; Tier-3 rebuttal vault backed up; `e:\Thesis Phase 1\` untouched.
17. **Common Q1 mistakes & pitfalls:** Deleting `.pt` checkpoints right after submission—**never delete!** Reviewers during Major/Minor Revision routinely ask for 1 extra metric or threshold plot on existing checkpoints; keeping the `~1.2 GB` Tier-3 checkpoint vault turns a 100-hour rebuttal into a 20-minute script!
18. **Recovery procedure, Definition of Done & Next step link:** Archive submission receipt and rebuttal vault manifest. **End of Blueprint — Ready for Q1 Peer-Review Rebuttal & Acceptance.**

---

## Master Cross-Reference Matrix (`STEP` ↔ `OS Section` ↔ `Gate` ↔ `Decisions` ↔ `Risks`)

| Step ID | Stage | Governing OS Sections | Associated Gate | Decisions Resolved / Enforced | Primary Mitigated Risks |
| :---: | :---: | :--- | :---: | :--- | :--- |
| `STEP-U01`–`U05` | `S01` | `§1.2, §2.1–2.4, §4.1–4.7` | — | `DEC-U04, DEC-U05` (`LOCKED`) | `RISK-U11, RISK-U12, RISK-U13` |
| `STEP-U06` | `S01` | `§1`–`§10, App. A–E` | — | `DEC-U16` (`LOCKED`) | `RISK-U10, RISK-U11, RISK-U12` |
| `STEP-U07`–`U08` | `S02` | `§1.4 (Rule 5), §3.1–3.5` | — | `DEC-U09` | `RISK-U09` |
| `STEP-U09`–`U10` | `S02` | `§8.1–8.2, §9.1 (GATE0)` | **`GATE0`** | `DEC-U01, DEC-U02, DEC-U03` | `RISK-U01, RISK-U13` |
| `STEP-U11`–`U14` | `S03` | `§1.4 (Rules 1 & 2), §5.2, §9.1` | **`GATE1`** | `DEC-U06, DEC-U07` | `RISK-U02, RISK-U03, RISK-U07` |
| `STEP-U15`–`U17` | `S04` | `§5.1–5.5, §6.1–6.4, §9.3` | — | `DEC-U08` | `RISK-U04, RISK-U05, RISK-U14` |
| `STEP-U18`–`U20` | `S05` | `§1.4 (Rules 3 & 4), §7.2, §9.1` | **`GATE2`** | `DEC-U10, DEC-U11, DEC-U12` | `RISK-U07, RISK-U08` |
| `STEP-U21`–`U25` | `S06` | `§5.5, §6.2, §7.1, §9.1` | **`GATE3`** | `DEC-U13` | `RISK-U09, RISK-U15` |
| `STEP-U26`–`U28` | `S07` | `§6.5–6.7, §7.3–7.4, §9.1` | **`GATE4`** | `DEC-U14, DEC-U16` | `RISK-U06, RISK-U10` |
| `STEP-U29`–`U30` | `S07` | `§1.3, §3.5, §5.3, §7.5, §9.1` | **`GATE5`** | `DEC-U15` | `RISK-U10, RISK-U11, RISK-U12` |

---

## Appendix `BP-A`: Ready-to-Run Kaggle `Tesla T4` Session Playbook (`Copy-Paste Reference`)

Every GPU session executed on Akhtaruzzaman Anik's or Mahajub Al Shabah's Kaggle account (`Accelerator: GPU T4 x2` or `GPU T4`, using `device: 0`) **must** follow this exact 5-cell structure so environment drift (`RISK-U13`), timeout loss (`RISK-U07`), and hash mismatches (`Rule 1`) are mathematically impossible.

### Cell 1 — Environment Pinning, Dataset Integrity & Symlink Bridge (`~45 sec`)
```python
import hashlib, json, os, subprocess, sys
from pathlib import Path

# 1. Pin exact Ultralytics version matching local Step-4 .venv
subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "ultralytics==8.4.216"])
import ultralytics, torch
assert ultralytics.__version__ == "8.4.216", f"Version drift: {ultralytics.__version__}"
assert torch.cuda.is_available(), "CUDA GPU not attached!"
print("GPU:", torch.cuda.get_device_name(0), "| VRAM (GB):", round(torch.cuda.get_device_properties(0).total_memory / 1e9, 2))

# 2. Verify mounted canonical OPG dataset manifest & symlink into odunlearn/data/ (so frozen study_opg.yaml works unmodified!)
DATASET_ROOT = Path("/kaggle/input/opg-canonical-7457")
MANIFEST_PATH = DATASET_ROOT / "opg_manifest.csv"
assert MANIFEST_PATH.exists(), f"Missing {MANIFEST_PATH} — attach private dataset opg-canonical-7457!"
rows = MANIFEST_PATH.read_text().splitlines()
assert len(rows) == 7458, f"Expected header + 7457 rows, got {len(rows)}"  # 1 header + 7,457 OPGs
REPO = Path("/kaggle/working/OPG_Unlearning")
DATA_LINK_DIR = REPO / "odunlearn/data"
DATA_LINK_DIR.mkdir(parents=True, exist_ok=True)
for item in ("opg_manifest.csv", "canonical_opg"):
    dst = DATA_LINK_DIR / item
    if not dst.exists():
        os.symlink(DATASET_ROOT / item, dst)
print("Verified opg_manifest.csv rows & symlink bridge:", len(rows) - 1)
```

### Cell 2 — Install Requirements, Verify `12/12` Unit Tests & Enforce `Rule 1` / `Rule 4` Locks (`~25 sec`)
```python
subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-r", str(REPO / "odunlearn/requirements.txt")])
# Run pytest with cwd=odunlearn so all 12 tests (including relative smoke/toy config tests) execute!
subprocess.check_call([sys.executable, "-m", "pytest", "-v", "tests"], cwd=str(REPO / "odunlearn"))

# If post-GATE1, verify study_opg.yaml SHA-256 matches 00_Protocol/gate1_config_freeze.json
freeze_file = REPO / "00_Protocol/gate1_config_freeze.json"
if freeze_file.exists():
    expected = json.loads(freeze_file.read_text())["study_opg_yaml_sha256"]
    actual = hashlib.sha256((REPO / "odunlearn/configs/study_opg.yaml").read_bytes()).hexdigest()
    assert actual == expected, f"RULE 1 VIOLATION: {actual} != {expected}"
    print("Rule 1 Gate-1 Config Freeze Verified:", actual)
```

### Cell 3 — Safe Batch Gold/Original Training (`<= 3–4` Requests per `12-Hour` Session via `run_study.py`)
```python
# Study.run() automatically trains seed<k>/original/model.pt (if missing), trains requested seed<k>/<rid>/gold/model.pt,
# and skips any model where model.pt + train_info.json already exist!
# Note: study_opg.yaml has seeds: [0, 1, 2]; use scripts_opg/run_train_subset.py --seed <k> to run a single seed cleanly!
subprocess.check_call([
    sys.executable, str(REPO / "odunlearn/scripts/run_study.py"),
    str(REPO / "odunlearn/configs/study_opg.yaml"),
    "--requests", "site-A", "site-B",
    "--methods", "original"
])
```

### Cell 4 — Full Unlearning + Site-Filtered Eval + Calibrated `MIA` + `Relearn` + Mechanical `summarise.py`
```python
WORKDIR = REPO / "odunlearn/runs/opg_study"  # matches study_opg.yaml workdir: ../runs/opg_study
subprocess.check_call([
    sys.executable, str(REPO / "odunlearn/scripts/run_study.py"),
    str(REPO / "odunlearn/configs/study_opg.yaml")
])
subprocess.check_call([
    sys.executable, str(REPO / "odunlearn/scripts/summarise.py"),
    str(WORKDIR / "results.jsonl"),
    "--out", str(WORKDIR / "report")  # emits results_flat.csv, endpoints.csv, hypotheses.json
])
```

### Cell 5 — Export Checkpoints (`seed<k>/.../model.pt` + `train_info.json`), `SHA-256` Receipts & Reports (`~30 sec`)
```python
import shutil
out_archive = Path("/kaggle/working/export_bundle")
out_archive.mkdir(exist_ok=True)

receipts = []
for pt in sorted(WORKDIR.glob("seed*/*/model.pt")) + sorted(WORKDIR.glob("seed*/*/*/model.pt")):
    rel_tag = "__".join(pt.relative_to(WORKDIR).parts[:-1])
    dest = out_archive / f"{rel_tag}__model.pt"
    shutil.copy2(pt, dest)
    tinfo = pt.parent / "train_info.json"
    if tinfo.exists():
        shutil.copy2(tinfo, out_archive / f"{rel_tag}__train_info.json")
    sha = hashlib.sha256(dest.read_bytes()).hexdigest()
    receipts.append({"tag": rel_tag, "sha256": sha, "bytes": dest.stat().st_size})

if (WORKDIR / "results.jsonl").exists():
    shutil.copy2(WORKDIR / "results.jsonl", out_archive / "results_export.jsonl")
if (WORKDIR / "report").exists():
    shutil.copytree(WORKDIR / "report", out_archive / "report", dirs_exist_ok=True)

(out_archive / "checkpoint_receipts.json").write_text(json.dumps(receipts, indent=2))
print(json.dumps(receipts, indent=2))
```

---

## Appendix `BP-B`: Exact `results.jsonl` & `results_flat.csv` Row Accounting and Schema Reference

### 1. Expected Row Matrix per Seed (`study_opg.yaml` + `runner.py:160-170`)

| Request Family | Requests (`rid`) | Applicable Methods Executed (`runner.py:160-170`) | Rows per Request | Subtotal Rows / Seed | 3-Seed Total (`Seeds 0,1,2`) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Site Requests (`6`)** | `site-A, site-B, site-C, site-D, site-E, site-F` | `probe_style, original, finetune, grad_ascent, random_relabel, salun, scrub, bn_recal, eau, eau@no_decouple, eau@target_clean, eau@target_background, eau@no_proj, eau@no_bnrecal, gold` (`suppress` skipped — `req.kind != "class"`) | **`15`** | `6 x 15 = 90` | **`270`** |
| **Class Requests (`2`)** | `class-HC05_Implant, class-HC01_Caries` | `original, finetune, grad_ascent, random_relabel, salun, scrub, bn_recal, suppress, eau, eau@no_decouple, eau@target_clean, eau@target_background, eau@no_proj, eau@no_bnrecal, gold` (`probe_style` skipped — `req.kind != "site"`) | **`15`** | `2 x 15 = 30` | **`90`** |
| **Sample Request (`1`)** | `sample-0.1-s<seed>` | `original, finetune, grad_ascent, random_relabel, salun, scrub, bn_recal, eau, eau@no_decouple, eau@target_clean, eau@target_background, eau@no_proj, eau@no_bnrecal, gold` (`probe_style` & `suppress` skipped) | **`14`** | `1 x 14 = 14` | **`42`** |
| **Primary Pre-Registered Total** | **All `9` OPG Requests** | **`16` Distinct Row Types (`gold` + `15` config entries)** | — | **`134` rows/seed** | **`402` rows** |
| **`GS-LoRA` Extension (`STEP-U22`)** | **All `9` OPG Requests** | `"gslora"` (CVPR 2024 detection adapter baseline) | **`1`** | `9 x 1 = 9` | **`+27` rows (`429` total)** |

### 2. Exact JSON Keys in Raw `results.jsonl` (`runner.py:221-225`) & Flattened `results_flat.csv` (`stats.py:29-65`)
- **Raw `results.jsonl` object per row:**
  - `seed` (`int`), `request` (`str`, e.g., `"site-A"`), `kind` (`"site"|"class"|"sample"`), `method` (`str`), `seconds` (`float`).
  - `metrics` (`dict`): `forget/all`, `nonmember/all`, `test_retain/all`, `test_forget/all` (plus `*/forget_cls` & `*/retain_cls` on class requests), each holding `{"mAP50", "mAP50_95", "n_images", "n_targets", "ap50", "n_preds_conf25"}`.
  - `mia` (`dict`): `{"uncal": {"auc", "tpr@1%", "tpr@5%", "n_m", "n_n"}, "gold_cal": {"auc", "tpr@1%", "tpr@5%", "n_m", "n_n"}}`.
  - `divergence` (`dict`): `{"forget": float, "test_retain": float}` (Bernoulli KL to gold).
  - `relearn` (`list[float] | null`): `4`-point trajectory `[F_ep0, F_ep1, F_ep2, F_ep3]` on scheduled methods + `original` + `gold`.
  - `sizes` (`dict` of split counts) and `extra` (`{"steps": int}` or `train_info` for `gold`).
- **Flattened `report/results_flat.csv` columns (`stats.flatten` + `stats.add_gaps`):**
  `seed, request, kind, method, seconds, F, N, R, TF` (site/sample) or `Fc, Fc_member, Fr, R` (class), `A, A_goldcal, tpr1, KL_forget, relearn_final`, plus signed gold gaps `dF, dN, dR, dTF, dFc, dFc_member, dFr, dA, d_relearn`.

---

## Appendix `BP-C`: Module-by-Module Technical Map of `odunlearn`

| Module Path | Core Classes / Functions | Exact Responsibility & Critical Invariants |
| :--- | :--- | :--- |
| `odunlearn/odunlearn/data.py` | `Harmonisation`, `materialise_pooled`, `build_request`, `write_class_removed_labels`, `_link_file` | Reads `opg_manifest.csv` + `harmonise_opg.yaml`, maps `34` source indices -> `HC01`–`HC05`, builds `forget/retain/nonmember/gold` splits & negative-class gold labels (`DEV-0001` `_link_file`). |
| `odunlearn/odunlearn/loaders.py` | `make_loader` | Deterministic DataLoader builder for train/eval/unlearn lists (`imgsz, batch, shuffle, augment`). |
| `odunlearn/odunlearn/masking.py` | `REGISTRY`, `_MaskedBCE`, `MaskedDetectionModel`, `MaskedTrainer` | Hooks `v8DetectionLoss.bce` with `(B, 1, nc)` per-image site concept mask (`OS §4.5`); saves plain Ultralytics `DetectionModel`. |
| `odunlearn/odunlearn/heads.py` | `raw_outputs`, `decode_boxes`, `voting_mask`, `region_masks`, `dfl_kl` | Version-tolerant Ultralytics 8.4 raw logit/DFL extractor + dual-criterion `voting_mask` (`center in box OR IoU >= 0.30`, `DP3`). |
| `odunlearn/odunlearn/train.py` | `train_detector`, `load_detector`, `save_detector` | Trains `original` & `gold` models (`epochs, patience, imgsz, batch`), writes `model.pt` + `train_info.json` (`seconds`), auto-skips existing `model.pt`. |
| `odunlearn/odunlearn/style.py` | `StyleBank`, `build_bank_from_loader` | Fits empirical luminance quantiles on `style_refs=128` retain images; applies stochastic retain histogram + gamma/contrast/blur/noise transforms (`OS §5.2`). |
| `odunlearn/odunlearn/unlearn/projection.py` | `RetainProjector` | Accumulates retain input-channel covariance $X^\top X$ (`from_layer=11, include_head=False`), `eigh` basis (`energy=0.95`, `k <= C_in - 1`), projects `gp <- gp - (gp @ U) @ U.T`. |
| `odunlearn/odunlearn/unlearn/methods.py` | `METHODS`, `Ctx`, `bn_recalibrate`, `run_method` | Equal-step loop (`5` passes over `forget`, `BS=8`, `AdamW 1e-4`), `DP1`–`DP5`, `EAU`, all `8` baselines, and `5` ablations. |
| `odunlearn/odunlearn/unlearn/gslora.py` *(STEP-U21)* | `ConvLoRALayer`, `inject_gslora`, `merge_and_strip_gslora` | CVPR-2024 group-sparse LoRA adapter ($r=8, \alpha=16, \lambda_{\text{gs}}=10^{-3}$) folded cleanly back into `Conv2d` weights on completion. |
| `odunlearn/odunlearn/evaluate.py` | `predict_records`, `summarise`, `output_divergence`, `bootstrap_ci`, `paired_gap_ci` | Inference (`conf=0.001, NMS=0.70`), site-aware prediction filtering, 101-pt `AP@50`, `KL_forget`, & `B=1,000` `GroupID` CIs. |
| `odunlearn/odunlearn/mia.py` | `attack` | Computes masked per-image detection loss (`uncal` & `gold_cal`) ROC `AUC` + `TPR@{1%,5%}FPR`. |
| `odunlearn/odunlearn/relearn.py` | `relearn_curve` | Fine-tunes for `3` epochs on `<= 400` forget images (`lr=1e-4`), returning `[F_1, F_2, F_3]` trajectory. |
| `odunlearn/odunlearn/stats.py` | `report`, `hypotheses` | **UNMODIFIED (`Rule 4`)**: computes `results_flat.csv`, `endpoints.csv`, and mechanical verdicts `hypotheses.json` (`H1, H3a, H3, H2, H5, H4`). |
| `odunlearn/odunlearn/runner.py` & `scripts/` | `Study`, `scripts/run_study.py`, `scripts/summarise.py` | End-to-end resumable study orchestrator (`seed<k>/.../model.pt`, deduplicated `results.jsonl`) and report generator. |

---

## Appendix `BP-D`: 12-Week Dual-Student Execution Calendar & Supervisor Sync Cadence

| Week | Stage | Akhtaruzzaman Anik (`232-15-252`) Tasks | Mahajub Al Shabah (`232-15-900`) Tasks | Supervisor Sync (`Ms Faiza Feroz & Israt Jahan`) |
| :---: | :---: | :--- | :--- | :--- |
| **W1** | `S01–S02` | `STEP-U01`–`U06` (`DONE`): Canonical `7,457` OPG export, `34/34` audit, `6.014 GB` zip, Q1 plans. | `STEP-U07`: Execute PRISMA queries (`Query-U1..U3`), deduplicate `papers.csv`, Stage 1–2 screening. | Present Q1 Master Plans (`OS` + `Blueprint`) & custody audit (`PASS`). |
| **W2** | `S02` | `STEP-U09`: Private Kaggle upload + 2-epoch T4 smoke (`amp=False` vs `amp=True`, lock `DEC-U01..03`). | `STEP-U08`: Write `>=25` extraction cards, `UGAP01`–`06` matrix, lock `GS-LoRA` equations (`DEC-U09`). | **`GATE0` Review & Sign-Off (`STEP-U10`)**. |
| **W3** | `S03` | `STEP-U11`: Train `Seed 0` `original_s0` + `6` site golds (`site-A..F`, `~11–15 GPU hrs`). | Assist `site-D..F` if split; prepare `calibrate_style_siteA_val.py` (`Rule 2` assertions). | Weekly telemetry brief (`TU17`). |
| **W4** | `S03–S04` | `STEP-U12` assist; `STEP-U15`: Train `Seed 0` class (`HC05, HC01`) & sample golds (`3` models). | `STEP-U12`–`U13`: Site-A-val style calibration + 6-site `H3a` probe -> **`STEP-U14` (`GATE1`)**. | **`GATE1` Co-Sign (`STEP-U14`) — Freeze `study_opg.yaml` (`Rule 1`)!** |
| **W5** | `S04–S05` | `STEP-U18` (Part 1): Train **`Seed 1`** `original` + `site-A..E` golds (`6` models on Anik T4). | `STEP-U16`–`U17`: Run full `Seed 0` `134`-row unlearning + `MIA` + `Relearn` + `H4`/`H5`/`Suppress` audit; start **`Seed 2`** golds. | Review `Seed 0` full results & `H4` `proj_head: true` diagnostic (`DEC-U08`). |
| **W6** | `S05` | `STEP-U18` (Part 2): Finish **`Seed 1`** remaining `4` golds (`~15–22 hrs` total); run `Seed 1` unlearn (`STEP-U19`). | `STEP-U18` (Part 2): Finish **`Seed 2`** `10` models (`~15–22 hrs` total); run `Seed 2` unlearn (`STEP-U19`). | Confirm `30/30` base checkpoints backed up to Tier-3 vault. |
| **W7** | `S05` | Verify `all_30_base_models_manifest.json` (`s0 != s1 != s2` SHA-256 check). | Merge 3-seed `results.jsonl` (`402` rows) + run unmodified `scripts/summarise.py` (`Rule 4`) -> `reports_tracked/opg_yolo11s/`. | **`GATE2` Review (`STEP-U20`) — Lock Q1 Journal (`DEC-U12`) & `S06` Scope!** |
| **W8** | `S06` | `STEP-U23` (Part 1): Launch `YOLOv8s` second-architecture OPG base/gold runs. | `STEP-U21`–`U22`: Implement & unit-test `unlearn/gslora.py` (`>=16` `pytest`), run 3-seed OPG `GS-LoRA` (`27` blocks). | Review `GS-LoRA` vs `EAU` head-to-head results. |
| **W9** | `S06` | `STEP-U24`: Build `PASCAL VOC` co-occurrence benchmark + run `VOC` 3-seed trainings. | Finish `YOLOv8s` & `VOC` unlearning + optional `8–16` shadow `LiRA` (`1` site + `1` class, `STEP-U25`). | **`GATE3` Sign-Off (`STEP-U25`) — Freeze All GPU Data Collection!** |
| **W10** | `S07` | Verify runtime `Speedup` math & co-author `FIG-U01` + `FIG-U06` (`CC-BY-4.0` overlays). | `STEP-U26`–`U27`: Run `Friedman + Nemenyi CD`, generate `TAB-U01`–`U07` & `FIG-U02..05, 07, 08`. | Inspect all `7` Tables & `8` Vector Figures. |
| **W11** | `S07` | `STEP-U28`: Execute **`GATE4` Clean-Room Reproduction (`R4`)**; draft Manuscript §3–§4 & `CLAIM-2024`. | Draft Manuscript Abstract, §1–§2, §5–§6, Supplement & `claim_traceability.csv`. | Full Manuscript Draft submitted to Supervisors for scholarly editing. |
| **W12** | `S07` | Apply supervisor revisions, run `audit_manuscript_numbers.py` (`0` diffs), tag `v1.0.0-q1-submission`. | Finalize Cover Letter, Highlights, `CRediT` (`DEC-U15`), Repro Checklist & Portal Proof. | **`GATE5` Final Sign-Off (`STEP-U30`) & Q1 Journal Submission!** |

---

## Appendix `BP-E`: Pre-Built Q1 Peer-Review Rebuttal Defense Matrix (`12` Reviewer Critiques Neutralized by Design)

| # | Anticipated Q1 Reviewer Critique (*MedIA / IEEE TMI / PR*) | How Our Experimental Architecture Neutralizes It Upfront | Exact Manuscript Asset |
| :---: | :--- | :--- | :--- |
| `1` | *"Why not just retrain from scratch? YOLO11s is small."* | Quantifies `10x`–`30x` wall-clock `Speedup` per request **and** motivates real multi-hospital consortia where `N` sequential revocations (`GDPR`, `CC-BY-NC-SA` withdrawal `Site B`, corrupted clinic `Site F`) make repeated full retraining unsustainable (`OS §1.3`). | `§1.3`, `TAB-U03` (`Speedup`) |
| `2` | *"Baselines (`SCRUB`, `SalUn`, `NegGrad+`) are from 2023/early-2024 classification."* | Includes CVPR-2024 **`GS-LoRA`** adapted directly to YOLO `Conv2d` layers (`STEP-U21`–`U22`) under identical `5`-epoch step budget, plus domain-specific `bn_recal` and `suppress`. | `TAB-U03`, `FIG-U07` |
| `3` | *"Did you tune `EAU` hyperparameters on the test set?"* | Cryptographic pre-registration (`Rule 1` `gate1_config_freeze.json`), `StyleBank` tuned strictly once on `Site A val (214 OPGs)` (`Rule 2`), and zero retuning when transferring to `YOLOv8s` and `PASCAL VOC`! | `§4.4`, `00_Protocol/` |
| `4` | *"Why doesn't `F` drop to `0.0` on site unlearning?"* | Explains clearly that retained clinics (`Sites A..E`) share pathology (`Caries`, `Periapical`); a gold model trained without `Site B` still generalizes to `Site B` (`F_gold > 0`)! True unlearning means **`F ≈ F_gold` (`|dF| <= 0.03`)**, whereas `eau@target_background` proves forcing `F -> 0` destroys generalisation. | `§5.1`, `TAB-U04`, `FIG-U04` |
| `5` | *"Couldn't you just mask out the forgotten class logit at inference (`bias = -50`)?"* | Tested explicitly via superficial head-surgery control **`Suppress`** (alongside **`H5`** sample-level non-inferiority vs `finetune`): `Suppress` gets `Fc = 0` in `0`s, yet fails `MIA` / `KL_forget` and rebounds immediately under fine-tuning (`FIG-U05`). | `TAB-U05`, `TAB-U06`, `FIG-U05` |
| `6` | *"Average ROC `AUC` is weak for membership inference (Carlini et al., 2022)."* | Reports difficulty-calibrated `loss_gold - loss_model` at **`tpr@1%` and `tpr@5%`** across all `9` requests + `8–16` shadow-detector `LiRA` check on `1` site + `1` class request (`STEP-U25`). | `TAB-U03`, `TAB-U06`, `TU11` |
| `7` | *"What happens under benign fine-tuning / relearning attacks (Łucki et al., 2024; Lethe, 2026)?"* | Pre-registered **`H4` 3-epoch relearning audit** (`relearn` `[ep0..ep3]` relative to relearned gold) reported transparently (`Rule 4`) alongside the `STEP-U17` `proj_head: true` / depth Pareto analysis! | `§5.4`, `TAB-U06`, `FIG-U05` |
| `8` | *"Dental panoramic X-rays have fixed anatomy; does this work on natural RGB scenes?"* | Validated unchanged across `3` seeds on **`PASCAL VOC 2007+2012`** high-co-occurrence indoor scenes (`person + chair + bottle + diningtable`, `STEP-U24`). | `TAB-U07`, `FIG-U08` |
| `9` | *"Is `EAU` tied to `YOLO11`'s `C2PSA` attention neck?"* | Repeated unchanged on **`YOLOv8s`** (`C2f` pure convolutional neck, `STEP-U23`). | `TAB-U07`, `FIG-U08` |
| `10` | *"Single-pathology hospitals (`Site D`, `Site F`) create false negatives when pooled!"* | Solved mathematically via `_MaskedBCE` during base training (`OS §4.5`) and **per-image median forget-channel distillation (`DP5`)** during unlearning (`TAB-U02`). | `§3.2`, `§3.4`, `TAB-U02` |
| `11` | *"Are improvements statistically significant across heterogeneous request sizes?"* | Dual statistical framework: `B = 1,000` patient-`GroupID`-clustered paired bootstrap CIs (`evaluate.py`) + Demšar (2006) `27`-block **`Friedman + Nemenyi CD`** & Holm-corrected Wilcoxon tests (`STEP-U26`). | `TAB-U03`–`U05`, `FIG-U07` |
| `12` | *"What happens when the forgotten hospital is the majority of training data (`>50%`)?"* | Naturally stress-tested by **`site-D` (`|D_f| = 2,707 = 53.0%` of train!)**, analyzed both inside global metrics and as an explicit scaling regime in `TAB-U04`. | `§4.1`, `TAB-U04`, `§6` |

---

## Appendix `BP-F`: Troubleshooting & Emergency Operational Recovery Playbook

1. **`CUDA out of memory` at `imgsz=1280, batch=8` during `STEP-U09`:** Enable `amp=True` uniformly in `train.py` (`Playbook A`, `DEC-U02`), verify `VRAM < 9.5 GB`, log `DEV-0002` before `GATE0`, and never mix `amp=False` `original` with `amp=True` `gold`.
2. **Kaggle `12h` session killed at Epoch `84/100` of a gold model:** Delete that single unfinished `<workdir>/seed<k>/<rid>/gold/` folder (do **not** resume from half-written `last.pt` if optimizer state may be truncated; restarting a single `1.5-hr` model cleanly guarantees identical LR schedule), while keeping completed sibling `seed<k>/<other_rid>/gold/{model.pt, train_info.json}` folders intact.
3. **`WinError 1314` on Windows local machine:** Already solved permanently via `_link_file` in `odunlearn/odunlearn/data.py` (`DEV-0001`). Never revert `_link_file` back to bare `os.symlink`.
4. **`validate_eau_repo.py` flags `RULE 1 VIOLATION`:** Run `git diff odunlearn/configs/study_opg.yaml` and `git checkout -- odunlearn/configs/study_opg.yaml` immediately. Additive experiments (`gslora`, `yolov8s`, `voc`, `durability_diag`) must live in **separate** `.yaml` files!
5. **`validate_eau_repo.py` flags `RULE 4 VIOLATION`:** Run `git checkout -- odunlearn/odunlearn/stats.py` immediately. Extra Q1 statistics (`Friedman + Nemenyi`) must live strictly in `scripts_opg/run_friedman_nemenyi.py`.
6. **`check_git_custody.py` flags a `.jpg`, `.pt`, `.pkl`, or `.zip` file:** Run `git reset` immediately, inspect `.gitignore`, move heavy artifacts under `data/` or `runs/*/models/`, and re-verify `GIT CUSTODY CHECK = PASS`.
7. **Duplicate `(seed, request, method)` key detected in `results.jsonl`:** Run `scripts_opg/merge_and_audit_results.py --dedupe-verify` against `compute_ledger.csv` checkpoint hashes to retain strictly the verified run.
8. **`NaN` in `auc_gold_cal` on a tiny class/site subset:** Verify both `members` (`|D_f| >= 1`) and `nonmembers` (`>= 1`) are non-empty in `real_requests_audit.json` (already verified `>= 47` across all `9` OPG requests!).
9. **Broken `file:///` Markdown link flagged by `validate_eau_repo.py`:** Fix path casing/slashes (forward slashes `/` required inside `file:///E:/OPG_Unlearning/...`) and re-run `validate_eau_repo.py`.
10. **Accidental edit inside `e:\Thesis Phase 1\`:** Run `git -C "e:\Thesis Phase 1" status` and restore immediately (`git -C "e:\Thesis Phase 1" checkout -- .`).
