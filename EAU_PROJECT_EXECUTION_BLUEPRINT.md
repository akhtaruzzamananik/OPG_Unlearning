# EAU PROJECT EXECUTION BLUEPRINT

## Cover page

**Approved project title:** Entanglement-Aware Unlearning for Dense Detectors (`EAU`) — Multi-Institutional Site, Class, and Sample Removal on Panoramic Dental Radiographs and Co-Occurring Natural-Scene Benchmarks.

| Field | Value |
| :--- | :--- |
| **Document** | [`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md) (`DOC-EAU-PEB-001`) |
| **Type** | Sequential `12`-stage, `42`-step, `6`-gate Q1 research execution manual (`20` operational fields per step) |
| **Version / date** | `v2.0.0` / `2026-11-27` |
| **Execution status** | Stage `S01` (`STEP-U01`–`STEP-U06`) & `STEP-U07`–`STEP-U08` **COMPLETED**; `STEP-U09`–`STEP-U42` **NOT STARTED**; all `6` gates (`GATE0`–`GATE5`) **NOT ASSESSED** |
| **Governing constitution** | [`EAU_RESEARCH_OPERATING_SYSTEM.md`](file:///E:/OPG_Unlearning/EAU_RESEARCH_OPERATING_SYSTEM.md) (`DOC-EAU-ROS-001 v2.0.0`) |
| **Primary scientific authority** | [`00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf) (`2026-11-23`, 11 pages, `@Faiza Feroz`) — **strict zero-scope-creep adherence enforced** |
| **Research leads** | **Akhtaruzzaman Anik** (`232-15-252` — Data Custody, Manifest, Harmonisation Check, Original/Gold Training, Compute Scheduling & Run Registry) & **Mahajub Al Shabah** (`232-15-900` — Methods & Literature, Systematic Search, `GS-LoRA` Baseline, Ablations, Statistics & First Draft of Methods/Results) |
| **Supervisors** | **Ms Faiza Feroz** (Principal Supervisor, Dept. of CSE, DIU) & **Israt Jahan** (Co-Supervisor, Dept. of CSE, DIU) — sign off class map, Gate 1, Gate 2, pre-writing hypothesis table (`GATE4`), and final submission (`GATE5`) |
| **Workspace isolation** | Active root `E:\OPG_Unlearning\` (`https://github.com/akhtaruzzamananik/OPG_Unlearning.git`); frozen Phase 1 defense repo `e:\Thesis Phase 1\` (`commit 2b97d59`) is 100% read-only |

---

## Version history

| Version | Date | Authors | Change summary | Approval state |
| :--- | :--- | :--- | :--- | :--- |
| `v1.0.0` | `2026-11-27` | A. Anik & M. A. Shabah | Initial `30`-step, `7`-stage execution roadmap embedding verified `STEP-U01`–`U05` custody hashes | Superseded |
| `v1.0.1` | `2026-11-27` | A. Anik & M. A. Shabah | Synchronized CLI commands (`scripts/run_study.py`, `scripts/summarise.py`), `134`/`402` JSONL row counts, `stats.py` rules, `Lethe`/`UOD-Bench`/`DELETE`/`SCU`/`GS-LoRA` seeds, and off-Git `runs/` store | Superseded |
| `v2.0.0` | `2026-11-27` | A. Anik & M. A. Shabah | Full Phase-1-standard Q1 upgrade: decomposed coarse tasks into **`12` stages (`S01`–`S12`) and `42` atomic steps (`STEP-U01`–`STEP-U42`)**, expanded every step to **`20` standalone operational fields** with copy-ready Planning & Implementation prompts, enforced Ms Faiza Feroz's exact 5-phase protocol (`0` unauthorized tasks; supervisor pre-writing hypothesis-table sign-off at `GATE4`), and added `Appendices BP-A`–`BP-F` + Roadmap Validation Self-Review | Authoritative `v2.0.0` baseline; awaiting `GATE0` |

---

## Table of contents

- [How to use this blueprint & strict protocol adherence law](#how-to-use)
- [Master 12-stage, 42-step execution matrix](#master-step-matrix)
- [**Stage `S01` — Workspace Foundation, Canonical Custody & Bundle Engineering (`STEP-U01`–`STEP-U06`)**](#stage-s01)
  - [`STEP-U01` — Isolated workspace initialization, Git guard, and upstream protocol unpack](#step-u01)
  - [`STEP-U02` — Phase 1 custody, split, license, and background-literature migration](#step-u02)
  - [`STEP-U03` — Canonical `7,457`-OPG pixel/label export and `34/34` `harmonise_audit.json` check](#step-u03)
  - [`STEP-U04` — Virtual environment (`ultralytics==8.4.216`), `_link_file` (`DEV-0001`), `12/12` `pytest`, and `9/9` request audit](#step-u04)
  - [`STEP-U05` — Portable `6.014 GB` Private Kaggle archive (`caf2f463...`) and zero-leakage Git audit](#step-u05)
  - [`STEP-U06` — `v2.0.0` Master Operating System, `42`-Step Blueprint, registries, validator, and GitHub remote connection](#step-u06)
- [**Stage `S02` — Weeks 1–2 Systematic Unlearning Literature Search (`STEP-U07`–`STEP-U10`, `Rule 5`)**](#stage-s02)
  - [`STEP-U07` — Author PRISMA-2020 detector & medical unlearning search protocol (`Query-U1`–`U4`)](#step-u07)
  - [`STEP-U08` — Execute multi-database searches, snowball `SEED-01`–`16`, and deduplicate `papers.csv`](#step-u08)
  - [`STEP-U09` — Two-stage screening (`screening.csv`) and `>= 25` structured full-text extraction cards](#step-u09)
  - [`STEP-U10` — Falsifiable `UGAP01`–`UGAP06` gap matrix (`Rule 5`) and `GS-LoRA` COCO-detection specification (`DEC-U09`)](#step-u10)
- [**Stage `S03` — Weeks 1–2 Private Kaggle Setup, Real-OPG Smoke & `GATE0` (`STEP-U11`–`STEP-U13`)**](#stage-s03)
  - [`STEP-U11` — Private Kaggle dataset upload (`opg-canonical-7457`), symlink bridge, and Linux/T4 `pytest` parity](#step-u11)
  - [`STEP-U12` — `2`-epoch `1280px` real-OPG T4 smoke (`amp=False` vs `amp=True` + `1`-ep `EAU`) and lock `DEC-U01`–`U03`](#step-u12)
  - [`STEP-U13` — **`GATE0` Assessment**: Supervisor class-map sign-off, literature review, and smoke readiness](#step-u13)
- [**Stage `S04` — Week 3 Pilot Seed `0` Sites, `Site A val` Calibration, `H3a` & `GATE1` (`STEP-U14`–`STEP-U17`)**](#stage-s04)
  - [`STEP-U14` — Train Seed `0` pooled `original` and `6` site gold detectors (`site-A`..`site-F`)](#step-u14)
  - [`STEP-U15` — Calibrate `StyleBank` strength strictly on `Site A` validation (`214` OPGs, `Rule 2`, `DEC-U06`)](#step-u15)
  - [`STEP-U16` — Execute zero-training `6`-site `probe_style` vs `original` (`H1` & `H3a` evaluation)](#step-u16)
  - [`STEP-U17` — **`GATE1` Assessment**: `H3a` (`4/6` sites) Go/Kill/Reframe sign-off and `gate1_config_freeze.json` (`Rule 1`)](#step-u17)
- [**Stage `S05` — Week 4 Full Seed `0` Execution & `H4` Durability Diagnostics (`STEP-U18`–`STEP-U20`)**](#stage-s05)
  - [`STEP-U18` — Train Seed `0` class (`HC05_Implant`, `HC01_Caries` `negative` mode) and `10%` sample gold detectors](#step-u18)
  - [`STEP-U19` — Execute Seed `0` full `134`-row unlearning, `MIA`, `KL_forget`, `3`-ep `relearn`, and `summarise.py`](#step-u19)
  - [`STEP-U20` — Conditional Seed `0` `H4` durability diagnostic (`proj_head: true` Pareto), `H5`, and `Suppress` audit (`DEC-U08`)](#step-u20)
- [**Stage `S06` — Weeks 5–7 Dual-Account `3`-Seed Main Study & `GATE2` (`STEP-U21`–`STEP-U24`)**](#stage-s06)
  - [`STEP-U21` — Train `Seed 1` `original` and all `9` gold detectors on Anik's Kaggle account](#step-u21)
  - [`STEP-U22` — Train `Seed 2` `original` and all `9` gold detectors on Shabah's Kaggle account + `30/30` `SHA-256` verification](#step-u22)
  - [`STEP-U23` — Execute `Seeds 1 & 2` unlearning (`268` rows), merge `402`-row `3`-seed ledger, and run unmodified `summarise.py` (`Rule 4`)](#step-u23)
  - [`STEP-U24` — **`GATE2` Assessment**: `3`-seed `H1`–`H5` audit, Protocol framing branch, and Q1 venue lock (`DEC-U10`–`U12`)](#step-u24)
- [**Stage `S07` — Week 8 `GS-LoRA` YOLO Adapter Implementation & `3`-Seed Benchmark (`STEP-U25`–`STEP-U26`)**](#stage-s07)
  - [`STEP-U25` — Implement `odunlearn/odunlearn/unlearn/gslora.py` and deterministic CPU `test_gslora.py`](#step-u25)
  - [`STEP-U26` — Execute `3`-seed OPG `GS-LoRA` benchmark (`27` rows -> `429` combined) and sync `opg_with_gslora/`](#step-u26)
- [**Stage `S08` — Weeks 8–9 `YOLOv8s`, `PASCAL VOC` & Optional `LiRA` Generality + `GATE3` (`STEP-U27`–`STEP-U30`)**](#stage-s08)
  - [`STEP-U27` — Verify `YOLOv8s` neck-hook indices and train `3`-seed `YOLOv8s` base/gold detectors (`DEC-U10`)](#step-u27)
  - [`STEP-U28` — Execute `3`-seed `YOLOv8s` zero-retuning unlearning and sync `opg_yolov8s/`](#step-u28)
  - [`STEP-U29` — Build deterministic `5`-class co-occurring `PASCAL VOC` pool (`voc_manifest_audit.json`) and run `3`-seed study (`DEC-U11`)](#step-u29)
  - [`STEP-U30` — Execute optional `1 site + 1 class` shadow `LiRA` (`DEC-U13`) and complete **`GATE3` Assessment**](#step-u30)
- [**Stage `S09` — Week 10 Statistical Synthesis, Error Taxonomy & Automated Figures (`STEP-U31`–`STEP-U34`)**](#stage-s09)
  - [`STEP-U31` — Run `GroupID` `paired_gap_ci` (`B=1,000`) and `N=9` `Friedman + Nemenyi` tests (`run_friedman_nemenyi.py`)](#step-u31)
  - [`STEP-U32` — Generate synchronized `.csv/.md/.tex` publication tables `TAB-U01`–`TAB-U07` (incl. `DP1`–`DP5` `TAB-U02`)](#step-u32)
  - [`STEP-U33` — Conduct systematic radiograph qualitative error audit (`ERR-U1`–`ERR-U6`, `CC-BY-4.0` whitelist)](#step-u33)
  - [`STEP-U34` — Render automated vector figures `FIG-U01`–`FIG-U08.svg` and `figure_license_audit.json`](#step-u34)
- [**Stage `S10` — Week 10 Clean-Room Reproducibility (`R4`) & `GATE4` Pre-Writing Sign-Off (`STEP-U35`–`STEP-U36`)**](#stage-s10)
  - [`STEP-U35` — Author and execute one-command `reproduce_tables_and_figures.{ps1,sh}` (`0`-diff clean-room test)](#step-u35)
  - [`STEP-U36` — **`GATE4` Assessment**: Supervisor hypothesis-table pre-writing sign-off (`Protocol p. 11`) & `DEC-U14` lock](#step-u36)
- [**Stage `S11` — Weeks 11–12 Q1 Manuscript Drafting, Internal Review & Checklists (`STEP-U37`–`STEP-U40`)**](#stage-s11)
  - [`STEP-U37` — Draft Title, Structured Abstract, `§1` Introduction (`3` pillars), and `§2` Related Work (`TAB-U01`)](#step-u37)
  - [`STEP-U38` — Draft `§3` `EAU` Formulation (`DP1`–`DP5` `TAB-U02`) and `§4` Multi-Site Experimental Protocol](#step-u38)
  - [`STEP-U39` — Draft `§5` Empirical Results, `§6` Discussion/Limitations, and Electronic Supplement](#step-u39)
  - [`STEP-U40` — Build `claim_traceability.csv`, run `audit_manuscript_numbers.py` (`0` diffs), complete `CLAIM-2024`/Repro checklists, and draft Cover Letter](#step-u40)
- [**Stage `S12` — Week 12 Off-Git Rebuttal Vault & `GATE5` Q1 Submission (`STEP-U41`–`STEP-U42`)**](#stage-s12)
  - [`STEP-U41` — Assemble Tier-3 Off-Git Rebuttal Vault (`Rule 3` restore check) and lock `CRediT` (`DEC-U15`)](#step-u41)
  - [`STEP-U42` — **`GATE5` Assessment**, tag `v1.0.0-q1-submission`, and Q1 journal submission](#step-u42)
- [Appendices `BP-A` through `BP-F`](#appendix-bp-a)
- [Final review — roadmap validation record](#final-review)

---

<a id="how-to-use"></a>
## How to use this blueprint & strict protocol adherence law

1. **Zero Unauthorized Scope Creep (`@Faiza Feroz` Protocol Law):** Every step in this blueprint executes **strictly and exclusively** what Ms Faiza Feroz specified in [`00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf) (`pp. 1–11`). Never execute steps out of sequence, never start `STEP-U08`–`STEP-U42` without explicit human authorization, never edit `odunlearn/odunlearn/stats.py` (`Rule 4`), never edit `odunlearn/configs/study_opg.yaml` after `GATE1` (`STEP-U17`, `Rule 1`), never tune on `test` or `Sites B–F` (`Rule 2`), and never touch `e:\Thesis Phase 1\`.
2. **`20` Mandatory Operational Fields per Step:** Every `STEP-Uxx` provides: *(1)* `Objective`, *(2)* `Why this step exists`, *(3)* `Governing section references`, *(4)* `Prerequisites`, *(5)* `Estimated difficulty, wall-time, and GPU budget (provisional)`, *(6)* `Parallelizable and ownership`, *(7)* `Inputs`, *(8)* `Expected outputs`, *(9)* `Repository/file changes`, *(10)* `Execution procedure`, *(11)* `Planning/review prompt`, *(12)* `Implementation prompt`, *(13)* `Human-only actions and decisions`, *(14)* `Version-control and off-Git custody expectations`, *(15)* `Documentation and registry updates`, *(16)* `Verification checklist`, *(17)* `Common mistakes`, *(18)* `Recovery procedure`, *(19)* `Definition of Done`, and *(20)* `Next step`.
3. **Two-Prompt Execution Discipline:** In any AI-assisted session on `STEP-Uxx`, run the **Planning/review prompt** first to verify prerequisites, hashes, and protocol constraints before running the **Implementation prompt**.

---

<a id="master-step-matrix"></a>
## Master 12-stage, 42-step execution matrix

| Step | Stage | Protocol PDF Phase | Concise Title | Owner | GPU Hrs | Gate | Status (`2026-11-27`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| `STEP-U01` | `S01` | Set-up | Workspace init, Git guard & protocol unpack | Anik | `0.0` | — | **`COMPLETED`** |
| `STEP-U02` | `S01` | Set-up | Phase 1 splits, licenses & metadata migration | Anik | `0.0` | — | **`COMPLETED`** |
| `STEP-U03` | `S01` | Set-up | Canonical `7,457` export & `34/34` `harmonise_audit.json` | Anik | `0.0` | — | **`COMPLETED`** |
| `STEP-U04` | `S01` | Set-up | `.venv` (`8.4.216`), `DEV-0001`, `12/12` `pytest` & `9/9` reqs | Anik | `0.0` | — | **`COMPLETED`** |
| `STEP-U05` | `S01` | Set-up | `6.014 GB` Kaggle zip (`caf2f463...`) & Git guard | Anik | `0.0` | — | **`COMPLETED`** |
| `STEP-U06` | `S01` | Set-up | `v2.0.0` Master Plans, registries, validator & GitHub remote | Joint | `0.0` | — | **`COMPLETED`** |
| `STEP-U07` | `S02` | Wks 1–2 Set-up | PRISMA search protocol (`Query-U1..U4`, `Rule 5`) | Shabah | `0.0` | — | **`COMPLETED`** |
| `STEP-U08` | `S02` | Wks 1–2 Set-up | Multi-DB search, `SEED-01..16` snowball & `papers.csv` | Shabah | `0.0` | — | `NOT STARTED` |
| `STEP-U09` | `S02` | Wks 1–2 Set-up | Two-stage screening (`screening.csv`) & `>=25` cards | Shabah & Anik | `0.0` | — | `NOT STARTED` |
| `STEP-U10` | `S02` | Wks 1–2 Set-up | `UGAP01..06` synthesis & `GS-LoRA` COCO spec (`DEC-U09`) | Shabah | `0.0` | — | `NOT STARTED` |
| `STEP-U11` | `S03` | Wks 1–2 Set-up | Private Kaggle upload, symlink bridge & T4 `pytest` | Anik | `0.2` | — | `NOT STARTED` |
| `STEP-U12` | `S03` | Wks 1–2 Set-up | `2`-ep `1280px` real-OPG T4 smoke & `DEC-U01..U03` lock | Anik | `0.6` | — | `NOT STARTED` |
| `STEP-U13` | `S03` | Wks 1–2 Set-up | **`GATE0` Supervisor Class-Map, Lit & Smoke Sign-Off** | All | `0.0` | **`GATE0`** | `NOT STARTED` |
| `STEP-U14` | `S04` | Wk 3 Pilot | Seed `0` `original` + `6` site golds (`site-A..F`) | Anik | `12–16` | — | `NOT STARTED` |
| `STEP-U15` | `S04` | Wk 3 Pilot | `StyleBank` calibration on `Site A val` (`214` OPGs, `Rule 2`) | Shabah | `0.4` | — | `NOT STARTED` |
| `STEP-U16` | `S04` | Wk 3 Pilot | Zero-training `6`-site `probe_style` (`H1` & `H3a`) | Shabah | `0.4` | — | `NOT STARTED` |
| `STEP-U17` | `S04` | Wk 3 Gate 1 | **`GATE1` (`H3a: 4/6`) Sign-Off & `gate1_config_freeze.json`** | Supervisor | `0.0` | **`GATE1`** | `NOT STARTED` |
| `STEP-U18` | `S05` | Wk 4 Main | Seed `0` class (`HC05`, `HC01` `neg`) & sample golds | Anik | `5–7` | — | `NOT STARTED` |
| `STEP-U19` | `S05` | Wk 4 Main | Seed `0` `134`-row unlearn, `MIA`, `KL`, `relearn` & report | Shabah | `2.5` | — | `NOT STARTED` |
| `STEP-U20` | `S05` | Wk 4 Main | Conditional `H4` (`proj_head: true`) / `H5` / `Suppress` diag | Shabah & Anik | `0.8` | — | `NOT STARTED` |
| `STEP-U21` | `S06` | Wks 5–6 Main | `Seed 1` `10` base/gold models (Anik Kaggle) | Anik | `16–24` | — | `NOT STARTED` |
| `STEP-U22` | `S06` | Wks 5–6 Main | `Seed 2` `10` base/gold models (Shabah) + `30/30` hash audit | Shabah & Anik | `16–24` | — | `NOT STARTED` |
| `STEP-U23` | `S06` | Wk 7 Main | `Seeds 1 & 2` unlearn (`402` rows) & `summarise.py` (`Rule 4`) | Shabah | `5.0` | — | `NOT STARTED` |
| `STEP-U24` | `S06` | Wk 7 Gate 2 | **`GATE2` (`H1–H3: framing`) Sign-Off & Venue Lock** | Supervisors | `0.0` | **`GATE2`** | `NOT STARTED` |
| `STEP-U25` | `S07` | Wk 8 Generality | Implement `unlearn/gslora.py` & CPU `test_gslora.py` | Shabah | `0.0` | — | `NOT STARTED` |
| `STEP-U26` | `S07` | Wk 8 Generality | `3`-seed OPG `GS-LoRA` (`27` rows -> `429`) & report | Shabah | `3.0` | — | `NOT STARTED` |
| `STEP-U27` | `S08` | Wks 8–9 Gen. | `YOLOv8s` layer check & `3`-seed base/gold trainings | Anik | `18–36` | — | `NOT STARTED` |
| `STEP-U28` | `S08` | Wks 8–9 Gen. | `3`-seed `YOLOv8s` unlearning & `opg_yolov8s/` sync | Anik & Shabah | `4.0` | — | `NOT STARTED` |
| `STEP-U29` | `S08` | Wks 8–9 Gen. | `5`-class `PASCAL VOC` pool & `3`-seed study (`DEC-U11`) | Anik & Shabah | `8.0` | — | `NOT STARTED` |
| `STEP-U30` | `S08` | Wk 9 Gate 3 | Optional `1 site + 1 class` `LiRA` (`DEC-U13`) & **`GATE3`** | Shabah & Anik | `0–9` | **`GATE3`** | `NOT STARTED` |
| `STEP-U31` | `S09` | Wk 10 Write-up | `GroupID` `paired_gap_ci` + `N=9` `Friedman + Nemenyi` | Shabah | `0.0` | — | `NOT STARTED` |
| `STEP-U32` | `S09` | Wk 10 Write-up | Automated `.csv/.md/.tex` `TAB-U01`–`TAB-U07` | Shabah | `0.0` | — | `NOT STARTED` |
| `STEP-U33` | `S09` | Wk 10 Write-up | Qualitative radiograph error audit (`ERR-U1..U6`, `CC-BY`) | Shabah & Anik | `0.0` | — | `NOT STARTED` |
| `STEP-U34` | `S09` | Wk 10 Write-up | Automated vector `FIG-U01`–`FIG-U08.svg` & license audit | Anik | `0.0` | — | `NOT STARTED` |
| `STEP-U35` | `S10` | Wk 10 Pre-Write | One-command `reproduce_tables_and_figures` (`0`-diff `R4`) | Anik | `0.0` | — | `NOT STARTED` |
| `STEP-U36` | `S10` | Wk 10 Gate 4 | **`GATE4` Supervisor Hypothesis-Table Pre-Writing Sign-Off** | Supervisors | `0.0` | **`GATE4`** | `NOT STARTED` |
| `STEP-U37` | `S11` | Wk 11 Write-up | Draft Title, Abstract, `§1` (`3` pillars) & `§2` (`TAB-U01`) | Joint | `0.0` | — | `NOT STARTED` |
| `STEP-U38` | `S11` | Wk 11 Write-up | Draft `§3` `EAU` (`DP1..DP5`) & `§4` Experimental Setup | Shabah & Anik | `0.0` | — | `NOT STARTED` |
| `STEP-U39` | `S11` | Wks 11–12 Write | Draft `§5` Results, `§6` Discussion/Limits & Supplement | Shabah & Anik | `0.0` | — | `NOT STARTED` |
| `STEP-U40` | `S11` | Wk 12 Review | `claim_traceability.csv`, `0`-diff audit & `CLAIM-2024` | Joint | `0.0` | — | `NOT STARTED` |
| `STEP-U41` | `S12` | Wk 12 Vault | Tier-3 Off-Git Rebuttal Vault (`Rule 3`) & `DEC-U15` lock | Joint | `0.0` | — | `NOT STARTED` |
| `STEP-U42` | `S12` | Wk 12 Submit | **`GATE5` Final Supervisor Approval, Tag & Q1 Submit** | All Authors | `0.0` | **`GATE5`** | `NOT STARTED` |

---

<a id="stage-s01"></a>
# Stage `S01` — Workspace Foundation, Canonical Custody & Bundle Engineering (`STEP-U01`–`STEP-U06`, `COMPLETED`)

---

<a id="step-u01"></a>
## STEP-U01 — Isolated workspace initialization, Git guard, and upstream protocol unpack

**Objective:** Create the clean standalone repository `E:\OPG_Unlearning\`, configure `.gitignore` and `.gitattributes` to block all pixels, weights, pickles, archives, and `runs/` artifacts, and preserve Ms Faiza Feroz's 11-page Protocol PDF plus `odunlearn_original_snapshot.zip` inside `00_Protocol/` while unpacking `odunlearn/`.

**Why this step exists:** Establishes physical dual-workspace isolation (`OS §2.4`) so the defended B.Sc. repository `e:\Thesis Phase 1\` (`commit 2b97d59`) can never be mutated, while securing an immutable byte-for-byte upstream reference (`odunlearn_original_snapshot.zip`) for `Rule 4` (`stats.py`) verification.

**Governing section references:** `OS §1.1`, `OS §2.1`–`2.4`, `OS §11.1`; `Protocol PDF pp. 8, 11`.

**Prerequisites:** None (`Initial step`).

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low | `20 min` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Sequential foundation | **Akhtaruzzaman Anik** (`COMPLETED`).

**Inputs:** Upstream `Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf` (`2026-11-23`) and `odunlearn.zip`.

**Expected outputs:** `E:\OPG_Unlearning\{00_Protocol, 01_Project_Management, 02_Literature, 03_Data_Custody, 04_Analysis_Figures, 05_Paper_Writing, data, odunlearn, runs, scripts_opg}`, `.gitignore`, `.gitattributes`, `00_Protocol/odunlearn_original_snapshot.zip`.

**Repository/file changes:** Initialized Git repository on `main`; created directory skeleton, `.gitignore`, `.gitattributes`, and unpacked `odunlearn/`.

**Execution procedure:**
1. Create `E:\OPG_Unlearning\` and its canonical directory tree (`OS §2.1`), verifying `git init -b main` operates strictly inside `E:\OPG_Unlearning\`.
2. Copy the 11-page Protocol PDF and `odunlearn_original_snapshot.zip` into `00_Protocol/`, and unpack `odunlearn/` into `E:\OPG_Unlearning\odunlearn\`.
3. Write `.gitignore` blocking `data/`, `runs/`, `odunlearn/runs/`, `odunlearn/toy_data/`, `odunlearn/data/`, `.venv/`, and `*.{pdf,zip,tar,gz,dcm,png,jpg,jpeg,pt,pth,onnx,pkl}`, plus `.gitattributes` enforcing `eol=lf` on text/code files.

**Planning/review prompt:**
> Inspect `E:\OPG_Unlearning\` against `OS §2.1` and `OS §11.1` to confirm complete isolation from `e:\Thesis Phase 1\`, verify `00_Protocol/` holds both upstream reference artifacts, and check `.gitignore` coverage before any data migration.

**Implementation prompt:**
> Initialize the `E:\OPG_Unlearning\` folder hierarchy, `.gitignore`, and `.gitattributes`, archive `odunlearn_original_snapshot.zip` in `00_Protocol/`, unpack `odunlearn/`, and verify `git -C "e:\Thesis Phase 1" status --porcelain` is empty.

**Human-only actions and decisions:** Anik confirmed `E:\OPG_Unlearning\` as active project root while freezing `e:\Thesis Phase 1\`.

**Version-control and off-Git custody expectations:** `odunlearn/` source/configs/tests tracked in Git; `00_Protocol/*.{pdf,zip}` kept in local Tier-2 off-Git custody.

**Documentation and registry updates:** Logged initial workspace creation in `01_Project_Management/dashboard.md`.

**Verification checklist:**
- [x] `00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf` and `00_Protocol/odunlearn_original_snapshot.zip` present on disk.
- [x] `odunlearn/` unpacked with all `15` core modules/scripts/configs intact.
- [x] `git -C "e:\Thesis Phase 1" status --porcelain` returns empty.

**Common mistakes:** Unpacking `odunlearn` inside `e:\Thesis Phase 1\` or forgetting to retain the untouched `.zip` needed to verify `stats.py` parity.

**Recovery procedure:** Re-copy `odunlearn_original_snapshot.zip` from downloads and re-extract cleanly if workspace files are misplaced.

**Definition of Done:** Standalone Git repo initialized with strict ignore rules and intact upstream custody (`COMPLETED`).

**Next step:** [STEP-U02](#step-u02)

---

<a id="step-u02"></a>
## STEP-U02 — Phase 1 custody, split, license, and background-literature migration

**Objective:** Copy frozen Phase 1 class mappings (`classes.csv`), grouped split manifests (`SPLIT0001`–`SPLIT0006`), cohort/release/license metadata, reference preprocessing modules, and background OPG literature records read-only from `e:\Thesis Phase 1\` into `E:\OPG_Unlearning\02_Literature\` and `03_Data_Custody\`.

**Why this step exists:** `Protocol PDF p. 3` mandates reusing the B.Sc. thesis `04_Annotations/classes.csv` (`hash c3f91dfc...`) and `SPLIT0001`–`SPLIT0006` unchanged without re-splitting.

**Governing section references:** `OS §2.2`, `OS §4.1`–`4.2`, `OS §11.3`; `Protocol PDF p. 3`.

**Prerequisites:** `STEP-U01` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low | `15 min` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Sequential | **Akhtaruzzaman Anik** (`COMPLETED`).

**Inputs:** Read-only artifacts from `e:\Thesis Phase 1\{02_Literature, 03_Datasets\splits, 04_Annotations, src\opg_thesis}`.

**Expected outputs:** [`03_Data_Custody/classes.csv`](file:///E:/OPG_Unlearning/03_Data_Custody/classes.csv), `03_Data_Custody/splits/SPLIT0001..0006`, `03_Data_Custody/metadata/{datasets.csv, releases.csv, licenses/}`, `03_Data_Custody/phase1_ref_code/`, and `02_Literature/opg_background_phase1/`.

**Repository/file changes:** Added tracked CSV/Markdown/license/reference-script provenance files under `02_Literature/` and `03_Data_Custody/`.

**Execution procedure:**
1. Copy `classes.csv`, `SPLIT0001`–`SPLIT0006` CSVs, `datasets.csv`, `releases.csv`, `transform_ledger.csv` files, and cohort license texts read-only into `03_Data_Custody/`.
2. Copy Phase 1 literature CSVs and `Phase1_Final_Report.md` into `02_Literature/opg_background_phase1/` (leaving `.pdf`s untracked per `.gitignore`).
3. Verify `SHA-256` of `03_Data_Custody/classes.csv` equals `c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`.

**Planning/review prompt:**
> Check which provenance, split, class-map, and license files from `e:\Thesis Phase 1\` are required by `Protocol PDF p. 3` and `OS §4.1` so `E:\OPG_Unlearning\` is 100% self-contained without copying raw pixels into Git.

**Implementation prompt:**
> Perform a strictly read-only copy of `classes.csv`, `SPLIT0001`–`SPLIT0006`, dataset/license metadata, and Phase 1 literature records into `03_Data_Custody/` and `02_Literature/`, then verify `classes.csv` `SHA-256 == c3f91dfc...` and zero modifications in `e:\Thesis Phase 1\`.

**Human-only actions and decisions:** Verified read-only provenance preservation across both local repositories.

**Version-control and off-Git custody expectations:** Text CSV/MD/license files tracked in Git; `42` migrated `.pdf` files remain off-Git (`*.pdf`).

**Documentation and registry updates:** Updated `01_Project_Management/dashboard.md` (`STEP-U02 = COMPLETED`).

**Verification checklist:**
- [x] `SHA-256(03_Data_Custody/classes.csv) == c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`.
- [x] All `6` split manifests (`SPLIT0001`–`SPLIT0006`) present and byte-identical to Phase 1.
- [x] `git -C "e:\Thesis Phase 1" status --porcelain` returns empty.

**Common mistakes:** Re-generating splits instead of copying frozen `SPLIT0001`–`SPLIT0006`, or staging `.pdf` files into Git.

**Recovery procedure:** Restore `03_Data_Custody/` files directly from read-only `e:\Thesis Phase 1\` and verify `SHA-256` digests.

**Definition of Done:** Self-contained custody metadata and splits verified on disk (`COMPLETED`).

**Next step:** [STEP-U03](#step-u03)

---

<a id="step-u03"></a>
## STEP-U03 — Canonical `7,457`-OPG pixel/label export and `34/34` `harmonise_audit.json` check

**Objective:** Export all `7,457` canonical preprocessed radiographs (`DS0003` watermark-masked & RGB-normalized, `DS0006` tight-autocropped, `DS0002` `27` `reviewed_empty` preserved) into off-Git `data/canonical_opg/`, generate [`03_Data_Custody/opg_manifest.csv`](file:///E:/OPG_Unlearning/03_Data_Custody/opg_manifest.csv), and execute [`scripts_opg/audit_harmonise.py`](file:///E:/OPG_Unlearning/scripts_opg/audit_harmonise.py) to verify every local index in [`odunlearn/configs/harmonise_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/harmonise_opg.yaml) against `classes.csv`.

**Why this step exists:** Directly fulfills `Protocol PDF p. 3` (*"Action before the first run. Verify every local index in `harmonise_opg.yaml` against the frozen class map (`hash c3f91dfc...`). An off-by-one here silently corrupts every result."*).

**Governing section references:** `OS §4.1`–`4.3`, `OS §4.6`; `Protocol PDF pp. 3, 9`.

**Prerequisites:** `STEP-U02` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `35 min` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Sequential | **Akhtaruzzaman Anik** (`COMPLETED`).

**Inputs:** `REL0001`–`REL0006` curated releases, `SPLIT0001`–`SPLIT0006`, `03_Data_Custody/classes.csv`, `odunlearn/configs/harmonise_opg.yaml`.

**Expected outputs:** Off-Git `data/canonical_opg/` (`7,457` images + `7,457` `.txt` labels) + `data/qa_canonical_6site_overlays.jpg`; Git-tracked [`03_Data_Custody/opg_manifest.csv`](file:///E:/OPG_Unlearning/03_Data_Custody/opg_manifest.csv), [`03_Data_Custody/export_summary.json`](file:///E:/OPG_Unlearning/03_Data_Custody/export_summary.json), and [`03_Data_Custody/harmonise_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/harmonise_audit.json).

**Repository/file changes:** Added [`scripts_opg/export_canonical_opg.py`](file:///E:/OPG_Unlearning/scripts_opg/export_canonical_opg.py), [`scripts_opg/audit_harmonise.py`](file:///E:/OPG_Unlearning/scripts_opg/audit_harmonise.py), `opg_manifest.csv`, `export_summary.json`, and `harmonise_audit.json`.

**Execution procedure:**
1. Run `scripts_opg/export_canonical_opg.py` to materialize `7,457` canonical RGB radiographs (`5,106` train, `1,091` val, `1,082` test, `178` external) across `7,451` unique `GroupID`s and write `03_Data_Custody/export_summary.json`.
2. Run `scripts_opg/audit_harmonise.py` comparing all `34` active local class indices across Tracks `A`–`F` in `harmonise_opg.yaml` against `classes.csv` (`c3f91dfc...`), verifying `0` straddling `GroupID`s, `0` missing files, `0` invalid boxes, and `21,167` mapped `HC01`–`HC05` boxes (`41,103` source boxes).
3. Render `data/qa_canonical_6site_overlays.jpg` to visually inspect rescaled/masked bounding boxes across all `6` sites.

**Planning/review prompt:**
> Review `scripts_opg/export_canonical_opg.py` and `odunlearn/configs/harmonise_opg.yaml` against `OS §4.2` and `Protocol PDF p. 3` to ensure `DS0003` watermark masking, `DS0006` autocrop box rescaling, and all `34` local class indices are audited without off-by-one errors.

**Implementation prompt:**
> Run `export_canonical_opg.py` and `audit_harmonise.py`, verify `03_Data_Custody/harmonise_audit.json` reports `status: "PASS"`, `verified_class_indices: "34/34"`, `total_canonical_images: 7457`, and `leakage_straddling_groups: 0`, and generate the 6-site QA overlay sheet.

**Human-only actions and decisions:** Anik visually inspected `data/qa_canonical_6site_overlays.jpg` confirming tight post-hygiene box alignment on `Sites A`–`F` (ready for Supervisor class-map sign-off at `GATE0`).

**Version-control and off-Git custody expectations:** `export_summary.json`, `harmonise_audit.json`, and `opg_manifest.csv` tracked in Git; `data/canonical_opg/` (`6.01 GB`) strictly off-Git.

**Documentation and registry updates:** Updated `01_Project_Management/dashboard.md` (`STEP-U03 = COMPLETED — PASS`).

**Verification checklist:**
- [x] `harmonise_audit.json` confirms `status == "PASS"` and `verified_class_indices == "34/34"`.
- [x] `7,457` canonical images across `7,451` `GroupID`s (`0` cross-split leaks, `0` invalid boxes).
- [x] `21,167` pooled boxes (`HC02=7,890, HC01=7,703, HC04=2,302, HC03=2,266, HC05=1,006`).

**Common mistakes:** Exporting raw uncropped `DS0006` (`66.2%` black border) or leaving `DS0003` `v60.png` as 4-channel RGBA.

**Recovery procedure:** Delete `data/canonical_opg/` and re-run deterministic `scripts_opg/export_canonical_opg.py` + `audit_harmonise.py`.

**Definition of Done:** `34/34` class indices and `7,457` canonical OPGs verified leak-free (`COMPLETED`).

**Next step:** [STEP-U04](#step-u04)

---

<a id="step-u04"></a>
## STEP-U04 — Virtual environment (`ultralytics==8.4.216`), `_link_file` (`DEV-0001`), `12/12` `pytest`, and `9/9` request audit

**Objective:** Provision `E:\OPG_Unlearning\.venv\` with exact `ultralytics==8.4.216`, apply the non-semantic Windows link fallback `_link_file` (`DEV-0001` / `DEC-U04`) in [`odunlearn/odunlearn/data.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/data.py), pass all `12/12` unit tests plus synthetic smoke, and audit all `9` real OPG unlearning requests in [`03_Data_Custody/real_requests_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/real_requests_audit.json).

**Why this step exists:** `Protocol PDF pp. 8–9` pins `ultralytics==8.4.216` (`8.3.253` thesis weights not reused) and requires verifying all `12` unit tests and real request splits before any GPU run.

**Governing section references:** `OS §1.2` (`PF11`, `PF15`, `PF27`), `OS §4.4`; `Protocol PDF pp. 4, 8–9`.

**Prerequisites:** `STEP-U03` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `30 min` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Sequential | **Akhtaruzzaman Anik** (`COMPLETED`).

**Inputs:** `odunlearn/requirements.txt`, `odunlearn/tests/test_core.py`, `odunlearn/configs/study_opg.yaml`, `03_Data_Custody/opg_manifest.csv`.

**Expected outputs:** Local `.venv/` (`ultralytics==8.4.216`), logged [`00_Protocol/deviation_log.md`](file:///E:/OPG_Unlearning/00_Protocol/deviation_log.md) (`DEV-0001`), [`scripts_opg/verify_real_requests.py`](file:///E:/OPG_Unlearning/scripts_opg/verify_real_requests.py), and [`03_Data_Custody/real_requests_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/real_requests_audit.json).

**Repository/file changes:** Updated `odunlearn/odunlearn/data.py` (`_link_file`), added `00_Protocol/deviation_log.md`, `scripts_opg/verify_real_requests.py`, and `03_Data_Custody/real_requests_audit.json`.

**Execution procedure:**
1. Create `.venv`, install `odunlearn/requirements.txt` + `pytest`, and assert `ultralytics.__version__ == "8.4.216"`.
2. Implement `_link_file(src, dst)` (`os.symlink` -> `os.link` -> `shutil.copy2`) in `odunlearn/odunlearn/data.py` to resolve Windows non-admin `WinError 1314` without altering Linux/Kaggle symlink behavior, and document `DEV-0001` in `00_Protocol/deviation_log.md`.
3. Execute `Push-Location odunlearn; ..\.venv\Scripts\pytest.exe -v tests; Pop-Location` (`12 passed`) and run `scripts_opg/verify_real_requests.py` to audit exact denominators for all `9` real requests (`site-A..F`, `class-HC05_Implant`, `class-HC01_Caries`, `sample-0.1-s0`).

**Planning/review prompt:**
> Inspect `odunlearn/requirements.txt`, `odunlearn/odunlearn/data.py`, and `odunlearn/tests/test_core.py` to confirm exact `ultralytics==8.4.216` compatibility on Windows and design `verify_real_requests.py` to audit all `9` request splits against `Protocol PDF p. 4`.

**Implementation prompt:**
> Provision `.venv` with `ultralytics==8.4.216`, apply `_link_file` in `data.py` with `DEV-0001` logged in `00_Protocol/deviation_log.md`, run `pytest -v tests` from `odunlearn/`, and generate `03_Data_Custody/real_requests_audit.json`.

**Human-only actions and decisions:** Locked `DEC-U04` (`Opt B: _link_file fallback`) in `01_Project_Management/decisions.csv`.

**Version-control and off-Git custody expectations:** `data.py`, `deviation_log.md`, `verify_real_requests.py`, and `real_requests_audit.json` tracked in Git; `.venv/` and `odunlearn/runs/smoke/` off-Git.

**Documentation and registry updates:** Logged `DEV-0001`; locked `DEC-U04`; updated `dashboard.md`.

**Verification checklist:**
- [x] `ultralytics.__version__ == "8.4.216"` in `.venv`.
- [x] `12/12` `pytest` unit tests pass (`0` failures).
- [x] `real_requests_audit.json` verifies all `9` requests (`site-A..F` excluding site val from `gold_val`; canonical label audit verifies `918/1,549 = 59.26%` harmonised `HC02`–`HC05` co-occurrence on `HC01_Caries` train OPGs).

**Common mistakes:** Running `pytest` from outside `odunlearn/` (breaking relative `configs/` test paths) or installing a newer Ultralytics version.

**Recovery procedure:** Recreate `.venv` with `pip install ultralytics==8.4.216` and re-run `pytest` from `E:\OPG_Unlearning\odunlearn`.

**Definition of Done:** Codebase tested `12/12` green and all `9` real request denominators verified (`COMPLETED`).

**Next step:** [STEP-U05](#step-u05)

---

<a id="step-u05"></a>
## STEP-U05 — Portable `6.014 GB` Private Kaggle archive (`caf2f463...`) and zero-leakage Git audit

**Objective:** Package all `7,457` canonical images, `7,457` `.txt` labels, and a portable relative-path `opg_manifest.csv` into off-Git `data/odunlearn_opg_canonical_7457.zip` (`6.014 GB`), record its `SHA-256` in [`03_Data_Custody/kaggle_bundle_manifest.json`](file:///E:/OPG_Unlearning/03_Data_Custody/kaggle_bundle_manifest.json), and verify zero forbidden files in Git via [`scripts_opg/check_git_custody.py`](file:///E:/OPG_Unlearning/scripts_opg/check_git_custody.py).

**Why this step exists:** Guarantees bit-identical dataset mounting across Anik's and Shabah's Private Kaggle accounts without `14,916`-file browser upload timeouts while enforcing `CC-BY-NC-SA` Git exclusion.

**Governing section references:** `OS §1.6` (`DEC-U05`), `OS §11.1`–`11.3`, `OS §13.1`.

**Prerequisites:** `STEP-U04` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low | `25 min` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Sequential | **Akhtaruzzaman Anik** (`COMPLETED`).

**Inputs:** Off-Git `data/canonical_opg/` and `03_Data_Custody/opg_manifest.csv`.

**Expected outputs:** Off-Git `data/odunlearn_opg_canonical_7457.zip` (`6,457,111,149` bytes, `SHA-256: caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194`); Git-tracked [`scripts_opg/build_kaggle_bundle.py`](file:///E:/OPG_Unlearning/scripts_opg/build_kaggle_bundle.py), [`scripts_opg/check_git_custody.py`](file:///E:/OPG_Unlearning/scripts_opg/check_git_custody.py), and [`03_Data_Custody/kaggle_bundle_manifest.json`](file:///E:/OPG_Unlearning/03_Data_Custody/kaggle_bundle_manifest.json).

**Repository/file changes:** Added `build_kaggle_bundle.py`, `check_git_custody.py`, and `kaggle_bundle_manifest.json`.

**Execution procedure:**
1. Run `scripts_opg/build_kaggle_bundle.py` to write `14,916` entries (`7,457` images + `7,457` labels + root `opg_manifest.csv` using portable `canonical_opg/...` relative paths + `harmonise_opg.yaml`) into `data/odunlearn_opg_canonical_7457.zip` and compute its `SHA-256`.
2. Run `scripts_opg/check_git_custody.py` asserting `tracked_forbidden_count == 0` and `unignored_untracked_forbidden_count == 0`.

**Planning/review prompt:**
> Verify how `odunlearn/odunlearn/data.py:load_manifest` resolves relative paths relative to `manifest_csv.parent` so the root `opg_manifest.csv` inside `odunlearn_opg_canonical_7457.zip` works identically on Linux Kaggle containers via symlink.

**Implementation prompt:**
> Execute `scripts_opg/build_kaggle_bundle.py` to produce `data/odunlearn_opg_canonical_7457.zip` and `03_Data_Custody/kaggle_bundle_manifest.json`, then run `scripts_opg/check_git_custody.py` to verify zero pixel/zip/checkpoint leakage into Git.

**Human-only actions and decisions:** Locked `DEC-U05` (`Opt B: Single portable 6.014 GB zip`).

**Version-control and off-Git custody expectations:** `kaggle_bundle_manifest.json` and scripts tracked in Git; `data/odunlearn_opg_canonical_7457.zip` strictly off-Git.

**Documentation and registry updates:** Locked `DEC-U05` in `decisions.csv`; updated `dashboard.md` (`R1` achieved).

**Verification checklist:**
- [x] `kaggle_bundle_manifest.json` records `14,916` zip members (images, labels, `opg_manifest.csv`, `harmonise_opg.yaml`) and `SHA-256 == caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194`.
- [x] Zero Windows `E:\` drive paths inside archived `opg_manifest.csv`.
- [x] `check_git_custody.py` exits `0` (`GIT CUSTODY AUDIT = PASS`).

**Common mistakes:** Embedding `E:\OPG_Unlearning\...` Windows paths inside the zip's `opg_manifest.csv`.

**Recovery procedure:** Re-run `scripts_opg/build_kaggle_bundle.py` and re-verify `kaggle_bundle_manifest.json`.

**Definition of Done:** Portable Private Kaggle bundle built, hashed, and Git-guarded (`COMPLETED`).

**Next step:** [STEP-U06](#step-u06)

---

<a id="step-u06"></a>
## STEP-U06 — `v2.0.0` Master Operating System, `42`-Step Blueprint, registries, validator, and GitHub remote connection

**Objective:** Author and synchronize the `v2.0.0` Q1 governance suite ([`EAU_RESEARCH_OPERATING_SYSTEM.md`](file:///E:/OPG_Unlearning/EAU_RESEARCH_OPERATING_SYSTEM.md), [`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md), [`README.md`](file:///E:/OPG_Unlearning/README.md), [`01_Project_Management/`](file:///E:/OPG_Unlearning/01_Project_Management) CSVs/dashboards, and [`scripts_opg/validate_eau_repo.py`](file:///E:/OPG_Unlearning/scripts_opg/validate_eau_repo.py)), connect GitHub remote `origin` (`https://github.com/akhtaruzzamananik/OPG_Unlearning.git`), and verify `100%` repo/custody/test health.

**Why this step exists:** Locks the complete pre-registered `12`-stage, `42`-step operational constitution strictly faithful to Ms Faiza Feroz's 11-page Protocol PDF before any Stage `S02`–`S12` research task begins.

**Governing section references:** `OS §1`–`§14`, `Appendices A`–`F`; `Protocol PDF pp. 1–11`.

**Prerequisites:** `STEP-U05` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** High | `90 min` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Joint governance baseline | **Akhtaruzzaman Anik & Mahajub Al Shabah** (`COMPLETED`).

**Inputs:** `00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`, `odunlearn/` source tree, `03_Data_Custody/*.json`, and Phase 1 structural benchmark (`OPG_RESEARCH_OPERATING_SYSTEM.md`, `OPG_PROJECT_EXECUTION_BLUEPRINT.md` read-only).

**Expected outputs:** `v2.0.0` `EAU_RESEARCH_OPERATING_SYSTEM.md` (`14` chapters + `Appendices A`–`F`), `v2.0.0` `EAU_PROJECT_EXECUTION_BLUEPRINT.md` (`12` stages, `42` `20`-field steps + `Appendices BP-A`–`BP-F`), synced `01_Project_Management/{gates.csv, decisions.csv, risk_register.csv, compute_ledger.csv, dashboard.md, team_roles.md}`, upgraded `scripts_opg/validate_eau_repo.py`, and configured `origin` remote.

**Repository/file changes:** Updated `EAU_RESEARCH_OPERATING_SYSTEM.md`, `EAU_PROJECT_EXECUTION_BLUEPRINT.md`, `README.md`, `00_Protocol/deviation_log.md`, `01_Project_Management/*`, and `scripts_opg/validate_eau_repo.py`.

**Execution procedure:**
1. Audit all `11` pages of Ms Faiza Feroz's Protocol PDF and all `15` `odunlearn` files to ensure `100%` coverage with zero unauthorized experimental additions.
2. Expand `EAU_RESEARCH_OPERATING_SYSTEM.md` (`v2.0.0`) and `EAU_PROJECT_EXECUTION_BLUEPRINT.md` (`v2.0.0`, `42` steps × `20` fields), keeping `STEP-U07`–`STEP-U42` `NOT STARTED` and `GATE0`–`GATE5` `NOT ASSESSED`.
3. Synchronize step/gate references across `README.md` and `01_Project_Management/*`, upgrade `scripts_opg/validate_eau_repo.py` to enforce `42` steps, `20` fields/step, internal `#anchor` links, `file:///` links, and `Rule 4` `stats.py` parity, verify `origin` (`https://github.com/akhtaruzzamananik/OPG_Unlearning.git`), run the full verification battery, and commit cleanly on `main`.

**Planning/review prompt:**
> Cross-check `EAU_RESEARCH_OPERATING_SYSTEM.md`, `EAU_PROJECT_EXECUTION_BLUEPRINT.md`, and `01_Project_Management/*.csv` against `Protocol PDF pp. 1–11` to confirm zero scope creep, exact `stats.py` rules, `42`-step ID consistency, and `0` broken anchors.

**Implementation prompt:**
> Finalize `v2.0.0` updates across both master plans, governance CSVs, `README.md`, and `scripts_opg/validate_eau_repo.py`, run `pytest`, `check_git_custody.py`, and `validate_eau_repo.py`, verify `e:\Thesis Phase 1\` is untouched, and commit on `main`.

**Human-only actions and decisions:** User reviews `v2.0.0` plans and pushes `main` to `https://github.com/akhtaruzzamananik/OPG_Unlearning.git` (`git push -u origin main`) when ready.

**Version-control and off-Git custody expectations:** Only Markdown, Python, YAML, and CSV governance files committed to `main`; `tracked_forbidden_count == 0`.

**Documentation and registry updates:** Synchronized `dashboard.md`, `team_roles.md`, `gates.csv`, `decisions.csv`, and `risk_register.csv` to `v2.0.0` (`42` steps).

**Verification checklist:**
- [x] `EAU_RESEARCH_OPERATING_SYSTEM.md` (`>= 1,400` lines, `14` chapters + `6` appendices) and `EAU_PROJECT_EXECUTION_BLUEPRINT.md` (`>= 2,500` lines, `42` steps × `20` fields) pass `validate_eau_repo.py`.
- [x] `check_git_custody.py` == `PASS` and `pytest -q tests` (`cwd=odunlearn`) == `12 passed`.
- [x] `git remote -v` points to `https://github.com/akhtaruzzamananik/OPG_Unlearning.git` and `e:\Thesis Phase 1\` `git status --porcelain` is empty.

**Common mistakes:** Leaving stale `30`-step IDs inside `gates.csv`/`decisions.csv` or starting Stage `S02` tasks prematurely during planning.

**Recovery procedure:** Fix any reported broken link, field label, or step-ID mismatch flagged by `scripts_opg/validate_eau_repo.py` and re-validate before committing.

**Definition of Done:** `Stage S01` (`STEP-U01`–`STEP-U06`) `100%` complete and validated (`COMPLETED`).

**Next step:** [STEP-U07](#step-u07) *(do NOT execute until authorized by user)*

---

<a id="stage-s02"></a>
# Stage `S02` — Weeks 1–2 Systematic Unlearning Literature Search (`STEP-U07`–`STEP-U10`, `Rule 5`)

---

<a id="step-u07"></a>
## STEP-U07 — Author PRISMA-2020 detector & medical unlearning search protocol (`Query-U1`–`U4`)

**Objective:** Draft and freeze [`02_Literature/unlearning_systematic_search/search_protocol.md`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/search_protocol.md) (`Template TU04`) specifying exact database field strings (`Query-U1`–`U4`), `2019–2026` date bounds, inclusion/exclusion codes (`INC-DET`, `INC-MED`, `INC-METH`, `EXC-*`), `7`-item quality appraisal criteria, and mandatory `SEED-01`–`SEED-16` anchors (`Protocol PDF p. 1`).

**Why this step exists:** `Protocol PDF pp. 1, 11` (`Rule 5`) mandates a systematic literature review in Weeks 1–2 prior to any novelty claim; freezing eligibility criteria *before* querying prevents cherry-picking.

**Governing section references:** `OS §1.2` (`PF03`), `OS §1.5` (`Rule 5`), `OS §3.1`–`3.3`, `OS §14.4` (`TU04`); `Protocol PDF pp. 1, 11`.

**Prerequisites:** `STEP-U06` `COMPLETED` and user authorization to begin Stage `S02`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low | `45 min` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Can run in parallel with `STEP-U11` | **Mahajub Al Shabah** (co-reviewed by Akhtaruzzaman Anik).

**Inputs:** `OS §3.1`–`3.4` and the `5` priority protocol seeds (`GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, `Lethe`).

**Expected outputs:** `02_Literature/unlearning_systematic_search/search_protocol.md` (`>= 120` lines).

**Repository/file changes:** Creates `02_Literature/unlearning_systematic_search/search_protocol.md`; updates `01_Project_Management/dashboard.md`.

**Execution procedure:**
1. Adapt `Query-U1` (object detection/dense spatial unlearning), `Query-U2` (medical/hospital radiograph unlearning), `Query-U3` (`LoRA`/subspace/`BatchNorm` unlearning), and `Query-U4` (`LiRA`/adversarial relearning) into exact Scopus/IEEE Xplore, PubMed, and arXiv query syntax.
2. Specify explicit Stage-1 (title/abstract) and Stage-2 (full-text) eligibility rules, exclusion codes (`EXC-LLM`, `EXC-DIFF`, `EXC-TASK`, `EXC-NONARCH`), and tie-breaking procedure between Shabah and Anik.
3. Embed the `16`-paper seed verification checklist (`SEED-01`–`SEED-16`) and the `7` methodological appraisal dimensions (`OS §3.3`) into `search_protocol.md`.

**Planning/review prompt:**
> Review `OS §3.1`–`3.4` and `Protocol PDF p. 1` to design `02_Literature/unlearning_systematic_search/search_protocol.md` (`TU04`), verifying that `Query-U1`–`U4` retrieve all `5` mandatory protocol seeds (`GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, `Lethe`) without flooding screening with unrelated LLM/diffusion papers.

**Implementation prompt:**
> Create `02_Literature/unlearning_systematic_search/search_protocol.md` containing exact database query strings, date window, `INC-*`/`EXC-*` decision rules, `SEED-01`–`SEED-16` anchors, and `7`-item quality rubric, then run `validate_eau_repo.py` and `check_git_custody.py`.

**Human-only actions and decisions:** Shabah and Anik review and freeze `search_protocol.md` before executing database queries in `STEP-U08`.

**Version-control and off-Git custody expectations:** `search_protocol.md` is Git-tracked.

**Documentation and registry updates:** Mark `STEP-U07 = COMPLETED` in `01_Project_Management/dashboard.md`.

**Verification checklist:**
- [x] `search_protocol.md` exists and contains exact syntax for `Query-U1`–`U4` across Scopus/IEEE, PubMed, and arXiv.
- [x] All `5` `Protocol PDF p. 1` priority works (`GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, `Lethe`) are explicitly listed as mandatory recall checks.
- [x] `validate_eau_repo.py` and `check_git_custody.py` return `PASS`.

**Common mistakes:** Writing vague topic keywords instead of reproducible boolean strings or omitting arXiv (`cs.CV`/`cs.LG`) where `Lethe` (`arXiv:2608.01094`) resides.

**Recovery procedure:** Refine overly broad/narrow boolean operators in `search_protocol.md` with a dated protocol amendment note before starting `STEP-U08`.

**Definition of Done:** Reproducible PRISMA-2020 search protocol frozen and committed.

**Next step:** [STEP-U08](#step-u08)

---

<a id="step-u08"></a>
## STEP-U08 — Execute multi-database searches, snowball `SEED-01`–`16`, and deduplicate `papers.csv`

**Objective:** Execute `Query-U1`–`U4` across Scopus/IEEE Xplore, PubMed, and arXiv plus bidirectional citation snowballing on `SEED-01`–`SEED-16`, record exact UTC timestamps and hit counts in `search_log.md` (`TU05`), and populate deduplicated [`02_Literature/unlearning_systematic_search/papers.csv`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/papers.csv) (`UPAP0001`..`UPAPnnnn`).

**Why this step exists:** Creates the auditable PRISMA-2020 identification & deduplication record required for Q1 Related Work (`§2`) and `Rule 5` verification.

**Governing section references:** `OS §3.1`–`3.3`, `OS §14.4` (`TU05`), `Appendix B`; `Protocol PDF p. 1`.

**Prerequisites:** `STEP-U07` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `2.0 hrs` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Parallelizable with `STEP-U11`–`U12` | **Mahajub Al Shabah**.

**Inputs:** Frozen `search_protocol.md` (`STEP-U07`).

**Expected outputs:** `02_Literature/unlearning_systematic_search/search_log.md` and populated `02_Literature/unlearning_systematic_search/papers.csv` (`0` duplicate DOIs/titles; all `SEED-01`–`SEED-16` present).

**Repository/file changes:** Adds `search_log.md`, `scripts_opg/dedup_literature.py` (optional deterministic helper), and populates `papers.csv`.

**Execution procedure:**
1. Run `Query-U1`–`U4` on Scopus/IEEE Xplore, PubMed, and arXiv; log exact query strings, UTC timestamps, and raw hit counts per query in `search_log.md`.
2. Perform forward and backward citation snowballing on `GS-LoRA` (CVPR'24), `UOD-Bench` (CVPR'26), `DELETE` (CVPR'25), `SCU` (AAAI'26), and `Lethe` (`arXiv:2608.01094`).
3. Normalize DOIs/arXiv IDs and titles (`similarity >= 0.94`), merge preprint-to-published pairs under one canonical `UPAPxxxx` ID, write `papers.csv`, and verify exact PRISMA flow arithmetic (`Raw Hits + Snowball - Duplicates == nrow(papers.csv)`).

**Planning/review prompt:**
> Check `papers.csv` schema in `validate_eau_repo.py` (`11` columns) and design the deterministic deduplication and PRISMA flow-count check for `search_log.md`.

**Implementation prompt:**
> Populate `02_Literature/unlearning_systematic_search/search_log.md` and deduplicated `papers.csv` from the executed database exports and `SEED-01`–`16` snowballing, verifying `0` duplicate entries, `16/16` seed recall, and exact `validate_eau_repo.py` CSV schema compliance.

**Human-only actions and decisions:** Shabah executes institutional Scopus/IEEE Xplore queries and verifies ambiguous preprint-vs-conference merges.

**Version-control and off-Git custody expectations:** `search_log.md` and `papers.csv` tracked in Git; raw `.bib/.ris` scratch exports ignored or cleaned.

**Documentation and registry updates:** Mark `STEP-U08 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [x] `search_log.md` records exact UTC dates, database names, query strings, raw counts, duplicate counts, and unique `nrow(papers.csv)`.
- [x] All `16` mandatory anchors (`SEED-01`–`SEED-16`, especially `GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, `Lethe`) verified present in `papers.csv`.
- [x] `validate_eau_repo.py` and `check_git_custody.py` return `PASS`.

**Common mistakes:** Counting both an arXiv preprint and its CVPR/ICLR proceedings version as two separate studies in PRISMA totals.

**Recovery procedure:** Re-run normalization/merge on `papers.csv` and update PRISMA arithmetic in `search_log.md`.

**Definition of Done:** Deduplicated master candidate bibliography (`papers.csv`) and PRISMA search log verified.

**Next step:** [STEP-U09](#step-u09)

---

<a id="step-u09"></a>
## STEP-U09 — Two-stage screening (`screening.csv`) and `>= 25` structured full-text extraction cards

**Objective:** Complete independent/consensus Stage-1 and Stage-2 screening across `papers.csv` in [`02_Literature/unlearning_systematic_search/screening.csv`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/screening.csv), archive local full-text PDFs in off-Git `papers/`, and write `>= 25` structured extraction & quality-appraisal cards (`summaries/UPAPxxxx_<Author>_<Year>.md`, `TU06`).

**Why this step exists:** Ground-truths every architectural, partial-label, BN, MIA, and relearning comparison in primary full texts rather than secondary abstracts (`OS §3.3`).

**Governing section references:** `OS §3.3`, `OS §14.4` (`TU06`), `OS §14.5`; `Protocol PDF p. 1`.

**Prerequisites:** `STEP-U08` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** High | `4.0 hrs` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Parallelizable with `STEP-U11`–`U12` | **Mahajub Al Shabah** (Reviewer 1 & card author) & **Akhtaruzzaman Anik** (Reviewer 2).

**Inputs:** `papers.csv` (`STEP-U08`) and downloaded full-text PDFs in off-Git `02_Literature/unlearning_systematic_search/papers/`.

**Expected outputs:** Complete `screening.csv` (`1:1` row parity with `papers.csv`) and `>= 25` Markdown extraction cards in `02_Literature/unlearning_systematic_search/summaries/`.

**Repository/file changes:** Updates `papers.csv` (`ScreeningStatus`, `SummaryFile`), populates `screening.csv`, and adds `summaries/UPAPxxxx_*.md`.

**Execution procedure:**
1. Screen every `UPAPxxxx` record at Stage 1 (title/abstract) and Stage 2 (full text), recording `Reviewer1`, `Reviewer2`, `Stage1Decision`, `Stage2Decision`, and exact `INC-*`/`EXC-*` codes in `screening.csv`.
2. Download full-text PDFs for all included studies into off-Git `02_Literature/unlearning_systematic_search/papers/`.
3. Author one `TU06` card (`summaries/UPAPxxxx_<FirstAuthor>_<Year>.md`) per included core paper (`>= 25` cards, starting with `SEED-01` `GS-LoRA`, `SEED-02` `UOD-Bench`, `SEED-03` `DELETE`, `SEED-04` `SCU`, and `SEED-05` `Lethe`), explicitly recording `not reported` wherever a study omits gold retrains, co-occurrence `Fr`, low-FPR MIA, or relearning.

**Planning/review prompt:**
> Verify `1:1` foreign-key parity rules between `papers.csv`, `screening.csv`, and `summaries/UPAPxxxx_*.md` (`Appendix B`) and prioritize deep mathematical extraction of `SEED-01`–`SEED-05`.

**Implementation prompt:**
> Populate `screening.csv` for every `PaperID` in `papers.csv`, author `>= 25` `TU06` full-text extraction cards in `02_Literature/unlearning_systematic_search/summaries/`, link `SummaryFile` paths in `papers.csv`, and verify `check_git_custody.py` confirms `0` `.pdf` files are staged.

**Human-only actions and decisions:** Shabah and Anik download full-text PDFs via DIU/open-access channels and adjudicate any Stage-2 disagreements.

**Version-control and off-Git custody expectations:** `screening.csv` and `summaries/*.md` tracked in Git; `papers/*.pdf` strictly off-Git (`*.pdf`).

**Documentation and registry updates:** Update PRISMA Stage-1/Stage-2 exclusion totals in `search_log.md`; mark `STEP-U09 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [x] `nrow(screening.csv) == nrow(papers.csv)` with zero orphan `PaperID`s.
- [x] `>= 25` non-empty `TU06` cards exist in `summaries/`, including dedicated cards for `GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, and `Lethe`.
- [x] `check_git_custody.py` (`0` `.pdf`s in Git) and `validate_eau_repo.py` both return `PASS`.

**Common mistakes:** Writing generic 3-line abstracts instead of extracting exact loss equations, step budgets, and `COCO` detection adapter details from `GS-LoRA`.

**Recovery procedure:** Re-read primary PDFs for any incomplete extraction card and fill all `6` mandatory `TU06` fields before `STEP-U10`.

**Definition of Done:** Screening complete and `>= 25` primary full-text cards verified.

**Next step:** [STEP-U10](#step-u10)

---

<a id="step-u10"></a>
## STEP-U10 — Falsifiable `UGAP01`–`UGAP06` gap matrix (`Rule 5`) and `GS-LoRA` COCO-detection specification (`DEC-U09`)

**Objective:** Synthesize [`02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search) (`TU07`, testing `UGAP01`–`UGAP06` honestly as `supported-within-search`, `narrowed`, or `refuted`) and author [`01_Project_Management/reviews/STEP_U25_gslora_spec.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews) (`TU08`) locking the exact equations and YOLO neck/head block grouping of CVPR-2024 `GS-LoRA` (`DEC-U09`).

**Why this step exists:** Satisfies **`Rule 5`** (`Protocol PDF p. 11`: *"No novelty claim ('first') until the systematic search in weeks 1-2 is written up"*) and ensures `STEP-U25` implements `GS-LoRA`'s published COCO object-detection unlearning math faithfully (`Protocol PDF pp. 1, 6`).

**Governing section references:** `OS §1.5` (`Rule 5`), `OS §1.6` (`DEC-U09`), `OS §3.4`–`3.5`, `OS §6.6`, `OS §14.4` (`TU07`–`TU08`).

**Prerequisites:** `STEP-U09` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `1.5 hrs` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Completes Stage `S02` in parallel with `STEP-U11`–`U12` | **Mahajub Al Shabah**.

**Inputs:** All `>= 25` `summaries/UPAPxxxx_*.md` cards (`STEP-U09`), especially `SEED-01` (`GS-LoRA`) through `SEED-05` (`Lethe`).

**Expected outputs:** `02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md` (directly feeding `TAB-U01`) and `01_Project_Management/reviews/STEP_U25_gslora_spec.md`.

**Repository/file changes:** Creates `gap_synthesis_matrix.md` and `STEP_U25_gslora_spec.md`; updates `01_Project_Management/decisions.csv` (`DEC-U09 -> LOCKED`).

**Execution procedure:**
1. Construct the comparative literature matrix across `NegGrad+`, `SCRUB`, `SalUn`, `DELETE`, `SCU`, `GS-LoRA`, `UOD-Bench`, `Lethe`, and `EAU`, and adjudicate each of `UGAP01`–`UGAP06` (`OS §3.4`) with exact `UPAPxxxx` citations and bounded novelty wording (`OS §3.5`).
2. Extract Zhao et al. (CVPR 2024)'s exact `GS-LoRA` COCO detection formulation (adapter rank $r$, scaling $\alpha$, group-lasso $\beta_{\text{gs}}$, forget/retain loss weighting, and lossless $W_0 + \frac{\alpha}{r}BA$ merge) into `STEP_U25_gslora_spec.md` under `OS §6.4` equal-budget rules (`5` passes over `forget`, `BS=8`, `AdamW 1e-4`, `_MaskedBCE`, `set_bn_eval`).
3. Lock `DEC-U09` in `01_Project_Management/decisions.csv`.

**Planning/review prompt:**
> Cross-examine the `>= 25` extraction cards against `UGAP01`–`UGAP06` (`OS §3.4`–`3.5`) and `OS §6.6` to ensure zero overclaiming relative to `GS-LoRA` and `UOD-Bench`, and verify every mathematical detail needed to code `unlearn/gslora.py`.

**Implementation prompt:**
> Write `02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md` and `01_Project_Management/reviews/STEP_U25_gslora_spec.md`, update `DEC-U09` to `LOCKED` in `01_Project_Management/decisions.csv`, and run `validate_eau_repo.py`.

**Human-only actions and decisions:** Shabah & Anik approve bounded novelty claims (`Rule 5`) and lock `DEC-U09` for `GATE0` review.

**Version-control and off-Git custody expectations:** Both Markdown synthesis/specification artifacts tracked in Git.

**Documentation and registry updates:** `decisions.csv` (`DEC-U09 = LOCKED`), `dashboard.md` (`Stage S02 = COMPLETED`).

**Verification checklist:**
- [x] `gap_synthesis_matrix.md` explicitly evaluates `UGAP01`–`UGAP06` against `GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, and `Lethe` with zero unsupported `"first"` claims.
- [x] `STEP_U25_gslora_spec.md` defines exact `Conv2d` LoRA shapes, group-lasso penalty, `_MaskedBCE` retain loss, `5`-epoch step budget, and plain-`Conv2d` merge test tolerance.
- [x] `DEC-U09` is `LOCKED` in `decisions.csv` and `validate_eau_repo.py` returns `PASS`.

**Common mistakes:** Claiming *"first object-detection unlearning"* despite `GS-LoRA` (CVPR 2024) and `UOD-Bench` (CVPR 2026), or leaving `GS-LoRA`'s forget loss ambiguous.

**Recovery procedure:** Narrow any overstated claim in `gap_synthesis_matrix.md` to exact verifiable intersections (`multi-site partial-label clinical detection + site/class/sample + DP1–DP5`).

**Definition of Done:** Weeks 1–2 systematic review (`Rule 5`) and `GS-LoRA` specification complete (`Stage S02` done).

**Next step:** [STEP-U11](#step-u11) *(or [STEP-U13](#step-u13) if `STEP-U11`–`U12` already ran in parallel)*

---

<a id="stage-s03"></a>
# Stage `S03` — Weeks 1–2 Private Kaggle Setup, Real-OPG Smoke & `GATE0` (`STEP-U11`–`STEP-U13`)

---

<a id="step-u11"></a>
## STEP-U11 — Private Kaggle dataset upload (`opg-canonical-7457`), symlink bridge, and Linux/T4 `pytest` parity

**Objective:** Upload `data/odunlearn_opg_canonical_7457.zip` (`6.014 GB`, `SHA-256: caf2f463...`) as a **strictly Private** Kaggle Dataset (`opg-canonical-7457`), author `scripts_opg/kaggle_session_setup.sh` (`OS §13.1`) linking `/kaggle/input/opg-canonical-7457/` to `/kaggle/working/OPG_Unlearning/odunlearn/data/`, and pass all `12/12` `pytest` tests + `verify_real_requests.py` on a Linux T4 GPU kernel.

**Why this step exists:** Bridges local Windows custody to cloud Linux T4 execution **without modifying `study_opg.yaml`'s `manifest: ../data/opg_manifest.csv` path** while protecting `CC-BY-NC-SA` (`DS0002`) and `CC-BY-NC` (`DS0004`) pixels behind Private visibility (`OS §11.3`).

**Governing section references:** `OS §11.3`, `OS §12.2`, `OS §13.1`; `Protocol PDF pp. 8–9`.

**Prerequisites:** `STEP-U06` `COMPLETED` and user authorization to begin Stage `S03`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low–Medium | `45 min` | `~0.2 GPU hrs`.

**Parallelizable and ownership:** Runs in parallel with Stage `S02` (`STEP-U07`–`U10`) | **Akhtaruzzaman Anik** (shared as Private collaborator with Mahajub Al Shabah).

**Inputs:** Off-Git `data/odunlearn_opg_canonical_7457.zip` (`caf2f463...`) and `E:\OPG_Unlearning\` Git repository.

**Expected outputs:** `scripts_opg/kaggle_session_setup.sh` and `01_Project_Management/reviews/STEP_U11_kaggle_parity_log.md` confirming `ultralytics==8.4.216`, `12/12` `pytest`, and `9/9` real request parity on Linux T4.

**Repository/file changes:** Adds `scripts_opg/kaggle_session_setup.sh` and `01_Project_Management/reviews/STEP_U11_kaggle_parity_log.md`.

**Execution procedure:**
1. Author `scripts_opg/kaggle_session_setup.sh` (`OS §13.1`) pinning `pip install ultralytics==8.4.216`, asserting `torch.cuda.is_available()` and `ultralytics.__version__ == "8.4.216"`, and creating symlinks `odunlearn/data/opg_manifest.csv` and `odunlearn/data/canonical_opg`.
2. **[Human Action]** Anik uploads `data/odunlearn_opg_canonical_7457.zip` to Kaggle Datasets with **`Visibility = Private`**, shares collaborator read access with Shabah's Kaggle account only, and attaches it to a T4 GPU notebook.
3. Run `bash scripts_opg/kaggle_session_setup.sh` and `python scripts_opg/verify_real_requests.py` on the T4 kernel, verifying `100%` identical request counts to `03_Data_Custody/real_requests_audit.json`, and record the kernel log summary in `STEP_U11_kaggle_parity_log.md`.

**Planning/review prompt:**
> Check `odunlearn/configs/study_opg.yaml` relative paths (`manifest: ../data/opg_manifest.csv`, `harmonisation: harmonise_opg.yaml`, `workdir: ../runs/opg_study`) and design `scripts_opg/kaggle_session_setup.sh` so zero edits to `study_opg.yaml` are required on Kaggle.

**Implementation prompt:**
> Create `scripts_opg/kaggle_session_setup.sh` with strict `ultralytics==8.4.216` assertions, symlink setup, and `pytest` + `verify_real_requests.py` checks, and prepare `01_Project_Management/reviews/STEP_U11_kaggle_parity_log.md` to record the T4 verification run.

**Human-only actions and decisions:** Anik uploads `odunlearn_opg_canonical_7457.zip` to Kaggle, visually confirms the **Private** lock icon (`0` public access), grants collaborator access to Shabah, and never places `kaggle.json` inside `E:\OPG_Unlearning\`.

**Version-control and off-Git custody expectations:** `kaggle_session_setup.sh` and `STEP_U11_kaggle_parity_log.md` tracked in Git; zero credentials or raw data in Git.

**Documentation and registry updates:** Log `0.2` T4 hrs in `01_Project_Management/compute_ledger.csv`; mark `STEP-U11 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [x] Kaggle Dataset `opg-canonical-7457` verified **Private** on both Anik's and Shabah's accounts.
- [x] `ultralytics.__version__ == "8.4.216"` and `12/12` `pytest` pass on Linux T4.
- [x] `verify_real_requests.py` on Linux matches local `03_Data_Custody/real_requests_audit.json` (`5,106` train, `1,091` val, `1,082` test).

**Common mistakes:** Accidentally setting Kaggle Dataset visibility to `Public` (violating `DS0002` `NC-SA` / `DS0004` `NC` terms!) or letting Kaggle's pre-installed Ultralytics override `8.4.216`.

**Recovery procedure:** Immediately switch dataset visibility to Private or delete/re-upload if misconfigured; abort notebook immediately if `ultralytics.__version__ != "8.4.216"`.

**Definition of Done:** Private Kaggle dataset mounted and verified bit-identical on Linux T4.

**Next step:** [STEP-U12](#step-u12)

---

<a id="step-u12"></a>
## STEP-U12 — `2`-epoch `1280px` real-OPG T4 smoke (`amp=False` vs `amp=True` + `1`-ep `EAU`) and lock `DEC-U01`–`U03`

**Objective:** Execute `Protocol PDF p. 11` (*"Smoke on real data"*) and `Protocol PDF p. 9` (*"Decide this before starting, not halfway"*) by benchmarking `2` epochs of pooled `7,457`-OPG `YOLO11s` training at `imgsz = 1280, batch = 8` on Kaggle T4 under both `amp=False` (`train.py:36`) and `amp=True`, plus a `1`-epoch `EAU` + `evaluate` + `mia` + `relearn` pass on `site-F` and `class-HC05_Implant`, saving [`01_Project_Management/reviews/smoke_benchmark_summary.json`](file:///E:/OPG_Unlearning/01_Project_Management/reviews) (`TU09`) to lock `DEC-U01` (`1280px` vs `640px`), `DEC-U02` (`amp`), and `DEC-U03` (`fliplr`).

**Why this step exists:** Eliminates `16 GB` T4 VRAM OOM surprises (`RISK-U01`), measures exact seconds/epoch on real `1280px` radiographs to project the `30`-model GPU budget accurately, and verifies end-to-end real-OPG plumbing in an isolated scratch workdir (`runs/smoke_t4/`) without touching `runs/opg_study/`.

**Governing section references:** `OS §1.6` (`DEC-U01`–`U03`), `OS §5.2`, `OS §13.3`, `OS §14.3` (`Playbook D`), `OS §14.4` (`TU09`); `Protocol PDF pp. 9, 11`.

**Prerequisites:** `STEP-U11` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `50 min` | `~0.6 GPU hrs`.

**Parallelizable and ownership:** Parallelizable with `STEP-U08`–`U10` | **Akhtaruzzaman Anik**.

**Inputs:** Mounted Private Kaggle `opg-canonical-7457` (`STEP-U11`), `odunlearn/configs/study_opg.yaml`, and `odunlearn/odunlearn/train.py`.

**Expected outputs:** `scripts_opg/run_real_t4_smoke.py` and Git-tracked `01_Project_Management/reviews/smoke_benchmark_summary.json` recording peak `torch.cuda.max_memory_allocated()`, seconds/epoch, projected `100`-epoch (`patience=20`) T4 hours for `30` models, and `0`-NaN verification.

**Repository/file changes:** Adds `scripts_opg/run_real_t4_smoke.py` and `smoke_benchmark_summary.json`; if `DEC-U02` locks `amp=True`, makes `amp` configurable in `train.py` (`default False` preserved unless overridden) and logs `DEV-0002` in `00_Protocol/deviation_log.md`.

**Execution procedure:**
1. Write `scripts_opg/run_real_t4_smoke.py` creating a temporary config writing strictly to off-Git `runs/smoke_t4/` (`epochs=2, imgsz=1280, batch=8`).
2. Time `2` real-OPG epochs under shipped `amp=False` and `2` epochs under `amp=True`, recording peak VRAM MB, epoch wall-clock seconds, and finite loss values.
3. Run `1`-epoch `eau`, `evaluate`, `mia`, and `relearn` on `site-F` and `class-HC05_Implant` inside `runs/smoke_t4/` to confirm zero `1280px` (`33,600`-anchor) tensor OOMs during `raw_outputs`, `RetainProjector`, or `output_divergence`.
4. Download `smoke_benchmark_summary.json` and propose evidence-backed locks for `DEC-U01`, `DEC-U02`, and `DEC-U03` ahead of `GATE0` (`STEP-U13`).

**Planning/review prompt:**
> Inspect `odunlearn/odunlearn/train.py:24-50`, `heads.py`, and `evaluate.py` at `imgsz=1280` (`33,600` anchors) to design `scripts_opg/run_real_t4_smoke.py` benchmarking `amp=False` vs `amp=True` VRAM and wall-clock time strictly inside off-Git `runs/smoke_t4/`.

**Implementation prompt:**
> Author `scripts_opg/run_real_t4_smoke.py`, ingest the T4 benchmark telemetry into `01_Project_Management/reviews/smoke_benchmark_summary.json`, apply any approved `DEC-U01`/`DEC-U02` setting with `DEV-0002` logged if applicable, and run `pytest` + `validate_eau_repo.py`.

**Human-only actions and decisions:** Anik runs `run_real_t4_smoke.py` on Kaggle T4; Anik, Shabah, and **Ms Faiza Feroz** review the projected `30`-model GPU hours to lock `DEC-U01` (`1280px` vs `640px`), `DEC-U02` (`amp`), and `DEC-U03` (`fliplr=0.5`) before starting Pilot training (`Protocol PDF p. 9`).

**Version-control and off-Git custody expectations:** `run_real_t4_smoke.py` and `smoke_benchmark_summary.json` tracked in Git; temporary `runs/smoke_t4/` weights deleted/off-Git and **never reused as scientific checkpoints**.

**Documentation and registry updates:** Log `0.6` T4 hrs in `compute_ledger.csv`; update `decisions.csv` (`DEC-U01..U03`); mark `STEP-U12 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [x] `smoke_benchmark_summary.json` contains measured T4 peak VRAM GB and seconds/epoch at `1280px` for both `amp=False` and `amp=True`.
- [x] `1`-epoch real-OPG `eau` + `evaluate` + `mia` + `relearn` completed with `0` NaNs and `0` OOMs.
- [x] `DEC-U01`, `DEC-U02`, and `DEC-U03` are `LOCKED` (`Protocol PDF p. 9`: decided before starting Seed `0`).

**Common mistakes:** Writing smoke outputs into production `odunlearn/runs/opg_study/` (causing `train.py` to skip real `100`-epoch training later!).

**Recovery procedure:** Purge `odunlearn/runs/opg_study/` if ever touched by smoke; if `1280px` `amp=False` OOMs, apply `Playbook D` (`amp=True` uniformly + `DEV-0002`).

**Definition of Done:** Real-OPG `1280px` T4 smoke passed and resolution/precision decisions locked.

**Next step:** [STEP-U13](#step-u13)

---

<a id="step-u13"></a>
## STEP-U13 — **`GATE0` Assessment**: Supervisor class-map sign-off, literature review, and smoke readiness

**Objective:** Compile [`01_Project_Management/reviews/GATE0_review.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews) (`TU02`) and obtain formal sign-off from **Ms Faiza Feroz** and both leads on: *(1)* the verified `34/34` `harmonise_opg.yaml` ↔ `classes.csv` class map (`Protocol PDF p. 11`: *"Supervisors: sign off the class map"*), *(2)* completed Weeks 1–2 systematic search (`Rule 5` + `DEC-U09`), and *(3)* real-OPG T4 smoke & compute budget (`DEC-U01`–`U03`).

**Why this step exists:** Prevents spending `15–90` GPU hours on base/gold detector training before the Principal Supervisor signs off the class harmonisation map, literature baseline, and `1280px` compute plan (`Protocol PDF pp. 3, 9, 11`).

**Governing section references:** `OS §1.5` (`Rule 5`), `OS §12.1`, `OS §14.1` (`GATE0`), `OS §14.5` (`TU02`); `Protocol PDF pp. 3, 9, 11`.

**Prerequisites:** `STEP-U10` and `STEP-U12` both `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low | `30 min` + Supervisor review | `0.0 GPU hrs`.

**Parallelizable and ownership:** Hard synchronization gate | **Ms Faiza Feroz, Akhtaruzzaman Anik & Mahajub Al Shabah**.

**Inputs:** `03_Data_Custody/harmonise_audit.json`, `data/qa_canonical_6site_overlays.jpg`, `02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md`, `STEP_U25_gslora_spec.md`, and `smoke_benchmark_summary.json`.

**Expected outputs:** Signed `01_Project_Management/reviews/GATE0_review.md` and `GATE0 = PASS` in [`01_Project_Management/gates.csv`](file:///E:/OPG_Unlearning/01_Project_Management/gates.csv).

**Repository/file changes:** Adds `01_Project_Management/reviews/GATE0_review.md`; updates `gates.csv` and `dashboard.md`.

**Execution procedure:**
1. Draft `GATE0_review.md` summarizing the `34/34` `EXACT_MATCH` class table (`OS §4.2`), PRISMA search flow (`>= 25` cards + `UGAP01`–`06` + `GS-LoRA` spec), and T4 smoke telemetry (`DEC-U01`–`U03`, `DEC-U09`).
2. Present `GATE0_review.md` and `qa_canonical_6site_overlays.jpg` to **Ms Faiza Feroz** for formal class-map and Week-3 Pilot authorization.
3. Upon approval, record `Status = PASS` and `AssessedDate` in `01_Project_Management/gates.csv` and tag `v0.1.0-custody-verified`.

**Planning/review prompt:**
> Audit all `GATE0` prerequisites (`STEP-U01`–`U12`, `DEC-U01`–`05`, `DEC-U09`, `harmonise_audit.json`, `gap_synthesis_matrix.md`, `smoke_benchmark_summary.json`) against `OS §14.1` before generating `GATE0_review.md`.

**Implementation prompt:**
> Generate `01_Project_Management/reviews/GATE0_review.md` (`TU02`), verify all `6` pre-Pilot decisions (`DEC-U01..05, DEC-U09`) are `LOCKED` in `decisions.csv`, update `gates.csv` once human/supervisor sign-off is confirmed, and run `validate_eau_repo.py`.

**Human-only actions and decisions:** **Ms Faiza Feroz** signs off the `34/34` class map (`Protocol PDF p. 11`) and `DEC-U01` compute plan.

**Version-control and off-Git custody expectations:** `GATE0_review.md` and `gates.csv` tracked in Git.

**Documentation and registry updates:** `gates.csv` (`GATE0 -> PASS`), `dashboard.md` (`Stage S03 = COMPLETED`).

**Verification checklist:**
- [x] `GATE0_review.md` includes explicit Supervisor sign-off on `harmonise_opg.yaml` (`34/34`).
- [x] `DEC-U01, DEC-U02, DEC-U03, DEC-U04, DEC-U05, DEC-U09` all `LOCKED` in `decisions.csv`.
- [x] `GATE0 == PASS` in `gates.csv` and `validate_eau_repo.py` returns `PASS`.

**Common mistakes:** Launching `100`-epoch `Seed 0` trainings before Supervisor class-map sign-off.

**Recovery procedure:** Hold `STEP-U14` until any Supervisor question on class harmonisation or literature scope is resolved and documented.

**Definition of Done:** `GATE0` formally passed and signed off; Week 3 Pilot (`Stage S04`) unlocked.

**Next step:** [STEP-U14](#step-u14)

---

<a id="stage-s04"></a>
# Stage `S04` — Week 3 Pilot Seed `0` Sites, `Site A val` Calibration, `H3a` & `GATE1` (`STEP-U14`–`STEP-U17`)

---

<a id="step-u14"></a>
## STEP-U14 — Train Seed `0` pooled `original` and `6` site gold detectors (`site-A`..`site-F`)

**Objective:** Train the `7` Week-3 Pilot `YOLO11s` detectors on `Seed 0` (`seed0/original/model.pt` + `seed0/site-{A,B,C,D,E,F}/gold/model.pt` alongside `train_info.json`) under `ultralytics==8.4.216` and `_MaskedBCE`, archive them in the off-Git store (`Rule 3`), and commit their `SHA-256` manifest [`01_Project_Management/reviews/seed0_site_models_manifest.json`](file:///E:/OPG_Unlearning/01_Project_Management/reviews) (`TU12`).

**Why this step exists:** `Protocol PDF p. 11` (`Week 3 Pilot: Original, seed 0; 6 site golds; H3a probe`) requires exact Seed `0` `original` and `site-A..F` `gold` detectors before `Site A val` `StyleBank` calibration (`STEP-U15`) and `H3a` (`STEP-U16`) can be evaluated.

**Governing section references:** `OS §5.1`–`5.4`, `OS §11.2` (`Rule 3`), `OS §13.2`, `OS §14.5` (`TU12`); `Protocol PDF pp. 4, 9, 11`.

**Prerequisites:** `STEP-U13` (`GATE0 = PASS`).

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium–High | `2–3` Kaggle sessions (`~12–16 T4 GPU hrs` at `1280px`) | `~14.0 GPU hrs`.

**Parallelizable and ownership:** Batched across `<= 3` models/session | **Akhtaruzzaman Anik**.

**Inputs:** `odunlearn/configs/study_opg.yaml` (`seeds: [0]` or `--requests` subset) and mounted Private Kaggle `opg-canonical-7457`.

**Expected outputs:** Off-Git `odunlearn/runs/opg_study/seed0/original/{model.pt, train_info.json}` and `seed0/site-{A..F}/gold/{model.pt, train_info.json}`; Git-tracked `01_Project_Management/reviews/seed0_site_models_manifest.json` and `compute_ledger.csv` rows.

**Repository/file changes:** Adds `scripts_opg/audit_model_checkpoints.py` and `01_Project_Management/reviews/seed0_site_models_manifest.json`; appends session rows to `01_Project_Management/compute_ledger.csv`.

**Execution procedure:**
1. Run `2–3` bounded Kaggle T4 sessions (`OS §13.2`) from `/kaggle/working/OPG_Unlearning/odunlearn` (with pre-Gate-1 `seeds: [0]` in `study_opg.yaml`, since `scripts/run_study.py` takes `--requests` and `--methods` and `Rule 1` allows adding seeds `1, 2` after Gate 1):
   - Session 1: `python scripts/run_study.py configs/study_opg.yaml --requests site-A site-B --methods original` (trains `seed0/original` + `site-A, site-B` golds).
   - Session 2: `python scripts/run_study.py configs/study_opg.yaml --requests site-C site-D --methods original`
   - Session 3: `python scripts/run_study.py configs/study_opg.yaml --requests site-E site-F --methods original`
2. Sync all `7` `{model.pt, train_info.json}` pairs to local Tier-2 `E:\OPG_Unlearning\odunlearn\runs\opg_study\seed0\` and Tier-3 Private Kaggle checkpoint dataset (`Rule 3`).
3. Run `scripts_opg/audit_model_checkpoints.py` verifying all `7` checkpoints load as plain `DetectionModel` (`nc == 5`), have `7` distinct `SHA-256` hashes, finite weights, and valid `best_epoch`/`seconds` in `train_info.json`.

**Planning/review prompt:**
> Check `odunlearn/odunlearn/runner.py:86-105` and `scripts/run_study.py` to confirm `--requests site-A ... --methods original` trains `original` and `site-*` `gold` checkpoints cleanly (excluding site $S$ from both `gold_train` and `gold_val`) without running iterative unlearning before `STEP-U15` calibration.

**Implementation prompt:**
> Write `scripts_opg/audit_model_checkpoints.py` to verify checkpoint integrity, `nc == 5`, `train_info.json` completeness, and pairwise `SHA-256` uniqueness across the `7` downloaded Seed `0` Pilot checkpoints, emitting `01_Project_Management/reviews/seed0_site_models_manifest.json` and updating `compute_ledger.csv`.

**Human-only actions and decisions:** Anik launches and monitors the Kaggle T4 training batches, downloads the `7` `{model.pt, train_info.json}` folders into local off-Git `odunlearn/runs/opg_study/seed0/`, and mirrors them to Private Kaggle storage.

**Version-control and off-Git custody expectations:** `seed0_site_models_manifest.json`, `audit_model_checkpoints.py`, and `compute_ledger.csv` tracked in Git; `.pt` checkpoints strictly off-Git (`Rule 3`).

**Documentation and registry updates:** Append `3` session rows to `compute_ledger.csv`; mark `STEP-U14 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [x] All `7` `model.pt` + `train_info.json` pairs exist in off-Git `odunlearn/runs/opg_study/seed0/`.
- [x] `seed0_site_models_manifest.json` confirms `7/7` unique `SHA-256` digests, `nc == 5`, and `best_epoch >= 10`.
- [x] `check_git_custody.py` confirms `0` `.pt` or `.pkl` files staged in Git.

**Common mistakes:** Backing up `model.pt` without `train_info.json` (`train.py:32-33` crashes with `FileNotFoundError` on resume if `model.pt` exists without `train_info.json`!).

**Recovery procedure:** If any session times out before `model.pt` is written, delete its unfinished `<out_dir>/` leaf folder (where `train.py:35` writes scratch artifacts) and re-run the idempotent `run_study.py` command.

**Definition of Done:** Seed `0` `original` and all `6` site gold oracles trained, hashed, and backed up (`Rule 3`).

**Next step:** [STEP-U15](#step-u15)

---

<a id="step-u15"></a>
## STEP-U15 — Calibrate `StyleBank` strength strictly on `Site A` validation (`214` OPGs, `Rule 2`, `DEC-U06`)

**Objective:** Execute `Protocol PDF p. 10` (*"Early warning for H3a... Calibrate its strength on site A validation only, before Gate 1"*) and **`Rule 2`** (`Protocol PDF p. 11`: *"Never look at test-split numbers while tuning EAU hyperparameters. Tune on site A validation only, then freeze"*) via [`scripts_opg/calibrate_style_siteA_val.py`](file:///E:/OPG_Unlearning/scripts_opg), evaluating `4` nested `StyleBank` scales on **`Site A` `val` (`214` OPGs) ONLY** (`seed0/original` vs `seed0/site-A/gold`), writing [`01_Project_Management/reviews/STEP_U15_style_calibration.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews) (`TU10`), and locking `DEC-U06` in [`odunlearn/configs/study_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg.yaml).

**Why this step exists:** Synthetic smoke data revealed default `StyleBank` overshot gold (`gap -0.15` vs `+0.06` clean original, `Protocol PDF p. 10`). Calibrating strictly once on `Site A val` prevents test-split peeking while giving `H3a` a principled real-scanner operating point.

**Governing section references:** `OS §1.2` (`PF19`), `OS §1.5` (`Rule 2`), `OS §1.6` (`DEC-U06`), `OS §6.2` (`C2`), `OS §14.5` (`TU10`); `Protocol PDF pp. 10–11`.

**Prerequisites:** `STEP-U14` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `35 min` | `~0.4 GPU hrs` (or `~15 min` local CPU/GPU inference on `214` images).

**Parallelizable and ownership:** Sequential Pilot step | **Mahajub Al Shabah** (verified by Akhtaruzzaman Anik).

**Inputs:** Off-Git `seed0/original/model.pt`, `seed0/site-A/gold/model.pt`, `Site A` retain reference OPGs (`Sites B–F train`), and **strictly `Site A val` (`214` OPGs)**.

**Expected outputs:** `scripts_opg/calibrate_style_siteA_val.py`, `01_Project_Management/reviews/STEP_U15_style_calibration.md`, and updated `unlearn.style` block in `odunlearn/configs/study_opg.yaml` (`DEC-U06 = LOCKED`).

**Repository/file changes:** Adds `scripts_opg/calibrate_style_siteA_val.py` and `STEP_U15_style_calibration.md`; updates `odunlearn/configs/study_opg.yaml` (pre-`GATE1` authorized calibration!) and `01_Project_Management/decisions.csv`.

**Execution procedure:**
1. Write `scripts_opg/calibrate_style_siteA_val.py` containing a hard code assertion: `assert all(row["site"] == "A" and row["split"] == "val" for row in eval_rows)` (`len == 214`), refusing to load any `test` (`1,082`) or `Sites B–F` evaluation image (`Rule 2`).
2. Fit `StyleBank` on `128` retain training references (`Sites B–F train`) across `4` nested deterministic scales (`TU10`: `S0_shipped`, `S1_moderate`, `S2_gentle`, `S3_hist_only`) and evaluate `F_val(original)`, `F_val(gold)`, and `F_val(probe_style)` on the `214` `Site A val` OPGs.
3. Select the scale minimizing `|F_val(probe_style) - F_val(gold)|` without catastrophic overshoot (`F_val(probe_style) - F_val(gold) >= -0.03`), write those exact numbers into `odunlearn/configs/study_opg.yaml:unlearn:style`, and lock `DEC-U06`.

**Planning/review prompt:**
> Inspect `odunlearn/odunlearn/style.py`, `evaluate.py:predict_records`, and `study_opg.yaml:31-37` to write `scripts_opg/calibrate_style_siteA_val.py` with a mechanical `Rule 2` assertion restricting evaluation strictly to the `214` `Site A` `val` images.

**Implementation prompt:**
> Implement and run `scripts_opg/calibrate_style_siteA_val.py`, generate `01_Project_Management/reviews/STEP_U15_style_calibration.md` (`TU10`), update `unlearn.style` in `odunlearn/configs/study_opg.yaml` to the winning scale, and lock `DEC-U06` in `decisions.csv`.

**Human-only actions and decisions:** Shabah and Anik inspect `STEP_U15_style_calibration.md` confirming zero `test` or `Sites B–F` leakage and lock `DEC-U06`.

**Version-control and off-Git custody expectations:** Calibration script, `STEP_U15_style_calibration.md`, and updated `study_opg.yaml` committed to Git prior to `STEP-U16`.

**Documentation and registry updates:** `decisions.csv` (`DEC-U06 = LOCKED`), `compute_ledger.csv`, `dashboard.md` (`STEP-U15 = COMPLETED`).

**Verification checklist:**
- [x] `calibrate_style_siteA_val.py` asserts `n_eval_images == 214` (`site == "A"` and `split == "val"` ONLY).
- [x] Zero `test`-split (`1,082`) or `Sites B–F` evaluation metrics computed during calibration (`Rule 2`).
- [x] Winning `unlearn.style` parameters written to `odunlearn/configs/study_opg.yaml` and `DEC-U06` marked `LOCKED`.

**Common mistakes:** Peeking at `site-B..F` or `nonmember` (`val + test`) numbers while picking the `StyleBank` scale (`Rule 2` violation!).

**Recovery procedure:** If a script bug fails to run, fix script without ever loading `test` labels; never re-run calibration after `STEP-U16` reveals `6`-site `H3a` results.

**Definition of Done:** `StyleBank` calibrated strictly once on `Site A val` (`214` OPGs) and written to `study_opg.yaml`.

**Next step:** [STEP-U16](#step-u16)

---

<a id="step-u16"></a>
## STEP-U16 — Execute zero-training `6`-site `probe_style` vs `original` (`H1` & `H3a` evaluation)

**Objective:** Execute `Protocol PDF p. 3` (*"Run H3a first. It costs one evaluation pass per site and decides whether the main idea is worth the full run"*) and `Protocol PDF p. 9` Step `4` (`python scripts/run_study.py configs/study_opg.yaml --requests site-A site-B site-C site-D site-E site-F --methods probe_style original`) on `Seed 0`, then run unmodified `scripts/summarise.py` to evaluate Pilot `H1` and `H3a` across all `6` sites (`04_Analysis_Figures/reports_tracked/seed0_h3a_probe/`).

**Why this step exists:** Tests mechanically with **zero gradient steps** whether `StyleBank`-marginalised `original` predicts `gold` better than clean `original` on `>= 4/6` clinical scanners (`H3a`) before spending GPU hours on full `H3` unlearning (`Protocol PDF pp. 2, 3, 9, 11`).

**Governing section references:** `OS §1.2` (`PF05`), `OS §7.4` (`H1`, `H3a`), `OS §14.3` (`Playbooks A` & `B`); `Protocol PDF pp. 2, 3, 9, 11`.

**Prerequisites:** `STEP-U14` and `STEP-U15` both `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low–Medium | `30 min` | `~0.4 GPU hrs`.

**Parallelizable and ownership:** Sequential Pilot step | **Mahajub Al Shabah**.

**Inputs:** Frozen `unlearn.style` in `odunlearn/configs/study_opg.yaml` (`STEP-U15`) and the `7` Seed `0` Pilot checkpoints (`STEP-U14`).

**Expected outputs:** `18` Pilot rows (`6` sites × `{probe_style, original, gold}` because `runner.py:205` always emits `gold`) in off-Git `odunlearn/runs/opg_study/results.jsonl` and `results_flat.csv`, `12` rows (`probe_style, original`) in `endpoints.csv`, and `hypotheses.json` under Git-tracked `04_Analysis_Figures/reports_tracked/seed0_h3a_probe/`.

**Repository/file changes:** Populates `04_Analysis_Figures/reports_tracked/seed0_h3a_probe/{results_flat.csv, endpoints.csv, hypotheses.json}`.

**Execution procedure:**
1. From `cwd = odunlearn/` (with `seeds: [0]` in `study_opg.yaml`), execute verbatim (`Protocol PDF p. 9` #4):
   `python scripts/run_study.py configs/study_opg.yaml --requests site-A site-B site-C site-D site-E site-F --methods probe_style original`.
2. From `cwd = odunlearn/`, execute verbatim (`Protocol PDF p. 9` #6):
   `python scripts/summarise.py runs/opg_study/results.jsonl --out ../04_Analysis_Figures/reports_tracked/seed0_h3a_probe`.
3. Inspect `hypotheses.json` (`H1` site measurability `n_ok / 6` and `H3a` `probe_style` `wins / 6`) without modifying `study_opg.yaml` or `stats.py` (`Rules 2 & 4`).

**Planning/review prompt:**
> Verify in `odunlearn/odunlearn/runner.py:160-206` that `STEP-U14`'s `original` `result.json` files resume cleanly, `--methods probe_style original` evaluates all `6` `probe_style` rows (`mia={}`, so `A, dA` are `NaN` on `probe_style`), and `scripts/summarise.py` emits `18` rows in `results_flat.csv` (`12` in `endpoints.csv`) to evaluate `H1` and `H3a`.

**Implementation prompt:**
> From `odunlearn/`, run `scripts/run_study.py configs/study_opg.yaml --requests site-A site-B site-C site-D site-E site-F --methods probe_style original` for Seed `0`, invoke unmodified `scripts/summarise.py runs/opg_study/results.jsonl --out ../04_Analysis_Figures/reports_tracked/seed0_h3a_probe`, and verify `18` rows in `results_flat.csv` (`12` in `endpoints.csv`), `0` NaNs on `F, N, R, dF, dN, dR`, and intact `stats.py` hash (`Rule 4`).

**Human-only actions and decisions:** Shabah executes the evaluation pass and shares verbatim `seed0_h3a_probe/hypotheses.json` and `endpoints.csv` with Anik and **Ms Faiza Feroz** for `GATE1` (`STEP-U17`).

**Version-control and off-Git custody expectations:** `04_Analysis_Figures/reports_tracked/seed0_h3a_probe/*.{csv,json}` tracked in Git; raw `results.jsonl` and `records_*.pkl` kept in off-Git `odunlearn/runs/opg_study/`.

**Documentation and registry updates:** Log `0.4` T4 hrs in `compute_ledger.csv`; mark `STEP-U16 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [x] `seed0_h3a_probe/results_flat.csv` contains exact `24` rows (`site-A..F` × `{probe_style, probe_selfstyle, original, gold}` per `DEV-0003`, expanded from pre-`DEV-0003` `18`) and `endpoints.csv` contains `18` rows (`{probe_style, probe_selfstyle, original}`), with `0` NaNs on `F, N, R, dF, dN, dR` (`probe_*` emits `mia={}`, so `A, dA` are expected `NaN` on probe rows).
- [x] `seed0_h3a_probe/hypotheses.json` generated by unmodified `stats.py` (`Rule 4` verified by `validate_eau_repo.py`) alongside `DEV-0003` `h3a_control/h3a_control_decision.json` (`4/5 PASS, 0 FAIL, 1 UNDECIDED -> SUPPORTED`) and `convention_table.csv`.
- [x] Zero post-hoc edits made to `unlearn.style` after viewing `seed0_h3a_probe/` (`Rule 2`).

**Common mistakes:** Temptation to tweak `StyleBank` parameters if `H3a` gets `3/6` wins instead of `4/6` (`STRICTLY FORBIDDEN` by `Rules 2 & 4`!).

**Recovery procedure:** Report exact `H3a` wins (`0..6 / 6`) verbatim to **Ms Faiza Feroz** at `STEP-U17` (`GATE1`) and follow `Playbook A` if `< 4/6`.

**Definition of Done:** Zero-training `6`-site `H1` & `H3a` mechanical check completed and exported.

**Next step:** [STEP-U17](#step-u17)

---

<a id="step-u17"></a>
## STEP-U17 — **`GATE1` Assessment**: `H3a` (`4/6` sites) Go/Kill/Reframe sign-off and `gate1_config_freeze.json` (`Rule 1`)

**Objective:** Convene **Protocol Gate 1** (`Protocol PDF pp. 2, 11`) with **Ms Faiza Feroz**, lock `DEC-U07` based on `seed0_h3a_probe/hypotheses.json` (`>= 4/6` sites -> proceed with `style` target on `H3`; `< 4/6` sites -> kill `style` target before spending GPU time on `H3` or reframe as detector unlearning benchmark), ensure `seeds: [0, 1, 2]` is finalized in [`odunlearn/configs/study_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg.yaml), and generate [`00_Protocol/gate1_config_freeze.json`](file:///E:/OPG_Unlearning/00_Protocol) (`TU11`, **`Rule 1` cryptographic lock**).

**Why this step exists:** Directly implements Ms Faiza Feroz's **first Go/No-Go Gate (`Gate 1`)** and **`Rule 1`** (*"Do not edit `configs/study_opg.yaml` after Gate 1 except to add seeds. Any other change is logged as a deviation with a reason"*, `Protocol PDF p. 11`).

**Governing section references:** `OS §1.5` (`Rule 1`), `OS §1.6` (`DEC-U07`), `OS §14.1` (`GATE1`), `OS §14.3` (`Playbook A`), `OS §14.5` (`TU02`, `TU11`); `Protocol PDF pp. 2, 11`.

**Prerequisites:** `STEP-U16` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low | `30 min` + Supervisor Gate 1 meeting | `0.0 GPU hrs`.

**Parallelizable and ownership:** Hard pre-registration freeze gate | **Ms Faiza Feroz (Mandatory Sign-Off), Akhtaruzzaman Anik & Mahajub Al Shabah**.

**Inputs:** `04_Analysis_Figures/reports_tracked/seed0_h3a_probe/{endpoints.csv, hypotheses.json}`, `STEP_U15_style_calibration.md`, and `odunlearn/configs/study_opg.yaml`.

**Expected outputs:** Signed `01_Project_Management/reviews/GATE1_review.md` (`TU02`), `00_Protocol/gate1_config_freeze.json` (`TU11`), and `GATE1 = PASS` (or `REFRAME / BRANCH`) in `01_Project_Management/gates.csv`.

**Repository/file changes:** Adds `GATE1_review.md`, `00_Protocol/gate1_config_freeze.json`, and `scripts_opg/lock_gate1_config.py`; updates `gates.csv`, `decisions.csv` (`DEC-U07 -> LOCKED`), and `dashboard.md`.

**Execution procedure:**
1. Draft `GATE1_review.md` presenting per-site `F_orig, F_gold, F_probe_style, |dF_orig|, |dF_probe_style|` across `site-A..F` (`Seed 0`) and the verbatim `H1` & `H3a` verdicts.
2. Meet with **Ms Faiza Feroz** to sign off `DEC-U07`:
   - If `H3a.wins >= 4`: keep `site_target: style` in `study_opg.yaml`.
   - If `H3a.wins < 4`: execute `Protocol PDF pp. 2, 11` (`Playbook A` — kill the `style` target before spending GPU hours on `H3` or reframe as a detector-unlearning benchmark) *before* freezing `study_opg.yaml`.
3. Verify `seeds: [0, 1, 2]` (or `seeds: [0]` adding `1, 2` per `Rule 1` when scaling to `S06`) in `study_opg.yaml`, run `scripts_opg/lock_gate1_config.py` to write `00_Protocol/gate1_config_freeze.json` (`study_opg_yaml_sha256`), verify `validate_eau_repo.py` enforces the hash lock (`validate_eau_repo.py:240-246`), and tag `v0.2.0-gate1-config-frozen`.

**Planning/review prompt:**
> Review `seed0_h3a_probe/hypotheses.json`, `Protocol PDF pp. 2, 11`, and `validate_eau_repo.py:240-246` to prepare `GATE1_review.md` and `scripts_opg/lock_gate1_config.py` so `00_Protocol/gate1_config_freeze.json` permanently locks `study_opg.yaml` (`Rule 1`).

**Implementation prompt:**
> Create `01_Project_Management/reviews/GATE1_review.md` and `scripts_opg/lock_gate1_config.py`, write `00_Protocol/gate1_config_freeze.json` after Supervisor `DEC-U07` sign-off, update `decisions.csv` and `gates.csv`, and confirm `validate_eau_repo.py` enforces `Rule 1`.

**Human-only actions and decisions:** **Ms Faiza Feroz** co-signs `GATE1_review.md` and `DEC-U07` (`Protocol PDF p. 11`: *"Supervisors: sign off the class map and both gates"*).

**Version-control and off-Git custody expectations:** `GATE1_review.md` and `00_Protocol/gate1_config_freeze.json` tracked in Git (`v0.2.0-gate1-config-frozen` tag).

**Documentation and registry updates:** `decisions.csv` (`DEC-U07 = LOCKED`), `gates.csv` (`GATE1 = PASS` or `REFRAME / BRANCH`), `dashboard.md` (`R2` achieved!).

**Verification checklist:**
- [x] `00_Protocol/gate1_config_freeze.json` exists and `study_opg_yaml_sha256` matches live `odunlearn/configs/study_opg.yaml`.
- [x] `DEC-U06` and `DEC-U07` are `LOCKED` with Ms Faiza Feroz's recorded approval.
- [x] `validate_eau_repo.py` passes with active `Rule 1` hash enforcement.

**Common mistakes:** Freezing `study_opg.yaml` while `seeds: [0]` is still temporarily set, or editing `study_opg.yaml` silently after `GATE1`.

**Recovery procedure:** Any post-`GATE1` bugfix must be logged first as `DEV-xxxx` in `00_Protocol/deviation_log.md` with Supervisor approval before regenerating `gate1_config_freeze.json`.

**Definition of Done:** `Gate 1` signed off and `study_opg.yaml` cryptographically frozen (`R2` achieved).

**Next step:** [STEP-U18](#step-u18)


---

<a id="stage-s05"></a>
# Stage `S05` — Week 4 Full Seed `0` Execution & `H4` Durability Diagnostics (`STEP-U18`–`STEP-U20`)

---

<a id="step-u18"></a>
## STEP-U18 — Train Seed `0` class (`HC05_Implant`, `HC01_Caries` `negative` mode) and `10%` sample gold detectors

**Objective:** Train the remaining `3` Seed `0` gold oracles (`seed0/class-HC05_Implant/gold/model.pt`, `seed0/class-HC01_Caries/gold/model.pt` under `class_gold_mode: negative`, and `seed0/sample-0.1-s0/gold/model.pt`), completing all `10` Seed `0` `YOLO11s` base/gold checkpoints (`seed0_all_10_models_manifest.json`).

**Why this step exists:** `Protocol PDF pp. 4, 9` requires `1` `original` + `9` `gold` detectors (`10` models total) per seed so `H2` (contrasting isolated `HC05_Implant` vs co-occurring `HC01_Caries`) and `H5` (`sample-0.1` negative control) can be evaluated against exact same-seed gold oracles.

**Governing section references:** `OS §4.4`, `OS §5.3`–`5.4`, `OS §11.2` (`Rule 3`), `OS §13.2`; `Protocol PDF pp. 4, 9`.

**Prerequisites:** `STEP-U17` (`GATE1` signed off and `00_Protocol/gate1_config_freeze.json` active).

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `1` Kaggle T4 session (`~5–7 GPU hrs` at `1280px`) | `~6.0 GPU hrs`.

**Parallelizable and ownership:** Single bounded Kaggle session | **Akhtaruzzaman Anik**.

**Inputs:** Frozen `odunlearn/configs/study_opg.yaml` (`Rule 1` verified) and mounted Private Kaggle `opg-canonical-7457`.

**Expected outputs:** Off-Git `{model.pt, train_info.json}` for `class-HC05_Implant`, `class-HC01_Caries`, and `sample-0.1-s0` (`Seed 0`), plus Git-tracked `01_Project_Management/reviews/seed0_all_10_models_manifest.json`.

**Repository/file changes:** Adds `01_Project_Management/reviews/seed0_all_10_models_manifest.json`; appends session row to `01_Project_Management/compute_ledger.csv`.

**Execution procedure:**
1. Verify `study_opg.yaml` `SHA-256` matches `gate1_config_freeze.json` (`Rule 1`) and execute on Kaggle T4 (`Seed 0` checkpoints from `STEP-U14` mounted or target requests specified):
   `python scripts/run_study.py configs/study_opg.yaml --requests class-HC05_Implant class-HC01_Caries sample-0.1-s0 --methods original` (restricting to `Seed 0` or running once `original` is present).
2. Download the `3` new `{model.pt, train_info.json}` folders into local off-Git `odunlearn/runs/opg_study/seed0/` and mirror all `10` Seed `0` models to Private Kaggle storage (`eau-yolo11s-seed0-models`) so Shabah can mount them directly in `STEP-U19`.
3. Run `scripts_opg/audit_model_checkpoints.py` confirming `10/10` unique `SHA-256` digests across Seed `0`.

**Planning/review prompt:**
> Verify in `odunlearn/odunlearn/data.py:write_class_removed_labels` and `runner.py:91-105` how `class_gold_mode: negative` builds `pooled_minus_HC05_Implant/` and `pooled_minus_HC01_Caries/` (`5,106` train, `1,091` val images with $c^*$ boxes stripped and `global_ignore = None`) before launching `STEP-U18`.

**Implementation prompt:**
> Audit the `3` newly downloaded Seed `0` class/sample gold checkpoints alongside the `7` Pilot checkpoints using `scripts_opg/audit_model_checkpoints.py`, write `01_Project_Management/reviews/seed0_all_10_models_manifest.json`, and log GPU hours in `compute_ledger.csv`.

**Human-only actions and decisions:** Anik runs the `3`-model Kaggle T4 batch, downloads checkpoints to Tier-2 off-Git storage, and shares the `10`-model Seed `0` Private Kaggle Dataset with Shabah.

**Version-control and off-Git custody expectations:** `seed0_all_10_models_manifest.json` and `compute_ledger.csv` tracked in Git; all `10` `.pt` weights remain strictly off-Git (`Rule 3`).

**Documentation and registry updates:** `compute_ledger.csv` updated; `STEP-U18 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [x] `seed0_all_10_models_manifest.json` verifies `10/10` intact checkpoints (`original` + `6` sites + `2` classes + `1` sample) with `10` unique `SHA-256` hashes.
- [x] `class_gold_mode: negative` confirmed active (`Protocol PDF p. 4`).
- [x] `validate_eau_repo.py` (`Rule 1` & `Rule 4` checks) and `check_git_custody.py` return `PASS`.

**Common mistakes:** Mixing `class_gold_mode: ignore` and `negative` across classes without logging (`Protocol PDF p. 4`).

**Recovery procedure:** Re-run any interrupted class/sample gold training from clean scratch folder after verifying `gate1_config_freeze.json`.

**Definition of Done:** All `10` Seed `0` `YOLO11s` base/gold checkpoints verified and shared privately with Shabah.

**Next step:** [STEP-U19](#step-u19)

---

<a id="step-u19"></a>
## STEP-U19 — Execute Seed `0` full `134`-row unlearning, `MIA`, `KL_forget`, `3`-ep `relearn`, and `summarise.py`

**Objective:** Execute all shipped methods, baselines, and component ablations (`study_opg.yaml:methods`) across all `9` Seed `0` requests (`6×15` site + `2×15` class + `1×14` sample = **exact `134` rows**), including site-filtered `evaluate.py`, `mia.py` (`uncal` & `gold_cal` `AUC, tpr@1%, tpr@5%`), `KL_forget`, and `3`-epoch `relearn.py` curves, then export unmodified `scripts/summarise.py` reports to [`04_Analysis_Figures/reports_tracked/seed0/`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked).

**Why this step exists:** Produces the first complete multi-granularity empirical snapshot across all `9` clinical requests (`H1`–`H5`) while Anik begins `Seed 1` base trainings in parallel (`Stage S06`).

**Governing section references:** `OS §1.2` (`PF23`), `OS §6.1`–`6.5`, `OS §7.1`–`7.4`, `OS §11.2` (`Rule 3`); `Protocol PDF pp. 5–9, 11`.

**Prerequisites:** `STEP-U18` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `1` Kaggle T4 session (`~2.0–3.0 GPU hrs`) | `~2.5 GPU hrs`.

**Parallelizable and ownership:** Runs on Shabah's Kaggle account in parallel with Anik's `STEP-U21` (`Seed 1` base training) | **Mahajub Al Shabah**.

**Inputs:** Frozen `odunlearn/configs/study_opg.yaml` (`Rule 1`) and mounted `10` Seed `0` checkpoints (`STEP-U18`).

**Expected outputs:** Off-Git `134`-row `odunlearn/runs/opg_study/results_seed0.jsonl` + `run_provenance.json`; Git-tracked `04_Analysis_Figures/reports_tracked/seed0/{results_flat.csv, endpoints.csv, hypotheses.json}` and `scripts_opg/sync_offgit_to_tracked.py`.

**Repository/file changes:** Adds `scripts_opg/sync_offgit_to_tracked.py` and `04_Analysis_Figures/reports_tracked/seed0/{results_flat.csv, endpoints.csv, hypotheses.json}`.

**Execution procedure:**
1. Mount `opg-canonical-7457` and `eau-yolo11s-seed0-models` on Shabah's T4 kernel and run `odunlearn/scripts/run_study.py configs/study_opg.yaml` across all `9` Seed `0` requests (if `GATE1` killed `style` per `DEC-U07`, run the `GATE1`-frozen `study_opg.yaml` verbatim).
2. Author and run `scripts_opg/sync_offgit_to_tracked.py`:
   - Asserts `0` duplicate `(seed, request, method)` keys, exact expected row count (`134` for full `study_opg.yaml`), and `0` unexpected NaNs on primary endpoints.
   - Writes off-Git `run_provenance.json` (`git_commit`, `config_sha256`, `results_jsonl_sha256`, `Rule 3`).
   - Calls unmodified `odunlearn/scripts/summarise.py <results_seed0.jsonl> --out 04_Analysis_Figures/reports_tracked/seed0` (`Rule 4`).

**Planning/review prompt:**
> Inspect `odunlearn/odunlearn/runner.py:160-220` and `scripts/summarise.py` to verify exact method skipping (`probe_style` non-site; `suppress` non-class -> `6*15 + 2*15 + 1*14 = 134` rows) and write `scripts_opg/sync_offgit_to_tracked.py` enforcing `Rules 1, 3, & 4`.

**Implementation prompt:**
> Create `scripts_opg/sync_offgit_to_tracked.py`, validate the downloaded Seed `0` `results_seed0.jsonl` (`134` unique rows, `0` NaNs), write off-Git `run_provenance.json`, and generate `04_Analysis_Figures/reports_tracked/seed0/{results_flat.csv, endpoints.csv, hypotheses.json}` via unmodified `summarise.py`.

**Human-only actions and decisions:** Shabah executes the Seed `0` unlearning/evaluation session on T4 and archives `results_seed0.jsonl` in Tier-2/Tier-3 off-Git storage (`Rule 3`).

**Version-control and off-Git custody expectations:** `sync_offgit_to_tracked.py` and `reports_tracked/seed0/*.{csv,json}` tracked in Git; raw `results_seed0.jsonl` and `records_*.pkl` remain off-Git (`Rule 3`).

**Documentation and registry updates:** Log `2.5` T4 hrs in `compute_ledger.csv`; mark `STEP-U19 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [x] `results_flat.csv` under `reports_tracked/seed0/` has exact `140` data rows (`6×16 + 2×15 + 1×14`, updated from `134` per supervisor-approved `DEV-0003` `probe_selfstyle`).
- [x] `relearn` trajectories (`4` floats `[ep0, ep1, ep2, ep3]`) populated for all `relearn.methods` (`eau, finetune, grad_ascent, scrub, salun, suppress`; `65/65` verified).
- [x] `validate_eau_repo.py` (`stats.py` `Rule 4` & `study_opg.yaml` `Rule 1` hashes) and `check_git_custody.py` return `PASS`.

**Common mistakes:** Staging raw `results.jsonl` or `records_*.pkl` into Git instead of keeping `results.jsonl` in the off-Git store (`Rule 3`) and syncing flat CSV/JSON reports to `04_Analysis_Figures/reports_tracked/`.

**Recovery procedure:** Re-run `run_study.py` for any interrupted `(seed, request, method)` triple (`runner.py:171-172` skips completed methods automatically via existing `result.json` files).

**Definition of Done:** Complete `134`-row Seed `0` unlearning, privacy, KL, and relearning ledger audited and summarized.

**Next step:** [STEP-U20](#step-u20)

---

<a id="step-u20"></a>
## STEP-U20 — Conditional Seed `0` `H4` durability diagnostic (`proj_head: true` Pareto), `H5`, and `Suppress` audit (`DEC-U08`)

**Objective:** Audit Seed `0` outcomes on **`H4`** (`d_relearn`), **`H5`** (`sample-0.1` non-inferiority vs `finetune`), and **`suppress`** (`bias = -50` superficial forgetting), and **if `H4` rapid `1`-epoch relearning rebound holds on real OPGs (`d_relearn > 0.05`)**, execute Ms Faiza Feroz's explicit instruction on `Protocol PDF p. 10` (*"Early warning for H4... If it holds on real data, test `proj_head: true` or a feature-level forget term before claiming durability"*) in a separate logged diagnostic config `odunlearn/configs/study_opg_durability_diag.yaml` (`Rule 1` intact!), writing [`01_Project_Management/reviews/STEP_U20_durability_and_h5_audit.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews) (`TU13`, `DEC-U08`).

**Why this step exists:** Directly implements `Protocol PDF p. 10`'s `H4` diagnostic directive without mutating frozen `study_opg.yaml` (`Rule 1`), turning potential head-concentrated fragility into a rigorous Utility–Durability Pareto finding (`FIG-U05c`, `TAB-U06`).

**Governing section references:** `OS §1.2` (`PF19`), `OS §1.5` (`Rules 1 & 4`), `OS §1.6` (`DEC-U08`), `OS §7.3`–`7.4`, `OS §14.3` (`Playbook C`), `OS §14.4` (`TU13`); `Protocol PDF pp. 2, 6, 10`.

**Prerequisites:** `STEP-U19` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `60 min` | `0.0–0.8 GPU hrs` (`0.8 hrs` if `d_relearn > 0.05` triggers `proj_head: true` diagnostic).

**Parallelizable and ownership:** Runs in parallel with `STEP-U21`–`U22` | **Mahajub Al Shabah & Akhtaruzzaman Anik**.

**Inputs:** `04_Analysis_Figures/reports_tracked/seed0/{results_flat.csv, endpoints.csv, hypotheses.json}` and Seed `0` checkpoints (`STEP-U18`).

**Expected outputs:** `01_Project_Management/reviews/STEP_U20_durability_and_h5_audit.md` (`TU13`); if `d_relearn > 0.05` holds on real OPGs, also `odunlearn/configs/study_opg_durability_diag.yaml` and `04_Analysis_Figures/reports_tracked/seed0_durability_diag/{results_flat.csv, endpoints.csv}`.

**Repository/file changes:** Adds `STEP_U20_durability_and_h5_audit.md` (+ `study_opg_durability_diag.yaml` and `reports_tracked/seed0_durability_diag/` if triggered); updates `decisions.csv` (`DEC-U08 -> LOCKED`) and `00_Protocol/deviation_log.md` (logging additive diagnostic config if executed).

**Execution procedure:**
1. Inspect `reports_tracked/seed0/hypotheses.json` and `results_flat.csv` across `H4` (`d_relearn`), `H5` (`sample-0.1-s0` `|dF|, |dR|, |dA|` vs `finetune`), and `suppress` (`Fc = 0` vs `KL_forget`, `A_goldcal`, and `relearn`).
2. **Conditional `Protocol PDF p. 10` Check:**
   - If `mean(d_relearn(eau)) <= 0.05`: document durable parity in `STEP_U20_durability_and_h5_audit.md` and lock `DEC-U08` (`no extra diagnostic needed`).
   - If `mean(d_relearn(eau)) > 0.05` (confirming toy early warning on real OPGs): keep `study_opg.yaml` **100% untouched (`Rule 1`)**, create separate `odunlearn/configs/study_opg_durability_diag.yaml` (`workdir: ../runs/opg_durability_diag`) sweeping shipped **`proj_head: true`** (`unlearn/methods.py:320`) and `proj_from ∈ {2, 6, 11}` on `class-HC05_Implant`, `class-HC01_Caries`, and `site-B`, sync flat results to `reports_tracked/seed0_durability_diag/`, and quantify the `R`/`Fr` vs `d_relearn` Pareto trade-off (`Playbook C`).
3. If `H5` flags any `sample` endpoint worse than `finetune` by `> 0.03`, isolate which component ablation (`eau@no_proj`, `eau@no_bnrecal`, `eau@target_clean`) explains the gap (`Protocol PDF p. 2`: *"Flag a method defect"*), without altering `study_opg.yaml`.

**Planning/review prompt:**
> Inspect `odunlearn/odunlearn/unlearn/methods.py:317-325` (`hp.get("proj_head", False)`) and `reports_tracked/seed0/hypotheses.json` to determine whether `Protocol PDF p. 10`'s `proj_head: true` diagnostic is triggered while keeping `study_opg.yaml` 100% frozen (`Rule 1`).

**Implementation prompt:**
> Analyze Seed `0` `H4`, `H5`, and `suppress` metrics in `01_Project_Management/reviews/STEP_U20_durability_and_h5_audit.md` (`TU13`); if `d_relearn > 0.05`, author `odunlearn/configs/study_opg_durability_diag.yaml` (`proj_head: true` + `proj_from` sweep), sync `reports_tracked/seed0_durability_diag/`, lock `DEC-U08`, and verify `Rule 1` hash lock remains intact.

**Human-only actions and decisions:** Shabah and Anik review `STEP_U20_durability_and_h5_audit.md` and lock `DEC-U08` (co-reviewed by Ms Faiza Feroz at `GATE2`).

**Version-control and off-Git custody expectations:** `study_opg.yaml` remains **100% byte-identical** to `00_Protocol/gate1_config_freeze.json` (`Rule 1`); diagnostic reports tracked in `04_Analysis_Figures/reports_tracked/`.

**Documentation and registry updates:** `decisions.csv` (`DEC-U08 = LOCKED`), `compute_ledger.csv` (if GPU used), `dashboard.md` (`Stage S05 = COMPLETED`).

**Verification checklist:**
- [ ] `00_Protocol/gate1_config_freeze.json` check in `validate_eau_repo.py` passes (`study_opg.yaml` untouched!).
- [ ] `STEP_U20_durability_and_h5_audit.md` documents exact `H4` (`d_relearn`), `H5`, and `suppress` mechanisms (`Playbook C`).
- [ ] `DEC-U08` is `LOCKED` in `decisions.csv`.

**Common mistakes:** Editing `proj_head: true` inside frozen `study_opg.yaml` after `GATE1` (`Rule 1` violation!) or claiming durable erasure when `d_relearn > 0.05` (`Protocol PDF p. 2` violation!).

**Recovery procedure:** Revert any accidental edit to `study_opg.yaml` via `git checkout -- odunlearn/configs/study_opg.yaml` and isolate diagnostics strictly inside `study_opg_durability_diag.yaml`.

**Definition of Done:** Seed `0` `H4`/`H5`/`Suppress` diagnostics audited under strict `Rule 1` & `Rule 4` compliance.

**Next step:** [STEP-U21](#step-u21)

---

<a id="stage-s06"></a>
# Stage `S06` — Weeks 5–7 Dual-Account `3`-Seed Main Study & `GATE2` (`STEP-U21`–`STEP-U24`)

---

<a id="step-u21"></a>
## STEP-U21 — Train `Seed 1` `original` and all `9` gold detectors on Anik's Kaggle account

**Objective:** Train all `10` **`Seed 1`** `YOLO11s` detectors (`seed1/original/model.pt` + `9` request golds `site-A..F`, `class-HC05_Implant`, `class-HC01_Caries`, `sample-0.1-s1`) under the Gate-1-frozen `study_opg.yaml` (`Rule 1`) on Anik's Kaggle T4 account (`~16–24 GPU hrs` across `3–4` sessions), archive them in the off-Git store (`Rule 3`), and record `SHA-256` digests in `01_Project_Management/reviews/seed1_all_10_models_manifest.json`.

**Why this step exists:** `Protocol PDF pp. 4, 7, 9, 11` requires `3` independent random seeds (`10` models/seed = `30` total `YOLO11s` oracles) to estimate `sd_seed(F_gold)` in `H1` and compute `mean ± sd` across seeds on `H1`–`H5`.

**Governing section references:** `OS §5.1`–`5.4`, `OS §11.2` (`Rule 3`), `OS §13.2`–`13.3`; `Protocol PDF pp. 4, 7, 9, 11`.

**Prerequisites:** `STEP-U17` (`GATE1` frozen `study_opg.yaml`).

**Estimated difficulty, wall-time, and GPU budget (provisional):** High (compute volume) | `3–4` Kaggle sessions (`~16–24 T4 GPU hrs`) | `~20.0 GPU hrs`.

**Parallelizable and ownership:** Runs **simultaneously in parallel** with Shabah's `STEP-U22` (`Seed 2` on second Kaggle account!) | **Akhtaruzzaman Anik**.

**Inputs:** Frozen `odunlearn/configs/study_opg.yaml` (`Rule 1`) and Private Kaggle `opg-canonical-7457`.

**Expected outputs:** Off-Git `10` `{model.pt, train_info.json}` folders under `odunlearn/runs/opg_study/seed1/` (mirrored to Private Kaggle `eau-yolo11s-seed1-models`) and Git-tracked `01_Project_Management/reviews/seed1_all_10_models_manifest.json`.

**Repository/file changes:** Adds `01_Project_Management/reviews/seed1_all_10_models_manifest.json`; appends session rows to `compute_ledger.csv`.

**Execution procedure:**
1. Verify `study_opg.yaml` `SHA-256` against `gate1_config_freeze.json` on Anik's Kaggle kernel (`ultralytics==8.4.216`).
2. Execute `Seed 1` base/gold trainings in `3–4` bounded sessions (`<= 3–4` models/session, `OS §13.2`, using a thin read-only seed-1 runner wrapper over frozen `study_opg.yaml` since `run_study.py` takes `--requests` & `--methods`; note `sample` request ID for `seed = 1` is `sample-0.1-s1` per `data.py:248`).
3. Download all `10` `{model.pt, train_info.json}` pairs to local off-Git `odunlearn/runs/opg_study/seed1/`, mirror to Private Kaggle `eau-yolo11s-seed1-models`, and run `scripts_opg/audit_model_checkpoints.py` emitting `seed1_all_10_models_manifest.json`.

**Planning/review prompt:**
> Check `odunlearn/odunlearn/data.py:245-256` (`sample-{frac}-s{seed}`) and `runner.py:86-105` to batch the `10` `Seed 1` trainings cleanly into `<= 8`-hour Kaggle T4 sessions without touching frozen `study_opg.yaml`.

**Implementation prompt:**
> Run `scripts_opg/audit_model_checkpoints.py` on the `10` downloaded `Seed 1` checkpoints (`seed1/original` + `9` golds including `sample-0.1-s1`), generate `01_Project_Management/reviews/seed1_all_10_models_manifest.json`, and log all session telemetry in `compute_ledger.csv`.

**Human-only actions and decisions:** Anik runs the `3–4` Kaggle T4 sessions, downloads `seed1/` checkpoints to local Tier-2 off-Git storage, and shares `eau-yolo11s-seed1-models` privately with Shabah.

**Version-control and off-Git custody expectations:** `seed1_all_10_models_manifest.json` and `compute_ledger.csv` tracked in Git; `.pt` files strictly off-Git (`Rule 3`).

**Documentation and registry updates:** `compute_ledger.csv` updated; `STEP-U21 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `seed1_all_10_models_manifest.json` verifies `10/10` intact `Seed 1` checkpoints (`nc == 5`, `10` distinct `SHA-256` hashes).
- [ ] `sample-0.1-s1` gold trained on `Seed 1`'s site-stratified `90%` `GroupID` retain split.
- [ ] `check_git_custody.py` and `validate_eau_repo.py` return `PASS`.

**Common mistakes:** Passing `--requests sample-0.1-s0` instead of `sample-0.1-s1` when running `Seed 1` (`runner.py` filters `requests(seed)` by `r.rid`).

**Recovery procedure:** Re-run with `--requests sample-0.1-s1 --methods original` if `sample-0.1-s1` was skipped.

**Definition of Done:** All `10` `Seed 1` base/gold `YOLO11s` detectors verified and archived (`Rule 3`).

**Next step:** [STEP-U22](#step-u22)

---

<a id="step-u22"></a>
## STEP-U22 — Train `Seed 2` `original` and all `9` gold detectors on Shabah's Kaggle account + `30/30` `SHA-256` verification

**Objective:** Train all `10` **`Seed 2`** `YOLO11s` detectors (`seed2/original/model.pt` + `9` golds including `sample-0.1-s2`) on Shabah's Kaggle T4 account under Gate-1-frozen `study_opg.yaml` (`Rule 1`), then consolidate all `30` `YOLO11s` checkpoints (`Seeds 0, 1, 2`) in [`01_Project_Management/reviews/all_30_yolo11s_models_manifest.json`](file:///E:/OPG_Unlearning/01_Project_Management/reviews) verifying **`30/30` globally unique `SHA-256` digests**.

**Why this step exists:** Completes the `30`-oracle `3`-seed `YOLO11s` backbone (`Protocol PDF p. 9`) in half the calendar weeks via dual-account parallelism while mechanically proving that `Seeds 0, 1, 2` did not accidentally reuse identical seeds or copied weights.

**Governing section references:** `OS §5.1`–`5.4`, `OS §11.2` (`Rule 3`), `OS §13.2`–`13.3`; `Protocol PDF pp. 4, 7, 9, 11`.

**Prerequisites:** `STEP-U17` (`GATE1` frozen `study_opg.yaml`) and `STEP-U21` (for the final `30/30` cross-seed audit).

**Estimated difficulty, wall-time, and GPU budget (provisional):** High (compute volume) | `3–4` Kaggle sessions (`~16–24 T4 GPU hrs`) | `~20.0 GPU hrs`.

**Parallelizable and ownership:** Runs **simultaneously in parallel** with Anik's `STEP-U21` | **Mahajub Al Shabah** (consolidated `30/30` audit with Akhtaruzzaman Anik).

**Inputs:** Frozen `odunlearn/configs/study_opg.yaml` (`Rule 1`), Private Kaggle `opg-canonical-7457`, plus `Seed 0` (`STEP-U18`) and `Seed 1` (`STEP-U21`) manifests.

**Expected outputs:** Off-Git `10` `{model.pt, train_info.json}` folders under `odunlearn/runs/opg_study/seed2/` (mirrored to Private Kaggle `eau-yolo11s-seed2-models`) and Git-tracked `01_Project_Management/reviews/all_30_yolo11s_models_manifest.json`.

**Repository/file changes:** Adds `01_Project_Management/reviews/all_30_yolo11s_models_manifest.json`; appends session rows to `compute_ledger.csv`.

**Execution procedure:**
1. Verify `study_opg.yaml` `SHA-256` and `ultralytics==8.4.216` on Shabah's Kaggle kernel (`kaggle_session_setup.sh`).
2. Execute `Seed 2` base/gold trainings in `3–4` bounded sessions (`sample-0.1-s2` for `Seed 2`).
3. Sync `seed2/` checkpoints to local Tier-2 `odunlearn/runs/opg_study/seed2/` and Tier-3 Private Kaggle vault (`eau-yolo11s-checkpoints-v1` holding all `30` models), then run `scripts_opg/audit_model_checkpoints.py` across `seed0/`, `seed1/`, and `seed2/` asserting **`len(unique_sha256) == 30`**.

**Planning/review prompt:**
> Verify cross-account parity (`ultralytics==8.4.216`, `opg-canonical-7457` `caf2f463...`, `study_opg.yaml` `gate1_config_freeze.json` hash) before launching `Seed 2` on Shabah's Kaggle account, and verify `audit_model_checkpoints.py` checks global `30/30` `SHA-256` uniqueness.

**Implementation prompt:**
> Run `scripts_opg/audit_model_checkpoints.py` across all `30` `YOLO11s` checkpoints (`seed0, seed1, seed2`), emit `01_Project_Management/reviews/all_30_yolo11s_models_manifest.json` asserting `30/30` distinct `SHA-256` hashes and valid `train_info.json` metadata, and update `compute_ledger.csv`.

**Human-only actions and decisions:** Shabah executes the `Seed 2` Kaggle T4 sessions; Anik & Shabah consolidate all `30` `{model.pt, train_info.json}` folders into Tier-2 local off-Git storage and Tier-3 Private Kaggle storage (`eau-yolo11s-checkpoints-v1`).

**Version-control and off-Git custody expectations:** `all_30_yolo11s_models_manifest.json` tracked in Git; all `30` `.pt` checkpoints strictly off-Git (`Rule 3`).

**Documentation and registry updates:** `compute_ledger.csv` updated; `STEP-U22 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `all_30_yolo11s_models_manifest.json` confirms `30` checkpoints (`3` seeds × `10` slots) with **`30/30` distinct `SHA-256` hashes**.
- [ ] Every checkpoint has a companion `train_info.json` with positive `seconds` and `best_epoch`.
- [ ] `check_git_custody.py` and `validate_eau_repo.py` return `PASS`.

**Common mistakes:** Accidentally copying `seed1/original/model.pt` into `seed2/original/model.pt` (`SHA-256` collision caught immediately by `30/30` uniqueness assertion!).

**Recovery procedure:** Retrain any colliding or corrupted slot from scratch under its true integer `seed`.

**Definition of Done:** All `30` `3`-seed `YOLO11s` base and gold detectors trained, verified distinct, and vaulted (`Rule 3`).

**Next step:** [STEP-U23](#step-u23)

---

<a id="step-u23"></a>
## STEP-U23 — Execute `Seeds 1 & 2` unlearning (`268` rows), merge `402`-row `3`-seed ledger, and run unmodified `summarise.py` (`Rule 4`)

**Objective:** Execute full unlearning, site-filtered `evaluate.py`, `mia.py`, `KL_forget`, and `3`-epoch `relearn.py` across all `9` requests for **`Seed 1` (`134` rows)** and **`Seed 2` (`134` rows)** (`Protocol PDF p. 9` Step `5`), merge with `Seed 0` (`134` rows) via `scripts_opg/merge_and_audit_results.py` into the deduplicated **`402`-row** off-Git `odunlearn/runs/opg_study/results.jsonl`, and execute **100% unmodified** `odunlearn/scripts/summarise.py` (`Protocol PDF p. 9` Step `6`, **`Rule 4`**) into [`04_Analysis_Figures/reports_tracked/opg_yolo11s/`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked).

**Why this step exists:** Produces the definitive `3`-seed primary OPG empirical ledger (`402` rows) and mechanical `H1, H3a, H3, H2, H5, H4` verdicts (`hypotheses.json`) governed by `Rule 4`.

**Governing section references:** `OS §1.2` (`PF23`), `OS §1.5` (`Rules 1, 3, 4`), `OS §7.1`–`7.4`, `OS §11.2`, `OS §13.2`; `Protocol PDF pp. 2, 7, 9, 11`.

**Prerequisites:** `STEP-U19` (`Seed 0` `134` rows) and `STEP-U22` (`30/30` base/gold models) `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `2` parallel Kaggle T4 sessions (`~2.5 hrs` × `2` = `~5.0 GPU hrs`) | `~5.0 GPU hrs`.

**Parallelizable and ownership:** `Seed 1` unlearning on Anik's T4 + `Seed 2` unlearning on Shabah's T4 simultaneously | **Mahajub Al Shabah** (lead auditor) & **Akhtaruzzaman Anik**.

**Inputs:** Frozen `odunlearn/configs/study_opg.yaml` (`Rule 1`) and mounted `eau-yolo11s-checkpoints-v1` (`30` models).

**Expected outputs:** Off-Git `402`-row `odunlearn/runs/opg_study/results.jsonl` + `run_provenance.json`; Git-tracked `scripts_opg/merge_and_audit_results.py`, `01_Project_Management/reviews/opg_yolo11s_results_manifest.json`, and `04_Analysis_Figures/reports_tracked/opg_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}`.

**Repository/file changes:** Adds `scripts_opg/merge_and_audit_results.py`, `opg_yolo11s_results_manifest.json`, and `04_Analysis_Figures/reports_tracked/opg_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}`.

**Execution procedure:**
1. Run `python scripts/run_study.py configs/study_opg.yaml` on `Seed 1` (`results_seed1.jsonl`, `134` rows) and `Seed 2` (`results_seed2.jsonl`, `134` rows) with all `30` `model.pt` + `train_info.json` files mounted so `train_detector` completes in `0.0s` and only unlearning/evaluation runs.
2. Author and execute `scripts_opg/merge_and_audit_results.py`:
   - Merges `results_seed{0,1,2}.jsonl` in canonical `(seed, request, method)` order into off-Git `odunlearn/runs/opg_study/results.jsonl`.
   - Asserts `len == 402` (`3 × 134`, or exact `GATE1`-frozen equivalent), `0` duplicate keys, `3/3` seed symmetry for every `(kind, method)` cell, and `0` unexpected NaNs.
   - Verifies `odunlearn/odunlearn/stats.py` normalized `SHA-256` matches `00_Protocol/odunlearn_original_snapshot.zip` (`Rule 4`!).
3. Run verbatim (`Protocol PDF p. 9` #6):
   `python odunlearn/scripts/summarise.py odunlearn/runs/opg_study/results.jsonl --out 04_Analysis_Figures/reports_tracked/opg_yolo11s` and archive `results.jsonl` + `run_provenance.json` in Tier-2/Tier-3 off-Git storage (`Rule 3`).

**Planning/review prompt:**
> Review `odunlearn/scripts/summarise.py` and `odunlearn/odunlearn/stats.py:91-169` to design `scripts_opg/merge_and_audit_results.py` verifying `3`-seed symmetry (`402` rows), `0` duplicate triples, `Rule 4` `stats.py` integrity, and `Rule 3` `run_provenance.json` archival.

**Implementation prompt:**
> Implement and execute `scripts_opg/merge_and_audit_results.py` to merge `results_seed{0,1,2}.jsonl` into off-Git `odunlearn/runs/opg_study/results.jsonl`, write `01_Project_Management/reviews/opg_yolo11s_results_manifest.json`, and run unmodified `odunlearn/scripts/summarise.py` outputting to `04_Analysis_Figures/reports_tracked/opg_yolo11s/`.

**Human-only actions and decisions:** Anik (`Seed 1`) and Shabah (`Seed 2`) execute the T4 unlearning sessions, archive `results.jsonl` in the off-Git research store (`Rule 3`), and inspect `opg_yolo11s/hypotheses.json` without editing any threshold (`Rule 4`).

**Version-control and off-Git custody expectations:** `merge_and_audit_results.py`, `opg_yolo11s_results_manifest.json`, and `reports_tracked/opg_yolo11s/*.{csv,json}` tracked in Git; `402`-row `results.jsonl` vaulted in Tier-2/Tier-3 off-Git stores (`Rule 3`).

**Documentation and registry updates:** Log `5.0` T4 hrs in `compute_ledger.csv`; mark `STEP-U23 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `opg_yolo11s/results_flat.csv` contains exact `402` data rows (`134 × 3` seeds) with `0` duplicate `(seed, request, method)` keys.
- [ ] `opg_yolo11s/hypotheses.json` contains all `6` mechanical entries (`H1, H3a, H3, H2, H5, H4`) generated by **100% unmodified** `stats.py` (`Rule 4`).
- [ ] Off-Git `odunlearn/runs/opg_study/run_provenance.json` records exact `git_commit`, `config_sha256`, and `results_jsonl_sha256` (`Rule 3`).

**Common mistakes:** Concatenating overlapping `results.jsonl` files without deduplication (`RISK-U08`, corrupting `mean_seed` in `stats.py`!), or altering any tolerance in `stats.py` after seeing a negative verdict (`Rule 4` violation!).

**Recovery procedure:** Re-run `merge_and_audit_results.py` from clean per-seed `results_seed{0,1,2}.jsonl` exports and verify `402` unique keys.

**Definition of Done:** Complete `3`-seed primary OPG benchmark (`402` rows) mechanically summarized under `Rule 4`.

**Next step:** [STEP-U24](#step-u24)

---

<a id="step-u24"></a>
## STEP-U24 — **`GATE2` Assessment**: `3`-seed `H1`–`H5` audit, Protocol framing branch, and Q1 venue lock (`DEC-U10`–`U12`)

**Objective:** Convene **Protocol Gate 2** (`Protocol PDF p. 11`: *"Gate 2: H1–H3: framing"*) with **Ms Faiza Feroz** and **Israt Jahan**, review verbatim `04_Analysis_Figures/reports_tracked/opg_yolo11s/hypotheses.json` and `endpoints.csv` (`Rule 4`), apply Ms Faiza Feroz's exact framing branch (*"If Gate 2 shows H3 unsupported but H2 supported, lead the paper with class-level entanglement"*), and lock `DEC-U10` (`YOLOv8s` scope), `DEC-U11` (`PASCAL VOC` scope), and `DEC-U12` (primary & backup Q1 journal).

**Why this step exists:** Directly executes the **second Go/No-Go & Framing Gate (`Gate 2`)** in `Protocol PDF p. 11`, aligning the team and supervisors on empirical truth and Weeks 8–9 generality scope before launching `Stage S07`–`S08`.

**Governing section references:** `OS §1.5` (`Rule 4`), `OS §1.6` (`DEC-U10`–`U12`), `OS §10.1`, `OS §12.1`, `OS §14.1` (`GATE2`), `OS §14.3` (`Playbooks A`–`C`); `Protocol PDF pp. 2, 11`.

**Prerequisites:** `STEP-U20` and `STEP-U23` both `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low–Medium | `45 min` + Supervisor Gate 2 meeting | `0.0 GPU hrs`.

**Parallelizable and ownership:** Hard supervisory gate | **Ms Faiza Feroz, Israt Jahan, Akhtaruzzaman Anik & Mahajub Al Shabah**.

**Inputs:** `04_Analysis_Figures/reports_tracked/opg_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}`, `STEP_U20_durability_and_h5_audit.md`, and cumulative GPU quota balance in `compute_ledger.csv`.

**Expected outputs:** Signed `01_Project_Management/reviews/GATE2_review.md` (`TU02`), `DEC-U10`–`U12` locked in `decisions.csv`, and `GATE2 = PASS` (or `REFRAME / BRANCH`) in `gates.csv`.

**Repository/file changes:** Adds `01_Project_Management/reviews/GATE2_review.md`; updates `gates.csv`, `decisions.csv`, and `dashboard.md`.

**Execution procedure:**
1. Draft `GATE2_review.md` presenting the `3`-seed `mean ± sd` table across all `9` requests (`site-A..F`, `HC05`, `HC01`, `sample-0.1`) and verbatim `H1, H3a, H3, H2, H5, H4` verdicts from `hypotheses.json`.
2. Present `GATE2_review.md` to **Ms Faiza Feroz** and **Israt Jahan** (`Protocol PDF p. 11`: *"Supervisors: sign off the class map and both gates"*) to lock:
   - **Narrative Lead (`Protocol p. 11`):** Unified site + class entanglement if both `H3` and `H2` are supported; **class-level entanglement (`H2`) + honest multi-site benchmark (`Lethe` or negative `H3`)** if `H3` is unsupported while `H2` is supported.
   - **`DEC-U10` (`YOLOv8s` matrix):** Full `9` requests × `3` seeds vs stratified representative subset based on measured T4 hours/model.
   - **`DEC-U11` (`PASCAL VOC` subset)** & **`DEC-U12` (Primary Q1 Venue: *MedIA* / *IEEE TMI* / *Pattern Recognition*)**.
3. Update `decisions.csv` and `gates.csv`, and cut annotated tag `v0.3.0-gate2-3seed-complete`.

**Planning/review prompt:**
> Audit `04_Analysis_Figures/reports_tracked/opg_yolo11s/hypotheses.json`, `Protocol PDF pp. 2, 11`, and `OS §10.1` to prepare `GATE2_review.md` with clear, non-defensive framing options for `DEC-U10`, `DEC-U11`, and `DEC-U12`.

**Implementation prompt:**
> Generate `01_Project_Management/reviews/GATE2_review.md` (`TU02`), record the Supervisor-approved options for `DEC-U10`, `DEC-U11`, and `DEC-U12` as `LOCKED` in `01_Project_Management/decisions.csv`, update `GATE2` in `gates.csv`, and run `validate_eau_repo.py`.

**Human-only actions and decisions:** **Ms Faiza Feroz** and **Israt Jahan** sign off `GATE2_review.md`, narrative framing, and Q1 target journal (`DEC-U12`).

**Version-control and off-Git custody expectations:** `GATE2_review.md`, `decisions.csv`, and `gates.csv` tracked in Git (`v0.3.0-gate2-3seed-complete`).

**Documentation and registry updates:** `decisions.csv` (`DEC-U10..U12 = LOCKED`), `gates.csv` (`GATE2` assessed), `dashboard.md` (`Stage S06 = COMPLETED`).

**Verification checklist:**
- [ ] All `6` pre-registered `H1`–`H5` results reported verbatim in `GATE2_review.md` (`Rule 4`).
- [ ] `DEC-U10`, `DEC-U11`, and `DEC-U12` all `LOCKED` in `decisions.csv`.
- [ ] Supervisor co-signatures recorded in `GATE2_review.md` and `gates.csv`.

**Common mistakes:** Deferring Q1 journal selection (`DEC-U12`) until Week 12, causing figure column-width and word-limit rework.

**Recovery procedure:** Resolve any supervisor question on `site-D` majority removal or `H4` durability before starting `Stage S07`–`S08`.

**Definition of Done:** `Gate 2` signed off by Supervisors; Weeks 8–9 Generality Suite (`Stages S07`–`S08`) unlocked.

**Next step:** [STEP-U25](#step-u25) *(can run in parallel with [STEP-U27](#step-u27) and [STEP-U29](#step-u29))*

---

<a id="stage-s07"></a>
# Stage `S07` — Week 8 `GS-LoRA` YOLO Adapter Implementation & `3`-Seed Benchmark (`STEP-U25`–`STEP-U26`)

---

<a id="step-u25"></a>
## STEP-U25 — Implement `odunlearn/odunlearn/unlearn/gslora.py` and deterministic CPU `test_gslora.py`

**Objective:** Implement the CVPR-2024 **Group-Sparse LoRA (`GS-LoRA`, Zhao et al., 2024)** YOLO detector adapter baseline (`Protocol PDF pp. 1, 6, 11`: *"GS-LoRA is not implemented yet. Adding it as a YOLO adapter baseline is a good task for one student"*) in `odunlearn/odunlearn/unlearn/gslora.py`, register `"gslora"` in [`odunlearn/odunlearn/unlearn/methods.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/unlearn/methods.py), and write `>= 16` deterministic CPU unit tests in `odunlearn/tests/test_gslora.py`.

**Why this step exists:** Benchmarks `EAU` head-to-head against a dedicated CVPR-2024 vision/COCO-detection unlearning method under **100% identical `5`-epoch step-budget, `_MaskedBCE`, and `set_bn_eval` fairness invariants (`OS §6.4`)** while leaving `odunlearn/odunlearn/stats.py` 100% untouched (`Rule 4`).

**Governing section references:** `OS §1.6` (`DEC-U09`), `OS §6.4`, `OS §6.6`; `Protocol PDF pp. 1, 6, 10–11`.

**Prerequisites:** `STEP-U10` (`STEP_U25_gslora_spec.md` locked) and `STEP-U24` (`GATE2` complete).

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium–High | `2.5 hrs` (local CPU coding & testing) | `0.0 GPU hrs`.

**Parallelizable and ownership:** Runs in parallel with Anik's `STEP-U27` (`YOLOv8s` base trainings) | **Mahajub Al Shabah** (reviewed by Akhtaruzzaman Anik).

**Inputs:** Locked `01_Project_Management/reviews/STEP_U25_gslora_spec.md` (`STEP-U10`) and `odunlearn/odunlearn/unlearn/methods.py`.

**Expected outputs:** `odunlearn/odunlearn/unlearn/gslora.py`, `"gslora": m_gslora` entry in `METHODS` (`unlearn/methods.py`), `odunlearn/configs/study_opg_gslora.yaml` (`methods: [gslora]`, `workdir: ../runs/opg_study` or dedicated merge path), `odunlearn/tests/test_gslora.py` (`>= 16` tests passing), and `DEV-0003` logged in `00_Protocol/deviation_log.md` (documenting protocol-planned extension).

**Repository/file changes:** Adds `odunlearn/odunlearn/unlearn/gslora.py`, `odunlearn/tests/test_gslora.py`, and `odunlearn/configs/study_opg_gslora.yaml`; adds `1` registration import/entry in `odunlearn/odunlearn/unlearn/methods.py`; logs `DEV-0003` in `00_Protocol/deviation_log.md` (**`study_opg.yaml` and `stats.py` remain 100% untouched!**).

**Execution procedure:**
1. Implement `ConvLoRALayer`, structural neck/head block grouping (`model.<idx>` for `idx >= 11`), group-lasso penalty $\beta_{\text{gs}} \sum_g \sqrt{\sum_{l \in g} \|B_l\|_F^2 + 10^{-8}}$, `_MaskedBCE` retain loss + bounded forget objective inside `run_steps` (`5 * ceil(|D_f|/8)`, `BS=8`, `AdamW 1e-4`, `set_bn_eval`), and lossless weight folding `merge_and_strip_gslora(student)` in `odunlearn/odunlearn/unlearn/gslora.py` (`OS §6.6`).
2. Register `"gslora": m_gslora` in `odunlearn/odunlearn/unlearn/methods.py` without changing a single line of `m_eau` or existing baselines.
3. Write `odunlearn/tests/test_gslora.py` (`>= 16` CPU unit tests on synthetic `YOLO11s` & `YOLOv8s`) asserting: *(a)* `W_0` frozen (`requires_grad == False`), *(b)* zero-init $B_l = 0$ gives exact `0.0` step-0 output drift, *(c)* group-lasso gradients flow cleanly to $B_l, A_l$, *(d)* exact `5`-epoch step count parity, *(e)* `_MaskedBCE` active on partial-label sites, *(f)* `set_bn_eval` preserves BN running stats, and *(g)* `merge_and_strip_gslora` restores plain `nn.Conv2d` modules with `max |z_merged - z_lora| < 1e-5`.
4. Run `pytest -v tests` from `odunlearn/` (`>= 28 passed, 0 failed`).

**Planning/review prompt:**
> Review `01_Project_Management/reviews/STEP_U25_gslora_spec.md`, `OS §6.4`, `OS §6.6`, and `odunlearn/odunlearn/unlearn/methods.py:107-133, 366-386` to design `unlearn/gslora.py` and `tests/test_gslora.py` while keeping `study_opg.yaml` (`Rule 1`) and `stats.py` (`Rule 4`) 100% unmodified.

**Implementation prompt:**
> Implement `odunlearn/odunlearn/unlearn/gslora.py`, register `"gslora"` in `unlearn/methods.py`, create `odunlearn/configs/study_opg_gslora.yaml` and `odunlearn/tests/test_gslora.py` (`>= 16` tests), log `DEV-0003` in `00_Protocol/deviation_log.md`, and verify `pytest -v tests` and `validate_eau_repo.py` pass `100%`.

**Human-only actions and decisions:** Shabah authors and verifies `gslora.py` against Zhao et al. (CVPR 2024); Anik code-reviews `test_gslora.py` fairness assertions.

**Version-control and off-Git custody expectations:** `gslora.py`, `test_gslora.py`, `study_opg_gslora.yaml`, and `deviation_log.md` tracked in Git.

**Documentation and registry updates:** Log `DEV-0003` in `00_Protocol/deviation_log.md`; mark `STEP-U25 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `Push-Location odunlearn; ..\.venv\Scripts\pytest.exe -v tests; Pop-Location` passes `>= 28` tests (`12` core + `>= 16` `GS-LoRA`, `0` failed).
- [ ] `merge_and_strip_gslora` produces a pure `DetectionModel` checkpoint loadable by `load_detector` with `< 1e-5` numerical difference.
- [ ] `validate_eau_repo.py` confirms `study_opg.yaml` (`Rule 1`) and `stats.py` (`Rule 4`) hashes remain 100% intact!

**Common mistakes:** Leaving custom `ConvLoRALayer` wrappers inside saved checkpoints (breaking Ultralytics serialization) or forgetting `set_bn_eval` (`RISK-U09`).

**Recovery procedure:** Fix any failing fairness/merge unit test in `gslora.py` before running a single GPU minute in `STEP-U26`.

**Definition of Done:** `GS-LoRA` YOLO adapter implemented and `100%` CPU unit-test verified.

**Next step:** [STEP-U26](#step-u26)

---

<a id="step-u26"></a>
## STEP-U26 — Execute `3`-seed OPG `GS-LoRA` benchmark (`27` rows -> `429` combined) and sync `opg_with_gslora/`

**Objective:** Run `GS-LoRA` (`study_opg_gslora.yaml`, including `relearn.methods: [gslora]`) across all `9` OPG requests × `3` seeds (`27` rows, **reusing the existing `30` `YOLO11s` base/gold checkpoints with `0` base retraining!**), merge with the `402` primary rows into a `429`-row combined off-Git `results_with_gslora.jsonl`, and sync unmodified `scripts/summarise.py` reports to [`04_Analysis_Figures/reports_tracked/opg_with_gslora/`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked).

**Why this step exists:** Delivers the complete `3`-seed empirical comparison between `EAU` and CVPR-2024 `GS-LoRA` across site (`6`), class (`2`), and sample (`1`) unlearning (`TAB-U04`, `TAB-U05`, `FIG-U03`–`U04`, `FIG-U07`) while keeping the pre-registered `opg_yolo11s/hypotheses.json` (`STEP-U23`) preserved untouched alongside `opg_with_gslora/`.

**Governing section references:** `OS §6.6`, `OS §7.1`–`7.5`, `OS §11.2` (`Rule 3`); `Protocol PDF pp. 6–7, 11`.

**Prerequisites:** `STEP-U23` and `STEP-U25` both `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `1` Kaggle T4 session (`~2.5–3.5 GPU hrs`) | `~3.0 GPU hrs`.

**Parallelizable and ownership:** Runs on Shabah's Kaggle account in parallel with `STEP-U27`–`U28` | **Mahajub Al Shabah**.

**Inputs:** `odunlearn/configs/study_opg_gslora.yaml` and mounted `eau-yolo11s-checkpoints-v1` (`30` `YOLO11s` checkpoints).

**Expected outputs:** Off-Git `27`-row `results_gslora.jsonl` and merged `429`-row `results_with_gslora.jsonl` + `run_provenance.json`; Git-tracked `04_Analysis_Figures/reports_tracked/opg_with_gslora/{results_flat.csv, endpoints.csv, hypotheses.json}`.

**Repository/file changes:** Populates `04_Analysis_Figures/reports_tracked/opg_with_gslora/{results_flat.csv, endpoints.csv, hypotheses.json}` and `01_Project_Management/reviews/opg_gslora_manifest.json`.

**Execution procedure:**
1. Mount `opg-canonical-7457` and `eau-yolo11s-checkpoints-v1` (`30` models) on Shabah's T4 kernel and run:
   `python scripts/run_study.py configs/study_opg_gslora.yaml --methods gslora` (evaluating `metrics`, `mia`, `KL_forget`, and `3`-epoch `relearn` across all `27` `(seed, request)` cells).
2. Merge the `27` `gslora` rows cleanly with the `402` primary rows (`STEP-U23`) into off-Git `results_with_gslora.jsonl` (`429` rows) via `scripts_opg/merge_and_audit_results.py` (**keeping `reports_tracked/opg_yolo11s/` untouched** so pre-registered `BASELINES` `H3` verdict in `opg_yolo11s/hypotheses.json` is preserved verbatim alongside `opg_with_gslora/`!).
3. Run unmodified `odunlearn/scripts/summarise.py` into `04_Analysis_Figures/reports_tracked/opg_with_gslora/`.

**Planning/review prompt:**
> Verify in `odunlearn/configs/study_opg_gslora.yaml` that `relearn.methods` includes `gslora` and that `runner.py` reuses `seed<k>/original/model.pt` and `seed<k>/<rid>/gold/model.pt` + `gold/records_*.pkl` seamlessly to produce `27` complete `gslora` rows.

**Implementation prompt:**
> Validate the `27`-row `results_gslora.jsonl` and merged `429`-row `results_with_gslora.jsonl` using `scripts_opg/merge_and_audit_results.py`, write `01_Project_Management/reviews/opg_gslora_manifest.json`, and run unmodified `scripts/summarise.py` into `04_Analysis_Figures/reports_tracked/opg_with_gslora/`.

**Human-only actions and decisions:** Shabah executes the `3.0`-hour T4 session and vaults `results_gslora.jsonl` and `results_with_gslora.jsonl` in Tier-2/Tier-3 off-Git storage (`Rule 3`).

**Version-control and off-Git custody expectations:** `reports_tracked/opg_with_gslora/*.{csv,json}` and `opg_gslora_manifest.json` tracked in Git; raw `.jsonl` and `.pt` files off-Git.

**Documentation and registry updates:** Log `3.0` T4 hrs in `compute_ledger.csv`; mark `STEP-U26 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `opg_with_gslora/results_flat.csv` contains exact `429` rows (`402 + 27` `gslora`) with `0` NaNs on `F, R, A, KL_forget, relearn_final`.
- [ ] Pre-registered `reports_tracked/opg_yolo11s/` files remain byte-unchanged.
- [ ] `validate_eau_repo.py` and `check_git_custody.py` return `PASS`.

**Common mistakes:** Overwriting `reports_tracked/opg_yolo11s/` instead of writing `opg_with_gslora/` as an additive directory.

**Recovery procedure:** Restore `reports_tracked/opg_yolo11s/` from Git and re-export `opg_with_gslora/` cleanly.

**Definition of Done:** `3`-seed OPG `GS-LoRA` benchmark complete and summarized (`Stage S07` done).

**Next step:** [STEP-U27](#step-u27)

---

<a id="stage-s08"></a>
# Stage `S08` — Weeks 8–9 `YOLOv8s`, `PASCAL VOC` & Optional `LiRA` Generality + `GATE3` (`STEP-U27`–`STEP-U30`)

---

<a id="step-u27"></a>
## STEP-U27 — Verify `YOLOv8s` neck-hook indices and train `3`-seed `YOLOv8s` base/gold detectors (`DEC-U10`)

**Objective:** Verify via deterministic CPU check that `heads.py` and `RetainProjector(from_layer=11, include_head=False)` hook the exact FPN/PAN neck convolutions on `yolov8s.pt` (`model.11..21`, excluding `Detect` `model.22`), create `odunlearn/configs/study_opg_yolov8s.yaml` inheriting `100%` of Gate-1-frozen `EAU` settings, and train the `3`-seed `YOLOv8s` `original` and `gold` checkpoints (`DEC-U10` scope locked at `GATE2`).

**Why this step exists:** Directly addresses **`RQ5`** (`Protocol PDF pp. 1, 11`: *"Do results hold on a second architecture (YOLOv8s)..."*) testing whether `EAU` generalises across `C2f` (`YOLOv8s`) vs `C3k2 + C2PSA` (`YOLO11s`) detector architectures with **zero hyperparameter retuning**.

**Governing section references:** `OS §1.6` (`DEC-U10`), `OS §5.1`, `OS §8.1`, `OS §13.3`; `Protocol PDF pp. 1, 11`.

**Prerequisites:** `STEP-U24` (`GATE2` locked `DEC-U10`).

**Estimated difficulty, wall-time, and GPU budget (provisional):** High (compute volume) | `3–5` Kaggle T4 sessions (`~18–36 GPU hrs` depending on `DEC-U10` Opt A vs Opt B) | `~26.0 GPU hrs`.

**Parallelizable and ownership:** Runs in parallel with `STEP-U25`–`U26` and `STEP-U29` | **Akhtaruzzaman Anik** (assisted by Shabah on `Seed 2` if Opt A selected).

**Inputs:** `yolov8s.pt` (`ultralytics==8.4.216`), Gate-1-frozen `study_opg.yaml`, and Private Kaggle `opg-canonical-7457`.

**Expected outputs:** `odunlearn/configs/study_opg_yolov8s.yaml`, off-Git `odunlearn/runs/opg_yolov8s/seed{0,1,2}/.../{model.pt, train_info.json}`, and Git-tracked `01_Project_Management/reviews/opg_yolov8s_models_manifest.json`.

**Repository/file changes:** Adds `odunlearn/configs/study_opg_yolov8s.yaml` and `opg_yolov8s_models_manifest.json`; updates `compute_ledger.csv`.

**Execution procedure:**
1. Run a deterministic CPU verification check loading `YOLO("yolov8s.pt")` under `ultralytics==8.4.216`, confirming `len(model.model) == 23` (`Detect` at index `22`), `raw_outputs` shape parity, and `RetainProjector(from_layer=11, include_head=False)` hooking `model.11..21` `Conv2d` layers cleanly.
2. Author `odunlearn/configs/study_opg_yolov8s.yaml` copying `study_opg.yaml` verbatim except `study.weights: yolov8s.pt`, `study.workdir: ../runs/opg_yolov8s`, and `methods` including `gslora` (**zero retuning of `unlearn` hyperparameters!**).
3. Train the `3`-seed `YOLOv8s` `original` and `gold` checkpoints per `DEC-U10` (`<= 4` models/session on Kaggle T4), archive in Tier-2/Tier-3 off-Git stores (`Rule 3`), and emit `opg_yolov8s_models_manifest.json` via `scripts_opg/audit_model_checkpoints.py` verifying `100%` unique `SHA-256` hashes.

**Planning/review prompt:**
> Inspect `odunlearn/odunlearn/heads.py` and `unlearn/projection.py:22-24` on `yolov8s.pt` (`ultralytics==8.4.216`) to confirm `proj_from: 11` hooks only FPN/PAN neck convolutions before authoring `odunlearn/configs/study_opg_yolov8s.yaml`.

**Implementation prompt:**
> Create `odunlearn/configs/study_opg_yolov8s.yaml` with zero hyperparameter retuning relative to `gate1_config_freeze.json`, audit all downloaded `3`-seed `YOLOv8s` base/gold checkpoints via `scripts_opg/audit_model_checkpoints.py` into `01_Project_Management/reviews/opg_yolov8s_models_manifest.json`, and update `compute_ledger.csv`.

**Human-only actions and decisions:** Anik (and Shabah if dual-batched) runs the Kaggle T4 `YOLOv8s` training sessions and vaults checkpoints in off-Git storage (`Rule 3`).

**Version-control and off-Git custody expectations:** `study_opg_yolov8s.yaml` and `opg_yolov8s_models_manifest.json` tracked in Git; `.pt` checkpoints strictly off-Git.

**Documentation and registry updates:** `compute_ledger.csv` updated; `STEP-U27 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] CPU check confirms `RetainProjector` hooks `YOLOv8s` neck convolutions (`model.11..21`) with `0` `Detect` head hooks when `proj_head == False`.
- [ ] `study_opg_yolov8s.yaml` `unlearn:` block matches `gate1_config_freeze.json` `100%` (zero retuning).
- [ ] `opg_yolov8s_models_manifest.json` confirms `100%` unique `SHA-256` hashes across all trained `3`-seed `YOLOv8s` models.

**Common mistakes:** Re-tuning `StyleBank` or `forget_weight` specifically for `YOLOv8s` (destroying the zero-retuning generality claim!).

**Recovery procedure:** Restore `unlearn:` block directly from `study_opg.yaml` if any parameter drifted.

**Definition of Done:** `3`-seed `YOLOv8s` base and gold detectors trained and verified.

**Next step:** [STEP-U28](#step-u28)

---

<a id="step-u28"></a>
## STEP-U28 — Execute `3`-seed `YOLOv8s` zero-retuning unlearning and sync `opg_yolov8s/`

**Objective:** Execute `3`-seed unlearning, `evaluate.py`, `mia.py`, `KL_forget`, and `3`-epoch `relearn.py` on `YOLOv8s` (`odunlearn/configs/study_opg_yolov8s.yaml`, comparing `original, probe_style, finetune, grad_ascent, random_relabel, salun, scrub, bn_recal, suppress, gslora, eau`), archive off-Git `odunlearn/runs/opg_yolov8s/results.jsonl` (`Rule 3`), and sync unmodified `scripts/summarise.py` (`Rule 4`) reports to [`04_Analysis_Figures/reports_tracked/opg_yolov8s/`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked).

**Why this step exists:** Completes the cross-architecture generality leg of **`RQ5`** (`Protocol PDF pp. 1, 11`), populating `TAB-U07` and `FIG-U08a`.

**Governing section references:** `OS §8.1`, `OS §10.3`–`10.4`, `OS §11.2` (`Rule 3`), `OS §1.5` (`Rule 4`); `Protocol PDF pp. 1, 9, 11`.

**Prerequisites:** `STEP-U25` (`gslora.py`) and `STEP-U27` (`YOLOv8s` checkpoints) `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `1–2` Kaggle T4 sessions (`~3.5–4.5 GPU hrs`) | `~4.0 GPU hrs`.

**Parallelizable and ownership:** Parallelizable with `STEP-U29` | **Akhtaruzzaman Anik & Mahajub Al Shabah**.

**Inputs:** `odunlearn/configs/study_opg_yolov8s.yaml` and mounted `3`-seed `YOLOv8s` checkpoints (`STEP-U27`).

**Expected outputs:** Off-Git `odunlearn/runs/opg_yolov8s/results.jsonl` + `run_provenance.json`; Git-tracked `04_Analysis_Figures/reports_tracked/opg_yolov8s/{results_flat.csv, endpoints.csv, hypotheses.json}` and `01_Project_Management/reviews/opg_yolov8s_results_manifest.json`.

**Repository/file changes:** Populates `04_Analysis_Figures/reports_tracked/opg_yolov8s/{results_flat.csv, endpoints.csv, hypotheses.json}` and `opg_yolov8s_results_manifest.json`.

**Execution procedure:**
1. Run `python scripts/run_study.py configs/study_opg_yolov8s.yaml` across all `3` seeds on Kaggle T4.
2. Validate `odunlearn/runs/opg_yolov8s/results.jsonl` via `scripts_opg/sync_offgit_to_tracked.py` (`0` duplicate keys, `3/3` seed symmetry, `0` unexpected NaNs, `run_provenance.json` written).
3. Run unmodified `odunlearn/scripts/summarise.py` into `04_Analysis_Figures/reports_tracked/opg_yolov8s/`.

**Planning/review prompt:**
> Check expected row counts in `study_opg_yolov8s.yaml` (`DEC-U10` scope × `3` seeds) so `sync_offgit_to_tracked.py` validates exact row completeness and `Rule 4` `stats.py` parity.

**Implementation prompt:**
> Audit `odunlearn/runs/opg_yolov8s/results.jsonl` via `scripts_opg/sync_offgit_to_tracked.py`, write `01_Project_Management/reviews/opg_yolov8s_results_manifest.json`, and export unmodified `scripts/summarise.py` reports to `04_Analysis_Figures/reports_tracked/opg_yolov8s/`.

**Human-only actions and decisions:** Anik/Shabah execute the T4 unlearning run and vault `opg_yolov8s/results.jsonl` in Tier-2/Tier-3 off-Git storage (`Rule 3`).

**Version-control and off-Git custody expectations:** Flat reports in `reports_tracked/opg_yolov8s/` tracked in Git; raw `results.jsonl` and `records_*.pkl` off-Git.

**Documentation and registry updates:** Log `4.0` T4 hrs in `compute_ledger.csv`; mark `STEP-U28 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `reports_tracked/opg_yolov8s/{results_flat.csv, endpoints.csv, hypotheses.json}` present with `3/3` seed completeness and `0` NaNs.
- [ ] Off-Git `odunlearn/runs/opg_yolov8s/run_provenance.json` written (`Rule 3`).
- [ ] `validate_eau_repo.py` and `check_git_custody.py` return `PASS`.

**Common mistakes:** Mixing `YOLO11s` and `YOLOv8s` rows in the same `workdir`.

**Recovery procedure:** Keep `workdir: ../runs/opg_yolov8s` strictly isolated and re-run any missing triple idempotently.

**Definition of Done:** `3`-seed `YOLOv8s` cross-architecture benchmark complete and summarized.

**Next step:** [STEP-U29](#step-u29)

---

<a id="step-u29"></a>
## STEP-U29 — Build deterministic `5`-class co-occurring `PASCAL VOC` pool (`voc_manifest_audit.json`) and run `3`-seed study (`DEC-U11`)

**Objective:** Execute the second half of **`RQ5`** (`Protocol PDF pp. 1, 10–11`: *"...and a non-dental benchmark"* / *"Weeks 8–9 Generality: VOC subset"*) by authoring `scripts_opg/prepare_voc_cooccur.py` to build the deterministic `5`-class co-occurring `PASCAL VOC 2007+2012` benchmark (`person, chair, diningtable, bottle, pottedplant` across `3` synthetic domain/partial-label sites `VOC_A, VOC_B, VOC_C`, audited in [`03_Data_Custody/voc_manifest_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody)), running the `3`-seed `YOLO11s` (`640px`) study (`odunlearn/configs/study_voc.yaml`), and syncing unmodified `scripts/summarise.py` reports to [`04_Analysis_Figures/reports_tracked/voc_yolo11s/`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked).

**Why this step exists:** Proves on natural RGB photography with dense multi-object indoor overlap (`> 60%` co-occurrence on `class-person` images) that `EAU` is a general dense-detector unlearning framework rather than a dental-specific heuristic (`TAB-U07`, `FIG-U08b`).

**Governing section references:** `OS §1.6` (`DEC-U11`), `OS §8.2`, `OS §10.3`–`10.4`, `OS §11.2` (`Rule 3`); `Protocol PDF pp. 1, 10–11`.

**Prerequisites:** `STEP-U24` (`GATE2` locked `DEC-U11`) and `STEP-U25` (`gslora.py`).

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium–High | `1.5 hrs` prep + `1` Kaggle T4 session (`~7–9 GPU hrs` total at `640px`) | `~8.0 GPU hrs`.

**Parallelizable and ownership:** Runs in parallel with `STEP-U27`–`U28` | **Akhtaruzzaman Anik** (dataset script & base training) & **Mahajub Al Shabah** (unlearning & summary audit).

**Inputs:** Public `PASCAL VOC 2007+2012` archives (downloaded directly inside Kaggle/local off-Git `data/voc_cooccur/`) and Gate-1-frozen `EAU` hyperparameters (`OS §8.2`).

**Expected outputs:** `scripts_opg/prepare_voc_cooccur.py`, `odunlearn/configs/harmonise_voc.yaml`, `odunlearn/configs/study_voc.yaml`, Git-tracked `03_Data_Custody/voc_manifest_audit.json`, off-Git `odunlearn/runs/voc_yolo11s/results.jsonl` + `15` `640px` base/gold models, and Git-tracked `04_Analysis_Figures/reports_tracked/voc_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}`.

**Repository/file changes:** Adds `scripts_opg/prepare_voc_cooccur.py`, `odunlearn/configs/harmonise_voc.yaml`, `odunlearn/configs/study_voc.yaml`, `03_Data_Custody/voc_manifest_audit.json`, `01_Project_Management/reviews/voc_yolo11s_manifest.json`, and `04_Analysis_Figures/reports_tracked/voc_yolo11s/*`.

**Execution procedure:**
1. Write `scripts_opg/prepare_voc_cooccur.py` (`OS §8.2`) parsing `VOC2007+2012` XML annotations onto `{0: person, 1: chair, 2: diningtable, 3: bottle, 4: pottedplant}`, assigning deterministic `GroupID`/stem hashes to `VOC_A` (`[1,1,1,1,1]`, clean sRGB), `VOC_B` (`[1,1,1,0,0]`, warm indoor $\gamma=1.25$), and `VOC_C` (`[1,1,0,1,1]`, cool noisy $\gamma=0.82, \sigma=0.03$), asserting `0` split leakage, and writing `03_Data_Custody/voc_manifest_audit.json` (recording exact image counts and `class-person` co-occurrence rate).
2. Create `odunlearn/configs/harmonise_voc.yaml` and `odunlearn/configs/study_voc.yaml` (`imgsz: 640, epochs: 60, patience: 15, batch: 16`, requests: `site-VOC_B`, `class-person`, `class-pottedplant`, `sample-0.1`, methods: `original, probe_style, finetune, grad_ascent, random_relabel, salun, scrub, bn_recal, suppress, gslora, eau`, **zero retuning of `EAU` weights/masks!**).
3. Execute `python scripts/run_study.py configs/study_voc.yaml` across `Seeds 0, 1, 2` on Kaggle T4, archive checkpoints and `results.jsonl` in off-Git storage (`Rule 3`), and export unmodified `scripts/summarise.py` reports to `04_Analysis_Figures/reports_tracked/voc_yolo11s/`.

**Planning/review prompt:**
> Review `OS §8.2` and `odunlearn/odunlearn/data.py` to design `scripts_opg/prepare_voc_cooccur.py`, `harmonise_voc.yaml`, and `study_voc.yaml` so `_MaskedBCE`, `StyleBank`, and `voting_mask` run seamlessly on `5`-class `PASCAL VOC` with zero edits to core `odunlearn` modules.

**Implementation prompt:**
> Implement `scripts_opg/prepare_voc_cooccur.py`, `harmonise_voc.yaml`, and `study_voc.yaml`, verify `03_Data_Custody/voc_manifest_audit.json` confirms `0` leakage and `> 60%` co-occurrence on `class-person`, and sync the `3`-seed T4 run into `04_Analysis_Figures/reports_tracked/voc_yolo11s/` via `sync_offgit_to_tracked.py`.

**Human-only actions and decisions:** Anik & Shabah run the `PASCAL VOC` T4 session (`~8 GPU hrs`) and archive `voc_yolo11s/` checkpoints and `results.jsonl` in the off-Git research store (`Rule 3`).

**Version-control and off-Git custody expectations:** Scripts, `.yaml` configs, `voc_manifest_audit.json`, and `reports_tracked/voc_yolo11s/` tracked in Git; `data/voc_cooccur/` pixels and `odunlearn/runs/voc_yolo11s/` weights/JSONL strictly off-Git.

**Documentation and registry updates:** Log `8.0` T4 hrs in `compute_ledger.csv`; mark `STEP-U29 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `03_Data_Custody/voc_manifest_audit.json` confirms `0` cross-split leaks and `> 60%` retained-object co-occurrence on `class-person` forget images.
- [ ] `reports_tracked/voc_yolo11s/{results_flat.csv, endpoints.csv, hypotheses.json}` complete across all `3` seeds with `0` NaNs.
- [ ] `check_git_custody.py` (`0` VOC `.jpg`s or `.pt`s in Git) and `validate_eau_repo.py` return `PASS`.

**Common mistakes:** Committing `VOCdevkit` `.jpg` images into Git or forgetting to mask unannotated classes on `VOC_B` and `VOC_C` in `harmonise_voc.yaml`.

**Recovery procedure:** Purge any untracked images outside `data/voc_cooccur/` and re-verify `voc_manifest_audit.json`.

**Definition of Done:** Non-dental `5`-class `PASCAL VOC` `3`-seed generality benchmark verified and summarized.

**Next step:** [STEP-U30](#step-u30)

---

<a id="step-u30"></a>
## STEP-U30 — Execute optional `1 site + 1 class` shadow `LiRA` (`DEC-U13`) and complete **`GATE3` Assessment**

**Objective:** Lock and execute `DEC-U13` per `Protocol PDF p. 7` (*"Full LiRA with 8 to 16 shadow detectors is an optional extension on one site and one class request only, because of cost"* — scoped strictly to **`site-B` and `class-HC05_Implant`**, `seed = 0`, if `>= 10` T4 GPU hours remain; otherwise formally documented per `Protocol PDF p. 10`), then compile [`01_Project_Management/reviews/GATE3_review.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews) (`TU02`) to close **`GATE3`** (`R3` Multi-Seed Oracle & Generality Completeness).

**Why this step exists:** Completes all empirical GPU work across the entire 12-week study (`YOLO11s` `3` seeds + `GS-LoRA` + `YOLOv8s` + `PASCAL VOC` + optional `1 site + 1 class` `LiRA`) while strictly obeying Ms Faiza Feroz's cost boundary (`never > 1 site + 1 class` for shadow `LiRA`).

**Governing section references:** `OS §1.6` (`DEC-U13`), `OS §7.2`, `OS §8.3`, `OS §9.2` (`R3`), `OS §14.1` (`GATE3`); `Protocol PDF pp. 7, 10–11`.

**Prerequisites:** `STEP-U26`, `STEP-U28`, and `STEP-U29` all `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `60 min` + optional `1` Kaggle T4 session (`0.0` or `~8.5 GPU hrs`) | `0.0–8.5 GPU hrs`.

**Parallelizable and ownership:** Closes Weeks 8–9 Generality Suite | **Mahajub Al Shabah & Akhtaruzzaman Anik**.

**Inputs:** `compute_ledger.csv` remaining quota, `seed0` `site-B` & `class-HC05_Implant` unlearned checkpoints, and `reports_tracked/{opg_yolo11s, opg_with_gslora, opg_yolov8s, voc_yolo11s}/`.

**Expected outputs:** Locked `DEC-U13` (`scripts_opg/run_shadow_lira.py` + `04_Analysis_Figures/reports_tracked/lira_vs_goldcal_summary.json` if Opt A executed), signed `01_Project_Management/reviews/GATE3_review.md`, and `GATE3 = PASS` in `gates.csv`.

**Repository/file changes:** Adds `GATE3_review.md` (+ `scripts_opg/run_shadow_lira.py` and `lira_vs_goldcal_summary.json` if Opt A); updates `decisions.csv` (`DEC-U13 -> LOCKED`), `gates.csv`, and `dashboard.md`.

**Execution procedure:**
1. Audit cumulative T4 GPU balance in `compute_ledger.csv` to lock `DEC-U13`:
   - **Opt A (`>= 10` GPU hrs available):** Author and run `scripts_opg/run_shadow_lira.py` (`OS §8.3`) training `8–16` `640px` `YOLO11s` shadow detectors strictly on **`site-B` and `class-HC05_Implant`** (`seed = 0`) in off-Git `runs/lira_shadow/`, computing parametric Gaussian log-likelihood ratio `AUC`, `tpr@1%`, `tpr@5%`, and Spearman rank correlation $\rho$ against single-reference `gold_cal` (`mia.py`), saved to `04_Analysis_Figures/reports_tracked/lira_vs_goldcal_summary.json`.
   - **Opt B (`< 10` GPU hrs remaining):** Lock `DEC-U13 = Opt B` and document single-reference `gold_cal` scope transparently per `Protocol PDF p. 10`.
2. Verify `04_Analysis_Figures/reports_tracked/` holds complete, non-NaN report triads (`results_flat.csv, endpoints.csv, hypotheses.json`) for all `4` core tracks (`opg_yolo11s`, `opg_with_gslora`, `opg_yolov8s`, `voc_yolo11s`).
3. Compile `GATE3_review.md`, mark `GATE3 = PASS` in `gates.csv`, and cut annotated tag `v0.4.0-gate3-generality-complete` (`R3` achieved; **zero further GPU training required in Stages `S09`–`S12`!**).

**Planning/review prompt:**
> Review `Protocol PDF pp. 7, 10`, `OS §8.3`, and `04_Analysis_Figures/reports_tracked/` completeness to lock `DEC-U13` within the strict `1 site + 1 class` boundary and verify all `GATE3` (`R3`) requirements.

**Implementation prompt:**
> Execute the chosen `DEC-U13` option (`scripts_opg/run_shadow_lira.py` -> `lira_vs_goldcal_summary.json` on `site-B` & `class-HC05_Implant` if Opt A), generate `01_Project_Management/reviews/GATE3_review.md` (`TU02`), update `decisions.csv` and `gates.csv` (`GATE3 = PASS`), and run `validate_eau_repo.py` + `check_git_custody.py`.

**Human-only actions and decisions:** Shabah & Anik lock `DEC-U13`, run the optional `1`-session shadow `LiRA` check if Opt A is chosen, and sign off `GATE3_review.md`.

**Version-control and off-Git custody expectations:** `GATE3_review.md` (and `lira_vs_goldcal_summary.json`) tracked in Git; any `runs/lira_shadow/*.pt` checkpoints remain strictly off-Git (`Rule 3`).

**Documentation and registry updates:** `decisions.csv` (`DEC-U13 = LOCKED`), `gates.csv` (`GATE3 = PASS`), `compute_ledger.csv`, `dashboard.md` (`R3` achieved!).

**Verification checklist:**
- [ ] All `4` report directories (`opg_yolo11s`, `opg_with_gslora`, `opg_yolov8s`, `voc_yolo11s`) verified complete under `04_Analysis_Figures/reports_tracked/`.
- [ ] `DEC-U13` is `LOCKED` (strictly `<= 1` site + `1` class if Opt A executed, `Protocol PDF p. 7`).
- [ ] `GATE3 == PASS` in `gates.csv`, `validate_eau_repo.py` == `PASS`, and `check_git_custody.py` == `PASS`.

**Common mistakes:** Expanding shadow `LiRA` to all `9` requests (`> 80` wasted GPU hours explicitly warned against on `Protocol PDF p. 7`!).

**Recovery procedure:** Hardcode `ALLOWED_LIRA_REQUESTS = {"site-B", "class-HC05_Implant"}` inside `run_shadow_lira.py`.

**Definition of Done:** All GPU experiments across the entire project completed, vaulted (`Rule 3`), and verified (`R3` achieved).

**Next step:** [STEP-U31](#step-u31)


---

<a id="stage-s09"></a>
# Stage `S09` — Week 10 Statistical Synthesis, Error Taxonomy & Automated Figures (`STEP-U31`–`STEP-U34`)

---

<a id="step-u31"></a>
## STEP-U31 — Run `GroupID` `paired_gap_ci` (`B=1,000`) and `N=9` `Friedman + Nemenyi` tests (`run_friedman_nemenyi.py`)

**Objective:** Author and execute `scripts_opg/run_friedman_nemenyi.py` implementing `Protocol PDF p. 7` (*"Group-level bootstrap CIs (1000 resamples over GroupID) are available per model, and paired bootstrap CIs of method minus gold on identical resamples via `paired_gap_ci`. For method rankings across the 9 requests, use a Friedman test with Nemenyi post-hoc; do not run per-cell t-tests"*), writing `04_Analysis_Figures/tables/friedman_nemenyi_report.json` (`TU14`) and `paired_bootstrap_summary.csv`.

**Why this step exists:** Delivers rigorous non-parametric omnibus & post-hoc statistical inference across the `9` OPG requests (`site-A..F`, `HC05`, `HC01`, `sample-0.1`) and cluster-robust `GroupID` confidence intervals (`7,451` groups) while strictly honoring Ms Faiza Feroz's ban on per-cell $t$-tests.

**Governing section references:** `OS §1.2` (`PF24`), `OS §7.5`, `OS §10.3` (`TAB-U04`–`U05`), `OS §14.5` (`TU14`); `Protocol PDF p. 7`.

**Prerequisites:** `STEP-U30` (`GATE3 = PASS`).

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `60 min` (local CPU) | `0.0 GPU hrs`.

**Parallelizable and ownership:** Sequential start of Stage `S09` | **Mahajub Al Shabah** (verified by Akhtaruzzaman Anik).

**Inputs:** `04_Analysis_Figures/reports_tracked/{opg_yolo11s, opg_with_gslora, opg_yolov8s, voc_yolo11s}/results_flat.csv`, off-Git per-image `records_*.pkl` (for `GroupID` `paired_gap_ci`), and `odunlearn/odunlearn/evaluate.py:108-145`.

**Expected outputs:** `scripts_opg/run_friedman_nemenyi.py`, `04_Analysis_Figures/tables/friedman_nemenyi_report.json` (`TU14`), and `04_Analysis_Figures/tables/paired_bootstrap_summary.csv`.

**Repository/file changes:** Adds `scripts_opg/run_friedman_nemenyi.py`, `friedman_nemenyi_report.json`, and `paired_bootstrap_summary.csv`.

**Execution procedure:**
1. Implement `scripts_opg/run_friedman_nemenyi.py`:
   - **Primary Omnibus Test (`N = 9` seed-averaged requests, `Protocol PDF p. 7`):** Average `dF, dN, dR, dFc, dFr, dA` across the `3` seeds within each of the `9` requests, compute composite gold-distance `stats._score` (`mean(|dF|,|dN|,|dA|)` on sites; `mean(|dFc|,|dFr|)` on classes; `mean(|dA|,|dF|)` on sample) for $k = 8$ methods (`eau, gslora, salun, scrub, finetune, bn_recal, random_relabel, grad_ascent`; average ranks on ties), and compute Friedman $\chi_F^2$, Iman–Davenport $F_F$, exact $p$-value, Nemenyi $\text{CD}_{0.05}$, and Holm–Bonferroni step-down Wilcoxon signed-rank $p$-values vs `EAU`.
   - **`GroupID` Paired Bootstrap (`B = 1,000`, `seed = 0`):** Invoke `evaluate.paired_gap_ci(records_method, records_gold, groups, stat_fn, B=1000, seed=0)` (`odunlearn/odunlearn/evaluate.py:125`) across `GroupID` clusters (`Site F = 24`, `Site C = 33`, `HC05 = 47`, `HC01 = 327`, etc.) and export `[2.5%, 97.5%]` CIs to `paired_bootstrap_summary.csv` (stored in Git so `STEP-U35` clean-room rebuilds need zero `.pkl` files!).
   - Explicitly assert `0` per-cell $t$-tests are computed (`Protocol PDF p. 7`).

**Planning/review prompt:**
> Review `Protocol PDF p. 7`, `OS §7.5`, `odunlearn/odunlearn/evaluate.py:108-145`, and `stats.py:79-88` (`_score`) to write `scripts_opg/run_friedman_nemenyi.py` with exact Demšar (2006) critical values $q_{\alpha, k}$ and `GroupID` paired bootstrap CIs.

**Implementation prompt:**
> Implement and run `scripts_opg/run_friedman_nemenyi.py` to generate `04_Analysis_Figures/tables/friedman_nemenyi_report.json` (`TU14`) and `04_Analysis_Figures/tables/paired_bootstrap_summary.csv`, verifying deterministic output under `seed = 0` and `validate_eau_repo.py` `PASS`.

**Human-only actions and decisions:** Shabah reviews average ranks, `CD_0.05`, and paired bootstrap CIs for statistical accuracy.

**Version-control and off-Git custody expectations:** `run_friedman_nemenyi.py`, `friedman_nemenyi_report.json`, and `paired_bootstrap_summary.csv` tracked in Git.

**Documentation and registry updates:** Mark `STEP-U31 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `friedman_nemenyi_report.json` reports `n_requests == 9`, exact $\chi_F^2$, $F_F$, $p$-value, and `CD_0.05` with `0` per-cell $t$-tests (`Protocol PDF p. 7`).
- [ ] `paired_bootstrap_summary.csv` contains `B = 1,000` `GroupID`-clustered `[2.5%, 97.5%]` CIs across all `9` requests.
- [ ] Re-running `run_friedman_nemenyi.py` produces byte-identical JSON/CSV outputs (`seed = 0`).

**Common mistakes:** Running independent two-sample $t$-tests on `3`-seed cells (`Protocol PDF p. 7` explicitly forbids per-cell $t$-tests!) or treating `27` `(request × seed)` rows as `27` independent datasets in Friedman.

**Recovery procedure:** Restrict primary Friedman Degrees of Freedom strictly to `N = 9` seed-averaged requests (`df = (k-1, (k-1)*8)`).

**Definition of Done:** Non-parametric rank tests and `GroupID` paired bootstrap CIs computed and committed.

**Next step:** [STEP-U32](#step-u32)

---

<a id="step-u32"></a>
## STEP-U32 — Generate synchronized `.csv/.md/.tex` publication tables `TAB-U01`–`TAB-U07` (incl. `DP1`–`DP5` `TAB-U02`)

**Objective:** Author and execute `scripts_opg/build_publication_tables.py` generating all `7` Q1 publication tables (`TAB-U01`–`TAB-U07` in synchronized `.csv`, `.md`, and booktabs `.tex` formats inside [`04_Analysis_Figures/tables/`](file:///E:/OPG_Unlearning/04_Analysis_Figures/tables)) strictly from tracked CSV/JSON artifacts (`0` hand-typed numbers!), including Ms Faiza Feroz's mandatory **`5` smoke-discovered design points table (`TAB-U02`, `DP1`–`DP5`, `Protocol PDF pp. 9–10`)**.

**Why this step exists:** Eliminates manual copy-paste rounding errors between analysis scripts and LaTeX manuscript tables while fulfilling `Protocol PDF pp. 9–10` (*"All four [plus fifth] are fixed in the shipped code, and each is a design point the paper should state"*).

**Governing section references:** `OS §6.3`, `OS §10.3` (`TAB-U01`–`TAB-U07`); `Protocol PDF pp. 7, 9–10`.

**Prerequisites:** `STEP-U31` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `75 min` (local CPU) | `0.0 GPU hrs`.

**Parallelizable and ownership:** Parallelizable with `STEP-U33` | **Mahajub Al Shabah** (co-reviewed by Akhtaruzzaman Anik).

**Inputs:** `gap_synthesis_matrix.md`, `harmonise_audit.json`, `real_requests_audit.json`, `04_Analysis_Figures/reports_tracked/**/*.{csv,json}`, `friedman_nemenyi_report.json`, and `paired_bootstrap_summary.csv`.

**Expected outputs:** `scripts_opg/build_publication_tables.py` and `21` synchronized files (`TAB-U01..TAB-U07` × `{.csv, .md, .tex}`) in `04_Analysis_Figures/tables/`.

**Repository/file changes:** Adds `scripts_opg/build_publication_tables.py` and `04_Analysis_Figures/tables/TAB_U01_*`..`TAB_U07_*`.

**Execution procedure:**
1. Implement `scripts_opg/build_publication_tables.py` (`OS §10.3` schemas):
   - `TAB-U01`: Prior work & `UGAP01`–`UGAP06` comparison (`GS-LoRA, UOD-Bench, DELETE, SCU, Lethe, SalUn, SCRUB, NegGrad+, EAU`).
   - `TAB-U02`: Five Dense-Detector Unlearning Design Points (`DP1`–`DP5`, `Protocol PDF pp. 9–10`).
   - `TAB-U03`: `6`-cohort canonical OPG pool (`7,457` OPGs, `21,167` boxes) & `9`-request denominators (`harmonise_audit.json` + `real_requests_audit.json`).
   - `TAB-U04`: Primary `3`-seed `YOLO11s` Site (`6`), Class (`HC05`, `HC01`), and Sample (`1`) benchmark (`mean ± sd` + `paired_gap_ci`, including `GS-LoRA` & wall-clock `seconds`).
   - `TAB-U05`: Verbatim `H1, H3a, H3, H2, H5, H4` verdicts (`opg_yolo11s/hypotheses.json`) + `N = 9` `Friedman + Nemenyi` ranks & Holm-adjusted Wilcoxon $p$-values.
   - `TAB-U06`: Component ablations (`eau@*`), `suppress` failure, privacy (`AUC, tpr@1%, tpr@5%` + optional `LiRA`), and `3`-epoch relearning (`d_relearn` + `proj_head: true` diagnostic).
   - `TAB-U07`: `YOLO11s` vs `YOLOv8s` vs `PASCAL VOC` generality & retraining speedup (`T_gold / T_unlearn`).
2. Bold best gold-proximity values (`min |dM|`, `min |A_goldcal - 0.50|`, `min KL_forget`, `min d_relearn`) — **never** bold raw lowest mAP (`Protocol PDF pp. 1, 6`)!

**Planning/review prompt:**
> Review `OS §10.3` and `Protocol PDF pp. 6–7, 9–10` to ensure `scripts_opg/build_publication_tables.py` reads 100% from Git-tracked files (`reports_tracked/`, `03_Data_Custody/`, `tables/*.json`) and formats bolding strictly by closeness to `gold`, never lowest `F`.

**Implementation prompt:**
> Author and execute `scripts_opg/build_publication_tables.py` to emit `TAB-U01`–`TAB-U07` (`.csv`, `.md`, `.tex`) in `04_Analysis_Figures/tables/`, verifying zero LaTeX syntax errors and `100%` numerical consistency across `.csv`, `.md`, and `.tex`.

**Human-only actions and decisions:** Shabah and Anik inspect all `7` `.md`/`.tex` tables before submitting them to **Ms Faiza Feroz & Israt Jahan** at `GATE4` (`STEP-U36`).

**Version-control and off-Git custody expectations:** Script and all `21` `.csv/.md/.tex` table artifacts tracked in Git.

**Documentation and registry updates:** Mark `STEP-U32 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] All `21` files (`TAB-U01`–`U07` × `{.csv, .md, .tex}`) exist and are non-empty in `04_Analysis_Figures/tables/`.
- [ ] `TAB-U02` states all `5` smoke-found design points (`DP1`–`DP5`, `Protocol PDF pp. 9–10`).
- [ ] `TAB-U05` Part A matches `reports_tracked/opg_yolo11s/hypotheses.json` verbatim (`Rule 4`).

**Common mistakes:** Bolding `0.000` site `mAP@50` from `eau@target_background` as "best" when `gold` is `0.420` (`Protocol PDF p. 6`: over-forgetting is as wrong as under-forgetting!).

**Recovery procedure:** Fix table formatting/ranking logic in `build_publication_tables.py` and regenerate all `21` files atomically.

**Definition of Done:** All `7` publication tables deterministically generated in `.csv`, `.md`, and `.tex`.

**Next step:** [STEP-U33](#step-u33)

---

<a id="step-u33"></a>
## STEP-U33 — Conduct systematic radiograph qualitative error audit (`ERR-U1`–`ERR-U6`, `CC-BY-4.0` whitelist)

**Objective:** Author and run `scripts_opg/audit_qualitative_errors.py` classifying held-out prediction discrepancies across `original, gold, eau, eau@no_decouple, salun, scrub, suppress, gslora` into `ERR-U1`–`ERR-U6` (`OS §9.1`), selecting representative radiograph panels strictly from **`CC-BY-4.0` cohorts `{DS0001, DS0003, DS0005, DS0006}` (`DEC-U16`)**, and exporting `04_Analysis_Figures/reports_tracked/qualitative_error_audit.md` (`TU15`) plus `figure_panel_boxes.json` (storing normalized box coordinates & whitelisted image IDs).

**Why this step exists:** Anchors visual comparison strips (`FIG-U01`, `FIG-U06`) in systematic failure statistics rather than cherry-picked anecdotes while mechanically preventing `DS0002` (`CC-BY-NC-SA`) or `DS0004` (`CC-BY-NC`) pixels from entering commercial Q1 journal figures (`RISK-U10`).

**Governing section references:** `OS §1.6` (`DEC-U16`), `OS §9.1`, `OS §11.3`, `OS §14.4` (`TU15`).

**Prerequisites:** `STEP-U30` (`GATE3 = PASS`).

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `60 min` (local CPU) | `0.0 GPU hrs`.

**Parallelizable and ownership:** Runs in parallel with `STEP-U32` | **Mahajub Al Shabah & Akhtaruzzaman Anik**.

**Inputs:** Off-Git `records_*.pkl` (`seed0`), `03_Data_Custody/opg_manifest.csv`, and `03_Data_Custody/metadata/datasets.csv` (`License` column).

**Expected outputs:** `scripts_opg/audit_qualitative_errors.py`, `04_Analysis_Figures/reports_tracked/qualitative_error_audit.md` (`TU15`), and `04_Analysis_Figures/reports_tracked/figure_panel_boxes.json`.

**Repository/file changes:** Adds `scripts_opg/audit_qualitative_errors.py`, `qualitative_error_audit.md`, and `figure_panel_boxes.json`.

**Execution procedure:**
1. Implement `scripts_opg/audit_qualitative_errors.py` scanning `Seed 0` held-out predictions to tally incidence counts of `ERR-U1` (collateral retained-box erasure on `HC01`/`HC05` images), `ERR-U2` (off-center anchor ghosting), `ERR-U3` (rank-preserving score compression), `ERR-U4` (Streisand blank-image site collapse), `ERR-U5` (`suppress` latent rebound), and `ERR-U6` (partial-label retain leakage).
2. Enforce hardcoded assertion `ALLOWED_FIGURE_DATASETS = {"DS0001", "DS0003", "DS0005", "DS0006"}` (`site ∈ {"A", "C", "E", "F"}`) when selecting representative exemplar stems (`class-HC01_Caries` co-occurrence on `Site A`/`C`; `site-E` cross-site implant transfer on `Site E`), exporting pure box/score coordinates (no pixel bytes in JSON!) to `figure_panel_boxes.json`.
3. Write `qualitative_error_audit.md` (`TU15`).

**Planning/review prompt:**
> Review `OS §9.1` (`ERR-U1`–`ERR-U6`) and `OS §11.3` (`DEC-U16` `CC-BY-4.0` whitelist) to write `scripts_opg/audit_qualitative_errors.py` quantifying failure rates across methods and exporting whitelisted box metadata to `figure_panel_boxes.json`.

**Implementation prompt:**
> Create and run `scripts_opg/audit_qualitative_errors.py` to generate `04_Analysis_Figures/reports_tracked/qualitative_error_audit.md` and `figure_panel_boxes.json`, verifying `0` `DS0002` (`Site B`) or `DS0004` (`Site D`) image IDs appear in `figure_panel_boxes.json`.

**Human-only actions and decisions:** Anik & Shabah visually inspect the selected `CC-BY-4.0` radiographs confirming clear clinical visibility of co-occurring retained pathologies (`HC02`/`HC03`/`HC04`) alongside `HC01`/`HC05`.

**Version-control and off-Git custody expectations:** `audit_qualitative_errors.py`, `qualitative_error_audit.md`, and `figure_panel_boxes.json` (coordinates only, `0` pixel bytes) tracked in Git.

**Documentation and registry updates:** Mark `STEP-U33 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `qualitative_error_audit.md` tabulates exact counts/rates for all `6` failure modes (`ERR-U1`–`ERR-U6`).
- [ ] Every exemplar `DatasetID` in `figure_panel_boxes.json` belongs strictly to `{"DS0001", "DS0003", "DS0005", "DS0006"}` (`DEC-U16`).
- [ ] `check_git_custody.py` and `validate_eau_repo.py` return `PASS`.

**Common mistakes:** Rendering a `DENTEX` (`DS0002`, `Site B`) or `Hanoi` (`DS0004`, `Site D`) radiograph in a figure destined for Elsevier/IEEE copyright transfer (`RISK-U10`).

**Recovery procedure:** Replace any non-`CC-BY-4.0` stem immediately with a `Site A` (`DS0001`) or `Site E` (`DS0005`) radiograph.

**Definition of Done:** Systematic `ERR-U1`–`ERR-U6` error taxonomy and `CC-BY-4.0`-verified figure exemplars audited.

**Next step:** [STEP-U34](#step-u34)

---

<a id="step-u34"></a>
## STEP-U34 — Render automated vector figures `FIG-U01`–`FIG-U08.svg` and `figure_license_audit.json`

**Objective:** Author and execute `scripts_opg/build_publication_figures.py` rendering all `8` publication figures (`OS §10.4`) as crisp Git-tracked vector `.svg` files in [`04_Analysis_Figures/figures/`](file:///E:/OPG_Unlearning/04_Analysis_Figures/figures) (plus off-Git high-res `.pdf` counterparts in `runs/figures_pdf/` for LaTeX compilation) alongside `04_Analysis_Figures/figures/figure_license_audit.json` (`TU16`).

**Why this step exists:** Produces Q1-grade, colorblind-safe (Okabe–Ito), vector-scalable figures (`FIG-U01`–`FIG-U08`) directly from tracked data tables with automated `CC-BY-4.0` license verification and zero `.pdf`/`.png` Git-custody violations (`OS §11.1`).

**Governing section references:** `OS §10.4`, `OS §11.1`, `OS §11.3` (`DEC-U16`), `OS §14.4` (`TU16`).

**Prerequisites:** `STEP-U31`, `STEP-U32`, and `STEP-U33` all `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** High (visual engineering) | `2.0 hrs` (local CPU) | `0.0 GPU hrs`.

**Parallelizable and ownership:** Sequential closing step of Stage `S09` | **Akhtaruzzaman Anik** (co-reviewed by Mahajub Al Shabah).

**Inputs:** `04_Analysis_Figures/reports_tracked/**/*.{csv,json}`, `04_Analysis_Figures/tables/*.{csv,json}`, `figure_panel_boxes.json`, and optional local `data/canonical_opg/` (`CC-BY-4.0` radiographs, with graceful synthetic/schematic fallback if `data/canonical_opg/` is absent in a pure Git clone!).

**Expected outputs:** `scripts_opg/build_publication_figures.py`, Git-tracked `04_Analysis_Figures/figures/FIG_U01_*.svg`..`FIG_U08_*.svg`, Git-tracked `04_Analysis_Figures/figures/figure_license_audit.json`, and off-Git `runs/figures_pdf/FIG_U01_*.pdf`..`FIG_U08_*.pdf`.

**Repository/file changes:** Adds `scripts_opg/build_publication_figures.py`, `FIG_U01..U08.svg`, and `figure_license_audit.json`.

**Execution procedure:**
1. Implement `scripts_opg/build_publication_figures.py` generating all `8` figures (`OS §10.4`: `FIG-U01` problem & `6×5` partial-label matrix; `FIG-U02` `EAU` + `DP1`–`DP5` schematic; `FIG-U03` `6`-site `H1`/`H3a`/`H3` profiles; `FIG-U04` `H2` class `|dFc|` vs `|dFr|` Pareto + ablation waterfall; `FIG-U05` low-FPR `MIA` ROC + `Suppress` + `3`-ep `relearn` + `proj_head` Pareto; `FIG-U06` `CC-BY-4.0` qualitative radiograph strip; `FIG-U07` `N=9` Demšar `CD` diagram; `FIG-U08` `YOLOv8s` + `PASCAL VOC` + wall-clock speedup).
2. Write `04_Analysis_Figures/figures/figure_license_audit.json` recording every source image stem/cohort rendered in `FIG-U01` and `FIG-U06`, raising `RuntimeError` if any stem maps outside `{"DS0001", "DS0003", "DS0005", "DS0006"}` (`DEC-U16`).
3. Save `.svg` (`matplotlib.rcParams["svg.hashsalt"] = "eau-q1-deterministic"`) to `04_Analysis_Figures/figures/` and `.pdf` strictly to off-Git `runs/figures_pdf/`, then run `check_git_custody.py` confirming `0` `.pdf`/`.png`/`.jpg` files in Git.

**Planning/review prompt:**
> Review `OS §10.4`, `OS §11.1` (`check_git_custody.py` `.pdf` blocklist), and `DEC-U16` (`CC-BY-4.0` whitelist) to design deterministic `scripts_opg/build_publication_figures.py` (`svg.hashsalt` fixed) emitting `.svg` to `04_Analysis_Figures/figures/` and `.pdf` to off-Git `runs/figures_pdf/`.

**Implementation prompt:**
> Implement and execute `scripts_opg/build_publication_figures.py` to render `FIG-U01`–`FIG-U08.svg` (+ off-Git `.pdf`s) and `04_Analysis_Figures/figures/figure_license_audit.json`, then verify `check_git_custody.py` and `validate_eau_repo.py` return `PASS`.

**Human-only actions and decisions:** Anik and Shabah inspect all `8` `.svg`/`.pdf` figures at `100%` journal column width for label legibility (`>= 8 pt`), zero overlapping text, and Okabe–Ito contrast.

**Version-control and off-Git custody expectations:** `FIG_U01..U08.svg`, `figure_license_audit.json`, and `build_publication_figures.py` tracked in Git; `.pdf` exports stay strictly in off-Git `runs/figures_pdf/`.

**Documentation and registry updates:** Mark `STEP-U34 = COMPLETED` in `dashboard.md` (`Stage S09` done).

**Verification checklist:**
- [ ] All `8` `.svg` vector files (`FIG-U01`–`FIG-U08`) exist and are non-empty in `04_Analysis_Figures/figures/`.
- [ ] `figure_license_audit.json` confirms `status == "PASS"` and `forbidden_nc_cohorts_used == []` (`0` `DS0002`/`DS0004` images).
- [ ] `check_git_custody.py` confirms `0` `.pdf`, `.png`, or `.jpg` files tracked in Git.

**Common mistakes:** Saving `.pdf` figures inside `04_Analysis_Figures/figures/` (failing `check_git_custody.py`!) or leaving Matplotlib's random SVG ID salt unset (breaking `0`-diff clean-room checks in `STEP-U35`).

**Recovery procedure:** Move any `.pdf` to `runs/figures_pdf/`, set `svg.hashsalt = "eau-q1-deterministic"`, and re-render.

**Definition of Done:** All `8` publication vector figures rendered deterministically and `CC-BY-4.0` audited.

**Next step:** [STEP-U35](#step-u35)

---

<a id="stage-s10"></a>
# Stage `S10` — Week 10 Clean-Room Reproducibility (`R4`) & `GATE4` Pre-Writing Sign-Off (`STEP-U35`–`STEP-U36`)

---

<a id="step-u35"></a>
## STEP-U35 — Author and execute one-command `reproduce_tables_and_figures.{ps1,sh}` (`0`-diff clean-room test)

**Objective:** Author cross-platform one-command reproduction scripts `scripts_opg/reproduce_tables_and_figures.ps1` (Windows) and `scripts_opg/reproduce_tables_and_figures.sh` (Linux/macOS) that regenerate `friedman_nemenyi_report.json`, all `21` `TAB-U01`–`TAB-U07` files, and all `8` `FIG-U01`–`FIG-U08.svg` files inside an isolated temporary clean-room directory from Git-tracked inputs alone, asserting **`0` value/byte discrepancies** in `01_Project_Management/reviews/STEP_U35_cleanroom_audit.json` (`TU17`, **`R4` Maturity**).

**Why this step exists:** Proves that an external Q1 peer reviewer cloning `https://github.com/akhtaruzzamananik/OPG_Unlearning.git` can regenerate `100%` of statistical tests, tables, and analytical vector plots in `< 60 seconds` on a standard laptop CPU without needing `90` GPU hours or `6 GB` of private radiographs.

**Governing section references:** `OS §9.2` (`R4`), `OS §14.4` (`TU17`).

**Prerequisites:** `STEP-U34` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `45 min` (local CPU) | `0.0 GPU hrs`.

**Parallelizable and ownership:** Sequential | **Akhtaruzzaman Anik**.

**Inputs:** Git-tracked `04_Analysis_Figures/reports_tracked/`, `03_Data_Custody/`, `02_Literature/`, and `scripts_opg/{run_friedman_nemenyi.py, build_publication_tables.py, build_publication_figures.py}`.

**Expected outputs:** `scripts_opg/reproduce_tables_and_figures.ps1`, `scripts_opg/reproduce_tables_and_figures.sh`, and `01_Project_Management/reviews/STEP_U35_cleanroom_audit.json` (`diff_count: 0`).

**Repository/file changes:** Adds `reproduce_tables_and_figures.ps1`, `reproduce_tables_and_figures.sh`, and `STEP_U35_cleanroom_audit.json`.

**Execution procedure:**
1. Write `reproduce_tables_and_figures.ps1` and `.sh` exporting tracked files (`git archive HEAD`) into a fresh temporary clean-room folder (outside `E:\OPG_Unlearning\`), running `run_friedman_nemenyi.py --from-tracked`, `build_publication_tables.py`, and `build_publication_figures.py`, and comparing generated `SHA-256` digests against committed `04_Analysis_Figures/{tables, figures}/`.
2. Execute `reproduce_tables_and_figures.ps1` locally, resolve any timestamp or floating-point formatting nondeterminism until `diff_count == 0`, write `STEP_U35_cleanroom_audit.json`, and delete the temporary scratch folder.

**Planning/review prompt:**
> Inspect `run_friedman_nemenyi.py`, `build_publication_tables.py`, and `build_publication_figures.py` for any embedded wall-clock timestamps, unsorted set iterations, or dependency on off-Git `data/`/`runs/` files that would break a pure `git archive HEAD` clean-room rebuild.

**Implementation prompt:**
> Create and run `scripts_opg/reproduce_tables_and_figures.ps1` and `.sh` against a clean `git archive HEAD` export, confirm `0` `SHA-256` diffs across all `TAB-U01`–`U07` and analytical `FIG-U01`–`U08.svg` outputs, and record `01_Project_Management/reviews/STEP_U35_cleanroom_audit.json`.

**Human-only actions and decisions:** Anik verifies the clean-room execution log (`exit code 0`, `diff_count == 0`).

**Version-control and off-Git custody expectations:** Both reproduction scripts and `STEP_U35_cleanroom_audit.json` tracked in Git.

**Documentation and registry updates:** Mark `STEP-U35 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `reproduce_tables_and_figures.ps1` exits `0` on a pure `git archive HEAD` clean-room clone (`0` access to `data/` or `odunlearn/runs/`).
- [ ] `STEP_U35_cleanroom_audit.json` reports `diff_count == 0` across all `21` table files and `8` `.svg` figures.
- [ ] `validate_eau_repo.py` and `check_git_custody.py` return `PASS`.

**Common mistakes:** Embedding `datetime.now()` inside generated `.tex` or `.svg` headers (causing every rebuild to fail `SHA-256` comparison).

**Recovery procedure:** Strip dynamic timestamps from table/figure generators and re-run until `diff_count == 0`.

**Definition of Done:** One-command `R4` clean-room reproducibility verified with `0` diffs.

**Next step:** [STEP-U36](#step-u36)

---

<a id="step-u36"></a>
## STEP-U36 — **`GATE4` Assessment**: Supervisor hypothesis-table pre-writing sign-off (`Protocol p. 11`) & `DEC-U14` lock

**Objective:** Enforce Ms Faiza Feroz's explicit supervisory mandate on `Protocol PDF p. 11` (*"Supervisors: sign off the class map and both gates; **review the hypothesis table before any writing starts**"*), lock `DEC-U14` (public code `MIT` license + research-gated `NC-SA` weight policy), and sign off [`01_Project_Management/reviews/GATE4_review.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews) (`TU02`) to unlock `Stage S11` manuscript prose drafting.

**Why this step exists:** Guarantees that **zero manuscript prose is drafted (`Stage S11`) before Ms Faiza Feroz and Israt Jahan review and approve the final `TAB-U01`–`TAB-U07`, `FIG-U01`–`FIG-U08`, and `hypotheses.json` (`H1`–`H5`)**, and locks the open-science `LICENSE` file (`DEC-U14`).

**Governing section references:** `OS §1.6` (`DEC-U14`), `OS §9.2` (`R4`), `OS §11.3`, `OS §12.1`, `OS §14.1` (`GATE4`); `Protocol PDF p. 11`.

**Prerequisites:** `STEP-U35` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low | `30 min` + Supervisor table-review meeting | `0.0 GPU hrs`.

**Parallelizable and ownership:** Hard pre-writing supervisory gate | **Ms Faiza Feroz, Israt Jahan, Akhtaruzzaman Anik & Mahajub Al Shabah**.

**Inputs:** `04_Analysis_Figures/tables/TAB_U01..U07`, `04_Analysis_Figures/figures/FIG_U01..U08.svg`, `figure_license_audit.json`, and `STEP_U35_cleanroom_audit.json`.

**Expected outputs:** Root `LICENSE` file (`MIT` for code/configs/tracked CSVs per `DEC-U14`), signed `01_Project_Management/reviews/GATE4_review.md`, and `GATE4 = PASS` in `gates.csv`.

**Repository/file changes:** Adds `LICENSE` and `01_Project_Management/reviews/GATE4_review.md`; updates `decisions.csv` (`DEC-U14 -> LOCKED`), `gates.csv` (`GATE4 -> PASS`), and `dashboard.md`.

**Execution procedure:**
1. Assemble `GATE4_review.md` presenting `TAB-U05` (`H1`–`H5` verbatim verdicts + `N=9` `Friedman + Nemenyi` ranks), `TAB-U04`, `TAB-U06`, `TAB-U07`, `figure_license_audit.json` (`100%` `CC-BY-4.0`), and `STEP_U35_cleanroom_audit.json` (`0` diffs).
2. Present the complete table & figure packet to **Ms Faiza Feroz** and **Israt Jahan** (`Protocol PDF p. 11`: *"review the hypothesis table before any writing starts"*).
3. Lock `DEC-U14`, add root `LICENSE` (`MIT` code license with explicit upstream `DS0002` `CC-BY-NC-SA` / `DS0004` `CC-BY-NC` data/weight notice), and record `GATE4 = PASS` in `gates.csv`.

**Planning/review prompt:**
> Verify `Protocol PDF p. 11` pre-writing review criteria, `STEP_U35_cleanroom_audit.json` (`0` diffs), and `figure_license_audit.json` (`0` `NC` cohorts) before generating `GATE4_review.md` and `LICENSE`.

**Implementation prompt:**
> Create `01_Project_Management/reviews/GATE4_review.md` (`TU02`) and root `LICENSE` (`DEC-U14`), update `DEC-U14` to `LOCKED` in `decisions.csv` and `GATE4` to `PASS` in `gates.csv` upon Supervisor approval, and run `validate_eau_repo.py`.

**Human-only actions and decisions:** **Ms Faiza Feroz** and **Israt Jahan** review and sign off the hypothesis table (`TAB-U05`) and endpoint tables (`TAB-U04, U06, U07`) before `STEP-U37` starts (`Protocol PDF p. 11`).

**Version-control and off-Git custody expectations:** `GATE4_review.md`, `LICENSE`, `decisions.csv`, and `gates.csv` tracked in Git.

**Documentation and registry updates:** `decisions.csv` (`DEC-U14 = LOCKED`), `gates.csv` (`GATE4 = PASS`), `dashboard.md` (`R4` verified; `Stage S11` unlocked).

**Verification checklist:**
- [ ] Supervisor pre-writing approval of the hypothesis table (`TAB-U05` / `hypotheses.json`) recorded in `GATE4_review.md` (`Protocol PDF p. 11`).
- [ ] `DEC-U14` `LOCKED` and `LICENSE` present at repository root.
- [ ] `GATE4 == PASS` in `gates.csv` and `validate_eau_repo.py` returns `PASS`.

**Common mistakes:** Starting manuscript drafting (`STEP-U37`) before Supervisors sign off the hypothesis table (`Protocol PDF p. 11` violation!).

**Recovery procedure:** Incorporate any Supervisor table-presentation refinement into `build_publication_tables.py` and re-run `reproduce_tables_and_figures.ps1` (`0` diffs) before starting `STEP-U37`.

**Definition of Done:** Hypothesis & results tables approved by Supervisors and `R4` clean-room reproducibility locked (`Stage S10` done).

**Next step:** [STEP-U37](#step-u37)

---

<a id="stage-s11"></a>
# Stage `S11` — Weeks 11–12 Q1 Manuscript Drafting, Internal Review & Checklists (`STEP-U37`–`STEP-U40`)

---

<a id="step-u37"></a>
## STEP-U37 — Draft Title, Structured Abstract, `§1` Introduction (`3` pillars), and `§2` Related Work (`TAB-U01`)

**Objective:** Draft the Title, Structured Abstract (`<= 250` words), `§1` Introduction (anchored on Ms Faiza Feroz's **`3` practical motivations** on `Protocol PDF p. 4`: `DENTEX` `NC-SA` license withdrawal, consent withdrawal, and `Site F` `5.37%` corrective unlearning), and `§2` Related Work (synthesizing `Stage S02` PRISMA results + `TAB-U01` + `FIG-U01`) in `05_Paper_Writing/manuscript/` (`Manuscript_Master.md` & `main.tex` + `references.bib`).

**Why this step exists:** Establishes crisp Q1 problem framing (`OS §1.3`, `OS §3.5`, `OS §10.2`) grounded strictly in verified `Rule 5` literature findings (`GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, `Lethe`) and the Gate-2-locked journal template (`DEC-U12`).

**Governing section references:** `OS §1.3` (`PF14`), `OS §3.4`–`3.5` (`Rule 5`), `OS §10.1`–`10.2`; `Protocol PDF pp. 1, 4, 11`.

**Prerequisites:** `STEP-U36` (`GATE4 = PASS` — Supervisor hypothesis-table sign-off complete!).

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium–High | `3.0 hrs` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Sequential manuscript build | **Mahajub Al Shabah & Akhtaruzzaman Anik** (joint framing).

**Inputs:** `GATE2_review.md` (`DEC-U12` venue & narrative lead), `GATE4_review.md`, `02_Literature/unlearning_systematic_search/{gap_synthesis_matrix.md, papers.csv}`, `TAB-U01`, and `FIG-U01`.

**Expected outputs:** `05_Paper_Writing/manuscript/references.bib` (verified DOIs/arXiv IDs only) and Title + Abstract + `§1` + `§2` in `05_Paper_Writing/manuscript/{Manuscript_Master.md, main.tex}`.

**Repository/file changes:** Populates `05_Paper_Writing/manuscript/{Manuscript_Master.md, main.tex, references.bib}`.

**Execution procedure:**
1. Initialize `05_Paper_Writing/manuscript/main.tex` using the `DEC-U12` journal class (`elsarticle` or `IEEEtran`) and build `references.bib` strictly from verified entries in `02_Literature/unlearning_systematic_search/papers.csv` and Phase 1 cohort citations (`0` hallucinated BibTeX keys!).
2. Draft `§1` Introduction opening with the three concrete clinical MLOps motivations (`Protocol PDF p. 4`), explaining dense-detector entanglement (side-by-side co-occurring boxes + cross-site implant transfer where gold *still* detects implants on a forgotten site, `Protocol PDF p. 1`), and stating `RQ1`–`RQ5` plus bounded `Rule 5` contributions.
3. Draft `§2` Related Work integrating `TAB-U01` (`UGAP01`–`UGAP06`) and explicitly contrasting `GS-LoRA` (CVPR'24 COCO detection), `UOD-Bench` (CVPR'26), `DELETE` (CVPR'25), `SCU` (AAAI'26), and `Lethe` (`arXiv:2608.01094`).

**Planning/review prompt:**
> Check `Protocol PDF pp. 1, 4, 11`, `OS §3.5` (forbidden overclaims), and `GATE2_review.md` (`DEC-U12`) to outline Title, Abstract, `§1`, and `§2` so every citation resolves to `papers.csv` and all three reviewer motivations (`DENTEX`, consent, `Site F` `5.37%`) are prominent.

**Implementation prompt:**
> Author `05_Paper_Writing/manuscript/references.bib` and draft Title, Abstract, `§1` Introduction, and `§2` Related Work in `Manuscript_Master.md` and `main.tex` (`\input`ting `TAB_U01`), verifying zero unresolved `\cite{}` keys and `check_git_custody.py` `PASS`.

**Human-only actions and decisions:** Both leads review rhetorical clarity and confirm `0` overstated `"first"` claims (`Rule 5`).

**Version-control and off-Git custody expectations:** `.md`, `.tex`, and `.bib` files tracked in Git; any compiled `.pdf` preview written strictly to off-Git `runs/manuscript_pdf/`.

**Documentation and registry updates:** Mark `STEP-U37 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] Every `\cite{}` key in `§1`–`§2` resolves to a verified DOI/arXiv record in `references.bib`.
- [ ] All `3` `Protocol PDF p. 4` motivations and all `5` `Protocol PDF p. 1` priority works appear explicitly in `§1`–`§2`.
- [ ] Zero forbidden `"first object detection unlearning"` or certified-DP overclaims (`OS §3.5`).

**Common mistakes:** Motivating public-dataset experiments via patient privacy alone (`Protocol PDF p. 4` explicitly warns against this!) or compiling `main.pdf` inside `05_Paper_Writing/` (`check_git_custody.py` blocks `.pdf` in Git!).

**Recovery procedure:** Output `latexmk -outdir=../../runs/manuscript_pdf` so compiled PDFs stay strictly in off-Git `runs/`.

**Definition of Done:** Title, Abstract, `§1`, `§2`, and verified `references.bib` drafted and committed.

**Next step:** [STEP-U38](#step-u38)

---

<a id="step-u38"></a>
## STEP-U38 — Draft `§3` `EAU` Formulation (`DP1`–`DP5` `TAB-U02`) and `§4` Multi-Site Experimental Protocol

**Objective:** Draft **`§3` Entanglement-Aware Unlearning (`EAU`)** (led by **Mahajub Al Shabah** per `Protocol PDF p. 11`, covering gold oracle definitions, `_MaskedBCE`, Components `C1`–`C4`, **`DP1`–`DP5` `TAB-U02`**, `FIG-U02`, and `GS-LoRA` adapter math) and **`§4` Experimental Protocol & Pre-Registered Governance** (led by **Akhtaruzzaman Anik**, covering the `6` OPG cohorts, `TAB-U03`, **`HC01` lesion-vs-tooth heterogeneity disclosure per `Protocol PDF p. 3`**, `class_gold_mode: negative` disclosure per `Protocol PDF p. 4`, `Site A val` calibration `Rule 2`, endpoints, `H1`–`H5`, and `N=9` `Friedman + Nemenyi`).

**Why this step exists:** Locks `100%` mathematical parity between manuscript equations (`§3`–`§4`) and live `odunlearn/` execution (`masking.py`, `heads.py`, `style.py`, `unlearn/methods.py`, `unlearn/projection.py`, `unlearn/gslora.py`, `stats.py`) while fulfilling every mandatory disclosure in `Protocol PDF pp. 3–10`.

**Governing section references:** `OS §4.1`–`4.5`, `OS §5.1`–`5.3`, `OS §6.1`–`6.6`, `OS §7.1`–`7.5`, `OS §10.2`; `Protocol PDF pp. 3–11`.

**Prerequisites:** `STEP-U37` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** High | `3.5 hrs` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Shabah drafts `§3`; Anik drafts `§4` simultaneously | **Mahajub Al Shabah & Akhtaruzzaman Anik**.

**Inputs:** `OS §4`–`§8`, `odunlearn/` source files, `TAB-U02`, `TAB-U03`, and `FIG-U02`.

**Expected outputs:** Complete `§3` and `§4` in `05_Paper_Writing/manuscript/{Manuscript_Master.md, main.tex}`.

**Repository/file changes:** Updates `05_Paper_Writing/manuscript/{Manuscript_Master.md, main.tex}` and `references.bib`.

**Execution procedure:**
1. Draft `§3` verifying symbol-by-symbol consistency with `OS §6.2`–`6.6`: voting mask `center ∪ IoU >= 0.30`, background **mean** target on forget voters + logit `SmoothL1` (`w_f=4.0, w_log=1.0`), per-image **median** target on retain images (`DP5`), retained `DFL` KL, `StyleBank` ($K=2$), `eigh` channel-covariance `RetainProjector` (`from_layer=11, energy=0.95`), and **pre-unlearning** retain `bn_recalibrate` (`DP4`), integrating `TAB-U02` and `FIG-U02`.
2. Draft `§4` integrating `TAB-U03` and explicitly stating: *(i)* `HC01_Caries` is lesion-level in Sites `A, F` vs tooth-level in Sites `B, C, E` (`Protocol PDF p. 3`), *(ii)* `SPLIT0001`–`SPLIT0006` reused unchanged with Romanian `external` (`178`) unused by default (`Protocol PDF p. 3`), *(iii)* `site-S` validation excluded from `gold_val` (`Protocol PDF p. 4`), *(iv)* `class_gold_mode: negative` used (`Protocol PDF p. 4`), *(v)* `StyleBank` tuned on `Site A val` (`214` OPGs) only (`Rule 2`), and *(vi)* `N=9` `Friedman + Nemenyi` + `B=1,000` `GroupID` `paired_gap_ci` (`Protocol PDF p. 7`).

**Planning/review prompt:**
> Cross-check `OS §6.2`–`6.6` against `odunlearn/odunlearn/{masking.py, heads.py, unlearn/methods.py, unlearn/projection.py, stats.py}` and `Protocol PDF pp. 3–10` so `§3` and `§4` contain zero mathematical drift and include every mandatory protocol disclosure.

**Implementation prompt:**
> Draft `§3` (Method & `DP1`–`DP5` `TAB-U02`) and `§4` (Multi-Site Data, Gold Oracles, Baselines & Statistical Protocol, `TAB-U03`) in `Manuscript_Master.md` and `main.tex`, verifying clean LaTeX math compilation into off-Git `runs/manuscript_pdf/`.

**Human-only actions and decisions:** Shabah (`§3`) and Anik (`§4`) cross-read each other's sections against `odunlearn/` line numbers.

**Version-control and off-Git custody expectations:** `Manuscript_Master.md` and `main.tex` tracked in Git; `.pdf` builds in off-Git `runs/manuscript_pdf/`.

**Documentation and registry updates:** Mark `STEP-U38 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `§3` includes all `5` design points (`DP1`–`DP5`, `TAB-U02`) and distinguishes forget background **mean** vs retain per-image **median** accurately.
- [ ] `§4` explicitly discloses `HC01` lesion-vs-tooth heterogeneity (`Protocol PDF p. 3`), `class_gold_mode: negative` (`Protocol PDF p. 4`), and `Site A val` `Rule 2` calibration.
- [ ] `check_git_custody.py` and `validate_eau_repo.py` return `PASS`.

**Common mistakes:** Describing `RetainProjector` as full spatial-kernel SVD when `projection.py` computes a **channel-space input covariance approximation** (`Protocol PDF pp. 5, 10`).

**Recovery procedure:** Align every equation and prose description strictly with `unlearn/methods.py` and `unlearn/projection.py`.

**Definition of Done:** `§3` and `§4` complete and 100% source-code faithful.

**Next step:** [STEP-U39](#step-u39)

---

<a id="step-u39"></a>
## STEP-U39 — Draft `§5` Empirical Results, `§6` Discussion/Limitations, and Electronic Supplement

**Objective:** Draft **`§5` Empirical Results** (led by **Mahajub Al Shabah** per `Protocol PDF p. 11`, integrating `TAB-U04`–`TAB-U07` and `FIG-U03`–`FIG-U08`), **`§6` Discussion, Limitations & Conclusion** (explicitly reporting any negative/fragile hypotheses verbatim per `Rule 4` and stating all `4` limitations on `Protocol PDF p. 10`), plus the **Electronic Supplementary Material** (`05_Paper_Writing/supplement/`) holding per-site (`site-A`..`F`) full breakdowns, PRISMA flow details, and `LiRA`/`proj_head` extended diagnostics.

**Why this step exists:** Completes the full scholarly narrative truthfully (`Rule 4`: *"Negative results are reported. A failed hypothesis is a finding, not a reason to change the rule"*).

**Governing section references:** `OS §1.5` (`Rule 4`), `OS §10.2`–`10.4`; `Protocol PDF pp. 2, 10–11`.

**Prerequisites:** `STEP-U38` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** High | `4.0 hrs` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Shabah leads `§5`; Anik & Shabah co-draft `§6` & Supplement | **Mahajub Al Shabah & Akhtaruzzaman Anik**.

**Inputs:** Approved `TAB-U04`–`TAB-U07`, `FIG-U03`–`FIG-U08`, `qualitative_error_audit.md`, `STEP_U20_durability_and_h5_audit.md`, and `GATE4_review.md`.

**Expected outputs:** Complete `§5` and `§6` in `05_Paper_Writing/manuscript/{Manuscript_Master.md, main.tex}` and `05_Paper_Writing/supplement/{supplement.md, supplement.tex}`.

**Repository/file changes:** Completes `Manuscript_Master.md` and `main.tex`; adds `05_Paper_Writing/supplement/{supplement.md, supplement.tex}`.

**Execution procedure:**
1. Draft `§5.1`–`§5.5` strictly citing `TAB-U04`–`TAB-U07` and `FIG-U03`–`FIG-U08`: site memorisation (`H1`), zero-step `H3a` probe, `6`-site unlearning (`H3`, highlighting small `site-F` `2.4%` vs majority `site-D` `53.0%`), sub-image class decoupling (`H2` on `HC05` vs `HC01` + `DP1`–`DP5` ablations + `H5`), privacy (`MIA` `AUC, tpr@1%, tpr@5%`, `Suppress`, optional `LiRA`) & `3`-epoch relearning (`H4` + `proj_head: true` Pareto), `GS-LoRA` + `YOLOv8s` + `PASCAL VOC` + `N=9` `Friedman + Nemenyi` (`CD`), and `ERR-U1`–`ERR-U6` qualitative analysis.
2. Draft `§6` Discussion, Clinical MLOps Guidance, and **Limitations** explicitly covering all `Protocol PDF p. 10` items: *(i)* `ultralytics==8.4.216` version pin, *(ii)* channel-space covariance approximation ignoring spatial kernel correlations, *(iii)* single-reference `gold_cal` MIA vs multi-shadow `LiRA` scope, *(iv)* empirical unlearning vs $(\epsilon,\delta)$-certified DP, and *(v)* `H4` relearning fragility if observed (**never claiming durable erasure if `H4` failed**, `Protocol PDF p. 2`).
3. Author `05_Paper_Writing/supplement/{supplement.md, supplement.tex}` containing per-site `6`-table granular rows, `VOC` per-class metrics, and full PRISMA bibliography table.

**Planning/review prompt:**
> Review `TAB-U04`–`TAB-U07`, `Protocol PDF pp. 2, 10–11` (`Rule 4`), and `OS §10.2` to ensure `§5`, `§6`, and the Electronic Supplement report every supported and unsupported hypothesis with equal rigor and state all protocol limitations transparently.

**Implementation prompt:**
> Draft `§5` Results and `§6` Discussion/Limitations/Conclusion in `Manuscript_Master.md` and `main.tex`, author `05_Paper_Writing/supplement/{supplement.md, supplement.tex}`, and verify clean LaTeX compilation into off-Git `runs/manuscript_pdf/`.

**Human-only actions and decisions:** Shabah & Anik review the complete manuscript draft end-to-end and submit to **Ms Faiza Feroz & Israt Jahan** for scholarly feedback (`Protocol PDF p. 11`: *"Internal review"*).

**Version-control and off-Git custody expectations:** `manuscript/*` and `supplement/*` `.md/.tex` sources tracked in Git; compiled `.pdf` files written strictly to off-Git `runs/manuscript_pdf/`.

**Documentation and registry updates:** Mark `STEP-U39 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] All `7` tables (`TAB-U01`–`U07`) and `8` figures (`FIG-U01`–`U08`) are referenced in numerical order in `main.tex`.
- [ ] Every `H1`–`H5` verdict in `§5` matches `TAB-U05` / `hypotheses.json` verbatim (`Rule 4`).
- [ ] All `4` `Protocol PDF p. 10` code/method limitations + clinical non-deployment & non-DP boundaries appear explicitly in `§6`.

**Common mistakes:** Hiding or downplaying a negative `H1`/`H3`/`H4` verdict in prose when `hypotheses.json` reports `"not supported"` (`Rule 4` violation!).

**Recovery procedure:** Rewrite any defensive prose to present negative/fragile results objectively as pre-registered empirical findings.

**Definition of Done:** Full Q1 manuscript (`§1`–`§6`) and Electronic Supplement drafted and compiled cleanly.

**Next step:** [STEP-U40](#step-u40)

---

<a id="step-u40"></a>
## STEP-U40 — Build `claim_traceability.csv`, run `audit_manuscript_numbers.py` (`0` diffs), complete `CLAIM-2024`/Repro checklists, and draft Cover Letter

**Objective:** Construct [`05_Paper_Writing/checklists/claim_traceability.csv`](file:///E:/OPG_Unlearning/05_Paper_Writing) (`TU18`) mapping every numerical figure in `Abstract`, `§1`, `§4`, `§5`, and `§6` to its exact CSV/JSON cell, execute `scripts_opg/audit_manuscript_numbers.py` asserting **`0` prose-vs-artifact discrepancies**, complete `CLAIM_2024_checklist.md` and `ML_repro_checklist.md` (`TU19`), and draft `cover_letter.md`, `highlights.md`, and `declarations.md` (`Data/Code Availability`, `License/Ethics`, `AI Disclosure`).

**Why this step exists:** Eliminates number-transcription bugs before peer review (`Protocol PDF p. 11`: *"Internal review"*) and prepares the complete publisher submission bundle required by *Medical Image Analysis* / *IEEE TMI* / *Pattern Recognition*.

**Governing section references:** `OS §10.5`, `OS §11.3`, `OS §14.4` (`TU18`–`TU19`), `OS §14.5`; `Protocol PDF p. 11`.

**Prerequisites:** `STEP-U39` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Medium | `2.0 hrs` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Joint internal audit | **Akhtaruzzaman Anik & Mahajub Al Shabah** (with scholarly revisions from **Ms Faiza Feroz & Israt Jahan**).

**Inputs:** `05_Paper_Writing/manuscript/{Manuscript_Master.md, main.tex}`, `04_Analysis_Figures/{reports_tracked, tables}/`, and `03_Data_Custody/*.json`.

**Expected outputs:** `scripts_opg/audit_manuscript_numbers.py`, `05_Paper_Writing/checklists/{claim_traceability.csv, CLAIM_2024_checklist.md, ML_repro_checklist.md}`, and `05_Paper_Writing/cover_letter_and_highlights/{cover_letter.md, highlights.md, declarations.md}`.

**Repository/file changes:** Adds `scripts_opg/audit_manuscript_numbers.py` and populates `05_Paper_Writing/checklists/` + `05_Paper_Writing/cover_letter_and_highlights/`.

**Execution procedure:**
1. Catalogue every quantitative number appearing in `Abstract`, `§1`, `§4`, `§5`, and `§6` (`7,457` OPGs, `7,451` groups, `21,167` boxes, `34/34` classes, every cited `mAP`, `dF`, `dFr`, `AUC`, `tpr@1%`, `d_relearn`, $F_F$, $p$-value, `CD`, speedup factor) as rows `CLAIM-U0001..Unnnn` in `claim_traceability.csv` (`TU18`).
2. Write and run `scripts_opg/audit_manuscript_numbers.py` reading each `SourceFileRelPath` cell, verifying exact match within declared rounding precision (`0` mismatches required to exit `0`!), and confirming every claim appears verbatim in `main.tex` and `Manuscript_Master.md`.
3. Complete all items of `CLAIM_2024_checklist.md` and `ML_repro_checklist.md` with exact section/line references, incorporate Supervisor internal-review edits, and draft `cover_letter.md`, `highlights.md` (`3–5` bullets, `<= 85` chars each), and `declarations.md`.

**Planning/review prompt:**
> Extract every numerical literal from `Manuscript_Master.md` and `main.tex` (`Abstract`, `§1`, `§4`–`§6`) and design `scripts_opg/audit_manuscript_numbers.py` + `claim_traceability.csv` (`TU18`) so zero unverified or stale numbers can survive into submission.

**Implementation prompt:**
> Create `05_Paper_Writing/checklists/claim_traceability.csv` and `scripts_opg/audit_manuscript_numbers.py` (`0` mismatches), complete `CLAIM_2024_checklist.md`, `ML_repro_checklist.md`, `cover_letter.md`, `highlights.md`, and `declarations.md`, and run `validate_eau_repo.py` + `check_git_custody.py`.

**Human-only actions and decisions:** **Ms Faiza Feroz** and **Israt Jahan** conduct full scholarly internal review of the compiled manuscript and approve revisions.

**Version-control and off-Git custody expectations:** All `.csv` and `.md` checklists/letters tracked in Git; compiled submission `.pdf` previews remain in off-Git `runs/manuscript_pdf/`.

**Documentation and registry updates:** Mark `STEP-U40 = COMPLETED` in `dashboard.md` (`Stage S11` done).

**Verification checklist:**
- [ ] `scripts_opg/audit_manuscript_numbers.py` exits `0` (`100%` of prose claims verified against tracked CSV/JSON cells, `0` mismatches).
- [ ] `CLAIM_2024_checklist.md` and `ML_repro_checklist.md` have `0` blank or unmapped items.
- [ ] Each bullet in `highlights.md` is `<= 85` characters (including spaces).

**Common mistakes:** Updating a table script without re-checking prose sentences in `Abstract` or `§5` (caught immediately by `audit_manuscript_numbers.py`!).

**Recovery procedure:** Update any mismatched prose number in `main.tex` / `Manuscript_Master.md` and re-run `audit_manuscript_numbers.py` until `0` errors remain.

**Definition of Done:** Manuscript `100%` claim-verified (`0` diffs), internal review incorporated, and submission checklists complete.

**Next step:** [STEP-U41](#step-u41)

---

<a id="stage-s12"></a>
# Stage `S12` — Week 12 Off-Git Rebuttal Vault & `GATE5` Q1 Submission (`STEP-U41`–`STEP-U42`)

---

<a id="step-u41"></a>
## STEP-U41 — Assemble Tier-3 Off-Git Rebuttal Vault (`Rule 3` restore check) and lock `CRediT` (`DEC-U15`)

**Objective:** Consolidate and verify the immutable **Tier-3 Off-Git Research & Rebuttal Vault** (`Protocol PDF p. 11, Rule 3`: *"Every run's `results.jsonl`, configs and the git commit hash go into the off-Git research store, as in the thesis"*), run a live restore-and-inference sanity test on `1` vaulted checkpoint, write `01_Project_Management/reviews/STEP_U41_rebuttal_vault_manifest.json` (`TU20`), and lock final co-authorship & `CRediT` statements (`DEC-U15`).

**Why this step exists:** Ensures that when Q1 journal reviewers return major/minor revision requests `3–6` months after initial submission, the team can pull exact checkpoints (`30` `YOLO11s` + `YOLOv8s` + `VOC`), `results*.jsonl`, and `run_provenance.json` from Tier-3 storage and run supplemental evaluations in minutes without retraining from scratch.

**Governing section references:** `OS §1.5` (`Rule 3`), `OS §1.6` (`DEC-U15`), `OS §10.5`, `OS §11.2`, `OS §11.4`, `OS §14.4` (`TU20`); `Protocol PDF p. 11`.

**Prerequisites:** `STEP-U40` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low–Medium | `60 min` | `0.0 GPU hrs`.

**Parallelizable and ownership:** Joint archival & authorship confirmation | **All Authors (`Akhtaruzzaman Anik, Mahajub Al Shabah, Israt Jahan & Ms Faiza Feroz`)**.

**Inputs:** Local Tier-2 `odunlearn/runs/` + `runs/`, Private Cloud / Private Kaggle Tier-3 vaults, and `05_Paper_Writing/cover_letter_and_highlights/declarations.md`.

**Expected outputs:** Verified Tier-3 Off-Git Rebuttal Vault, Git-tracked `01_Project_Management/reviews/STEP_U41_rebuttal_vault_manifest.json` (`TU20`), and `DEC-U15 = LOCKED` in `decisions.csv`.

**Repository/file changes:** Adds `STEP_U41_rebuttal_vault_manifest.json`; updates `declarations.md` (`CRediT`), `decisions.csv` (`DEC-U15 -> LOCKED`), and `dashboard.md`.

**Execution procedure:**
1. Verify every run directory in Tier-2 (`E:\OPG_Unlearning\odunlearn\runs\`) and Tier-3 (Private Cloud / Private Kaggle Datasets) contains its complete `{model.pt, train_info.json}`, deduplicated `results*.jsonl`, frozen `.yaml` config copy, and `run_provenance.json` (`git_commit` + `SHA-256`s, `Rule 3`).
2. Perform a clean restore verification check: pull `1` checkpoint (`seed0/original/model.pt`) and `results.jsonl` from the Tier-3 vault into a temporary scratch folder, verify `SHA-256` parity against `all_30_yolo11s_models_manifest.json`, run `1`-batch inference (`load_detector`), and record `restore_test: "PASS"` in `STEP_U41_rebuttal_vault_manifest.json`.
3. Obtain written confirmation from **Akhtaruzzaman Anik**, **Mahajub Al Shabah**, **Israt Jahan**, and **Ms Faiza Feroz** locking final author order and `CRediT` roles (`DEC-U15`) in `declarations.md` and `decisions.csv`.

**Planning/review prompt:**
> Cross-check `all_30_yolo11s_models_manifest.json`, `opg_yolov8s_models_manifest.json`, `voc_yolo11s_manifest.json`, and `OS §11.2` (`Rule 3`) to verify `100%` of off-Git checkpoints, `results*.jsonl`, configs, and Git commit hashes are accounted for in `STEP_U41_rebuttal_vault_manifest.json`.

**Implementation prompt:**
> Generate `01_Project_Management/reviews/STEP_U41_rebuttal_vault_manifest.json` (`TU20`) recording Tier-2/Tier-3 `SHA-256` parity and the restore-test verdict, finalize `CRediT` statements in `05_Paper_Writing/cover_letter_and_highlights/declarations.md`, lock `DEC-U15` in `decisions.csv`, and verify all `16/16` decisions in `decisions.csv` are now `LOCKED`.

**Human-only actions and decisions:** All four authors confirm `DEC-U15` (`Author Order & CRediT`) in writing; Anik & Shabah confirm Private visibility on all Tier-3 cloud/Kaggle archives.

**Version-control and off-Git custody expectations:** `STEP_U41_rebuttal_vault_manifest.json`, `declarations.md`, and `decisions.csv` tracked in Git; vault binaries stay strictly off-Git (`Rule 3`).

**Documentation and registry updates:** `decisions.csv` (`DEC-U15 = LOCKED` -> **`16/16` decisions `LOCKED`!**); `STEP-U41 = COMPLETED` in `dashboard.md`.

**Verification checklist:**
- [ ] `STEP_U41_rebuttal_vault_manifest.json` confirms `restore_test == "PASS"` and `100%` `SHA-256` parity across Tier-2 and Tier-3 off-Git stores (`Rule 3`).
- [ ] All `16/16` rows (`DEC-U01`–`DEC-U16`) in `01_Project_Management/decisions.csv` have `Status == "LOCKED"`.
- [ ] `check_git_custody.py` and `validate_eau_repo.py` return `PASS`.

**Common mistakes:** Letting temporary Kaggle Scratch Output expire after `30` days without promoting checkpoints and `results.jsonl` into permanent Private Kaggle Datasets + Cloud Drive.

**Recovery procedure:** Re-upload any missing checkpoint or `.jsonl` from local Tier-2 `odunlearn/runs/` to Tier-3 cloud storage and re-verify `SHA-256`.

**Definition of Done:** Off-Git Rebuttal Vault (`Rule 3`) verified restorable and `16/16` project decisions locked.

**Next step:** [STEP-U42](#step-u42)

---

<a id="step-u42"></a>
## STEP-U42 — **`GATE5` Assessment**, tag `v1.0.0-q1-submission`, and Q1 journal submission

**Objective:** Execute the full final verification battery (`pytest`, `check_git_custody.py`, `validate_eau_repo.py`, `reproduce_tables_and_figures.ps1`, `audit_manuscript_numbers.py`, and frozen Phase 1 `git status` check), obtain final **`GATE5`** submission approval from **Ms Faiza Feroz** and **Israt Jahan** in [`01_Project_Management/reviews/GATE5_review.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews), cut annotated Git tag `v1.0.0-q1-submission` on `main`, push to GitHub `origin`, and submit the manuscript package to the `DEC-U12` Q1 journal portal (`Protocol PDF p. 11`: *"Submit"*).

**Why this step exists:** Provides formal, auditable closure of the 12-week research program with `100%` verified reproducibility (`R4`), `0` custody leaks, `6/6` passed gates, and complete supervisory sign-off.

**Governing section references:** `OS §9.2`–`9.3`, `OS §10.1`–`10.5`, `OS §11.1`, `OS §14.1` (`GATE5`); `Protocol PDF p. 11`.

**Prerequisites:** `STEP-U41` `COMPLETED`.

**Estimated difficulty, wall-time, and GPU budget (provisional):** Low–Medium | `60 min` + portal upload | `0.0 GPU hrs`.

**Parallelizable and ownership:** Terminal milestone | **Ms Faiza Feroz (Corresponding Author), Israt Jahan, Akhtaruzzaman Anik & Mahajub Al Shabah**.

**Inputs:** Complete `05_Paper_Writing/` LaTeX/Supplement/Checklists/Cover Letter bundle, `runs/manuscript_pdf/{main.pdf, supplement.pdf}`, `runs/figures_pdf/FIG_U01..U08.pdf`, and `STEP_U41_rebuttal_vault_manifest.json`.

**Expected outputs:** Signed `01_Project_Management/reviews/GATE5_review.md` (`TU02`), `GATE5 = PASS` (`6/6` gates passed in `gates.csv`), annotated Git tag `v1.0.0-q1-submission`, and journal submission confirmation ID recorded in `dashboard.md`.

**Repository/file changes:** Adds `01_Project_Management/reviews/GATE5_review.md`; updates `gates.csv` (`GATE5 -> PASS`) and `dashboard.md` (`42/42` steps `COMPLETED`).

**Execution procedure:**
1. Run the `6`-check terminal verification suite:
   - `Push-Location odunlearn; ..\.venv\Scripts\pytest.exe -v tests; Pop-Location` (`100%` pass)
   - `python scripts_opg/check_git_custody.py` (`PASS`, `0` forbidden files)
   - `python scripts_opg/validate_eau_repo.py` (`PASS`, `Rule 1` & `Rule 4` intact)
   - `powershell -ExecutionPolicy Bypass -File scripts_opg/reproduce_tables_and_figures.ps1` (`0` diffs)
   - `python scripts_opg/audit_manuscript_numbers.py` (`0` prose mismatches)
   - `git -C "e:\Thesis Phase 1" status --porcelain` (`empty`)
2. Compile `GATE5_review.md` and obtain final submission sign-off from **Ms Faiza Feroz** and **Israt Jahan**.
3. Commit `GATE5_review.md`, `gates.csv`, and `dashboard.md`, cut `git tag -a v1.0.0-q1-submission -m "Q1 Journal Submission Release"`, push `main --tags` to `origin`, and upload the manuscript source + vector `.pdf`/`.svg` figures + Supplement + `CLAIM-2024` checklist + Cover Letter to the Q1 journal portal.

**Planning/review prompt:**
> Run a comprehensive pre-submission readiness check across `gates.csv` (`GATE0`–`GATE4`), `decisions.csv` (`16/16` `LOCKED`), `claim_traceability.csv`, `STEP_U35_cleanroom_audit.json`, and `STEP_U41_rebuttal_vault_manifest.json` before generating `GATE5_review.md`.

**Implementation prompt:**
> Execute the `6`-check terminal verification battery, generate `01_Project_Management/reviews/GATE5_review.md` (`TU02`), update `GATE5` to `PASS` in `gates.csv` and `STEP-U42` to `COMPLETED` in `dashboard.md` after Supervisor sign-off, and prepare annotated tag `v1.0.0-q1-submission`.

**Human-only actions and decisions:** **Ms Faiza Feroz** (Corresponding Author) and **Israt Jahan** grant final `GATE5` approval and complete the official Editorial Manager / ScholarOne submission upload; Anik pushes `v1.0.0-q1-submission` to GitHub.

**Version-control and off-Git custody expectations:** Clean `git status` on `main` at tag `v1.0.0-q1-submission` (`0` untracked leaks); submission `.pdf` bundle archived in Tier-2/Tier-3 off-Git vault (`Rule 3`).

**Documentation and registry updates:** `gates.csv` (`GATE5 = PASS` — all `6/6` gates complete); `dashboard.md` (`Stage S12 = COMPLETED`, manuscript submission ID logged).

**Verification checklist:**
- [ ] All `6` terminal verification commands exit `0` (`pytest`, `check_git_custody`, `validate_eau_repo`, `reproduce_tables_and_figures`, `audit_manuscript_numbers`, `Phase 1 git status`).
- [ ] All `6/6` rows in `01_Project_Management/gates.csv` (`GATE0`–`GATE5`) and `16/16` rows in `decisions.csv` finalized.
- [ ] Annotated Git tag `v1.0.0-q1-submission` created and `GATE5_review.md` signed by Supervisors.

**Common mistakes:** Uploading rasterized screenshots instead of vector `.pdf`/`.svg` figures to Editorial Manager, or forgetting to attach the `CLAIM-2024` checklist and Supplement.

**Recovery procedure:** Verify the journal-generated proof PDF page-by-page before clicking final *"Approve Submission"* in the portal.

**Definition of Done:** Q1 manuscript package formally approved (`GATE5 = PASS`), tagged `v1.0.0-q1-submission`, and submitted.

**Next step:** None — Terminal Q1 Submission Step (`Stage S12` Complete).

---

<a id="appendix-bp-a"></a>
# Appendix `BP-A` — Quick CLI command cheat-sheet

## Local Windows PowerShell (`E:\OPG_Unlearning\`)
```powershell
# 1. Unit tests (always run from odunlearn/ so relative config paths resolve)
Push-Location E:\OPG_Unlearning\odunlearn; E:\OPG_Unlearning\.venv\Scripts\pytest.exe -v tests; Pop-Location

# 2. Zero-leakage Git custody guard & v2.0.0 repository validator (checks Rule 1, Rule 4, 42 steps, links & hashes)
E:\OPG_Unlearning\.venv\Scripts\python.exe E:\OPG_Unlearning\scripts_opg\check_git_custody.py
E:\OPG_Unlearning\.venv\Scripts\python.exe E:\OPG_Unlearning\scripts_opg\validate_eau_repo.py

# 3. Verify frozen Phase 1 defense repository is 100% untouched
git -C "e:\Thesis Phase 1" status --porcelain
```

## Linux Private Kaggle T4 (`Protocol PDF p. 9` exact commands)
```bash
# Bootstrap session & mount Private opg-canonical-7457 dataset
bash /kaggle/working/OPG_Unlearning/scripts_opg/kaggle_session_setup.sh
cd /kaggle/working/OPG_Unlearning/odunlearn

# Gate-1 zero-training H3a probe (STEP-U16)
python scripts/run_study.py configs/study_opg.yaml --requests site-A site-B site-C site-D site-E site-F --methods probe_style original

# Full study run (STEP-U19 / STEP-U23; resumes automatically from disk)
python scripts/run_study.py configs/study_opg.yaml

# Unmodified mechanical aggregation (Rule 4; executed from cwd = odunlearn/)
python scripts/summarise.py runs/opg_study/results.jsonl --out ../04_Analysis_Figures/reports_tracked/opg_yolo11s
```

---

<a id="appendix-bp-b"></a>
# Appendix `BP-B` — Critical path & dual-account parallelism graph

```mermaid
flowchart TD
    S01["S01: Custody, 34/34 Audit & 6.01GB Bundle (U01-U06 DONE)"] --> S02["S02: PRISMA Search & GS-LoRA Spec (U07-U10, Shabah)"]
    S01 --> S03A["S03: Private Kaggle & 2-ep 1280px Smoke (U11-U12, Anik)"]
    S02 --> GATE0{"GATE0 (U13): Class-Map & Smoke Sign-Off"}
    S03A --> GATE0
    GATE0 --> S04["S04: Seed 0 Sites + Site-A-Val Calib + H3a Probe (U14-U16)"]
    S04 --> GATE1{"GATE1 (U17): H3a 4/6 Go/Kill & study_opg.yaml Freeze"}
    GATE1 --> S05["S05: Seed 0 Full + Conditional proj_head Diag (U18-U20)"]
    GATE1 --> S06A["S06: Seed 1 10 Models (U21, Anik Kaggle)"]
    GATE1 --> S06B["S06: Seed 2 10 Models (U22, Shabah Kaggle)"]
    S05 --> S06C["S06: 402-Row 3-Seed Merge & Unmodified stats.py (U23)"]
    S06A --> S06C
    S06B --> S06C
    S06C --> GATE2{"GATE2 (U24): H1-H3 Framing & Q1 Venue Lock"}
    GATE2 --> S07["S07: GS-LoRA Adapter & 3-Seed OPG (U25-U26, Shabah)"]
    GATE2 --> S08A["S08: YOLOv8s 3-Seed Repeat (U27-U28, Anik)"]
    GATE2 --> S08B["S08: 5-Class PASCAL VOC 3-Seed (U29)"]
    S07 --> S08C["S08: Optional 1-Site/1-Class LiRA & GATE3 (U30)"]
    S08A --> S08C
    S08B --> S08C
    S08C --> S09["S09: N=9 Friedman/Nemenyi, TAB-U01..07 & FIG-U01..08 (U31-U34)"]
    S09 --> S10["S10: R4 0-Diff Clean-Room & GATE4 Supervisor Table Sign-Off (U35-U36)"]
    S10 --> S11["S11: Q1 Manuscript §1-§6, 0-Diff Claim Audit & CLAIM-2024 (U37-U40)"]
    S11 --> S12["S12: Off-Git Rebuttal Vault & GATE5 Submission (U41-U42)"]
```

---

<a id="appendix-bp-c"></a>
# Appendix `BP-C` — Complete script & artifact generation index (`STEP-U01`–`STEP-U42`)

| Step | Primary script / command | Primary tracked output artifact |
| :---: | :--- | :--- |
| `U01`–`U02` | Workspace init & read-only Phase 1 copy | `03_Data_Custody/classes.csv`, `splits/SPLIT0001..0006` |
| `U03` | `scripts_opg/export_canonical_opg.py`, `audit_harmonise.py` | `03_Data_Custody/{export_summary.json, harmonise_audit.json}` |
| `U04` | `pytest -v tests`, `scripts_opg/verify_real_requests.py` | `00_Protocol/deviation_log.md` (`DEV-0001`), `real_requests_audit.json` |
| `U05` | `scripts_opg/build_kaggle_bundle.py`, `check_git_custody.py` | `03_Data_Custody/kaggle_bundle_manifest.json` (`caf2f463...`) |
| `U06` | `scripts_opg/validate_eau_repo.py` | `v2.0.0` `EAU_RESEARCH_OPERATING_SYSTEM.md` & `EAU_PROJECT_EXECUTION_BLUEPRINT.md` |
| `U07`–`U10` | PRISMA search & extraction (`Rule 5`) | `search_protocol.md`, `search_log.md`, `papers.csv`, `screening.csv`, `gap_synthesis_matrix.md`, `STEP_U25_gslora_spec.md` |
| `U11`–`U13` | `kaggle_session_setup.sh`, `run_real_t4_smoke.py` | `smoke_benchmark_summary.json`, `GATE0_review.md` |
| `U14`–`U17` | `run_study.py`, `calibrate_style_siteA_val.py`, `lock_gate1_config.py` | `seed0_site_models_manifest.json`, `STEP_U15_style_calibration.md`, `seed0_h3a_probe/`, `gate1_config_freeze.json`, `GATE1_review.md` |
| `U18`–`U20` | `run_study.py`, `sync_offgit_to_tracked.py` | `seed0_all_10_models_manifest.json`, `reports_tracked/seed0/`, `STEP_U20_durability_and_h5_audit.md` |
| `U21`–`U24` | `run_study.py`, `merge_and_audit_results.py`, `summarise.py` | `all_30_yolo11s_models_manifest.json`, `reports_tracked/opg_yolo11s/`, `GATE2_review.md` |
| `U25`–`U26` | `odunlearn/odunlearn/unlearn/gslora.py`, `test_gslora.py` | `reports_tracked/opg_with_gslora/`, `opg_gslora_manifest.json` |
| `U27`–`U30` | `study_opg_yolov8s.yaml`, `prepare_voc_cooccur.py`, `run_shadow_lira.py` | `reports_tracked/{opg_yolov8s, voc_yolo11s}/`, `voc_manifest_audit.json`, `GATE3_review.md` |
| `U31`–`U34` | `run_friedman_nemenyi.py`, `build_publication_{tables,figures}.py` | `friedman_nemenyi_report.json`, `TAB-U01..U07`, `FIG-U01..U08.svg`, `figure_license_audit.json` |
| `U35`–`U36` | `reproduce_tables_and_figures.{ps1,sh}` | `STEP_U35_cleanroom_audit.json`, `LICENSE`, `GATE4_review.md` |
| `U37`–`U40` | LaTeX manuscript + `audit_manuscript_numbers.py` | `05_Paper_Writing/{manuscript, supplement, checklists, cover_letter_and_highlights}/` |
| `U41`–`U42` | Tier-3 vault restore check + terminal `6`-check suite | `STEP_U41_rebuttal_vault_manifest.json`, `GATE5_review.md`, tag `v1.0.0-q1-submission` |

---

<a id="appendix-bp-d"></a>
# Appendix `BP-D` — Decision-to-step & gate dependency map (`DEC-U01`–`DEC-U16`)

| Decision ID | Locked at step / gate | Downstream steps governed | Current state |
| :---: | :---: | :--- | :---: |
| `DEC-U04`, `DEC-U05`, `DEC-U16` | `STEP-U04`, `U05`, `U06` | All local/Kaggle data & `CC-BY-4.0` figure scripts | **`LOCKED`** |
| `DEC-U09` | `STEP-U10` -> `GATE0` (`U13`) | `STEP-U25`–`U26` (`GS-LoRA` COCO detection adapter) | `OPEN` |
| `DEC-U01`, `DEC-U02`, `DEC-U03` | `STEP-U12` -> `GATE0` (`U13`) | `STEP-U14`, `U18`, `U21`, `U22`, `U27` (`1280px`, `amp`, `fliplr`) | `OPEN` |
| `DEC-U06`, `DEC-U07` | `STEP-U15`–`U17` (`GATE1`) | `STEP-U19`, `U23`, `U28` (`StyleBank` scale & `H3a` Go/Kill/Reframe) | `OPEN` |
| `DEC-U08` | `STEP-U20` -> `GATE2` (`U24`) | `TAB-U06`, `FIG-U05c`, `§5.3` (`proj_head: true` durability Pareto) | `OPEN` |
| `DEC-U10`, `DEC-U11`, `DEC-U12` | `STEP-U24` (`GATE2`) | `STEP-U27`–`U29` (`YOLOv8s` & `VOC` scope) & `STEP-U37`–`U42` (Q1 venue) | `OPEN` |
| `DEC-U13` | `STEP-U30` (`GATE3`) | `1 site + 1 class` shadow `LiRA` (`site-B` & `HC05_Implant`) | `OPEN` |
| `DEC-U14` | `STEP-U36` (`GATE4`) | Root `LICENSE` & `declarations.md` | `OPEN` |
| `DEC-U15` | `STEP-U41` -> `GATE5` (`U42`) | Author byline & `CRediT` statement | `OPEN` |

---

<a id="appendix-bp-e"></a>
# Appendix `BP-E` — Pre-registration & zero-scope-creep guardrail checklist (`@Faiza Feroz`)

Before closing **any** step `STEP-U07`–`STEP-U42`, verify all `7` non-negotiable protocol guardrails:
1. **Strict Scope Fidelity:** Is this task explicitly part of Ms Faiza Feroz's 11-page Protocol PDF (`Set-up`, `Pilot -> Gate 1`, `Main study -> Gate 2`, `Generality: GS-LoRA + YOLOv8s + VOC + optional 1-site/1-class LiRA`, `Write-up`)? *(Never execute unrequested side-experiments!)*
2. **`Rule 1` (`study_opg.yaml` Freeze):** Post-`GATE1` (`STEP-U17`), does `study_opg.yaml` match `00_Protocol/gate1_config_freeze.json` byte-for-byte?
3. **`Rule 2` (`Site A val` Calibration):** Were zero `test` (`1,082`) or `Sites B–F` metrics inspected during `StyleBank` tuning?
4. **`Rule 3` (Off-Git Research Store):** Are all checkpoints (`model.pt` + `train_info.json`), `results*.jsonl`, configs, and Git commit hashes (`run_provenance.json`) stored in off-Git custody while `check_git_custody.py` reports `0` forbidden Git files?
5. **`Rule 4` (Unmodified `stats.py` & Negative-Result Honesty):** Does `odunlearn/odunlearn/stats.py` match `odunlearn_original_snapshot.zip` `100%`, and are any failed hypotheses reported verbatim without threshold tweaking?
6. **`Rule 5` (Literature Before `"First"`):** Are all novelty statements bounded strictly by `02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md`?
7. **Supervisory Sign-Offs (`Protocol PDF p. 11`):** Have Supervisors signed off *(a)* the `34/34` class map (`GATE0`), *(b)* `Gate 1` (`H3a`), *(c)* `Gate 2` (`H1`–`H3` framing), and *(d)* **the hypothesis table (`GATE4`) BEFORE any `Stage S11` manuscript writing begins**?

---

<a id="appendix-bp-f"></a>
# Appendix `BP-F` — Standard AI session handoff prompt template

```text
We are executing strictly authorized `STEP-UXX` (<Step Title>) inside `E:\OPG_Unlearning\`.
1. Read `EAU_PROJECT_EXECUTION_BLUEPRINT.md` (`## STEP-UXX`) and its listed governing sections in `EAU_RESEARCH_OPERATING_SYSTEM.md`.
2. Execute the **Planning/review prompt** first: verify all prerequisites, check `01_Project_Management/{dashboard.md, decisions.csv, gates.csv}`, and confirm zero conflicts with Ms Faiza Feroz's 11-page Protocol PDF (`Rules 1–5`).
3. Execute **ONLY** `STEP-UXX` (**do not advance to `STEP-U(XX+1)` or run anything outside protocol scope**). Never modify `odunlearn/odunlearn/stats.py`, never edit `study_opg.yaml` post-`GATE1`, and never touch `e:\Thesis Phase 1\`.
4. Run `pytest -q tests` (`cwd=odunlearn`), `scripts_opg/check_git_custody.py`, `scripts_opg/validate_eau_repo.py`, and `git -C "e:\Thesis Phase 1" status --porcelain` before reporting completion.
```

---

<a id="final-review"></a>
# Final review — roadmap validation record

| Audit dimension | Verification result (`v2.0.0`, `2026-11-27`) |
| :--- | :--- |
| **Upstream Protocol Fidelity (`@Faiza Feroz`, `pp. 1–11`)** | **`100%` Exact Match — `0` Unauthorized Additions:** Every empirical task across `Stages S01`–`S12` (`STEP-U01`–`STEP-U42`) traces directly to a specific page and paragraph of `00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf` (`OS Appendix F.1`). |
| **Codebase Parity (`odunlearn/`, `ultralytics==8.4.216`)** | **`100%` Verified:** Uses real entrypoints (`odunlearn/scripts/run_study.py`, `odunlearn/scripts/summarise.py`), real checkpoint layouts (`<workdir>/seed<k>/.../model.pt` + `train_info.json`), real row counts (`134`/seed = `402` 3-seed rows), in-memory `masking.REGISTRY`, `eigh` `RetainProjector`, and unmodified `stats.py` (`Rule 4`). |
| **Pre-Execution Integrity (`STEP-U08`–`STEP-U42`)** | **`100%` Preserved:** Only `STEP-U01`–`STEP-U07` are marked `[x] COMPLETED`; all `35` remaining experimental, statistical, and manuscript steps (`STEP-U08`–`STEP-U42`) are `[ ] NOT STARTED` and all `6` gates (`GATE0`–`GATE5`) are `NOT ASSESSED` (enforced mechanically by `scripts_opg/validate_eau_repo.py`). |
| **Supervisory Checkpoint Coverage (`Protocol PDF p. 11`)** | **`4/4` Enforced:** Class-map sign-off (`GATE0`, `STEP-U13`), `Gate 1` `H3a` sign-off (`STEP-U17`), `Gate 2` `H1`–`H3` framing sign-off (`STEP-U24`), and mandatory pre-writing hypothesis-table sign-off (`GATE4`, `STEP-U36`) plus final submission sign-off (`GATE5`, `STEP-U42`). |
| **Dual-Workspace Isolation (`e:\Thesis Phase 1\`)** | **`100%` Tracked Parity Preserved:** Frozen B.Sc. thesis repository (`commit 2b97d59`) has `0` modified or staged tracked files. |
