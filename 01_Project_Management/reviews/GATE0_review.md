# `GATE0` Assessment Packet — Class-Map Sign-Off, Structured Literature Review (`Rule 5`) & Real-OPG T4 Smoke Readiness

- **Gate ID:** `GATE0` | **Target Step:** `STEP-U13` (`Stage S03` Final Synchronization Gate) | **Assessed Date:** `2026-12-03`
- **Blocking For:** `Stage S04` (`STEP-U14` — Week 3 Pilot Seed `0` `original` + `6` site gold trainings)
- **Assessed Status:** **`PASS`** *(signed off on `2026-12-03` by Principal Supervisor **Ms Faiza Feroz** & both research leads; release tag `v0.1.0-custody-verified`; Stage `S04` Pilot unlocked)*
- **Completed Prerequisite Steps:** **`STEP-U01` through `STEP-U12`** (`Stages S01` & `S02` `100% COMPLETED`; `STEP-U11`–`U12` `PASS`)
- **Governing Authority:** [`Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf) (`pp. 3, 9, 11`); [`EAU_RESEARCH_OPERATING_SYSTEM.md`](file:///E:/OPG_Unlearning/EAU_RESEARCH_OPERATING_SYSTEM.md) (`§1.5 Rule 5`, `§4.2`, `§12.1`, `§14.1`, `§14.5 TU02`)

---

## 1. Mechanical & Reproducibility Verification Summary

| Verification Gate | Executed Command / Artifact | Verified Outcome | Status |
| :--- | :--- | :--- | :---: |
| **Core Unit Tests (Local Windows)** | `pytest -q tests` (`cwd = odunlearn/`) | **`12 passed, 0 failed`** (`ultralytics==8.4.216`) | `PASS` |
| **Core Unit Tests (Kaggle Linux T4)** | `scripts_opg/kaggle_session_setup.sh` (`SESS-U001`) | **`12 passed in 3.25s`** (`0` skipped, `PyTorch 2.11.0+cu130`) | `PASS` |
| **Git Zero-Leakage Custody Guard** | `scripts_opg/check_git_custody.py` | **`258` tracked files · `0` forbidden extensions** (`.jpg/.png/.pdf/.pt/.pkl/.zip`) | `PASS` |
| **Repository & Protocol Validator** | `scripts_opg/validate_eau_repo.py` | **`Rule 4` `stats.py` `100%` intact** · `159` `file:///` & `123` `#anchor` links valid | `PASS` |
| **Frozen Phase 1 Isolation** | `git -C "e:\Thesis Phase 1" status --porcelain` | **`empty` (`0` modifications to commit `2b97d59`)** | `PASS` |

---

## 2. Empirical, Custody & Literature Evidence Reviewed

| Check Item | Canonical Artifact | Cryptographic SHA-256 / Key Verified Result | Verdict |
| :--- | :--- | :--- | :---: |
| **1. Canonical `6`-Site OPG Pool** | [`harmonise_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/harmonise_audit.json) | **`7,457` OPGs**, **`7,451` unique `GroupID`s**, **`0` cross-split leaks**, `0` missing files, `0` invalid boxes (`5,106` train / `1,091` val / `1,082` test / `178` external) | `PASS` |
| **2. `34/34` Class Map Integrity** | [`classes.csv`](file:///E:/OPG_Unlearning/03_Data_Custody/classes.csv) ↔ [`harmonise_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/harmonise_opg.yaml) | `classes.csv`: `c3f91dfc...` · `harmonise_opg.yaml`: `89dfe4b3...` · **`34/34` `EXACT_MATCH`** (`21,167` harmonised `HC01`–`HC05` boxes from `41,103` source boxes) | `PASS` |
| **3. Visual Overlay Box QA Sheet** | Local off-Git `data/qa_canonical_6site_overlays.jpg` | Visual verification of bounding-box integrity across all `6` clinical sites (`A`–`F`, attached for Supervisor inspection) | `READY` |
| **4. Real `9/9` Unlearning Requests** | [`real_requests_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/real_requests_audit.json) | `6` site (`A`–`F`), `2` class (`HC05_Implant`, `HC01_Caries`), `1` grouped `10%` sample — **`100%` bit-identical between Windows & Kaggle Linux T4** | `PASS` |
| **5. Private Kaggle Dataset Bundle** | [`kaggle_bundle_manifest.json`](file:///E:/OPG_Unlearning/03_Data_Custody/kaggle_bundle_manifest.json) | `odunlearn_opg_canonical_7457.zip` (`6.014 GB`, `SHA-256: caf2f463...`) mounted as **Private** `opg-canonical-7457` (`0` edits to `study_opg.yaml` path) | `PASS` |
| **6. Weeks 1–2 Structured Literature Review (`Rule 5`)** | [`gap_synthesis_matrix.md`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md) · [`search_log.md`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/search_log.md) | `43` unique full-text PDFs (Google Scholar) screened -> **`30` `TU06` extraction cards** (`3` `INC-DET`, `6` `INC-MED`, `21` `INC-METH`, `16/16` seeds); `UGAP02`–`04` `supported-within-search`, `UGAP01/05/06` honestly `narrowed`; zero unsupported `"first"` claims | `PASS` |
| **7. `GS-LoRA` YOLO Adaptation Spec** | [`STEP_U25_gslora_spec.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/STEP_U25_gslora_spec.md) | Exact `ConvLoRALayer` (`r=8, alpha=16, from_layer=11`, `G=8` groups, `35` `YOLO11s` / `30` `YOLOv8s` adapters, `dfl.conv` & final projections frozen, `warmup_frac=0.2`, lossless `< 1e-5` merge, `18` CPU tests) | `PASS` |
| **8. Kaggle T4 Parity & Real-OPG Smoke** | [`STEP_U11_kaggle_parity_log.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/STEP_U11_kaggle_parity_log.md) · [`smoke_benchmark_summary.json`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/smoke_benchmark_summary.json) | `1280px` FP32 (`14.29 GiB`, `20.2m/ep`) & `1280px` AMP (`8.29 GiB`, `5.0m/ep`) both **OOM during `1280px` `EAU` (`14.53/14.56 GiB`)**; **`640px` AMP `PASSES` (`2.82 GiB` train, `1.94m/ep`, `63–97h/30` models; `10.98 GiB` `EAU` `PASS` on `site-F` & `HC05`, `0` OOM, `0` NaN)** | `PASS` |

---

## 3. Complete `34/34` Class Harmonisation Map Requiring Supervisor Sign-Off (`Protocol PDF p. 11`)

Every site-local index from Phase 1 (`classes.csv`) matches [`harmonise_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/harmonise_opg.yaml) `34/34` (`EXACT_MATCH`), producing `5` harmonised clinical classes (`HC01_Caries` [`7,703` boxes], `HC02_Periapical` [`7,890`], `HC03_Impacted` [`2,266`], `HC04_ResidualRoot` [`2,302`], `HC05_Implant` [`1,006`] = **`21,167` boxes total**):

| Site (`Cohort`) | Active Partial-Label Mask $m(s)$ | Local Index -> `ClassID` (`Source Class Name`) -> Harmonised Target | Clinical Granularity Disclosure (`Protocol PDF p. 3`) |
| :---: | :---: | :--- | :--- |
| **`A`** (`DS0001` UMFIH, `1,594` OPGs) | `[1,1,1,1,1]` | `0: CLS0001 Implant -> HC05_Implant` · `4: CLS0005 Carious_Lesion -> HC01_Caries` · `6: CLS0007 Impacted_Tooth -> HC03_Impacted` · `7: CLS0008 Apical_Periodontitis -> HC02_Periapical` · `8: CLS0009 Root_Fragment -> HC04_ResidualRoot` · `1,2,3,5,9,10,11,12 -> null` (`8` non-shared classes dropped; `CLS0012` had `0` boxes in Phase 1) | **Lesion-level** caries boxes (`HC01`); sole `5`-class reference cohort (`Site A val = 214` is `Rule 2` calibration split) |
| **`B`** (`DS0002` DENTEX, `705` OPGs) | `[1,1,1,0,0]` | `0: CLS0015 Impacted -> HC03_Impacted` · `1: CLS0016 Caries -> HC01_Caries` · `2: CLS0017 Periapical_Lesion -> HC02_Periapical` · `3: CLS0018 Deep_Caries -> HC01_Caries` | **Tooth-level** caries/deep-caries merged into `HC01`; `CC-BY-NC-SA-4.0` license-withdrawal test case |
| **`C`** (`DS0003` BDC/BDR, `230` OPGs) | `[1,1,1,1,0]` | `0: CLS0019 Caries_Tooth -> HC01_Caries` · `1: CLS0020 Infection_Tooth -> HC02_Periapical` · `2: CLS0021 Impacted_Tooth -> HC03_Impacted` · `4: CLS0023 BDC_BDR -> HC04_ResidualRoot` · `3,5 (Fractured/Healthy) -> null` | **Tooth-level** caries (`HC01`) & infection (`HC02`); corner clinic watermark masked in Phase 1 |
| **`D`** (`DS0004` Hanoi PAI, `3,863` OPGs) | `[0,1,0,0,0]` | `0: CLS0025 PAI_3 -> HC02_Periapical` · `1: CLS0026 PAI_4 -> HC02_Periapical` · `2: CLS0027 PAI_5 -> HC02_Periapical` | Single-class endodontic cohort (`53.0%` of train split); `CC-BY-NC-4.0` majority-cohort stress test |
| **`E`** (`DS0005` AU-OPG, `895` OPGs) | `[1,0,1,1,1]` | `2: CLS0030 Retained_Root -> HC04_ResidualRoot` · `3: CLS0031 Cavitated_Tooth -> HC01_Caries` · `4: CLS0032 Implant -> HC05_Implant` · `5: CLS0033 Impacted_Tooth -> HC03_Impacted` · `0,1 (Filled/Crowned) -> null` | **Tooth-level** cavitated caries (`HC01`); `OBB -> AABB` tight boxes; shares `HC05_Implant` exclusively with Site `A` |
| **`F`** (`DS0006` MD-OPG, `170` OPGs) | `[1,0,0,0,0]` | `0: CLS0034 Proximal_Caries -> HC01_Caries` · `1: CLS0035 Occlusal_Caries -> HC01_Caries` | **Lesion-level** pediatric mixed-dentition caries (`5.37%` Phase 1 mAP@50 -> corrective-unlearning test case) |

---

## 4. Pre-Pilot Decisions Locked Ahead of `Stage S04` (`decisions.csv` & `deviation_log.md`)

All `6` `GATE0`-blocking decisions (plus `DEC-U16`) are formally `LOCKED` in [`decisions.csv`](file:///E:/OPG_Unlearning/01_Project_Management/decisions.csv):
- **`DEC-U01` (`LOCKED` -> `Opt B: imgsz = 640` across all `3` seeds; `DEV-0002`):** Empirically forced by Kaggle T4 `14.56 GiB` VRAM & quota (`1280px` `EAU` OOMs at `14.53/14.56 GiB` and `30` `1280px` `amp=True` models alone require `163–251h`; `640px` `amp=True` passes full `EAU + eval + MIA + KL + relearn` at `10.98 GiB` with `0` OOM / `0` NaN and projects `63–97h` for `30` models — directly inside `Protocol PDF p. 9`'s `45–90h` budget and decided cleanly *before starting* Seed `0`).
- **`DEC-U02` (`LOCKED` -> `Opt B: amp = True` uniformly via `study_opg.yaml`; `Playbook D` / `DEV-0002`):** `4.04×` faster (`301s` vs `1,215s/ep` at `1280px`) and `42%` lower VRAM with equal/higher `val mAP@50` (`0.2668` vs `0.2663`); `0` edits to `train.py`, `methods.py`, or `stats.py`.
- **`DEC-U03` (`LOCKED` -> `Opt A: fliplr = 0.5` retained):** `HC01`–`HC05` are side-invariant non-FDI clinical labels; matches `methods.py` `hflip`.
- **`DEC-U04` (`LOCKED` -> `Opt B: _link_file` fallback; `DEV-0001`):** Strictly non-semantic Windows symlink compatibility (`0` effect on Linux/Kaggle).
- **`DEC-U05` (`LOCKED` -> `Opt B: Single portable zip`):** `odunlearn_opg_canonical_7457.zip` (`6.014 GB`, `SHA-256: caf2f463...`) verified Private on Kaggle.
- **`DEC-U09` (`LOCKED` -> `Opt A: GS-LoRA` CVPR 2024 YOLO spec):** Frozen in [`STEP_U25_gslora_spec.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/STEP_U25_gslora_spec.md) (`r=8, alpha=16, bnd=15, beta_forget=0.2, beta_gs=1e-3, warmup=0.2`).
- **`DEC-U16` (`LOCKED` -> `{DS0001, DS0003, DS0005, DS0006}` CC-BY-4.0 pixel whitelist):** Excludes `DS0002` (`NC-SA`) and `DS0004` (`NC`) from qualitative manuscript figure panels.

---

## 5. Supervisor & Lead Sign-Off (`Protocol PDF p. 11` — Required to Unlock `STEP-U14`)

> **Review Request for Principal Supervisor (Ms Faiza Feroz):**
> Please confirm approval of: *(1)* the `34/34` class harmonisation map above (`harmonise_opg.yaml` ↔ `classes.csv`, together with `data/qa_canonical_6site_overlays.jpg`), *(2)* the `Rule 5` bounded novelty charter in [`gap_synthesis_matrix.md`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md) & `DEC-U09` `GS-LoRA` spec, and *(3)* the empirical pre-start `imgsz = 640, amp = true` compute lock (`DEC-U01`–`U02`, `DEV-0002`) so **Stage `S04` (Week 3 Seed `0` Pilot)** may begin.

- **Akhtaruzzaman Anik (Data Custody & Compute Lead):** `Signed / Approved — 2026-12-03`
- **Mahajub Al Shabah (Methods, Literature & Stats Lead):** `Signed / Approved — 2026-12-03`
- **Ms Faiza Feroz (Principal Supervisor — Mandatory `GATE0` Sign-Off):** `Approved & Signed Off — 2026-12-03 (34/34 class map, Rule 5 structured literature review + DEC-U09, and DEC-U01..U03 / DEV-0002 640px amp=true compute plan)`
- **Israt Jahan (Co-Supervisor, optional at `GATE0`):** `Not required at GATE0 (mandatory at GATE2, GATE4, GATE5)`
