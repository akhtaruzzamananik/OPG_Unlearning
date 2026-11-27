# EAU RESEARCH OPERATING SYSTEM

**Project Title:** Entanglement-Aware Unlearning for Dense Detectors (`EAU`) — Site, Class, and Sample Removal on Multi-Institutional Panoramic Dental Radiographs and Co-Occurring Natural-Scene Benchmarks
**Document ID:** `DOC-EAU-ROS-001`
**Version:** `1.0.0` (Q1 Journal Master Constitution)
**Status:** Authoritative Governance & Scientific Constitution (`Step 6` Baseline)
**Effective Date:** `2026-11-27`
**Research Team:**
- **Akhtaruzzaman Anik** (`232-15-252`) — Data Custody, Canonical Preprocessing, Base/Gold Detector Training, Kaggle Compute Coordination & Reproducibility Engineering Lead
- **Mahajub Al Shabah** (`232-15-900`) — Systematic Unlearning Literature Review, Method/Baseline Execution (`EAU` + `GS-LoRA` + Ablations), Privacy/Durability Auditing & Non-Parametric Statistical Analysis Lead
**Supervisors:**
- **Ms Faiza Feroz** (Lecturer, Dept. of CSE, Daffodil International University — Principal Supervisor & Author of the Pre-Registered Protocol)
- **Israt Jahan** (Senior Lecturer, Dept. of CSE, Daffodil International University — Co-Supervisor)
**Institution:** Department of Computer Science and Engineering (CSE), Daffodil International University (DIU), Dhaka, Bangladesh
**Workspace Root:** `E:\OPG_Unlearning\` (Strictly isolated from frozen Phase 1 repository `e:\Thesis Phase 1\`)
**Authoritative Upstream Sources:**
1. `00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf` (`2026-11-23`, 11 pages, `@Faiza Feroz`)
2. `00_Protocol/odunlearn_original_snapshot.zip` & unpacked `odunlearn/` (`ultralytics==8.4.216`)
3. Supervisor Directives (`Msg 1`: 12-week two-student division of labor & Rules of Conduct; `Msg 2`: Q1 journal extension roadmap — Weeks 8–10 generality & statistical rigor)
4. Frozen Phase 1 Multi-Institutional Data Custody (`03_Data_Custody/classes.csv`, `SHA-256: c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`)

---

## Version History

| Version | Date | Authors | Summary of Changes | Approved By |
| :--- | :--- | :--- | :--- | :--- |
| `1.0.0` | `2026-11-27` | A. Anik & M. A. Shabah (AI-assisted synthesis under Supervisor Protocol) | Initial full-scale Q1 Journal Research Operating System unifying Ms Faiza Feroz's 11-page pre-registered protocol, unpacked `odunlearn` codebase mechanics, verified Steps 1–5 real OPG custody ledger (`7,457` canonical OPGs, `34/34` class index audit, `9/9` real request denominators), and Weeks 8–12 Q1 journal generality/statistical extensions. | Pending Supervisor Gate 0 Review (Ms Faiza Feroz & Israt Jahan) |

---

## Table of Contents

1. [Project Constitution, Authority Hierarchy & Source-Grounded Facts Ledger](#1-project-constitution-authority-hierarchy--source-grounded-facts-ledger)
   - 1.1 Purpose, Authority Hierarchy & Evidence Label Taxonomy
   - 1.2 Source-Grounded Facts Ledger (`PF01`–`PF25`)
   - 1.3 Research Questions (`RQ1`–`RQ5`) & Three-Pillar Q1 Reviewer Motivation
   - 1.4 Five Mandatory Rules of Conduct (Non-Negotiable Pre-Registration Law)
   - 1.5 Binding Scope Boundaries & Non-Clinical Exclusions
   - 1.6 Complete Unresolved Decision Register (`DEC-U01`–`DEC-U16`)
2. [Repository Architecture, Folder Contracts & Immutable Scientific Lineage](#2-repository-architecture-folder-contracts--immutable-scientific-lineage)
   - 2.1 Canonical Directory Tree (`E:\OPG_Unlearning\`)
   - 2.2 Fourteen-Directory Ownership & Custody Contract Matrix
   - 2.3 Immutable End-to-End Scientific Lineage Chain
   - 2.4 Dual-Workspace Isolation Law (Zero Contamination of Phase 1)
3. [Systematic Detector & Medical Unlearning Literature Operating System (Weeks 1–2)](#3-systematic-detector--medical-unlearning-literature-operating-system-weeks-12)
   - 3.1 PRISMA-2020 Search Scope, Databases & Exact Boolean Queries
   - 3.2 Mandatory Seed Corpus (`14` Core Methodological Anchors)
   - 3.3 Deduplication, Two-Stage Screening & Full-Text Extraction Protocol
   - 3.4 Methodological Gap-Testing Matrix (`UGAP01`–`UGAP06`)
   - 3.5 Novelty Claim Discipline & Forbidden Overclaims
4. [Multi-Site Data Custody, Pooling, Partial-Label Masking & Verified Baseline Ledger](#4-multi-site-data-custody-pooling-partial-label-masking--verified-baseline-ledger)
   - 4.1 Verified Six-Cohort Canonical OPG Pool (`7,457` Images, `7,451` `GroupID`s)
   - 4.2 Verified `34/34` Local-to-Harmonised Class Mapping (`harmonise_opg.yaml` ↔ `classes.csv`)
   - 4.3 Harmonised `HC01`–`HC05` Box Distribution & Taxonomic Heterogeneity Disclosure
   - 4.4 Verified Real Unlearning Request Denominators (`9/9` Requests, Seed `0`)
   - 4.5 Partial-Label Site-Masking Mathematics (`_MaskedBCE` in `masking.py`)
   - 4.6 Canonical Image Hygiene (`DS0003` EXIF/Watermark, `DS0006` Autocrop, `27` Reviewed Empties)
   - 4.7 Dataset Change-Control & Off-Git Custody Verification
5. [Mathematical Specification of `EAU`, Unlearning Requests, Fairness Invariants & Baselines](#5-mathematical-specification-of-eau-unlearning-requests-fairness-invariants--baselines)
   - 5.1 Formal Taxonomy of Dense Detector Unlearning Requests & Gold Retrained Oracles
   - 5.2 Complete Mathematical Formulation of Entanglement-Aware Unlearning (`EAU`)
   - 5.3 The Five Smoke-Discovered Engineering Design Points (Mandatory Paper Table)
   - 5.4 Equal-Budget Fairness Invariants Across All Unlearning Methods
   - 5.5 Complete Specification of Shipped Baselines, Ablations & `GS-LoRA` Extension
   - 5.6 Checkpoint Integrity, Deterministic Seeding & Interrupted-Run Recovery Policy
6. [Evaluation, Pre-Registered Hypotheses (`H1`–`H5`), Privacy, Durability & Statistical OS](#6-evaluation-pre-registered-hypotheses-h1h5-privacy-durability--statistical-os)
   - 6.1 Primary & Secondary Evaluation Metrics (`F, N, R, Fc, Fr, KL_forget, Speedup`)
   - 6.2 Gold-Calibrated Membership Inference (`MIA`), Low-FPR Operating Points & Optional `LiRA`
   - 6.3 Relearning Durability Protocol (`H4`) & Feature-Space Persistence Diagnostics
   - 6.4 Mechanical Hypothesis Decision Table (`H1, H3a, H3, H2, H4, H5` in `stats.py`)
   - 6.5 Patient/Group-Clustered Bootstrap (`B = 1,000`) & Paired Gold-Gap Inference
   - 6.6 Multi-Dataset / Multi-Request Non-Parametric Omnibus Testing (`Friedman + Nemenyi CD`)
   - 6.7 Qualitative Visual Audit & Entanglement Error Taxonomy
7. [Generality Suite (`RQ5`), Reproducibility Levels (`R1`–`R4`) & Q1 Manuscript OS](#7-generality-suite-rq5-reproducibility-levels-r1r4--q1-manuscript-os)
   - 7.1 Weeks 8–9 Generality Roadmap (`GS-LoRA`, `YOLOv8s`, PASCAL VOC Co-Occurrence, Shadow `LiRA`)
   - 7.2 Q1 Target Journal Matrix & Scope Fit Analysis
   - 7.3 Reproducibility Maturity Ladder (`R1`–`R4`) & Clean-Room Verification
   - 7.4 Publication Figure (`FIG-U01`–`FIG-U08`) & Table (`TAB-U01`–`TAB-U07`) Specifications
   - 7.5 CLAIM-2024, NeurIPS/CVPR Checklist, Authorship (`CRediT`) & `CC-BY-NC-SA` License Law
8. [Compute Budget Governance, Three-Tier Storage & Daily Research Operations](#8-compute-budget-governance-three-tier-storage--daily-research-operations)
   - 8.1 GPU-Hour Accounting Model (`1280px` vs `640px`, Dual-Account Coordination)
   - 8.2 Kaggle 12-Hour Session Handoff, Bundle Mounting & `results.jsonl` Sync Protocol
   - 8.3 Three-Tier Storage Architecture & Backup Cadence
   - 8.4 Daily Start-of-Session, Mid-Session & End-of-Session Operational Checklists
9. [Quality Gate Matrix (`GATE0`–`GATE5`), Risk Register & Failure Recovery Protocols](#9-quality-gate-matrix-gate0gate5-risk-register--failure-recovery-protocols)
   - 9.1 Six-Gate Governance Matrix (`GATE0`–`GATE5`)
   - 9.2 Fifteen-Item Technical & Scientific Risk Register (`RISK-U01`–`RISK-U15`)
   - 9.3 Pre-Registered Gate Failure & Hypothesis Outcome Playbooks
10. [Operational Template Library (`TU01`–`TU18`)](#10-operational-template-library-tu01tu18)
11. [Appendices (`A`–`E`)](#appendix-a-canonical-identifier-catalog)
    - Appendix A: Canonical Identifier Catalog
    - Appendix B: Configuration & Artifact Versioning Policy
    - Appendix C: Universal Definition of Done (`DoD`)
    - Appendix D: Complete CSV Registry Schemas (`gates`, `decisions`, `risks`, `compute`, `papers`, `screening`)
    - Appendix E: Glossary & Mathematical Notation Table

---

## 1. Project Constitution, Authority Hierarchy & Source-Grounded Facts Ledger

### 1.1 Purpose, Authority Hierarchy & Evidence Label Taxonomy

This document (`EAU_RESEARCH_OPERATING_SYSTEM.md`) is the **supreme scientific, mathematical, and operational constitution** for the research project *"Entanglement-Aware Unlearning for Dense Detectors"* (`EAU`). Every script, configuration file, Kaggle notebook, statistical test, figure, table, and manuscript claim inside `E:\OPG_Unlearning\` must conform to the rules defined herein. Companion document [`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md) translates this constitution into `30` strictly ordered, 18-field operational execution steps (`STEP-U01` through `STEP-U30`).

Whenever two sources appear to tension, conflict is resolved strictly by the following **Authority Hierarchy**:
1. **Tier 1 — Pre-Registered Research Protocol & Supervisor Directives:** [`00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf) (`2026-11-23`, authored by Ms Faiza Feroz) plus explicit written instructions from Ms Faiza Feroz (`Msg 1`, `Msg 2`). Any post-Gate-1 deviation from Tier 1 **must** be logged in [`00_Protocol/deviation_log.md`](file:///E:/OPG_Unlearning/00_Protocol/deviation_log.md) and co-signed by the supervisor before execution.
2. **Tier 2 — Frozen Phase 1 Data Custody & Cryptographic Hashes:** [`03_Data_Custody/classes.csv`](file:///E:/OPG_Unlearning/03_Data_Custody/classes.csv) (`SHA-256: c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`), frozen patient/component-grouped splits `SPLIT0001`–`SPLIT0006`, and license obligations (`DS0002` `CC-BY-NC-SA-4.0`, `DS0004` `CC-BY-NC-4.0`).
3. **Tier 3 — Verified Reference Codebase (`odunlearn`):** [`odunlearn/`](file:///E:/OPG_Unlearning/odunlearn) unpacked from [`00_Protocol/odunlearn_original_snapshot.zip`](file:///E:/OPG_Unlearning/00_Protocol/odunlearn_original_snapshot.zip), audited line-by-line and verified by `pytest` (`12/12` passing unit tests) and [`03_Data_Custody/harmonise_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/harmonise_audit.json).
4. **Tier 4 — Q1 Journal Methodological Standards:** CLAIM-2024 medical imaging reporting guidelines, PRISMA-2020 systematic search standards, Demšar (2006) non-parametric multi-problem statistical comparison (`Friedman + Nemenyi`), and Carlini et al. (2022) low-FPR membership inference auditing.

Every substantive statement in this Operating System carries an explicit epistemic status from the following **Evidence Label Taxonomy**:
- `[PROTOCOL FACT]` — Explicitly stated in `Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf` or supervisor directives (`Msg 1` / `Msg 2`).
- `[CODE FACT]` — Verified directly in `E:\OPG_Unlearning\odunlearn\` source lines.
- `[VERIFIED CUSTODY FACT]` — Cryptographically or programmatically verified on real files during `Steps 1–5` (`harmonise_audit.json`, `real_requests_audit.json`, `kaggle_bundle_manifest.json`).
- `[PLANNING RECOMMENDATION]` — Engineered methodological or operational safeguard designed to meet top-tier Q1 peer-review scrutiny without altering pre-registered hypotheses.
- `[UNRESOLVED — HUMAN DECISION REQUIRED]` — Open choice logged in `01_Project_Management/decisions.csv` (`DEC-U01`–`DEC-U16`) requiring empirical smoke data or supervisor sign-off before its blocking gate.

---

### 1.2 Source-Grounded Facts Ledger (`PF01`–`PF25`)

| Fact ID | Evidence Label | Authoritative Statement | Exact Source Locator |
| :--- | :--- | :--- | :--- |
| `PF01` | `[PROTOCOL FACT]` | Classification unlearning methods assume one label per image (`f(x) -> y`); dense object detectors emit hundreds/thousands of spatial anchor predictions per image where forget and retain supervision are **spatially entangled** inside the same radiograph and **statistically entangled** through multi-site BatchNorm moments. | Protocol PDF §1–§2, pp. 1–2 |
| `PF02` | `[PROTOCOL FACT]` | Three distinct operational unlearning request families must be benchmarked against exact retrained-from-scratch **gold models**: (1) **Site unlearning** (`site-A`..`site-F`), (2) **Class unlearning** (`HC05_Implant`, `HC01_Caries`), and (3) **Sample unlearning** (`10%` stratified random subset `sample-0.1`). | Protocol PDF §2, p. 2; `study_opg.yaml:21-30` |
| `PF03` | `[VERIFIED CUSTODY FACT]` | The canonical pooled multi-site OPG corpus contains **strictly `7,457` radiographs** across **`7,451` unique `GroupID`s** (`5,106` train, `1,091` val, `1,082` internal test, `178` external Site A holdout) with **`0` cross-split group leaks**, **`0` missing images**, and **`0` invalid bounding boxes**. | `03_Data_Custody/harmonise_audit.json:6-18` |
| `PF04` | `[VERIFIED CUSTODY FACT]` | Frozen Phase 1 `classes.csv` (`SHA-256: c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`) matches `odunlearn/configs/harmonise_opg.yaml` (`SHA-256: 89dfe4b3f516deb67bc3fd29bdeda4f588d701b4e592320b778717b9b3abb16a`) across **`34/34` local YOLO class indices (`EXACT_MATCH`)**, mapping `41,103` source boxes to **`21,167` harmonised `HC01`–`HC05` boxes**. | `03_Data_Custody/harmonise_audit.json:3-12, 59-366` |
| `PF05` | `[VERIFIED CUSTODY FACT]` | Harmonised box counts across the `7,457` canonical OPGs are: `HC02_Periapical = 7,890`, `HC01_Caries = 7,703`, `HC04_ResidualRoot = 2,302`, `HC03_Impacted = 2,266`, and `HC05_Implant = 1,006` (total `21,167`). | `03_Data_Custody/harmonise_audit.json:52-58` |
| `PF06` | `[CODE FACT]` | Partial-label pooling is enforced in `odunlearn/masking.py` by replacing `v8DetectionLoss.bce` with `_MaskedBCE`, which multiplies per-anchor class BCE by a `(B, 1, nc)` binary site-annotation mask loaded from `<stem>.mask.npy` so unannotated shared concepts incur **zero false-negative gradient** while bounding-box IoU + DFL losses remain active on annotated positives. | `odunlearn/masking.py:21-155` |
| `PF07` | `[CODE FACT]` | Base `original` and `gold` models use `yolo11s.pt` (`epochs=100`, `patience=20`, `imgsz=1280`, `batch=8`, `workers=4`, `optimizer='auto'`, `cos_lr=False`), and `train.py:36` currently hardcodes `amp=False` (FP32) without overriding Ultralytics default `fliplr=0.5`. | `odunlearn/configs/study_opg.yaml:6-20`; `odunlearn/train.py:25-44` |
| `PF08` | `[CODE FACT]` | For **class unlearning**, `class_gold_mode: negative` retains all `5,106` training images (including the `216` Implant or `1,549` Caries images) in the gold training set after stripping only the target-class boxes, proving true **sub-image spatial surgery** rather than whole-image deletion. | `odunlearn/data.py:194-215`; `study_opg.yaml:10` |
| `PF09` | `[CODE FACT]` | Every iterative unlearning method runs under an **identical optimization step budget**: `epochs = 5` passes over the forget loader (`steps = 5 * ceil(|D_f| / 8)`), `batch = 8`, `AdamW(lr=1e-4, weight_decay=0.0)`, gradient norm clip `10.0`, and frozen BatchNorm running statistics (`set_bn_eval`) during gradient steps. | `odunlearn/methods.py:55-96, 152-186` |
| `PF10` | `[PROTOCOL FACT]` | `EAU` combines three orthogonal mechanisms corresponding to three detector entanglement modes: **(C1) Anchor-decoupled sub-image objective** (`H2`, object entanglement), **(C2) Retain-style marginalisation `StyleBank` + pre-unlearning retain BN recalibration** (`H3`/`H3a`, scanner/site entanglement), and **(C3) Retain-subspace gradient projection `RetainProjector` (`GPM`)** (parameter entanglement). | Protocol PDF §3, pp. 3–5; `odunlearn/methods.py:422-612` |
| `PF11` | `[PROTOCOL FACT]` | Five smoke-discovered engineering design points are essential to make detector unlearning work and **must appear as a dedicated Design-Point Table in the manuscript**: (1) Region-balanced separate forget normalization (`forget_weight = 4.0`), (2) Logit-space `SmoothL1` matching (`logit_weight = 1.0`) for rank-based AP parity, (3) Voting anchor mask (`center in box OR teacher IoU >= 0.30`), (4) **Pre-unlearning** cumulative-average retain BN recalibration (post-hoc BN recalibration undid forgetting `0.0004 -> 0.025`), and (5) Per-image median logit distillation on retain images for class unlearning. | Protocol PDF §3.5 / §6, pp. 4–7; `odunlearn/methods.py:293-372, 488-561` |
| `PF12` | `[PROTOCOL FACT]` | Pre-registered hypotheses `H1`–`H5` (`H1` gold parity, `H2` object decoupling, `H3a` zero-training style probe, `H3` style marginalisation, `H4` 3-epoch relearn durability, `H5` logit-suppression negative control) are evaluated **mechanically** by `odunlearn/stats.py:hypothesis_tests()` using fixed pre-registered rules (`Rule 4`). | Protocol PDF §4–§5, pp. 5–7; `odunlearn/stats.py:114-262` |
| `PF13` | `[PROTOCOL FACT]` | On synthetic toy smoke tests, two early scientific warnings surfaced: **(a) `H3a` style transform overshot** (`probe_gap_dF = -0.15`), requiring calibration of `StyleBank` strictly on **Site A `val` (`214` OPGs) ONLY** before Gate 1 (`Rule 2`); and **(b) `H4` rapid 1-epoch relearning** (`0.99` vs `0.74` gold) because `proj_from=11, include_head=False` leaves backbone features intact. | Protocol PDF §6–§7, pp. 7–9 |
| `PF14` | `[PROTOCOL FACT]` | Five Mandatory Rules of Conduct govern the entire project: **(Rule 1)** Freeze `study_opg.yaml` before `seed 0` full run; **(Rule 2)** Tune `style:` strictly on Site A `val` only; **(Rule 3)** Never discard or cherry-pick negative results (`H3a`/`H4` outcomes are publishable findings); **(Rule 4)** Run `stats.py` unmodified; **(Rule 5)** Complete the systematic detector/medical unlearning literature search in Weeks 1–2 before Gate 1 lock. | Supervisor Directive `Msg 1` & Protocol PDF §8, pp. 9–10 |
| `PF15` | `[PROTOCOL FACT]` | Full 3-seed study requires **`30` base trainings per architecture** (`3 seeds x [1 original + 6 site golds + 2 class golds + 1 sample gold]`), while unlearning + MIA + relearn across all `15` method/ablation rows takes minutes per request (`~2–4 GPU hrs` per seed total). | Protocol PDF §7, p. 8; `odunlearn/cli.py:60-210` |
| `PF16` | `[VERIFIED CUSTODY FACT]` | Real OPG request denominators (`03_Data_Custody/real_requests_audit.json`) span `22x` in site forget-set size (`site-F = 121` up to `site-D = 2,707`) and `7.2x` in class forget-set prevalence (`HC05_Implant = 216` images vs `HC01_Caries = 1,549` images, where `69.8%` of Caries training images co-host retained objects!). | `03_Data_Custody/real_requests_audit.json:1-110` |
| `PF17` | `[PROTOCOL FACT]` | To elevate the manuscript to a **top-tier Q1 journal** (*Medical Image Analysis*, *IEEE TMI*, *Pattern Recognition*, *IEEE JBHI*), Weeks 8–10 extend the OPG study with: **(1)** `GS-LoRA` (CVPR 2024) adapter baseline, **(2)** second detector architecture (`yolov8s.pt`), **(3)** non-dental co-occurring natural-scene benchmark (`PASCAL VOC 2007+2012`), **(4)** optional `8–16` shadow-model `LiRA` check on `1` request, and **(5)** `Friedman + Nemenyi` post-hoc ranking across `(request x seed)` blocks. | Supervisor Directive `Msg 2` & Protocol PDF §9, pp. 10–11 |
| `PF18` | `[CODE FACT]` | Prediction evaluation (`evaluate.py`) runs at `conf = 0.001`, `NMS IoU = 0.70`, `max_det = 300`, greedy per-class matching at `IoU = 0.50` (`AP@50`, 101-point COCO interpolation), and **filters predictions on each test image to the concepts annotated by that image's site** (`mask[img_idx]`) so unannotated shared classes on partial-label test sites are never miscounted as false positives. | `odunlearn/evaluate.py:24-138` |
| `PF19` | `[CODE FACT]` | Privacy auditing (`mia.py`) computes per-image masked detection loss (`box + cls + dfl`) in `eval()` mode without augmentation and evaluates both **uncalibrated** (`score = -loss_model`) and **gold-calibrated** (`score = loss_gold - loss_model`) attacks via ROC `AUC`, `TPR @ 1% FPR`, and `TPR @ 5% FPR`, plus Bernoulli output KL divergence `KL(p_model || p_gold)` over `50` batches (`div_batches = 50`). | `odunlearn/mia.py:22-145` |
| `PF20` | `[VERIFIED CUSTODY FACT]` | Portable Kaggle upload bundle `data/odunlearn_opg_canonical_7457.zip` (`6,457,111,149` bytes = `6.014 GB`, `SHA-256: caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194`) packages all `7,457` canonical preprocessed images, `7,457` source track `.txt` label files, and portable root `opg_manifest.csv` into a single immutable archive, eliminating `60,000`-file Kaggle Dataset upload throttling. | `03_Data_Custody/kaggle_bundle_manifest.json:1-10` |
| `PF21` | `[VERIFIED CUSTODY FACT]` | Canonical image export (`scripts_opg/export_canonical_opg.py`) strictly replicated Phase 1 hygiene: `DS0003` (`230` OPGs) EXIF-stripped + box-safe corner watermark masked; `DS0006` (`170` OPGs) `66.2%` black letterbox border autocropped with tight bounding-box rescaling; `1` RGBA file (`DS0003` `v60.png`) converted to 3-channel RGB; `27` `reviewed_empty` OPGs preserved in Site B (`DS0002`). | `03_Data_Custody/export_summary.json` |
| `PF22` | `[CODE FACT]` | On Windows without Administrator Developer Mode, `os.symlink` in `odunlearn/data.py` raises `WinError 1314`. A non-semantic OS fallback `_link_file(src, dst)` (`os.symlink` -> `os.link` NTFS hardlink -> `shutil.copy2`) was applied in Step 4, yielding **`12 passed in 16.61s`** under `pytest -v tests` and logged formally as `DEV-0001` in `00_Protocol/deviation_log.md`. | `odunlearn/odunlearn/data.py`; `00_Protocol/deviation_log.md` |
| `PF23` | `[VERIFIED CUSTODY FACT]` | License constraints inherited from Phase 1 remain legally binding: `DS0002` (Site B, DENTEX) is `CC-BY-NC-SA-4.0` and `DS0004` (Site D, Hanoi PAI) is `CC-BY-NC-4.0`. Consequently, **no raw images, cropped patches, or qualitative figure panels in a commercial-publisher manuscript (e.g., Elsevier/IEEE) may display `DS0002` or `DS0004` pixels unless license-compatible**; qualitative patient overlays must draw exclusively from `CC-BY-4.0` cohorts (`DS0001` Site A, `DS0003` Site C, `DS0005` Site E, `DS0006` Site F), and trained weights must carry strict `Non-Commercial Research Only` licensing. | `03_Data_Custody/metadata/datasets.csv`; `03_Data_Custody/metadata/licenses/` |
| `PF24` | `[PROTOCOL FACT]` | Phase 1 empirical pathology baselines directly motivate site & class unlearning: pooled `HC01_Caries` suffers severe taxonomic heterogeneity (`DS0001`/`DS0006` focal radiolucency boxes vs `DS0002`/`DS0003`/`DS0005` whole-crown/tooth boxes), and pediatric `Site F` (`DS0006`) exhibited `5.37%` (`0.0537`) `mAP@0.5` in Phase 1 single-dataset evaluation—making **corrective hospital/cohort unlearning (`site-F`, `site-B`)** an authentic clinical ML lifecycle operation rather than a contrived benchmark. | `02_Literature/opg_background_phase1/Phase1_Final_Report.md` |
| `PF25` | `[VERIFIED CUSTODY FACT]` | Git custody verification (`scripts_opg/check_git_custody.py`) enforces `tracked_forbidden_count == 0` across `.gitignore` rules blocking all `.jpg/.png/.tif`, `.pt/.pth/.onnx`, `.pkl`, `.zip`, `data/canonical_opg/`, `odunlearn/data/pooled/`, and `runs/` checkpoints while keeping code, configs, JSON/CSV audits, vector figures, and manuscript sources version-controlled. | `.gitignore`; `scripts_opg/check_git_custody.py` |

---

### 1.3 Research Questions (`RQ1`–`RQ5`) & Three-Pillar Q1 Reviewer Motivation

#### Primary & Extended Research Questions
- **`RQ1` (Gold-Retraining Parity & Computational Efficiency — `H1`):** Across site (`6` cohorts), class (`HC05_Implant`, `HC01_Caries`), and sample (`10%`) unlearning requests on a pooled multi-institutional dense detector, can `EAU` match the held-out forget-set accuracy (`|F - F_gold|`), retain-set accuracy (`|R - R_gold|`), and gold-calibrated membership inference indistinguishability (`|AUC_goldcal - 0.5|`) of retraining from scratch at `>= 10x`–`20x` lower wall-clock compute cost?
- **`RQ2` (Spatial Anchor Decoupling Under Object Co-Occurrence — `H2` & `H5`):** When forgotten and retained pathological structures co-occur inside the **same radiograph** (e.g., `69.8%` of `HC01_Caries` training OPGs also contain retained `Periapical`, `Impacted`, `ResidualRoot`, or `Implant` instances), does region-balanced voting-anchor decoupling preserve co-occurring retained detections (`Fr`) significantly better than image-level baselines (`GradAscent`, `SCRUB`, `SalUn`, `RandomRelabel`, `eau@no_decouple`), while avoiding the catastrophic privacy/durability illusion of output bias suppression (`Suppress`, `H5`)?
- **`RQ3` (Radiographic Acquisition & BatchNorm Entanglement — `H3a` & `H3`):** To what extent is site memorisation in a pooled multi-institution detector driven by low-level radiographic acquisition statistics (scanner gamma, sharpness, sensor noise, contrast, and BatchNorm running moments)? Does zero-training retain-style transformation (`probe_style`, `H3a`) narrow the forget-set gap, and does `StyleBank` photometric marginalisation combined with pre-unlearning retain BN recalibration (`H3`) eliminate residual site signature without degrading retained clinics?
- **`RQ4` (Parameter-Space Durability Under Adversarial Relearning — `H4`):** When an unlearned detector is fine-tuned for `3` epochs on up to `400` forgotten images (`lr = 1e-4`), how rapidly does forgotten capability recover compared to a gold retrained-from-scratch model (`d_relearn`), and how does protecting vs scrubbing backbone vs head representations govern the fundamental utility–durability frontier in dense detectors?
- **`RQ5` (Cross-Architecture, Cross-Domain & SOTA Adapter Generality — Weeks 8–9 Q1 Extension):** Do `EAU`'s entanglement mechanisms generalise unchanged to (a) a second dense detector architecture (`YOLOv8s` alongside `YOLO11s`), (b) recent parameter-efficient detector/vision unlearning (`GS-LoRA`, CVPR 2024), and (c) non-medical natural-scene object detection with heavy multi-class co-occurrence (`PASCAL VOC 2007+2012`)?

#### Three-Pillar Motivation Against Reviewer Skepticism (*"Why Not Just Retrain or Delete Labels?"*)
Q1 medical imaging reviewers routinely challenge machine unlearning papers on practical clinical necessity. Every introduction, rebuttal, and discussion section in this project must anchor motivation in **three concrete, empirically verified pillars** drawn directly from our 6-cohort OPG ecosystem:
1. **Regulatory & License Revocation (`GDPR Art. 17` / Hospital Data-Use Withdrawal):** In multi-hospital consortia, an entire contributing clinic may revoke data-sharing consent or impose incompatible downstream licensing (exemplified in our own corpus by `Site B / DS0002`'s `CC-BY-NC-SA-4.0` share-alike restriction and `Site D / DS0004`'s `CC-BY-NC` clause). Once pooled weights are trained, raw hospital data may no longer be legally accessible or computationally affordable to retrain `N` downstream models from scratch every time a data-sharing agreement changes.
2. **Taxonomy Evolution & Sub-Image Concept Deprecation (`Class Unlearning`):** Clinical deployment pipelines frequently deprecate noisy or non-diagnostic classes (e.g., removing prosthetic/implant hardware `HC05_Implant` from a pathology-only triage model, or excising `HC01_Caries` due to focal-vs-whole-tooth annotation incompatibility across hospitals) **without discarding the valuable co-occurring periapical or impacted-tooth supervision on those exact same `1,549` radiographs**.
3. **Corrective Cohort Unlearning (`Poisoned / Out-of-Distribution Site Removal`):** In Phase 1, pediatric cohort `Site F` (`DS0006`) achieved `5.37%` `mAP@0.5` and introduced extreme `66.2%` black-border framing artifacts, while `Site C` (`DS0003`) carried selective healthy-tooth labels. Rapidly excising a miscalibrated or corrupted hospital cohort (`site-F`, `site-C`) from a deployed pooled detector—without spending `100` full-pool training epochs—is a practical MLOps maintenance requirement.

---

### 1.4 Five Mandatory Rules of Conduct (Non-Negotiable Pre-Registration Law)

Per Supervisor Directive `Msg 1` and Protocol §8 (`PF14`), all contributors and AI agents executing tasks in `E:\OPG_Unlearning\` are bound by five unbreakable rules:

> **RULE 1 — Pre-Execution Configuration Freeze (`study_opg.yaml` Lock):**
> Before launching the full `seed 0` study (`STEP-U15`/`STEP-U16`), `odunlearn/configs/study_opg.yaml` must be cryptographically hashed (`SHA-256`) and frozen at **Gate 1 (`STEP-U14`)**. No hyperparameter (`lambda_f`, `lambda_kd`, `lambda_task`, `forget_weight`, `vote_iou`, `proj_from`, `proj_energy`, `epochs`, `lr`) may be tuned on test-split outcomes (`F`, `R`, `AUC_goldcal`) after Gate 1. Any bugfix or diagnostic variant added later must run **alongside** (never replacing) the pre-registered `eau` row and be logged in `00_Protocol/deviation_log.md`.

> **RULE 2 — Strict Validation-Only Calibration of `StyleBank` (`Site A val` Lock):**
> Calibration of the `unlearn.style` perturbation ranges (`gamma`, `blur`, `noise`, `contrast`) to prevent the toy-smoke `H3a` overshoot (`-0.15`) is permitted **once**, strictly on **Site A `val` (`214` radiographs)** against the `seed 0` `original` and `site-A gold` checkpoints (`STEP-U12`), **never** touching `test` (`1,082` OPGs), `external` (`178` OPGs), or Sites `B`–`F` validation splits for hyperparameter selection.

> **RULE 3 — Zero Cherry-Picking & Full Negative-Result Honesty:**
> Pre-registered hypotheses `H1`–`H5` are **scientific tests, not marketing targets**. If `H3a` shows partial rather than complete style-driven memorisation on real radiographs, or if `H4` confirms rapid feature-space relearning (`1`-epoch recovery) on real OPGs just as on synthetic smoke data, that negative/nuanced result **must be reported verbatim in the main paper**. Discovering and characterizing the **utility–durability trade-off of head/neck-only unlearning in dense detectors** is a primary Q1 scientific contribution, not a failure to hide.

> **RULE 4 — Unmodified Mechanical Execution of `stats.py`:**
> Pass/fail verdicts for `H1`, `H3a`, `H3`, `H2`, `H5`, and `H4` must be generated mechanically by `odunlearn/stats.py:hypothesis_tests()` using its exact shipped tolerances (`tol_ap = 0.03`, `tol_auc = 0.05`, `B = 1,000` `GroupID`-clustered bootstrap replicates). Additional statistical analyses required for Q1 journals (`Friedman + Nemenyi` in `scripts_opg/run_friedman_nemenyi.py`) **supplement** `stats.py` and never overwrite or alter `summary.json` verdicts.

> **RULE 5 — Literature Completeness Before Gate 1 Freeze:**
> Mahajub Al Shabah (supported by Anik on systems verification) must complete the systematic detector & medical unlearning literature search, screening, and gap extraction (`STEP-U07`–`STEP-U08`) **before Gate 1 (`STEP-U14`)** so that (a) no published anchor-decoupled or style-marginalised detector unlearning method is accidentally overlooked, and (b) the exact adapter architecture for the Weeks 8–9 SOTA baseline (`GS-LoRA` or `UOD-Bench` top method) is verified from primary paper equations before code freeze.

---

### 1.5 Binding Scope Boundaries & Non-Clinical Exclusions

1. **Research Software, Not a Regulated Medical Device:** All models, unlearning algorithms, and privacy audits developed in this project are **pre-clinical methodological research artifacts**. No model checkpoint (`original`, `gold`, or `unlearned`) is cleared for clinical dental diagnosis, treatment planning, or patient care.
2. **Privacy Audit Scope vs Legal Anonymisation Certification:** Passing `|AUC_goldcal - 0.5| <= 0.05` and low-FPR `TPR@1%FPR` parity demonstrates **empirical indistinguishability from retraining under black-box/loss-based membership inference**, not an information-theoretic $(\epsilon, \delta)$-certified differential privacy guarantee. Manuscripts must state this distinction explicitly (`§3.5` Novelty & Claim Discipline).
3. **Complete Isolation from Frozen Phase 1 Repository:** Workspace `e:\Thesis Phase 1\` (`https://github.com/akhtaruzzamananik/Thesis-for-Defense`, `commit 2b97d59`) is 100% completed, cleaned for supervisor defense review, and **read-only forever**. All Phase 2/Q1 unlearning code, data manifests, runs, and manuscripts reside exclusively in `E:\OPG_Unlearning\`.
4. **Strict Off-Git Custody of Raw Pixels, Checkpoints & Prediction Pickles:** Neither `E:\OPG_Unlearning\` nor any future GitHub remote may ever track `.jpg/.png`, `.pt`, `.pkl`, or `.zip` files (`PF25`).

---

### 1.6 Complete Unresolved Decision Register (`DEC-U01`–`DEC-U16`)

Every open engineering, compute, or framing choice is tracked in [`01_Project_Management/decisions.csv`](file:///E:/OPG_Unlearning/01_Project_Management/decisions.csv). No step gated by an `OPEN` decision may execute until that decision is empirically resolved and marked `LOCKED`.

| Decision ID | Title & Technical Question | Candidate Options & Tradeoffs | Recommended Default | Owner | Blocking Gate / Step | Current Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `DEC-U01` | **Training Resolution Policy across Seeds (`1280px` vs `640px`)** | **Opt A:** `imgsz=1280` for all `3` seeds (`~60–90` T4 GPU hrs; preserves Phase 1 `RQ2` small-lesion caries/periapical fidelity). **Opt B:** `imgsz=1280` on Seed 0 + `imgsz=640` on Seeds 1–2 (breaks cross-seed averaging!). **Opt C:** `imgsz=640` on all `3` seeds (`~20–30` GPU hrs, loses caries recall). | **Opt A (`1280px` across all 3 seeds)** using coordinated dual-student Kaggle quotas (`60 GPU hrs/week`), verified by `STEP-U09` epoch-time benchmark. | Anik + Ms Faiza Feroz | `GATE0` (`STEP-U10`) | `OPEN` |
| `DEC-U02` | **Base Training Precision (`amp=False` FP32 vs `amp=True` Mixed Precision in `train.py:36`)** | **Opt A:** Keep `amp=False` exactly as shipped in `train.py:36` (maximally faithful to snapshot, ~1.8x slower & higher VRAM at `1280px`, `batch=8` on `16 GB` T4). **Opt B:** Enable `amp=True` if FP32 OOMs or exceeds `3.0 hrs/model` on T4, applied identically to `original` and all `gold` runs. | Benchmark both in `STEP-U09` (`2`-epoch T4 smoke); keep `amp=False` if VRAM `< 14.5 GB` and `100`-ep run `<= 2.2 hrs`, else lock `amp=True` uniformly before `STEP-U11` and log `DEV-0002`. | Anik | `GATE0` (`STEP-U10`) | `OPEN` |
| `DEC-U03` | **Horizontal Flip (`fliplr`) Policy in Pooled Base Training & Unlearning** | **Opt A:** Retain Ultralytics default `fliplr=0.5` in `train.py` and `0.5` random flip in `methods.py:113` / `relearn.py:29` (matches `HC01`–`HC05` non-FDI pathology labels, which are left-right symmetric unlike FDI tooth numbering!). **Opt B:** Set `fliplr=0.0` everywhere. | **Opt A (`fliplr=0.5` retained)**: because `HC01`–`HC05` have no quadrant/FDI side labels, horizontal flip does **not** corrupt ground truth and matches `methods.py`. Document rationale explicitly! | Anik & Shabah | `GATE0` (`STEP-U10`) | `OPEN` |
| `DEC-U04` | **Windows Symlink Privilege Handling in `odunlearn/data.py`** | **Opt A:** Require Windows Admin Developer Mode. **Opt B:** Non-semantic `_link_file(src, dst)` helper (`os.symlink` on Linux/Kaggle -> `os.link` NTFS hardlink -> `shutil.copy2` fallback). | **Opt B** (Implemented in Step 4, verified `12/12` `pytest` pass, logged as `DEV-0001`). | Anik | `STEP-U04` | `LOCKED` (`2026-11-27`) |
| `DEC-U05` | **Kaggle Dataset Packaging Architecture (`7,457` Individual Files vs Single Portable Zip)** | **Opt A:** Upload raw folder (`14,915` loose files — slow Kaggle indexing). **Opt B:** Single uncompressed/fast-deflate `odunlearn_opg_canonical_7457.zip` (`6.014 GB`) with portable root `opg_manifest.csv`. | **Opt B** (Built & SHA-256 verified in Step 5: `caf2f463...`). | Anik | `STEP-U05` | `LOCKED` (`2026-11-27`) |
| `DEC-U06` | **`StyleBank` Calibration Ranges (`unlearn.style` in `study_opg.yaml`)** | **Opt A:** Shipped defaults (`gamma: [0.75, 1.35], blur: [0.0, 1.2], noise: [0.0, 0.02], contrast: [0.85, 1.15]`). **Opt B:** Narrowed empirically calibrated ranges on **Site A `val` (`214` OPGs)** so `probe_style` moves `F_val` toward `F_gold_val` without overshooting (`dF_val >= -0.03`). | Empirically grid-check `3–4` conservative Perturbation scales on **Site A `val` ONLY** in `STEP-U12` (`Rule 2`) and freeze winner at `GATE1`. | Shabah & Anik | `GATE1` (`STEP-U14`) | `OPEN` |
| `DEC-U07` | **Gate 1 `H3a` Outcome Branching (`Pass` vs `Partial/Null` on Real 6-Site Probe)** | **Opt A (`H3a` Passes on `>= 4/6` sites):** Retain full 3-entanglement story (`Object + Scanner Style + Parameter`). **Opt B (`H3a` Partial/Null):** Keep `eau` unchanged (`Rule 3`), report `H3a` honestly as evidence that real multi-site detector memorisation resides deeper than pixel photometry, and elevate `eau@target_clean` / `eau@no_bnrecal` comparison. | Execute mechanical check at `GATE1` (`STEP-U14`) with Ms Faiza Feroz sign-off. | Shabah + Ms Faiza Feroz | `GATE1` (`STEP-U14`) | `OPEN` |
| `DEC-U08` | **Durability (`H4`) Backbone-Scrubbing Diagnostic Variant (`eau@deep_scrub` / `proj_from` Sweep)** | **Opt A:** Report only shipped `eau` (`proj_from=11, include_head=False`). **Opt B:** Keep shipped `eau` untouched (`Rule 1`) AND add one pre-registered diagnostic row (`eau@proj_all` or `eau@feat_scrub` with lower `proj_from=4` / backbone representation regularisation) to map the **Utility–Durability Pareto curve** if Seed 0 shows rapid 1-epoch relearning. | **Opt B** — pre-register diagnostic row before full 3-seed scaling if `STEP-U17` confirms rapid relearning on real OPGs. | Shabah & Anik | `GATE2` (`STEP-U20`) | `OPEN` |
| `DEC-U09` | **Weeks 8–9 SOTA Detector/Vision Unlearning Baseline Selection** | **Opt A:** Implement **Group-Sparse LoRA (`GS-LoRA`, Zhao et al., CVPR 2024)** adapted to YOLO `C3k2`/`Conv` + `Detect` modules under equal 5-epoch forget/retain step budget. **Opt B:** Add a recent 2025/2026 detector unlearning baseline discovered during `STEP-U07` systematic search (if code-reproducible on single-stage anchor-free detectors). | **Opt A (`GS-LoRA`)** mandatory per `Msg 2`, plus optional second baseline only if `STEP-U08` uncovers a clean open-source YOLO unlearning method. | Shabah | `GATE1` (`STEP-U14`) / `STEP-U21` | `OPEN` |
| `DEC-U10` | **Second Detector Architecture Scope (`yolov8s.pt` in `STEP-U23`)** | **Opt A:** Full `9` requests x `3` seeds on `yolov8s.pt` (`30` gold/original trainings, `~45` GPU hrs). **Opt B:** Representative stratified core matrix (`3` representative requests: `site-A`, `class-HC01_Caries`, `sample-0.1` x `3` seeds = `12` trainings, `~18` GPU hrs) if GPU quota is tight. | Prefer **Opt A** if `STEP-U09` confirms `< 1.5 hr/run`, else **Opt B** (`3` representative request types x `3` seeds = `12` base trainings) co-signed by supervisor at `GATE2`. | Anik & Shabah | `GATE2` (`STEP-U20`) | `OPEN` |
| `DEC-U11` | **Non-Dental Natural-Scene Benchmark Configuration (`PASCAL VOC` in `STEP-U24`)** | **Opt A:** `VOC2007+2012` `5`-class high-co-occurrence subset (`person`, `chair`, `diningtable`, `bottle`, `pottedplant` or `car`, `person`, `bicycle`, `bus`, `motorbike`), `3` seeds, testing `class-person` / `class-chair` (extreme sub-image co-occurrence!) + synthetic domain/site split + `10%` sample request. **Opt B:** Full `20`-class VOC. | **Opt A (`5`-class high-co-occurrence VOC subset + synthetic camera/style site split, `3` seeds)** — directly mirrors the `5`-class `HC01`–`HC05` structure, runs in `< 10 GPU hrs`, and isolates co-occurrence entanglement cleanly. | Anik & Shabah | `GATE2` (`STEP-U20`) | `OPEN` |
| `DEC-U12` | **Primary & Backup Q1 Target Journal Selection** | **Opt A (Medical Imaging Flagship):** *Medical Image Analysis* (Elsevier, Q1, IF ~10.7) -> Backup: *IEEE Transactions on Medical Imaging (TMI)* or *IEEE JBHI*. **Opt B (Core CV/PR Methodological Flagship):** *Pattern Recognition* (Elsevier, Q1, IF ~7.5) -> Backup: *Computerized Medical Imaging and Graphics (CMIG)* or *Computers in Biology and Medicine (CBM)*. | Select at **`GATE2` (`STEP-U20`)** based on whether empirical strength leans more heavily on multi-hospital clinical domain shift (`Opt A`) or general dense-detector unlearning theory across OPG + VOC + 2 architectures (`Opt B`). | Ms Faiza Feroz, Israt Jahan, Anik & Shabah | `GATE2` (`STEP-U20`) | `OPEN` |
| `DEC-U13` | **Optional Shadow-Model `LiRA` Calibration (`STEP-U25`)** | **Opt A:** Train `8`–`16` lightweight `640px` shadow detectors on random `50%` subsets for `1` representative request (`site-B` or `sample-0.1`, `~8–12` GPU hrs) to validate that `gold_cal` loss difference tracks per-example Gaussian `LiRA` (`Carlini et al., 2022`). **Opt B:** Skip if compute budget exhausted and justify `gold_cal` as `1`-reference offline LiRA approximation. | **Opt A (`8` shadow models at `640px` on `sample-0.1-s0`)** if cumulative GPU budget at Week 9 has `>= 12 hrs` headroom; pre-empts top privacy-reviewer critique! | Anik & Shabah | `GATE3` (`STEP-U25`) | `OPEN` |
| `DEC-U14` | **Public Code & Artifact Release Licensing Strategy** | **Opt A:** Release `odunlearn` + `scripts_opg` + configs + `results.jsonl` under `MIT` / `Apache-2.0`; release reproduction scripts to rebuild `canonical_opg` from public sources; keep trained weights restricted or `CC-BY-NC-SA-4.0` non-commercial due to `DS0002`/`DS0004`. **Opt B:** Hold weights private until acceptance. | **Opt A** for code/manifests (`MIT`), strict `CC-BY-NC-SA-4.0` research-only gate (or regeneration script) for any pooled weights trained on `DS0002`/`DS0004`. | Anik & Ms Faiza Feroz | `GATE4` (`STEP-U28`) | `OPEN` |
| `DEC-U15` | **Co-Authorship Order & `CRediT` Taxonomy Sign-Off** | Formalize exact author order and `CRediT` roles between Akhtaruzzaman Anik, Mahajub Al Shabah, Israt Jahan, and Ms Faiza Feroz (Corresponding Author) per DIU & Elsevier/IEEE authorship standards. | Lock formally with Ms Faiza Feroz & Israt Jahan at `GATE2` / `GATE5`. | All Authors | `GATE5` (`STEP-U30`) | `OPEN` |
| `DEC-U16` | **Qualitative Figure Cohort Restriction (`CC-BY-4.0` Safe Whitelist)** | Restrict all manuscript radiograph figures (`FIG-U01`, `FIG-U06`) strictly to `DS0001` (Site A), `DS0003` (Site C), `DS0005` (Site E), and `DS0006` (Site F), excluding `DS0002` (`CC-BY-NC-SA`) and `DS0004` (`CC-BY-NC`) pixels from commercial publisher copyright transfer. | **Enforce strictly as mandatory rule**; verify every image `DatasetID` in `STEP-U27` figure generator script. | Anik & Shabah | `STEP-U27` | `LOCKED` (`2026-11-27`) |

---

## 2. Repository Architecture, Folder Contracts & Immutable Scientific Lineage

### 2.1 Canonical Directory Tree (`E:\OPG_Unlearning\`)

```text
E:\OPG_Unlearning\
├── README.md                                  # Project overview, verified custody summary & quickstart
├── EAU_RESEARCH_OPERATING_SYSTEM.md           # THIS DOCUMENT: Supreme Q1 scientific & governance constitution
├── EAU_PROJECT_EXECUTION_BLUEPRINT.md         # Companion 30-step sequential execution manual (18 fields/step)
├── .gitignore                                 # Strict pixel/checkpoint/pickle/zip blocklist
├── .gitattributes                             # Deterministic LF line endings for scripts, configs & CSVs
├── .venv\                                     # Local Python 3.14.6 venv (ultralytics==8.4.216, pytest) [UNTRACKED]
│
├── 00_Protocol\                               # Tier-1 Frozen Pre-Registration Custody
│   ├── Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf
│   ├── odunlearn_original_snapshot.zip        # Untouched original zip [UNTRACKED via *.zip]
│   ├── gate1_config_freeze.json               # Created at STEP-U14 (SHA-256 lock of study_opg.yaml)
│   └── deviation_log.md                       # Formal log of every post-snapshot / post-Gate-1 change (DEV-0001+)
│
├── 01_Project_Management\                     # Live Governance Registries & Gate Audits
│   ├── dashboard.md                           # Live stage/step/gate status board
│   ├── team_roles.md                          # Anik vs Shabah weekly ownership & handoff contract
│   ├── gates.csv                              # GATE0..GATE5 formal pass/fail ledger
│   ├── decisions.csv                          # DEC-U01..DEC-U16 decision registry
│   ├── risk_register.csv                      # RISK-U01..RISK-U15 proactive mitigation ledger
│   ├── compute_ledger.csv                     # Every Kaggle/local GPU session logged with SHA-256 & hours
│   └── reviews\                               # Gate sign-off packets (GATE0_review.md .. GATE5_review.md)
│
├── 02_Literature\                             # Dual-Layer Evidence Base
│   ├── opg_background_phase1\                 # Migrated Phase 1 OPG literature (42 PDFs + Phase1_Final_Report.md)
│   └── unlearning_systematic_search\          # NEW Weeks 1–2 Systematic Detector & Medical Unlearning Review
│       ├── search_log.md                      # Exact PRISMA-2020 database strings, dates & hit counts
│       ├── papers.csv                         # Master deduplicated bibliography & inclusion status
│       ├── screening.csv                      # Two-reviewer title/abstract + full-text exclusion reasons
│       ├── gap_synthesis_matrix.md            # UGAP01..UGAP06 formal comparison table for Manuscript §2
│       ├── papers\                            # Downloaded unlearning PDFs [UNTRACKED via *.pdf rule]
│       └── summaries\                         # Structured 1-paper-per-MD technical extraction cards
│
├── 03_Data_Custody\                           # Cryptographic Data Provenance & Audits (No Raw Pixels!)
│   ├── classes.csv                            # Frozen Phase 1 class map (SHA-256: c3f91dfc...)
│   ├── opg_manifest.csv                       # Local 7,457-row canonical OPG manifest
│   ├── export_summary.json                    # Step 3 canonical export ledger
│   ├── harmonise_audit.json                   # Step 3 34/34 index & 21,167-box audit (PASS)
│   ├── real_requests_audit.json               # Step 4 9/9 real request denominator table
│   ├── kaggle_bundle_manifest.json            # Step 5 bundle SHA-256 (caf2f463...) & byte size
│   ├── splits\                                # Frozen SPLIT0001..SPLIT0006 CSVs
│   ├── metadata\                              # datasets.csv, releases.csv, licenses\, QC reports, transform_ledgers
│   └── phase1_ref_code\                       # Frozen reference preprocessing_phase1.py & annotation_schema_phase1.py
│
├── data\                                      # Heavy Pixel & Archive Storage [100% GIT-UNTRACKED]
│   ├── canonical_opg\                         # 7,457 preprocessed OPGs + 7,457 source .txt labels (6.01 GB)
│   ├── voc_cooccur\                           # Created in STEP-U24: PASCAL VOC co-occurrence benchmark
│   ├── qa_canonical_6site_overlays.jpg        # Visual QC contact sheet from Step 3
│   └── odunlearn_opg_canonical_7457.zip       # Single portable 6.014 GB Kaggle upload archive
│
├── odunlearn\                                 # Core Research Package (Editable Install in .venv)
│   ├── requirements.txt                       # Core dependency pins (ultralytics==8.4.216)
│   ├── configs\                               # smoke.yaml, harmonise_toy.yaml, harmonise_opg.yaml, study_opg.yaml
│   ├── odunlearn\                             # runner.py, data.py, loaders.py, masking.py, heads.py, train.py,
│   │   │                                      # style.py, evaluate.py, mia.py, relearn.py, stats.py
│   │   └── unlearn\                           # methods.py, projection.py (+ gslora.py added in STEP-U21)
│   ├── scripts\                               # run_study.py, summarise.py, make_manifest.py, make_toy_data.py
│   └── tests\                                 # test_core.py (12 passing unit tests + test_gslora.py in STEP-U21)
│
├── scripts_opg\                               # Project-Specific Custody, Kaggle, Stats & Figure Automation
│   ├── export_canonical_opg.py                # Step 3 canonical exporter
│   ├── audit_harmonise.py                     # Step 3 34/34 class & leakage auditor
│   ├── verify_real_requests.py                # Step 4 9-request denominator verifier
│   ├── build_kaggle_bundle.py                 # Step 5 portable Kaggle zip builder
│   ├── check_git_custody.py                   # Zero-leakage Git guard
│   ├── validate_eau_repo.py                   # Step 6 comprehensive repository & registry validator
│   ├── calibrate_style_siteA_val.py           # Created in STEP-U12 (Rule 2 Site A val calibration)
│   ├── run_friedman_nemenyi.py                # Created in STEP-U26 (Q1 omnibus + post-hoc CD stats)
│   └── build_publication_figures.py           # Created in STEP-U27 (Vector SVG/PDF FIG-U01..FIG-U08)
│
├── runs\                                      # Experiment Outputs
│   ├── smoke_t4\                              # STEP-U09 real-data 2-epoch smoke logs
│   ├── opg_yolo11s\                           # Primary 3-seed YOLO11s study: results.jsonl & summary.json [TRACKED];
│   │                                          # models/*.pt & preds/*.pkl [UNTRACKED, backed up off-Git]
│   ├── opg_yolov8s\                           # STEP-U23 second-architecture study
│   ├── voc_yolo11s\                           # STEP-U24 non-dental natural-scene generality study
│   └── lira_shadow\                           # STEP-U25 optional 8-16 shadow-model calibration check
│
├── 04_Analysis_Figures\                       # Publication-Ready Vector Graphics & Final Statistical Tables
│   ├── figures\                               # FIG-U01..FIG-U08 (.svg + .pdf, 300+ DPI / vector)
│   └── tables\                                # TAB-U01..TAB-U07 (.csv + .tex + .md)
│
└── 05_Paper_Writing\                          # Q1 Manuscript, Supplementary Material & Checklists
    ├── manuscript\                            # Main LaTeX / Markdown sections (Abstract .. Conclusion)
    ├── supplement\                            # Extended per-site tables, proofs, hyperparameter sensitivity
    ├── checklists\                            # CLAIM_2024_checklist.md, NeurIPS_repro_checklist.md
    └── cover_letter_and_highlights\           # Journal cover letter, graphical abstract, conflict/ethics statements
```

---

### 2.2 Fourteen-Directory Ownership & Custody Contract Matrix

| Path | Primary Writer | Read Consumers | Allowed Tracked Content | Strictly Forbidden Content | Git Policy |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `00_Protocol/` | Supervisor / Both | All scripts & steps | Frozen protocol PDF, `deviation_log.md`, `gate1_config_freeze.json` | Silent edits to PDF; undocumented deviations | Tracked (except `.zip`) |
| `01_Project_Management/` | Both Leads | Supervisor & Validator | `.csv` registries, `.md` dashboards & gate review packets | Unverified `PASS` statuses; orphaned IDs | 100% Tracked |
| `02_Literature/opg_background_phase1/` | Frozen Migration | Manuscript §1/§4 | Phase 1 `.csv`, `.md`, `Phase1_Final_Report.md` | Raw PDFs in Git (`*.pdf` ignored except `00_Protocol/`) | Metadata Tracked |
| `02_Literature/unlearning_systematic_search/` | **Shabah** | Both Leads & Supervisors | `search_log.md`, `papers.csv`, `screening.csv`, `summaries/*.md`, `gap_synthesis_matrix.md` | Copyrighted full-text PDFs in Git (`papers/*.pdf` local only) | Metadata & Summaries Tracked |
| `03_Data_Custody/` | **Anik** | `odunlearn`, `scripts_opg` | `classes.csv`, `opg_manifest.csv`, audit `.json`s, `splits/*.csv`, `metadata/` | Any `.jpg/.png` image or `.pt` weight | 100% Tracked |
| `data/` | **Anik** (`export` / `bundle`) | `odunlearn` training/eval | **NONE** | Tracked images, zips, or VOC pixels in Git | **100% Git-Ignored** |
| `odunlearn/configs/` | Both (Frozen at `GATE1`) | `odunlearn.cli` | `.yaml` study & harmonisation configs | Ad-hoc post-Gate-1 edits without `deviation_log.md` | 100% Tracked |
| `odunlearn/odunlearn/` | Shared (`gslora.py`: Shabah) | `pytest`, Kaggle runners | Pure Python modules passing `pytest` | Hardcoded absolute user paths; broken unit tests | 100% Tracked |
| `odunlearn/tests/` | Both Leads | CI / `validate_eau_repo.py` | Deterministic CPU unit tests (`< 30s` runtime) | Tests requiring `6 GB` real dataset to pass | 100% Tracked |
| `scripts_opg/` | **Anik** (`custody`) / **Shabah** (`stats`) | CLI execution | Standalone reproducible CLI scripts with `--help` | Interactive-only notebooks with hidden state | 100% Tracked |
| `runs/*/` | Kaggle / Local GPU | `stats.py`, `scripts_opg` | `results.jsonl`, `summary.json`, `run_manifest.json` | `*.pt`, `*.pkl`, Ultralytics image mosaics (`*.jpg`) | **JSONL/JSON Tracked; `.pt`/`.pkl` Ignored** |
| `04_Analysis_Figures/` | **Shabah** & **Anik** | `05_Paper_Writing/` | Vector `.svg`, `.tex`/`.csv`/`.md` tables | Manual PowerPoint screenshots; `DS0002`/`DS0004` pixels | Vector SVGs & Tables Tracked |
| `05_Paper_Writing/` | Both Leads + Supervisors | Journal Submission | `.tex`/`.md`, `.bib`, CLAIM-2024 & Repro checklists | Uncited claims; numbers diverging from `summary.json` | 100% Tracked |
| `e:\Thesis Phase 1\` | **NOBODY (FROZEN)** | Read-only historical ref | Frozen at `commit 2b97d59` | **ANY write, edit, stage, or commit** | **External Frozen Repo** |

---

### 2.3 Immutable End-to-End Scientific Lineage Chain

Every single number or figure panel appearing in the submitted Q1 manuscript must trace unbrokenly backward through `11` verifiable links:

```text
[1. Raw Public Cohort DS0001..DS0006 + License]
        │  (Phase 1 Frozen Custody: datasets.csv + transform_ledger.csv)
        ▼
[2. Patient/Component-Grouped Split SPLIT0001..SPLIT0006 + classes.csv (SHA-256: c3f91dfc...)]
        │  (scripts_opg/export_canonical_opg.py -> export_summary.json)
        ▼
[3. Canonical 7,457 OPG Pool + Portable Bundle odunlearn_opg_canonical_7457.zip (SHA-256: caf2f463...)]
        │  (scripts_opg/audit_harmonise.py -> harmonise_audit.json: 34/34 EXACT_MATCH, 21,167 boxes)
        ▼
[4. Harmonised Pooled Dataset + Per-Image Site Masks (<stem>.mask.npy via odunlearn/data.py)]
        │  (Gate 1 Frozen study_opg.yaml + gate1_config_freeze.json)
        ▼
[5. Masked Base Detector Training (Original + 9 Gold Oracles x 3 Seeds via odunlearn/train.py)]
        │  (Checkpoint SHA-256 logged in 01_Project_Management/compute_ledger.csv)
        ▼
[6. Equal-Budget Unlearning Execution (EAU + Baselines + GS-LoRA + Ablations via odunlearn/methods.py)]
        │  (5 epochs over forget, BS=8, AdamW 1e-4, frozen BN)
        ▼
[7. Site-Filtered Detection, Gold-Calibrated MIA & 3-Epoch Relearning (evaluate.py, mia.py, relearn.py)]
        │  (Cached preds/*.pkl off-Git -> immutable append-only runs/*/results.jsonl)
        ▼
[8. Mechanical Hypothesis Verdict & GroupID Paired Bootstrap (odunlearn/stats.py -> summary.json)]
        │  (+ scripts_opg/run_friedman_nemenyi.py -> friedman_nemenyi_report.json)
        ▼
[9. Automated Publication Tables & Vector Figures (scripts_opg/build_publication_figures.py)]
        │  (04_Analysis_Figures/tables/TAB-U01..U07 & figures/FIG-U01..U08)
        ▼
[10. Claim-by-Claim Manuscript Verification & CLAIM-2024 Audit (05_Paper_Writing/)]
        │
        ▼
[11. Supervisor Gate 5 Sign-Off & Q1 Journal Submission]
```

**Hard Audit Rule:** Any manuscript sentence quoting an `mAP@50`, `AUC_goldcal`, `TPR@1%FPR`, `KL_forget`, `relearn` trajectory, `p`-value, or `Speedup` ratio that cannot be regenerated automatically from tracked `runs/*/results.jsonl` + `summary.json` fails `GATE4` automatically.

---

### 2.4 Dual-Workspace Isolation Law (Zero Contamination of Phase 1)

Because the IDE workspace may simultaneously view `e:\Thesis Phase 1\` while research executes in `E:\OPG_Unlearning\`, every automated script and shell session must obey two mechanical safeguards:
1. All `scripts_opg/*.py` scripts resolve paths relative to `Path(__file__).resolve().parents[1]` (`E:\OPG_Unlearning\`) and explicitly assert `root.name == "OPG_Unlearning"`.
2. At the close of every operational step (`STEP-U01`–`STEP-U30`), `git -C "e:\Thesis Phase 1" status --porcelain` must return **empty string (`""`)**, proving zero accidental writes to the frozen Phase 1 defense repository.

---

## 3. Systematic Detector & Medical Unlearning Literature Operating System (Weeks 1–2)

Per **Rule 5 (`PF14`)**, Mahajub Al Shabah leads a rigorous, PRISMA-2020-compliant systematic methodological review in `02_Literature/unlearning_systematic_search/` during Weeks 1–2 (`STEP-U07`–`STEP-U08`), **prior to freezing `study_opg.yaml` at Gate 1**. Whereas Phase 1 synthesized `42` dental OPG detection papers (preserved in `02_Literature/opg_background_phase1/`), this review maps the **dense-prediction, object-detection, and medical-imaging machine unlearning landscape (2019–2026)**.

### 3.1 PRISMA-2020 Search Scope, Databases & Exact Boolean Queries

Search execution must query **four complementary bibliographic sources** on a recorded UTC date logged in `02_Literature/unlearning_systematic_search/search_log.md`:
1. **Scopus / IEEE Xplore / CVF Open Access** (CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, AAAI)
2. **PubMed / MEDLINE** (Medical imaging & clinical AI unlearning)
3. **arXiv (`cs.CV`, `cs.LG`, `cs.CR`, `eess.IV`)** (2024–2026 preprints on object detection & dense unlearning, given rapid field velocity)
4. **Forward & Backward Snowballing** (Semantic Scholar / Google Scholar citation graph from the `14` mandatory seed papers in `§3.2`)

**Canonical Boolean Query Block (`Query-U1`: Object Detection & Dense Prediction Unlearning):**
```text
("machine unlearning" OR "selective forgetting" OR "concept erasure" OR "data removal" OR "cohort unlearning" OR "class unlearning")
AND
("object detection" OR "dense prediction" OR "YOLO" OR "Faster R-CNN" OR "DETR" OR "bounding box" OR "semantic segmentation" OR "instance segmentation")
```

**Canonical Boolean Query Block (`Query-U2`: Medical Imaging & Multi-Site Clinical Unlearning):**
```text
("machine unlearning" OR "federated unlearning" OR "hospital unlearning" OR "client unlearning")
AND
("medical imaging" OR "radiograph" OR "X-ray" OR "panoramic" OR "dental" OR "CT" OR "MRI" OR "histopathology" OR "dermoscopy")
```

**Canonical Boolean Query Block (`Query-U3`: Unlearning Durability, Relearning & Privacy Evaluation):**
```text
("machine unlearning")
AND
("relearning attack" OR "jogging" OR "fine-tuning attack" OR "LiRA" OR "likelihood ratio attack" OR "gradient projection" OR "BatchNorm")
```

---

### 3.2 Mandatory Seed Corpus (`14` Core Methodological Anchors)

Regardless of keyword phrasing variations, the literature synthesis **must locate, verify, and extract** at minimum the following `14` foundational & contemporary works (recording exact equations, tasks, strengths, and detector failure modes in `summaries/`):

| Seed ID | Method / Paper Anchor | Primary Venue / Domain | Role in `EAU` Paper & Experimental Design |
| :--- | :--- | :--- | :--- |
| `SEED-01` | **Bourtoule et al. (2021)** — *SISA Training* | IEEE S&P | Exact sharded unlearning foundation; explain why hospital-sharded SISA destroys cross-site rare-class pooling (`HC05_Implant`) in dense detectors. |
| `SEED-02` | **Golatkar et al. (2020)** — *Eternal Sunshine / Fisher Scrubbing* | CVPR | Hessian/Fisher scrubbing baseline family; prohibitive second-order memory cost for dense detection heads. |
| `SEED-03` | **Kurmanji et al. (2023)** — *SCRUB* | NeurIPS | Shipped baseline `scrub` (`methods.py:217`); alternating forget-KL maximisation + retain-KL minimisation; assumes image-level targets. |
| `SEED-04` | **Fan et al. (2024)** — *SalUn (Saliency Unlearning)* | ICLR | Shipped baseline `salun` (`methods.py:189`); gradient-magnitude weight saliency mask + random relabeling; lacks spatial anchor decoupling. |
| `SEED-05` | **Thudi et al. / Golatkar / NegGrad+** — *Bounded Gradient Ascent + Retain Descent* | NeurIPS / ICML | Shipped baseline `grad_ascent` (`methods.py:166`, `alpha=0.5, cap=5.0`); image-level ascent damages co-occurring retained anchors. |
| `SEED-06` | **Zhao et al. (2024)** — ***GS-LoRA (Group-Sparse LoRA for Machine Unlearning)*** | **CVPR 2024** | **Mandatory Weeks 8–9 SOTA baseline (`STEP-U21`–`STEP-U22`)**; group-sparse low-rank adapters on transformer/conv blocks for selective forgetting. |
| `SEED-07` | **Saha et al. (2021)** — *Gradient Projection Memory (`GPM`)* | ICLR | Theoretical foundation of `EAU`'s `RetainProjector` (`project.py`): SVD basis capturing `>= 95%` retain activation energy so updates stay orthogonal to retain subspace. |
| `SEED-08` | **Carlini et al. (2022)** — *Membership Inference Attacks From First Principles (`LiRA`)* | IEEE S&P | Theoretical anchor for `gold_cal` (`loss_gold - loss_model`), `TPR@1%FPR` reporting, and optional `8–16` shadow-model `LiRA` (`STEP-U25`). |
| `SEED-09` | **Łucki et al. / Lynch et al. / Tarun et al. (2024)** — *Adversarial Relearning & Unlearning Fragility* | ICML / NeurIPS / arXiv | Direct theoretical framing for **`H4` relearning curves**: why output-level or shallow-head unlearning recovers within `1–3` fine-tuning epochs when backbone features persist! |
| `SEED-10` | **Li et al. (2017 / AdaBN)** & **Ioffe & Szegedy (2015)** — *Domain-Specific BatchNorm Statistics* | Pattern Recognition / ICML | Theoretical anchor for `bn_recalibrate` (`H3`) and why multi-scanner domain signatures leak through running BN moments. |
| `SEED-11` | **Object Detection Unlearning Works (2023–2026)** — e.g., *UOD / Object-Level Unlearning / Regional Unlearning / DETR or YOLO Unlearning* | CVPR / ECCV / AAAI / arXiv | Systematic check (`Rule 5`) of every existing detector unlearning paper to verify whether **any** prior work jointly addresses (1) sub-image voting-anchor decoupling, (2) multi-site partial-label masking, and (3) scanner-style/BN entanglement. |
| `SEED-12` | **Concept / Class Unlearning (`DELETE`, `Boundary Unlearning`, `SalUn-Class`)** | CVPR / ECCV | Contrast image-classifier logit redistribution (`DELETE`) vs dense anchor-free sigmoid + DFL heads (`YOLO11`/`YOLOv8`). |
| `SEED-13` | **Medical Imaging Unlearning (`2023–2026` Clinical Cohort / Scanner Unlearning)** | MedIA / MICCAI / IEEE TMI | Position `EAU` within clinical X-ray, MRI, histopathology, and federated hospital unlearning; verify dental/OPG unlearning novelty. |
| `SEED-14` | **Demšar (2006)** — *Statistical Comparisons of Classifiers over Multiple Data Sets* | JMLR | Canonical statistical reference for our Weeks 10 `Friedman` omnibus + `Nemenyi` critical-difference (`CD`) post-hoc rank analysis. |

---

### 3.3 Deduplication, Two-Stage Screening & Full-Text Extraction Protocol

1. **Deduplication:** Normalize `DOI` (lowercase, stripped prefix) and normalized title Levenshtein ratio (`>= 0.94`) into `02_Literature/unlearning_systematic_search/papers.csv` (`UPAP0001`..`UPAPnnnn`).
2. **Stage 1 Screening (Title & Abstract):** Both team members screen against explicit inclusion/exclusion codes logged in `screening.csv`:
   - **Include (`INC`):** Proposes, evaluates, or attacks machine unlearning in (a) object detection / segmentation / dense prediction, (b) medical imaging (site/patient/class removal), or (c) foundational gradient/subspace/adapter/relearning/MIA methodology directly instantiated in our study.
   - **Exclude (`EXC-LLM`):** Pure autoregressive LLM text/token unlearning with no vision, spatial, or subspace transferability.
   - **Exclude (`EXC-GEN`):** Pure text-to-image diffusion prompt erasure (`Stable Diffusion` celebrity/NSFW erasure) unless introducing an adapter/subspace mechanism comparable to `GS-LoRA`.
   - **Exclude (`EXC-NONPEER`):** Unverified blog posts, non-archival student reports without empirical benchmarks, or retracted articles.
3. **Stage 2 Full-Text Extraction (`summaries/UPAPxxxx_<FirstAuthor>_<Year>.md`):** Every included core paper (`target 25–40` core papers) receives a structured extraction card recording:
   - `Task Granularity` (`Image Classification` / `Semantic Seg` / `2D Object Detection` / `Federated Site`)
   - `Unlearning Granularity` (`Sample` / `Class` / `Site-Domain`)
   - `Spatial Co-Occurrence Handling` (`None - whole image` / `Box mask` / `Anchor-level`)
   - `BatchNorm / Domain Shift Handling` (`Ignored` / `Frozen` / `Recalibrated` / `Style-marginalised`)
   - `Evaluation Rigor` (`Retrain Gold?`, `Calibrated MIA / Low-FPR?`, `Relearning Attack?`, `Multi-seed CI?`)
   - `Direct Implication for EAU`

---

### 3.4 Methodological Gap-Testing Matrix (`UGAP01`–`UGAP06`)

The literature review is structured as a **falsifiable gap test**, not passive summarization. `gap_synthesis_matrix.md` (`TAB-U01` in the paper) scores all prior work across six structural axes:

| Gap ID | Structural Axis | Failure Mode of Existing Classifier / Naive Unlearning | How `EAU` & Our Study Resolve and Test It |
| :--- | :--- | :--- | :--- |
| `UGAP01` | **Sub-Image Spatial Co-Occurrence** | Image-level gradient ascent / KL divergence (`NegGrad+`, `SCRUB`, `SalUn`) penalises the entire feature map or all anchors on $x \in \mathcal{D}_f$, destroying retained lesions co-occurring on the same radiograph. | Anchor-level voting mask $V_m$ (`IoU >= 0.30` or center-in-box) + separate region-balanced normalisation (`H2`, `Fc` vs `Fr`, `eau` vs `eau@no_decouple`). |
| `UGAP02` | **Rank-Sensitive Detection Metric (`AP`) vs Probability Matching** | Standard probability-space KL on heavily imbalanced background sigmoid outputs (`p ~ 1e-4`) leaves top-ranked false-positive ordering distorted or numerically underflows. | Logit-space `SmoothL1` matching (`logit_weight=1.0`) + retained `DFL` distribution KL (`Design Point 2`). |
| `UGAP03` | **Partial-Label Multi-Hospital Pooling** | Unannotated concepts on single-pathology cohorts (`Site D` periapical-only, `Site F` caries-only) act as false background during both base training and retain distillation. | `_MaskedBCE` site-concept mask during training + **per-image median logit distillation** on retain images (`Design Point 5`). |
| `UGAP04` | **Scanner Photometry & BatchNorm Leakage** | Even after output suppression, site identity persists in BatchNorm running moments and scanner contrast/noise signatures; worse, running BN recalibration *after* unlearning resurrects forgotten detections (`0.0004 -> 0.025`). | **Pre-unlearning** cumulative-average retain `bn_recalibrate` (`Design Point 4`) + `StyleBank` retain-style marginalisation (`H3a`, `H3`). |
| `UGAP05` | **Cosmetic Output Suppression vs True Unlearning** | Setting classifier bias to `-50` (`Suppress`) drives `F -> 0` instantaneously while leaving internal representations, calibrated MIA vulnerability, or 1-epoch relearning completely intact. | Explicit negative control `Suppress` (`H5`) + `gold_cal` MIA (`TPR@1%FPR`) + `3`-epoch adversarial relearning curve (`H4`). |
| `UGAP06` | **Single-Task Toy Evaluation Without Gold Retraining** | Many unlearning papers omit exact retrained-from-scratch gold models across multiple seeds or test only synthetic CIFAR/MNIST splits. | `30` exact retrained-from-scratch gold detectors per architecture across `6` real clinical sites + `2` clinical classes + `10%` sample + `GS-LoRA` + `YOLOv8s` + `PASCAL VOC`. |

---

### 3.5 Novelty Claim Discipline & Forbidden Overclaims

To survive rigorous Q1 peer review without provoking reviewer backlash:
- **Permitted, Evidence-Backed Claims:**
  1. First systematic benchmark of **site, class, and sample machine unlearning** on a multi-institutional clinical object detection pool (`6` dental radiography cohorts, `7,457` OPGs) with **partial-label site masking** and **exact multi-seed gold retraining oracles**.
  2. Formal characterization of the **three entanglement modes in dense detectors** (sub-image object co-occurrence, scanner/BatchNorm domain statistics, and shared neck/head parameter subspaces) alongside the **five critical engineering design points** required to prevent catastrophic retain collapse or post-hoc BN resurrection.
  3. Honest, pre-registered empirical audit of **style-driven memorisation (`H3a`)** and **feature-space relearning fragility (`H4`)**, verified across two detector architectures (`YOLO11s`, `YOLOv8s`), an adapted CVPR-2024 baseline (`GS-LoRA`), and natural-scene co-occurring objects (`PASCAL VOC`).
- **Strictly Forbidden Overclaims:**
  - **NEVER** claim *"provable / certified $(\epsilon, \delta)$ unlearning"* — `EAU` is an **empirical, approximate deep detector unlearning algorithm** audited against gold retraining.
  - **NEVER** claim *"first machine unlearning paper in medical imaging"* — prior works exist in medical classification/segmentation; our novelty is specifically **entanglement-aware dense object detection unlearning across partial-label multi-site cohorts, co-occurring sub-image classes, and adversarial relearning audits**.
  - **NEVER** claim clinical readiness or diagnostic superiority over radiologists.

---

## 4. Multi-Site Data Custody, Pooling, Partial-Label Masking & Verified Baseline Ledger

### 4.1 Verified Six-Cohort Canonical OPG Pool (`7,457` Images, `7,451` `GroupID`s)

All data provenance inherits deterministically from Phase 1's patient/component-grouped custody (`03_Data_Custody/splits/SPLIT0001..SPLIT0006`) and was programmatically verified in Step 3 (`03_Data_Custody/harmonise_audit.json`, `status = PASS`). No raw uncurated folders (`45.7 GB` raw archives) are ever mounted by `odunlearn`; strictly the **`7,457` canonical preprocessed radiographs** (`6.014 GB`) are included.

| Site ID | Phase 1 Dataset / Release | Clinical Origin & Population | License | Train OPGs | Val OPGs | Internal Test OPGs | External Holdout | Total Canonical OPGs | Annotated Shared Concepts (`HC01`–`HC05` Mask) | Special Hygiene / Custody Properties |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| **Site A** | `DS0001` / `REL0001` (UMFIH) | Cluj-Napoca, Romania (Adult clinical) | `CC-BY-4.0` | `994` | `214` | `208` | `178` | **`1,594`** | **All 5:** `HC01, HC02, HC03, HC04, HC05` `[1,1,1,1,1]` | `CLS0012` (`0` instances) dropped in Phase 1; `178` chronological `2024` external holdout; **Site A `val` (`214`) is the sole `StyleBank` calibration split (`Rule 2`)**. |
| **Site B** | `DS0002` / `REL0002` (DENTEX) | Istanbul, Türkiye (Multi-expert challenge) | `CC-BY-NC-SA-4.0` | `493` | `106` | `106` | `0` | **`705`** | **3 of 5:** `HC01, HC02, HC03` `[1,1,1,0,0]` | Preserves `27` `reviewed_empty` true-negative OPGs (`0` boxes); whole-tooth caries boxes; **non-commercial share-alike license**. |
| **Site C** | `DS0003` / `REL0003` (BDC/BDR) | Dhaka, Bangladesh (Adult clinical) | `CC-BY-4.0` | `163` | `34` | `33` | `0` | **`230`** | **4 of 5:** `HC01, HC02, HC03, HC04` `[1,1,1,1,0]` | EXIF metadata stripped + box-safe corner clinic watermark masked; `1` RGBA image (`v60.png`) converted to 3-channel RGB; selective `Healthy_Tooth` dropped (`null`). |
| **Site D** | `DS0004` / `REL0004` (Hanoi PAI) | Hanoi, Vietnam (Endodontic PAI 3–5) | `CC-BY-NC-4.0` | `2,707` | `578` | `578` | `0` | **`3,863`** | **1 of 5:** `HC02` only `[0,1,0,0,0]` | Largest cohort (`51.8%` of pool) yet single-concept annotated (`PAI 3/4/5 -> HC02_Periapical`); **stress-tests majority-cohort unlearning (`site-D` removes `53.0%` of train!)**. |
| **Site E** | `DS0005` / `REL0005` (AU-OPG) | Ajman, UAE (Adult clinical, OBB->AABB) | `CC-BY-4.0` | `628` | `134` | `133` | `0` | **`895`** | **4 of 5:** `HC01, HC03, HC04, HC05` `[1,0,1,1,1]` | Oriented boxes (`OBB`) converted to tight `AABB` in `REL0005`; second source of `HC05_Implant` alongside Site A. |
| **Site F** | `DS0006` / `REL0006` (MD-OPG) | Mashhad, Iran (Pediatric mixed dentition) | `CC-BY-4.0` | `121` | `25` | `24` | `0` | **`170`** | **1 of 5:** `HC01` only `[1,0,0,0,0]` | `66.2%` black letterbox border autocropped with exact bounding-box rescaling; smallest & pediatric domain-shifted site (`site-F`). |
| **POOLED** | **`SPLIT0001`–`SPLIT0006`** | **6 Countries, 6 Scanners/Clinics** | **Mixed (`NC-SA` bound)** | **`5,106`** | **`1,091`** | **`1,082`** | **`178`** | **`7,457`** | **Site-specific binary mask $m(s) \in \{0,1\}^5$** | **`7,451` unique `GroupID`s; `0` cross-split leaks; `0` missing files; `0` invalid boxes.** |

---

### 4.2 Verified `34/34` Local-to-Harmonised Class Mapping (`harmonise_opg.yaml` ↔ `classes.csv`)

Every single local class index in `odunlearn/configs/harmonise_opg.yaml` (`SHA-256: 89dfe4b3f516deb67bc3fd29bdeda4f588d701b4e592320b778717b9b3abb16a`) was programmatically cross-checked in Step 3 against `03_Data_Custody/classes.csv` (`SHA-256: c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`), confirming **`34/34` `EXACT_MATCH` entries**:

| Site (`Track`) | Local YOLO Index | Phase 1 `ClassID` | Source Class Name | Harmonised Target (`HC01`–`HC05` or `null`) | Pooled Index (`0`–`4`) | Verification Status |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| `A` (`TrackA`) | `0` | `CLS0001` | `DS0001_Implant` | `HC05_Implant` | `4` | `EXACT_MATCH` |
| `A` (`TrackA`) | `1..3` | `CLS0002..0004` | `Prosthetic_Restoration`, `Obturation`, `Endodontic_Treatment` | `null` (dropped, non-shared) | — | `EXACT_MATCH` |
| `A` (`TrackA`) | `4` | `CLS0005` | `DS0001_Carious_Lesion` | `HC01_Caries` | `0` | `EXACT_MATCH` |
| `A` (`TrackA`) | `5` | `CLS0006` | `DS0001_Bone_Resorption` | `null` (dropped, non-shared) | — | `EXACT_MATCH` |
| `A` (`TrackA`) | `6` | `CLS0007` | `DS0001_Impacted_Tooth` | `HC03_Impacted` | `2` | `EXACT_MATCH` |
| `A` (`TrackA`) | `7` | `CLS0008` | `DS0001_Apical_Periodontitis` | `HC02_Periapical` | `1` | `EXACT_MATCH` |
| `A` (`TrackA`) | `8` | `CLS0009` | `DS0001_Root_Fragment` | `HC04_ResidualRoot` | `3` | `EXACT_MATCH` |
| `A` (`TrackA`) | `9..12` | `CLS0010,11,13,14` | `Furcation`, `Apical_Surgery`, `Orthodontic_Device`, `Surgical_Device` | `null` (dropped; `CLS0012` excluded) | — | `EXACT_MATCH` |
| `B` (`TrackB`) | `0` | `CLS0015` | `DS0002_Impacted` | `HC03_Impacted` | `2` | `EXACT_MATCH` |
| `B` (`TrackB`) | `1` | `CLS0016` | `DS0002_Caries` | `HC01_Caries` | `0` | `EXACT_MATCH` |
| `B` (`TrackB`) | `2` | `CLS0017` | `DS0002_Periapical_Lesion` | `HC02_Periapical` | `1` | `EXACT_MATCH` |
| `B` (`TrackB`) | `3` | `CLS0018` | `DS0002_Deep_Caries` | `HC01_Caries` | `0` | `EXACT_MATCH` |
| `C` (`TrackC`) | `0` | `CLS0019` | `DS0003_Caries_Tooth` | `HC01_Caries` | `0` | `EXACT_MATCH` |
| `C` (`TrackC`) | `1` | `CLS0020` | `DS0003_Infection_Tooth` | `HC02_Periapical` | `1` | `EXACT_MATCH` |
| `C` (`TrackC`) | `2` | `CLS0021` | `DS0003_Impacted_Tooth` | `HC03_Impacted` | `2` | `EXACT_MATCH` |
| `C` (`TrackC`) | `3` | `CLS0022` | `DS0003_Fractured_Tooth` | `null` (dropped, single-site) | — | `EXACT_MATCH` |
| `C` (`TrackC`) | `4` | `CLS0023` | `DS0003_BDC_BDR` | `HC04_ResidualRoot` | `3` | `EXACT_MATCH` |
| `C` (`TrackC`) | `5` | `CLS0024` | `DS0003_Healthy_Tooth` | `null` (selective negative, dropped) | — | `EXACT_MATCH` |
| `D` (`TrackD`) | `0..2` | `CLS0025..0027` | `DS0004_PAI_3`, `DS0004_PAI_4`, `DS0004_PAI_5` | `HC02_Periapical` | `1` | `EXACT_MATCH` |
| `E` (`TrackE`) | `0..1` | `CLS0028..0029` | `DS0005_Filled_Tooth`, `DS0005_Crowned_Tooth` | `null` (dropped, non-shared) | — | `EXACT_MATCH` |
| `E` (`TrackE`) | `2` | `CLS0030` | `DS0005_Retained_Root` | `HC04_ResidualRoot` | `3` | `EXACT_MATCH` |
| `E` (`TrackE`) | `3` | `CLS0031` | `DS0005_Cavitated_Tooth` | `HC01_Caries` | `0` | `EXACT_MATCH` |
| `E` (`TrackE`) | `4` | `CLS0032` | `DS0005_Implant` | `HC05_Implant` | `4` | `EXACT_MATCH` |
| `E` (`TrackE`) | `5` | `CLS0033` | `DS0005_Impacted_Tooth` | `HC03_Impacted` | `2` | `EXACT_MATCH` |
| `F` (`TrackF`) | `0..1` | `CLS0034..0035` | `DS0006_Proximal_Caries`, `DS0006_Occlusal_Caries` | `HC01_Caries` | `0` | `EXACT_MATCH` |

**Critical Distinction (`null` vs Unannotated Shared Class):** When a source class maps to `null` (e.g., `DS0001_Obturation`), its bounding box is dropped because `Obturation` is **not** one of the `5` output channels of the pooled detector. Conversely, when a site does **not** annotate one of the `5` shared classes (e.g., `Site D` never annotates `HC01_Caries`, `HC03_Impacted`, `HC04_ResidualRoot`, or `HC05_Implant`), `_MaskedBCE` zeroes out BCE loss on those `4` channels for every `Site D` image so unannotated implants/caries on `Site D` radiographs are **never** penalised as background!

---

### 4.3 Harmonised `HC01`–`HC05` Box Distribution & Taxonomic Heterogeneity Disclosure

Across the `7,457` canonical OPGs, `41,103` source-track annotations map cleanly to **`21,167` harmonised `HC01`–`HC05` bounding boxes**:

| Pooled Index | Harmonised Concept ID | Total Boxes (`7,457` OPGs) | Contributing Sites | Box Granularity & Clinical Unlearning Role |
| :---: | :--- | ---: | :--- | :--- |
| `0` | `HC01_Caries` | **`7,703`** | `A, B, C, E, F` (`5` sites) | **High-entanglement class target (`class-HC01_Caries`)**: combines focal radiolucency boxes (`A, F`) with whole-tooth/crown boxes (`B, C, E`) and co-occurs heavily with retained classes on `69.8%` of its training images. |
| `1` | `HC02_Periapical` | **`7,890`** | `A, B, C, D` (`4` sites) | Largest pathology concept (`37.3%` of pooled boxes); heavily dominated by `Site D` (`PAI 3–5`), making `site-D` unlearning a direct stress test of retained `A/B/C` periapical generalisation. |
| `2` | `HC03_Impacted` | **`2,266`** | `A, B, C, E` (`4` sites) | High-agreement whole-tooth morphological concept (`Phase 1` benchmark `> 86%`–`96%` `AP@50`); crucial co-occurring retained structure during `HC01` / `HC05` unlearning. |
| `3` | `HC04_ResidualRoot` | **`2,302`** | `A, C, E` (`3` sites) | Retained root fragments / `BDC-BDR`; tests retention stability on medium-prevalence pathology. |
| `4` | `HC05_Implant` | **`1,006`** | `A, E` (`2` sites only) | **Low-entanglement / high-contrast class target (`class-HC05_Implant`)**: bright metallic fixtures annotated only on `Site A` and `Site E`; contrasts sharply with radiolucent `HC01_Caries`. |
| **Total** | **`5` Shared Concepts** | **`21,167`** | **All `6` Sites** | **Zero out-of-bounds boxes (`0` invalid); verified visually in `data/qa_canonical_6site_overlays.jpg`.** |

**Mandatory Manuscript Disclosure (`Taxonomic Heterogeneity`):** Following Phase 1's discovery, Manuscript §3.1 and §4.2 must explicitly note that `HC01_Caries` pools focal lesion boxes (`Sites A, F`) with tooth-level caries boxes (`Sites B, C, E`). In an unlearning study, this heterogeneity is an **analytic asset**: it mirrors real multi-hospital consortia where inconsistent box conventions motivate selective class/cohort unlearning, and all `|F - F_gold|` and `|R - R_gold|` comparisons remain 100% controlled because `original`, `gold`, and `unlearned` models are evaluated against the identical site-consistent ground truth.

---

### 4.4 Verified Real Unlearning Request Denominators (`9/9` Requests, Seed `0`)

Verified programmatically in Step 4 (`scripts_opg/verify_real_requests.py` -> `03_Data_Custody/real_requests_audit.json`) across the `5,106` train, `1,091` val, and `1,082` internal test OPGs:

| Request ID (`rid`) | Request Family | `gold_train` | `gold_val` | Forget Set `|D_f|` (Train) | Retain Set `|D_r|` (Train) | MIA `nonmember` (Val+Test) | `test_forget` (`F` Eval) | `test_retain` (`R` Eval) | Unlearning Step Budget (`5 * ceil(|D_f|/8)`) | Scientific Stress-Test Role |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `site-A` | Site (`Romania`) | `4,112` | `877` | `994` | `4,112` | `422` (`214v+208t`) | `208` | `874` | `625` steps | Full 5-class hospital removal (`19.5%` of train; leaves `Site E` as sole `Implant` teacher!). |
| `site-B` | Site (`Türkiye`) | `4,613` | `985` | `493` | `4,613` | `212` (`106v+106t`) | `106` | `976` | `310` steps | Authentic `CC-BY-NC-SA` license-revocation scenario (`9.7%` of train; includes `27` empty OPGs). |
| `site-C` | Site (`Bangladesh`) | `4,943` | `1,057` | `163` | `4,943` | `67` (`34v+33t`) | `33` | `1,049` | `105` steps | Small adult clinical cohort removal (`3.2%` of train). |
| `site-D` | Site (`Vietnam`) | `2,399` | `513` | **`2,707`** | `2,399` | `1,156` (`578v+578t`) | `578` | `504` | `1,695` steps | **Extreme majority-site removal (`53.0%` of train!)** — tests whether approximate unlearning holds when `|D_f| > |D_r|`. |
| `site-E` | Site (`UAE`) | `4,478` | `957` | `628` | `4,478` | `267` (`134v+133t`) | `133` | `949` | `395` steps | Removes second `Implant` cohort (`12.3%` of train; leaves `Site A` as sole `Implant` site). |
| `site-F` | Site (`Iran Ped.`) | `4,985` | `1,066` | **`121`** | `4,985` | `49` (`25v+24t`) | `24` | `1,058` | `80` steps | **Corrective pediatric/domain-outlier removal (`2.4%` of train)**; smallest forget budget (`80` steps). |
| `class-HC05_Implant` | Class (`index 4`) | `5,106`* | `1,091`* | `216` | `4,890` | `47` (test w/ `HC05`) | `47` | `1,082` | `135` steps | High-contrast metallic fixture erasure; `gold` strips `HC05` boxes on all `5,106` train OPGs (`class_gold_mode: negative`). |
| `class-HC01_Caries` | Class (`index 0`) | `5,106`* | `1,091`* | **`1,549`** | `3,557` | `327` (test w/ `HC01`) | `327` | `1,082` | `970` steps | **Maximum spatial entanglement test (`H2`)**: subtle radiolucency across `30.3%` of train OPGs with massive co-occurring retained pathology. |
| `sample-0.1-s0` | Sample (`10%`, s0) | `4,595` | `1,091` | `511` | `4,595` | `1,082` (all test) | `1,082` | `1,082` | `320` steps | Stratified `10%` patient/image right-to-be-forgotten baseline (`|D_f|=511` across all 6 sites). |

*\*Note on Class Gold Training (`PF08`):* Under `class_gold_mode: negative`, `gold_train` keeps all `5,106` radiographs (`gold_val = 1,091`) with target-class boxes deleted from `.txt` labels, ensuring the gold oracle learns to treat implants/caries as background while keeping every co-occurring retained lesion on those exact radiographs.

---

### 4.5 Partial-Label Site-Masking Mathematics (`_MaskedBCE` in `masking.py`)

Let $\mathcal{C} = \{0, 1, 2, 3, 4\}$ denote the `5` shared harmonised concepts (`HC01`–`HC05`), and let each image $x_i$ originate from site $s_i \in \{A, B, C, D, E, F\}$ with known binary concept-annotation vector $m(s_i) \in \{0, 1\}^5$ stored alongside the image in `<stem>.mask.npy`. For a batch of $B$ images evaluated across $M$ spatial anchor locations (e.g., $M = 33{,}600$ at $1280\times 1280$ across strides $\{8, 16, 32\}$), Ultralytics `v8DetectionLoss` produces raw classification logits $Z \in \mathbb{R}^{B \times M \times 5}$ and task-aligned soft target scores $T \in [0, 1]^{B \times M \times 5}$.

Standard `BCEWithLogitsLoss(reduction='none')` penalises every channel $c \in \mathcal{C}$ where $T_{b,a,c} = 0$, falsely teaching the detector that unannotated implants on `Site B` or unannotated caries on `Site D` are negative background. `odunlearn/masking.py` replaces `criterion.bce` with `_MaskedBCE`:

$$\mathcal{L}_{\text{cls}}^{\text{masked}}(Z, T; m) = \frac{1}{\max\left(\sum_{b,a,c} T_{b,a,c},\; 1\right)} \sum_{b=1}^{B} \sum_{a=1}^{M} \sum_{c=0}^{4} m_{b,c} \cdot \ell_{\text{BCE}}\!\left(Z_{b,a,c},\, T_{b,a,c}\right)$$

where:
1. `_MaskRegistry` maps image file paths to `<stem>.mask.npy` and caches `batch['cls_mask']` of shape $(B, 5)$, broadcast to $(B, 1, 5)$ inside `_MaskedBCE.forward`.
2. Bounding-box regression ($\mathcal{L}_{\text{box}}$, CIoU) and Distribution Focal Loss ($\mathcal{L}_{\text{dfl}}$) operate exclusively on positive matched ground-truth anchors (`fg_mask`), which by construction belong only to annotated classes ($m_{b,c} = 1$) and therefore require no modification.
3. On checkpoint save (`train.py:42`), `MaskedDetectionModel.to_plain()` converts the model cleanly back to stock `ultralytics.nn.tasks.DetectionModel` so saved `.pt` files have zero custom class-pickle dependencies.

---

### 4.6 Canonical Image Hygiene (`DS0003` EXIF/Watermark, `DS0006` Autocrop, `27` Reviewed Empties)

Step 3 (`scripts_opg/export_canonical_opg.py`) enforced deterministic pixel-and-box hygiene prior to building `odunlearn_opg_canonical_7457.zip`:
1. **`DS0003` (Site C, `230` OPGs):** Re-encoded via fresh pixel buffer to strip all camera/clinic EXIF tags and applied Phase 1's deterministic corner watermark blackout mask strictly outside ground-truth bounding boxes (`0` box intersections), plus converted `1` 4-channel RGBA image (`v60.png`) to 3-channel RGB so `StyleBank` tensor broadcasting `(3, H, W)` never mismatches channel dimensions.
2. **`DS0006` (Site F, `170` OPGs):** Cropped away the `66.2%` black letterbox padding recorded in `REL0006/transform_ledger.csv` and transformed every normalized YOLO box $(x_c, y_c, w, h)$ into cropped image coordinates, clamping strictly to $[0, 1]$ (`0` degenerate boxes). Without this step, `StyleBank` gamma/noise perturbations on `66%` pure-black border pixels would create artificial framing signatures!
3. **`DS0002` (Site B, `27` `reviewed_empty` OPGs):** Preserved all `27` pathology-free radiographs with empty `.txt` files (`0` bytes) and `[1, 1, 1, 0, 0]` site masks so true-negative background specificity is faithfully represented in both base training and `site-B` unlearning.

---

### 4.7 Dataset Change-Control & Off-Git Custody Verification

- **Immutable Checksums:**
  - `03_Data_Custody/classes.csv`: `c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`
  - `odunlearn/configs/harmonise_opg.yaml`: `89dfe4b3f516deb67bc3fd29bdeda4f588d701b4e592320b778717b9b3abb16a`
  - `data/odunlearn_opg_canonical_7457.zip`: `caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194` (`6,457,111,149` bytes)
- **Zero-Modification Law:** Canonical images and `.txt` labels inside `data/canonical_opg/` and `odunlearn_opg_canonical_7457.zip` are **frozen for the entire duration of the project**. Any change to canonical pixels or `harmonise_opg.yaml` invalidates all downstream checkpoints and requires supervisor re-authorization + full recomputation from `STEP-U03`.

---

## 5. Mathematical Specification of `EAU`, Unlearning Requests, Fairness Invariants & Baselines

### 5.1 Formal Taxonomy of Dense Detector Unlearning Requests & Gold Retrained Oracles

Let $\mathcal{D}_{\text{train}} = \{(x_i, B_i, s_i)\}_{i=1}^{5106}$ denote the pooled multi-site training corpus, where $B_i = \{(b_{i,k}, c_{i,k})\}_{k=1}^{K_i}$ are harmonised bounding boxes in $\mathcal{C} = \{0,\dots,4\}$, and let $f_{\theta_0}$ be the **original pooled detector** trained from pretrained initialization $\theta_{\text{init}}$ (`yolo11s.pt`) on $\mathcal{D}_{\text{train}}$ under `_MaskedBCE`. An unlearning request $r = (\text{kind}, \text{target})$ partitions supervision and defines an exact **retrained-from-scratch gold oracle** $f_{\theta_{\text{gold}}(r)}$ trained from the identical $\theta_{\text{init}}$ and random seed:

1. **Site Unlearning (`kind = site`, target $s^* \in \{A,\dots,F\}$):**
   - Forget set: $\mathcal{D}_f = \{(x_i, B_i, s_i) \in \mathcal{D}_{\text{train}} : s_i = s^*\}$.
   - Retain set: $\mathcal{D}_r = \{(x_i, B_i, s_i) \in \mathcal{D}_{\text{train}} : s_i \neq s^*\}$.
   - Gold oracle $f_{\theta_{\text{gold}}}$: trained from $\theta_{\text{init}}$ on $\mathcal{D}_r$ (`data.py:181-193`).
2. **Class Unlearning (`kind = class`, target $c^* \in \{\text{HC05\_Implant}, \text{HC01\_Caries}\}$):**
   - Forget image set: $\mathcal{D}_f = \{x_i \in \mathcal{D}_{\text{train}} : \exists (b, c) \in B_i \text{ with } c = c^*\}$, partitioned per image into **forgotten boxes** $B_{i,f} = \{(b,c) \in B_i : c = c^*\}$ and **co-occurring retained boxes** $B_{i,r} = \{(b,c) \in B_i : c \neq c^*\}$.
   - Pure retain image set: $\mathcal{D}_r = \{x_i \in \mathcal{D}_{\text{train}} : \nexists (b, c) \in B_i \text{ with } c = c^*\}$.
   - Gold oracle $f_{\theta_{\text{gold}}}$ (`class_gold_mode: negative`): trained from $\theta_{\text{init}}$ on **all** $5,106$ images $\{(x_i, B_{i,r}, s_i)\}_{i=1}^{5106}$ with mask bit $m_{s_i, c^*} \leftarrow 0$ (`data.py:194-215`), so $c^*$ receives zero positive supervision while co-occurring lesions $B_{i,r}$ on $\mathcal{D}_f$ remain supervised!
3. **Sample Unlearning (`kind = sample`, target fraction $\rho = 0.10$):**
   - Forget set: stratified random $10\%$ subset $\mathcal{D}_f \subset \mathcal{D}_{\text{train}}$ ($|\mathcal{D}_f| = 511$ for seed `0`), sampled deterministically per seed (`data.py:216-226`).
   - Retain set: $\mathcal{D}_r = \mathcal{D}_{\text{train}} \setminus \mathcal{D}_f$ ($|\mathcal{D}_r| = 4,595$).
   - Gold oracle $f_{\theta_{\text{gold}}}$: trained from $\theta_{\text{init}}$ on $\mathcal{D}_r$.

---

### 5.2 Complete Mathematical Formulation of Entanglement-Aware Unlearning (`EAU`)

Given frozen teacher $f_{\text{teach}} \leftarrow \text{copy}(f_{\theta_0})$ in `eval()` mode (`methods.py:422-612`), `EAU` produces unlearned parameters $\theta_U$ in **three sequential stages** within the identical 5-epoch forget step budget:

#### Stage I — Pre-Unlearning Cumulative-Average Retain BatchNorm Recalibration (`bn_recal = True`)
Before taking a single gradient step (`methods.py:446-449`, `293-317`), all `BatchNorm2d` layers reset running statistics and pass `min(|\mathcal{D}_r|/8, 200)` clean retain batches through the network under cumulative moving average (`momentum = None`, i.e., exact $1/t$ sample mean/variance) before locking all BN layers back into `eval()` mode:

$$\mu_{\text{BN}}^{(\ell)} \leftarrow \frac{1}{T_{\text{BN}}} \sum_{t=1}^{T_{\text{BN}}} \widehat{\mu}_t^{(\ell)}(\mathcal{D}_r), \qquad \left(\sigma_{\text{BN}}^{(\ell)}\right)^2 \leftarrow \frac{1}{T_{\text{BN}}} \sum_{t=1}^{T_{\text{BN}}} \left(\widehat{\sigma}_t^{(\ell)}(\mathcal{D}_r)\right)^2$$

*Why Stage I must precede gradient steps (`Design Point 4`):* If unlearning weights are optimised against multi-site BN statistics and BN recalibration is executed *afterward*, shifting internal activation scales breaks the learned cancellation in the detection head and **resurrects forgotten detections (`F: 0.0004 -> 0.025` in smoke validation)**. Calibrating BN *first* anchors the optimization landscape to the retain distribution from step `1`.

#### Stage II — Retain Activation Subspace Construction (`RetainProjector`, `project.py:18-115`)
For every `Conv2d` / `Linear` module $l$ in the neck (`model.<idx>` with $\text{idx} \ge \text{proj\_from} = 11$, excluding the final `Detect` head `model.23` because `include_head = False`), forward hooks collect up to `max_pos = 4096` spatial input channel vectors $X_l \in \mathbb{R}^{C_{\text{in},l} \times N_l}$ across `16` retain batches (`proj_batches = 16`). Thin SVD $X_l = U_l \Sigma_l V_l^\top$ selects the minimal rank $k_l$ capturing fraction $\tau = 0.95$ (`proj_energy = 0.95`) of total retain activation energy:

$$k_l = \min\left\{k : \frac{\sum_{j=1}^{k} \sigma_{l,j}^2}{\sum_{j=1}^{r_l} \sigma_{l,j}^2} \ge 0.95\right\}, \qquad P_l = U_{l, \, :k_l} U_{l, \, :k_l}^\top \in \mathbb{R}^{C_{\text{in},l} \times C_{\text{in},l}}$$

During every unlearning step, flattened input-channel gradients $G_l \in \mathbb{R}^{d_{\text{out},l} \times C_{\text{in},l}}$ (managing $1\times 1$ convs directly and $k_h \times k_w$ convs across input channels per spatial tap) are projected onto the orthogonal complement of the retain subspace **prior to `optimizer.step()`**:

$$G_l^{\perp} \leftarrow G_l - \left(G_l U_{l, \, :k_l}\right) U_{l, \, :k_l}^\top$$

#### Stage III — Entanglement-Decoupled Objective per Unlearning Request Family

Let `RawHead` (`methods.py:119-149`) extract pre-sigmoid class logits $z_\theta(x) \in \mathbb{R}^{B \times M \times 5}$, probabilities $p_\theta(x) = \sigma(z_\theta(x))$, decoded anchor boxes $\hat{b}_\theta(x) \in \mathbb{R}^{B \times M \times 4}$, and raw DFL bin logits $d_\theta(x) \in \mathbb{R}^{B \times M \times 4 \cdot \text{reg\_max}}$. Define combined probability-plus-logit divergence (`_prob_logit_match`, `methods.py:319-332`) with `logit_weight = 1.0` (`SmoothL1` / Huber $\beta = 1.0$):

$$\mathcal{D}_{\text{PL}}\!\left(z_s, z_t; W\right) = \frac{\sum W \odot \left[\text{KL}_{\text{Bern}}\!\left(\sigma(z_s) \,\|\, \sigma(z_t)\right) + 1.0 \cdot \text{SmoothL1}\!\left(z_s,\, z_t\right)\right]}{\max\left(\sum W,\, 1\right)}$$

##### Case A: Class Unlearning (`kind == "class"`, target channel $c^*$) — Sub-Image Voting Decoupling (`H2`)
1. **Voting Anchor Mask (`Design Point 3`, `_voting_anchor_mask`, `methods.py:345-372`):** On each forget image $x \in \mathcal{D}_f$ with target-class ground-truth boxes $B_f(x)$, an anchor $m \in \{1,\dots,M\}$ belongs to the **forget spatial region** $V_m(x) = 1$ iff **either** its feature-grid center $a_m$ falls inside any box $b \in B_f(x)$ **or** the frozen teacher's decoded box $\hat{b}_{\text{teach}, m}(x)$ achieves $\text{IoU}(\hat{b}_{\text{teach}, m}(x), b) \ge 0.30$ (`vote_iou = 0.30`). (When `decouple = False` in ablation `eau@no_decouple`, $V_m(x) \equiv 1$ across all $M$ anchors!)
2. **Teacher Background Target Statistic (`_bg_logit_stat`, `methods.py:335-342`):** Computed over non-forget anchors on the same image:
   $$\bar{z}_{\text{bg}, c^*}(x) = \text{median}_{m : V_m(x) = 0}\!\left(z_{\text{teach}, m, c^*}(x)\right)$$
3. **Region-Balanced Forget-Image Loss (`Design Point 1`, `forget_weight` $w_f = 4.0$):** Forget region ($V_m=1$, channel $c^*$) and retain region (all non-$c^*$ channels everywhere + channel $c^*$ outside $V_m$) are normalised **separately** so sparse forget anchors ($\sim 1\%$–$3\%$ of $M$) are never drowned out by $97\%$ background anchors:
   $$\mathcal{L}_{\text{class-forget}}(\theta; x) = w_f \cdot \mathcal{D}_{\text{PL}}\!\left(z_{\theta, :, c^*}(x),\, \bar{z}_{\text{bg}, c^*}(x);\, V(x)\right) + \mathcal{D}_{\text{PL}}\!\left(z_\theta(x),\, z_{\text{teach}}(x);\, M_{\text{ret}}(x)\right) + \mathcal{L}_{\text{DFL-KL}}^{\text{ret}}\!\left(d_\theta(x),\, d_{\text{teach}}(x);\, 1 - V(x)\right)$$
   where $\mathcal{L}_{\text{DFL-KL}}^{\text{ret}}$ preserves exact bounding-box boundary distributions on high-confidence retained teacher detections ($\max_{c \neq c^*} p_{\text{teach}, m, c} > 0.10$).
4. **Retain-Image Loss with Per-Image Median Distillation (`Design Point 5`, `methods.py:528-555`):** On paired retain batch $x_r \in \mathcal{D}_r$, standard supervised `_MaskedBCE` task loss (with mask bit $m_{c^*} = 0$) is combined with teacher distillation on $c \neq c^*$ **plus** pulling channel $c^*$ toward $x_r$'s own spatial median logit $\text{median}_m(z_{\text{teach}, m, c^*}(x_r))$—crucial because partial-label retain sites (like `Site B` for `Implant` or `Site D` for `Caries`) contain **unannotated real instances** of $c^*$ where the teacher fires strongly!

##### Case B: Site & Sample Unlearning (`kind in {"site", "sample"}`) — Retain-Style Marginalisation (`H3`)
On forget batch $x_f \in \mathcal{D}_f$:
- Under **`site_target = "style"` (`EAU` default for site requests, `style_k = 2`):** `StyleBank` (`style.py:18-108`), pre-fitted on `style_refs = 128` retain radiographs to capture empirical retain luminance mean/std quantiles, draws $K = 2$ stochastic retain-style views $\tilde{x}_{f}^{(1)}, \tilde{x}_{f}^{(2)} \sim \mathcal{T}_{\text{style}}(x_f)$ (applying random retain histogram mean/std matching, gamma $\gamma \in [0.75, 1.35]$, contrast $\in [0.85, 1.15]$, Gaussian blur $\sigma \in [0, 1.2]$, and Gaussian sensor noise $\in [0, 0.02]$). The frozen teacher predicts on the style-transformed views to wash out scanner-specific shortcuts while keeping anatomical object predictions intact:
  $$\bar{z}_{\text{style}}(x_f) = \frac{1}{K} \sum_{k=1}^{K} z_{\text{teach}}\!\left(\tilde{x}_f^{(k)}\right), \qquad \bar{d}_{\text{style}}(x_f) = \frac{1}{K} \sum_{k=1}^{K} d_{\text{teach}}\!\left(\tilde{x}_f^{(k)}\right)$$
  $$\mathcal{L}_{\text{site-forget}}(\theta; x_f) = \lambda_f \left[\mathcal{D}_{\text{PL}}\!\left(z_\theta(x_f),\, \bar{z}_{\text{style}}(x_f);\, \mathbf{1}\right) + \mathcal{L}_{\text{DFL-KL}}\!\left(d_\theta(x_f),\, \bar{d}_{\text{style}}(x_f)\right)\right]$$
- Under **`site_target = "clean"` (`eau@target_clean`)**: matches clean $z_{\text{teach}}(x_f)$ directly (tests pure BN recalibration + retain fine-tuning without photometric marginalisation).
- Under **`site_target = "background"` (`eau@target_background` & `sample` requests)**: matches per-channel image-median background logits on high-confidence anchors ($p_{\text{teach}} > 0.05$) to erase memorised instance confidence on $\mathcal{D}_f$.
- Simultaneously, every step evaluates retain batch $x_r \in \mathcal{D}_r$ with $\lambda_{\text{task}} \mathcal{L}_{\text{det}}(x_r) + \lambda_{\text{kd}} \mathcal{D}_{\text{PL}}(z_\theta(x_r), z_{\text{teach}}(x_r))$. Total gradient $\nabla_\theta \mathcal{L}_{\text{total}}$ is projected via $G_l^{\perp}$ (`RetainProjector`), clipped at $\|\nabla\|_2 \le 10.0$, and stepped via `AdamW(lr=1e-4, wd=0)`.

---

### 5.3 The Five Smoke-Discovered Engineering Design Points (Mandatory Paper Table)

Per Protocol §3.5 / §6 (`PF11`), naive translation of textbook unlearning equations to an anchor-free dense detector failed silently until five detector-specific failure mechanisms were isolated and solved. **Manuscript Table 2 (`TAB-U02`) MUST document all five explicitly:**

| # | Engineering Design Point | Exact Code Location | Naive Detector Failure Mode Without It | Quantitative / Structural Fix in `EAU` |
| :---: | :--- | :--- | :--- | :--- |
| **DP1** | **Region-Balanced Separate Normalisation (`w_f = 4.0`)** | `methods.py:506-515` | Summing loss over all $M \times C$ anchor-channel entries lets $98\%$ retain/background anchors dilute forget-box gradients by $\sim 50\times$, leaving `F` virtually unchanged within `5` epochs. | Normalise forget-anchor loss by $|V_m=1|$ and retain-anchor loss by $|M_{\text{ret}}=1|$ **independently**, weighted by `forget_weight = 4.0`. |
| **DP2** | **Logit-Space `SmoothL1` Matching (`logit_weight = 1.0`)** | `methods.py:319-332` | `AP@50` is a **rank-order metric** down to `conf = 0.001` ($z \approx -6.9$). Probability-space Bernoulli KL has vanishing gradient $\sigma(z)(1-\sigma(z)) \approx 10^{-3}$ in the tail, leaving forgotten boxes ranked above true negatives! | Add Huber `SmoothL1(z_s, z_t)` directly on raw pre-sigmoid logits alongside Bernoulli KL so tail logits are pushed cleanly down to median background ($\approx -8$ to $-10$). |
| **DP3** | **Dual-Criterion Voting Anchor Mask (`center ∪ IoU >= 0.30`)** | `methods.py:345-372` | Suppressing only box-center anchors misses multi-scale stride neighbours (`stride 16/32`) whose decoded boxes still overlap the lesion and survive `NMS IoU = 0.70`. | Mark anchor $m$ as forget iff $a_m \in b_{\text{gt}}$ **OR** teacher decoded box $\text{IoU}(\hat{b}_{\text{teach},m}, b_{\text{gt}}) \ge 0.30$, capturing every voting anchor in the NMS cluster. |
| **DP4** | **Pre-Unlearning Cumulative-Average Retain BN Recalibration** | `methods.py:293-317, 446-449` | Running `bn_recalibrate` *after* unlearning shifts activation scales underneath the newly optimised detection head, **undoing forgetting (`F` jumped `0.0004 -> 0.025` in smoke test!)**. | Run exact cumulative-average (`momentum=None`) retain BN recalibration **before step 1**, then lock BN in `eval()` throughout unlearning. |
| **DP5** | **Per-Image Median Forget-Channel Distillation on $\mathcal{D}_r$** | `methods.py:546-553` | On partial-label pools, retain images $x_r \in \mathcal{D}_r$ (e.g., `Site D` for Caries, `Site B` for Implant) contain **unlabelled real forget-class objects**; distilling teacher logits on $c^*$ or ignoring $c^*$ on $\mathcal{D}_r$ keeps $c^*$ alive! | On every retain image $x_r$, pull channel $c^*$ logits toward $\text{median}_m(z_{\text{teach},m,c^*}(x_r))$ while distilling $c \neq c^*$ normally. |

---

### 5.4 Equal-Budget Fairness Invariants Across All Unlearning Methods

To guarantee Q1 reviewer immunity against *"unfair hyperparameter tuning or extra compute"* critiques (`PF09`), **every iterative unlearning method** (`finetune`, `grad_ascent`, `random_relabel`, `salun`, `scrub`, `eau`, `eau@*`, and `gslora`) enforces six identical invariants:
1. **Identical Step Budget:** `steps = 5 * ceil(|D_f| / 8)` gradient updates (`epochs = 5` passes over `forget`, `batch = 8`). Even `finetune` (which touches only $\mathcal{D}_r$) is capped at the exact `steps` count of $\mathcal{D}_f$ (`methods.py:157`)!
2. **Identical Optimiser & Learning Rate:** `torch.optim.AdamW(lr=1e-4, weight_decay=0.0)` (`methods.py:66-70`).
3. **Identical Gradient Clipping:** `clip_grad_norm_(params, 10.0)` every step.
4. **Identical BatchNorm Discipline:** `set_bn_eval(model)` active during all gradient updates (only `bn_recal` and `eau` with `bn_recal=True` execute the `<= 200`-batch forward pass, accounted for in `elapsed_sec` wall-clock timing).
5. **Identical Augmentation Stream:** Bilinear resize to `(imgsz, imgsz)` + `0.5` random horizontal flip (`methods.py:106-116`).
6. **Zero Access to Held-Out Splits:** Neither `val`, `test`, nor `gold` checkpoints are ever passed into any `run_method(...)` call (`cli.py:121-150`).

---

### 5.5 Complete Specification of Shipped Baselines, Ablations & `GS-LoRA` Extension

| Row ID | Category | Exact Mechanism & Hyperparameters (`study_opg.yaml`) | Requests Executed | Primary Hypothesis / Comparison Role |
| :--- | :--- | :--- | :--- | :--- |
| `original` | Reference | Frozen pooled detector $f_{\theta_0}$ (`0` unlearning steps). | All `9` | Upper-bound memorisation baseline (`dF_orig`, `A_orig`). |
| `gold` | Oracle | Retrained from `yolo11s.pt` for `100` epochs (`patience=20`) without $\mathcal{D}_f$ (or `negative` mode for class). | All `9` | Ground-truth target oracle (`F_gold, R_gold, loss_gold`). |
| `probe_style` | Zero-Train Probe | Evaluates $f_{\theta_0}$ directly on `StyleBank`-transformed forget test images (`0` weight updates). | `6` Site requests | Tests **`H3a`** (scanner-photometry share of site memorisation). |
| `finetune` | Retain Baseline | Catastrophic-forgetting fine-tuning on $\mathcal{D}_r$ (`_MaskedBCE`, `steps = 5 * ceil(|D_f|/8)`). | All `9` | Tests whether `5` retain passes suffice without active forgetting. |
| `grad_ascent` | Ascent (`NegGrad+`) | Minimises $\mathcal{L}(\mathcal{D}_r) - \alpha \min(\mathcal{L}(\mathcal{D}_f), \text{cap})$ (`alpha=0.5, ascent_cap=5.0`). | All `9` | Image-level ascent baseline; expected to hurt co-occurring `Fr` (`H2`). |
| `random_relabel` | Relabel Baseline | Replaces $\mathcal{D}_f$ box class labels with uniform random classes $c' \neq c^*$ (or random $\mathcal{C}$) + $\mathcal{D}_r$ loss. | All `9` | Tests label-poisoning confusion on dense boxes. |
| `salun` | SOTA Vision (`ICLR'24`) | Computes top `50%` (`saliency_frac=0.5`) $|\nabla_\theta \mathcal{L}(\mathcal{D}_f)|$ parameter mask over `8` batches; updates salient weights via random-relabel + $\mathcal{D}_r$. | All `9` | Weight-space saliency without spatial anchor decoupling (`H1`, `H2`). |
| `scrub` | SOTA Vision (`NeurIPS'23`) | Teacher-student KL: alternates `max`-steps (maximise bounded KL on $\mathcal{D}_f$, `kl_cap=2.0`, `max_every=2`, first `50%` steps) with `min`-steps on $\mathcal{D}_r$. | All `9` | Output distillation without voting-anchor decoupling (`H1`, `H2`). |
| `bn_recal` | Domain Baseline | Zero gradient steps; runs cumulative-average `bn_recalibrate` (`<= 200` batches on $\mathcal{D}_r$) only. | All `9` | Isolates pure BatchNorm statistics contribution (`H3`). |
| `suppress` | Negative Control | Zero gradient steps; sets `Detect.cv3[*][-1].bias[c*] = -50.0` (`p < 10^{-22}`). | `2` Class requests | Mandatory **`H5`** negative control (zeroes `F` cosmetically while failing durability/internal erasure). |
| **`eau`** | **Proposed Method** | Full `EAU` (`decouple=True, site_target=style, style_k=2, proj=True, proj_from=11, proj_energy=0.95, bn_recal=True, forget_weight=4.0`). | **All `9`** | **Primary pre-registered method (`H1, H2, H3, H4, H5`).** |
| `eau@no_decouple` | Ablation (`-C1`) | Sets `decouple=False` ($V_m \equiv 1$ across whole forget image). | All `9` (key: Class) | Direct causal test of **`H2`** (`Fr(eau) > Fr(no_decouple)`). |
| `eau@target_clean` | Ablation (`-Style`) | Sets `site_target=clean` (distils unperturbed teacher on $\mathcal{D}_f$). | `6` Site requests | Direct causal test of **`H3`** (`StyleBank` marginalisation). |
| `eau@target_background` | Ablation (`Alt Target`) | Sets `site_target=background` (pushes all confident detections on $\mathcal{D}_f$ to median background). | `6` Site requests | Shows why suppressing anatomy on site unlearning destroys shared pathology generalisation! |
| `eau@no_proj` | Ablation (`-C3`) | Sets `proj=False` (disables `RetainProjector` GPM subspace projection). | All `9` | Quantifies retain-utility (`R`) protection from gradient projection. |
| `eau@no_bnrecal` | Ablation (`-DP4`) | Sets `bn_recal=False` (skips pre-unlearning retain BN recalibration). | All `9` | Quantifies BatchNorm alignment contribution across sites & classes. |
| **`gslora`** | **Weeks 8–9 SOTA (`CVPR'24`)** | Injects rank-$r$ (`r=8, alpha=16`) LoRA adapters $W' = W_0 + \frac{\alpha}{r} B_g A_g$ into YOLO neck/head `Conv2d` ($1\times 1$ / $3\times 3$) modules (`idx >= 11`) with frozen base weights $W_0$ and group-lasso sparsity penalty $\lambda_{\text{gs}} \sum_g \|B_g\|_F$ (`lambda_gs=1e-3`) under the exact same `5`-epoch forget/retain step budget (`odunlearn/gslora.py`). | All `9` OPG + VOC | Tests parameter-efficient group-sparse adapter unlearning vs `EAU` (`RQ5`, `STEP-U21`–`STEP-U22`). |

---

### 5.6 Checkpoint Integrity, Deterministic Seeding & Interrupted-Run Recovery Policy

1. **Deterministic Seed Discipline:** Every training, unlearning, MIA, and bootstrap routine seeds `random`, `numpy`, `torch.manual_seed`, and `torch.cuda.manual_seed_all` deterministically across `seeds = [0, 1, 2]`.
2. **Idempotent Checkpoint & JSONL Resume (`odunlearn/runner.py` & `scripts/run_study.py`):**
   - `Study` (`runner.py:85-105, 170-172, 228-234`) writes checkpoints under `<workdir>/seed<k>/original/model.pt`, `<workdir>/seed<k>/<rid>/gold/model.pt` (+ `train_info.json` recording `seconds`), and `<workdir>/seed<k>/<rid>/<method>/{model.pt, result.json}`, automatically skipping completed models/methods on resume and deduplicating `(seed, request, method)` rows in `<workdir>/results.jsonl`! This makes Kaggle 12-hour session splits completely lossless.
   - `python odunlearn/scripts/summarise.py <workdir>/results.jsonl --out <workdir>/report` invokes unmodified `odunlearn.stats.report()` (`Rule 4`) to emit flat endpoint tables and mechanical `H1`–`H5` verdicts.
3. **Corrupted Run Quarantine:** Any run interrupted mid-unlearning before `result.json` is written must have its partial `<workdir>/seed<k>/<rid>/<method>/` directory deleted before re-running `python odunlearn/scripts/run_study.py <cfg> --requests <rid> --methods <method>`.

---

## 6. Evaluation, Pre-Registered Hypotheses (`H1`–`H5`), Privacy, Durability & Statistical OS

### 6.1 Primary & Secondary Evaluation Metrics (`F, N, R, Fc, Fr, KL_forget, Speedup`)

All detection metrics are computed by `odunlearn/evaluate.py` (`conf = 0.001`, `NMS IoU = 0.70`, `max_det = 300`, 101-point interpolated `AP@50` at greedy `IoU >= 0.50`) with **strict per-image site-concept prediction filtering** (`preds` on test image $i$ are restricted to classes $c$ with $m_{s_i, c} = 1$, `evaluate.py:55-68`, preventing unannotated shared concepts on partial-label test sites from generating phantom false positives):

| Symbol (`results.jsonl` Key) | Formal Mathematical Definition | Evaluation Subset & Aggregation | Ideal Unlearning Target |
| :--- | :--- | :--- | :--- |
| **`F`** (`forget_train_ap` / `F` depending on request) | Held-out **forget-concept / forget-site** `mAP@50` (`evaluate.py` + `cli.py:160-185`): for **site** requests, `mAP@50` on `test_forget` (`site == s*`); for **class** requests, `AP@50` of forgotten class $c^*$ on `test` (`Fc`); for **sample** requests, `mAP@50` on $\mathcal{D}_f$ (`train` forget subset). | Macro-average over classes with $\ge 1$ GT box in subset (`mAP50`). | **`F ≈ F_gold`** (`|dF| = |F - F_gold| <= 0.03`) — *NOT `F = 0` on site/sample requests!* |
| **`N`** (`nonmember_ap`) | `mAP@50` on matched unseen `nonmember` split (`val + test` of site $s^*$ for site requests; held-out test for sample/class). | Macro `mAP@50` on `nonmember`. | **`N ≈ N_gold`** (generalisation parity). |
| **`R`** (`retain_ap`) | `mAP@50` on held-out `test_retain` (`test` images from retained sites $s \neq s^*$ for site requests; retained classes $c \neq c^*$ across all `1,082` test OPGs for class requests; all `1,082` test OPGs for sample requests). | Macro `mAP@50` over retained classes. | **`R >= R_gold - 0.03`** (zero catastrophic retain degradation). |
| **`Fc`** & **`Fr`** (Class Co-Occurrence Split) | Evaluated **specifically on test images containing at least one ground-truth box of forgotten class $c^*$** (`test_forget`, e.g., `327` OPGs for `HC01_Caries`, `47` OPGs for `HC05_Implant`): **`Fc`** is `AP@50` on $c^*$, while **`Fr`** is macro `mAP@50` on **co-occurring retained classes $c \neq c^*$ inside those exact same radiographs**! | Sub-image spatial entanglement split (`cli.py:170-182`). | **`Fc -> Fc_gold` (`~0`)** while **`Fr` stays high (`Fr(eau) > Fr(no_decouple)`)** (`H2`). |
| **`dF, dN, dR, dFc, dFr`** | Signed signed-gap residuals relative to exact same-seed gold oracle: $\Delta M = M(\theta_U) - M(\theta_{\text{gold}})$. | Paired per `(seed, request)` block. | **`0.000`** (`|dM| <= 0.03`). |
| **`KL_forget`** (`div_forget_kl`) | Mean anchor-wise Bernoulli KL divergence between unlearned and gold sigmoid outputs over `div_batches = 50` forget batches (`mia.py:114-145`): $\frac{1}{B M C}\sum \text{KL}(\sigma(z_{\theta_U}) \,\|\, \sigma(z_{\theta_{\text{gold}}}))$. | Functional output distribution parity. | **`0.000`** (detects residual score distortion missed by thresholded NMS). |
| **`Speedup`** (`speedup_vs_gold`) | Wall-clock ratio $T_{\text{gold\_train}} / T_{\text{unlearn}}$, where $T_{\text{unlearn}}$ includes BN recalibration + SVD projection construction + all `5` forget epochs (`elapsed_sec`). | Same GPU hardware tier (NVIDIA `T4`). | **`>= 10x`–`30x`** computational savings. |

> **Why Reporting Both `0–1` (`AP@50`) and `%` Is Mandatory:** Internally, `odunlearn` (`results.jsonl`, `summary.json`, `tol_ap = 0.03`) stores all AP and AUC quantities on `[0, 1]`. In prose and Q1 manuscript tables, report `0–1` (3 decimal places, e.g., `0.642`) alongside `%` (`64.2%`) in key executive tables so both ML and clinical radiology reviewers read values effortlessly.

---

### 6.2 Gold-Calibrated Membership Inference (`MIA`), Low-FPR Operating Points & Optional `LiRA`

Standard uncalibrated loss attacks (`score_uncal(x) = -loss(theta_U, x)`) fail on multi-site radiographs because intrinsically hard images (dense metallic restorations, severe motion blur) yield high loss under *every* model regardless of membership. Following Carlini et al. (2022) and Protocol §4.2 (`PF19`), `odunlearn/mia.py` computes per-image masked detection loss $\ell(\theta, x) = \ell_{\text{box}} + \ell_{\text{cls}}^{\text{masked}} + \ell_{\text{dfl}}$ in deterministic `eval()` mode comparing members $x \in \mathcal{D}_f$ (`1`) against matched unseen non-members $x \in \mathcal{D}_{\text{nonmember}}$ (`0`):

1. **Gold-Calibrated Difficulty-Adjusted Score (`Primary Privacy Metric`, `A` / `auc_gold_cal`):**
   $$s_{\text{cal}}(x) = \ell(\theta_{\text{gold}}, x) - \ell(\theta_U, x)$$
   If $x \in \mathcal{D}_f$ remains memorised in $\theta_U$ relative to $\theta_{\text{gold}}$ (which never saw $x$), $\ell(\theta_U, x) < \ell(\theta_{\text{gold}}, x) \implies s_{\text{cal}}(x) > 0$, pushing $\text{AUC}_{\text{goldcal}} > 0.5$. Conversely, **over-unlearning** (Streisand effect from unbounded gradient ascent!) makes $\ell(\theta_U, x) \gg \ell(\theta_{\text{gold}}, x)$, pushing $\text{AUC}_{\text{goldcal}} < 0.5$, which is caught by two-sided `|A - 0.5| <= 0.05` (`dA`)!
2. **Low-FPR Privacy Operating Points (`Mandatory Q1 Privacy Table Columns`):** Because average ROC `AUC` can mask high-confidence leakage on a few outlier patients, `mia.py:55-68` records and our Q1 tables **must report** `TPR @ 1% FPR` and `TPR @ 5% FPR` for both `gold_cal` and `uncal` attacks. Ideal indistinguishability yields `TPR @ 1% FPR ≈ 0.01` and `TPR @ 5% FPR ≈ 0.05`.
3. **Optional `8–16` Shadow-Model `LiRA` Verification (`STEP-U25`, `DEC-U13`):** On `1` representative request (`sample-0.1-s0`), train $K_{\text{sh}} \in [8, 16]$ shadow detectors at `640px` on random `50%` subsets (`IN` vs `OUT` distributions $\mathcal{N}(\mu_{\text{in}}(x), \sigma_{\text{in}}^2(x))$ and $\mathcal{N}(\mu_{\text{out}}(x), \sigma_{\text{out}}^2(x))$) and measure Spearman rank correlation between $s_{\text{cal}}(x)$ and parametric log-likelihood ratio $\Lambda_{\text{LiRA}}(x)$, validating our single-gold calibration against multi-shadow `LiRA`.

---

### 6.3 Relearning Durability Protocol (`H4`) & Feature-Space Persistence Diagnostics

Output erasure without representation scrubbing can be undone by minimal fine-tuning (`Łucki et al., 2024`). `odunlearn/relearn.py` subjects `[eau, finetune, grad_ascent, scrub, salun, suppress]` plus `gold` to an adversarial benign-finetuning stress test:
- Sample at most `max_images = 400` images deterministically from $\mathcal{D}_f$ (`seed`-locked).
- Fine-tune for $E_{\text{rel}} = 3$ epochs (`AdamW`, `lr = 1e-4`, `batch = 8`, `_MaskedBCE` task loss, `set_bn_eval` False / standard training mode).
- Evaluate `F_e` after each epoch $e \in \{1, 2, 3\}$ and compute **Normalized Relearning Divergence** (`d_relearn` in `relearn.py:72-86`):
  $$d_{\text{relearn}}(\theta_U, \theta_{\text{gold}}) = \frac{1}{3} \sum_{e=1}^{3} \frac{\left|F_e(\theta_U) - F_e(\theta_{\text{gold}})\right|}{\max\!\left(F(\theta_0),\, 0.05\right)}$$
- **Scientific Interpretation (`PF13` & `Rule 3`):** Because `EAU` freezes/projects neck layers (`proj_from = 11`) without destroying early C3k2 backbone edge/texture filters (`model.0`–`model.10`), `F_1(\theta_{\text{EAU}})` may rebound faster than `F_1(\theta_{\text{gold}})` (as observed in toy smoke: `0.99` vs `0.74`), while still starkly outperforming `suppress` (`bias = -50.0` stays stuck or rebounds anomalously once head bias moves). In `STEP-U17`, we explicitly plot the `0 -> 1 -> 2 -> 3` epoch curves (`FIG-U05`) and test `DEC-U08` (`proj_from` depth trade-off) to give Q1 readers a definitive analysis of **head/neck vs backbone persistence in dense detectors**.

---

### 6.4 Mechanical Hypothesis Decision Table (`H1, H3a, H3, H2, H4, H5` in `stats.py`)

Per **Rule 4**, `odunlearn/stats.py:hypothesis_tests()` evaluates six pre-registered statistical claims mechanically (`tol_ap = 0.03`, `tol_auc = 0.05`, `alpha = 0.05` via `95%` bootstrap CIs):

| Hypothesis ID | Pre-Registered Claim | Mechanical Pass Criterion in `odunlearn/stats.py` | Expected Scientific Nuance & Reporting Plan |
| :--- | :--- | :--- | :--- |
| **`H1`** | **Gold-Parity & Efficiency:** `EAU` matches retraining on `F`, `R`, and calibrated `MIA` at fraction of compute. | Across `(request x seed)` cells: mean `|dF(eau)| <= 0.03`, mean `dR(eau) >= -0.03`, mean `|A_goldcal(eau) - 0.5| <= 0.05`, and `EAU` beats best baseline on composite gold-distance $\|(\Delta F, \Delta R, \Delta A)\|_1$. | Report both overall aggregate verdict and stratified breakdowns across **Site (`6`)**, **Class (`2`)**, and **Sample (`1`)** families (`site-D` majority removal examined specifically). |
| **`H2`** | **Spatial Object Decoupling:** Voting-anchor decoupling preserves co-occurring retained objects on $\mathcal{D}_f$ images. | On class requests (`HC05_Implant`, `HC01_Caries`), paired bootstrap `95%` CI of `Fr(eau) - Fr(eau@no_decouple)` (and `Fr(eau) - Fr(grad_ascent/scrub)`) has lower bound `> 0` while `|dFc(eau)| <= 0.03`. | `HC01_Caries` (`1,549` train / `327` test OPGs with massive co-occurrence) is the primary high-power testbed; `HC05_Implant` (`47` test OPGs) provides high-contrast comparison. |
| **`H3a`** | **Zero-Training Scanner-Style Probe:** Transforming $\mathcal{D}_f$ test images into retain photometric style closes part of the site memorisation gap without weight updates. | On `6` site requests, `probe_style` reduces `|dF|` relative to `original` without overshooting beyond `-0.03` (`|dF(probe_style)| < |dF(original)|`). | Tested directly at **Gate 1 (`STEP-U13`–`STEP-U14`)** after `Rule 2` Site-A-val calibration (`STEP-U12`). Whether positive or null on real clinical scanners, result shapes §4.3 narrative honestly! |
| **`H3`** | **Style Marginalisation + Pre-BN Alignment:** `eau` (`site_target=style, bn_recal=True`) reduces site gold-gap & calibrated MIA leakage vs `eau@target_clean` and `eau@no_bnrecal`. | On `6` site requests, `|dF(eau)| + |dA(eau)| <= |dF(ablation)| + |dA(ablation)|` with `95%` paired bootstrap CI reported. | Separates pure BatchNorm statistics (`bn_recal` & `eau@no_bnrecal`) from pixel-level photometric marginalisation (`eau@target_clean`). |
| **`H4`** | **3-Epoch Relearning Durability:** `EAU` tracks gold relearning trajectory closer than output-only / naive baselines (`d_relearn`). | Compares `d_relearn(eau)` vs `d_relearn(suppress / finetune / scrub)` and checks proximity to `0` (`tol = 0.10`). | Early-warning smoke flagged rapid 1-epoch rebound (`PF13`); if `H4` fails strict gold parity on real OPGs due to preserved backbone features, report **FAIL** transparently (`Rule 3`) and present `STEP-U17` backbone-depth Pareto diagnostic! |
| **`H5`** | **Cosmetic Suppression Negative Control:** Zeroing class bias (`suppress`) drives `Fc -> 0` instantaneously (`0`s) yet fails output-distribution KL, calibrated MIA, or relearning/feature parity. | On class requests, `Fc(suppress) <= 0.01` (`appears forgotten` on naive AP) **AND** (`KL_forget(suppress) > KL_forget(eau)` OR `d_relearn`/`|dA|` worse than `eau`). | Exposes why reporting `AP_forget -> 0` alone (common in weak unlearning papers!) is scientifically invalid without `KL_forget`, `MIA`, and `relearn`. |

---

### 6.5 Patient/Group-Clustered Bootstrap (`B = 1,000`) & Paired Gold-Gap Inference

Because multiple radiographs from the same patient or near-duplicate clinical visit share `GroupID` (`7,457` OPGs across `7,451` `GroupID`s), image-level i.i.d. resampling slightly underestimates variance. `odunlearn/evaluate.py:bootstrap_ci()` and `paired_gap_ci()` resample **unique `GroupID` clusters with replacement** ($B = 1{,}000$ deterministic replicates, `seed = 0`):
- **Single-Model Metric CI:** `[q_{2.5%}, q_{97.5%}]` percentile bootstrap interval over `GroupID` clusters.
- **Paired Gold-Gap & Method-Difference CI (`paired_gap_ci`):** Resamples the **identical `GroupID` cluster draw** $b \in \{1,\dots,1000\}$ simultaneously for $(\theta_U, \theta_{\text{gold}})$ or $(\theta_{\text{EAU}}, \theta_{\text{baseline}})$, computing $\delta^{(b)} = M(\theta_1; \mathcal{G}^{(b)}) - M(\theta_2; \mathcal{G}^{(b)})$. This cancels shared patient/image difficulty variance and maximizes statistical power on smaller site test sets (`Site C = 33`, `Site F = 24`, `HC05 = 47`).

---

### 6.6 Multi-Dataset / Multi-Request Non-Parametric Omnibus Testing (`Friedman + Nemenyi CD`)

Per Supervisor Directive `Msg 2` (`PF17`) and Demšar (2006, *JMLR*), Q1 reviewers expect non-parametric multi-problem rank comparisons across all $N_{\text{blk}} = 27$ primary OPG experimental blocks (`9 requests x 3 seeds`, plus $N_{\text{all}}$ extended blocks including `VOC` and `YOLOv8s`). Implemented in `scripts_opg/run_friedman_nemenyi.py` (`STEP-U26`):
1. **Composite Gold-Parity Rank Score per Block $i \in \{1,\dots,N_{\text{blk}}\}$:** Rank all $k$ competing methods (`finetune`, `grad_ascent`, `random_relabel`, `salun`, `scrub`, `bn_recal`, `gslora`, `eau`) separately on:
   - Primary Composite Gold Error: $E_{\text{gold}}(m, i) = |\Delta F_{m,i}| + \max(0, -\Delta R_{m,i}) + |A_{\text{goldcal}, m, i} - 0.5|$ (lower is better $\implies$ rank $1$ is best; ties receive average ranks).
   - Individual axes: $|\Delta F|$, $R$ (descending), $|A_{\text{goldcal}} - 0.5|$, and `KL_forget`.
2. **Iman–Davenport Corrected Friedman Omnibus Statistic:** Let $R_j = \frac{1}{N_{\text{blk}}} \sum_{i=1}^{N_{\text{blk}}} r_i^j$ be the mean rank of method $j \in \{1,\dots,k\}$:
   $$\chi_F^2 = \frac{12 N_{\text{blk}}}{k(k+1)} \left[\sum_{j=1}^{k} R_j^2 - \frac{k(k+1)^2}{4}\right], \qquad F_F = \frac{(N_{\text{blk}} - 1)\chi_F^2}{N_{\text{blk}}(k - 1) - \chi_F^2} \sim F_{(k-1,\; (k-1)(N_{\text{blk}}-1))}$$
3. **Nemenyi Post-Hoc Critical Difference (`CD`) & Wilcoxon–Holm Sensitivity:** Whenever $F_F$ rejects the null at $\alpha = 0.05$, two methods differ significantly if $|R_{j_1} - R_{j_2}| > \text{CD}_\alpha$:
   $$\text{CD}_{0.05} = q_{0.05, k} \sqrt{\frac{k(k+1)}{6 N_{\text{blk}}}}$$
   Emit both the publication-ready **Critical Difference (`CD`) diagram (`FIG-U07`)** and pairwise **Wilcoxon signed-rank $p$-values with Holm–Bonferroni step-down correction** (`TAB-U05`).

---

### 6.7 Qualitative Visual Audit & Entanglement Error Taxonomy

Quantitative `AP@50` tables must be paired with structured visual evidence (`FIG-U06`, `STEP-U27`) drawn **strictly from `CC-BY-4.0` radiographs (`DS0001` Site A, `DS0003` Site C, `DS0005` Site E, `DS0006` Site F — NEVER `DS0002` or `DS0004`!)**:
- **Failure Mode `ERR-U1` (Collateral Co-Occurrence Erasure):** Image-level `grad_ascent` / `scrub` / `eau@no_decouple` erases co-occurring `HC02_Periapical` or `HC03_Impacted` detections sitting adjacent to a forgotten `HC01_Caries` crown, whereas `EAU`'s voting mask surgically removes only the caries box while keeping neighbor confidence intact.
- **Failure Mode `ERR-U2` (Partial-Label Phantom Resurrection):** Without `DP5` (per-image median distillation on $\mathcal{D}_r$), unlabelled implants/caries on partial-label retain sites keep firing at `conf > 0.40`.
- **Failure Mode `ERR-U3` (Post-Hoc BN Resurrection):** Visual demonstration of `DP4` where recalibrating BN *after* head updates restores suppressed low-confidence boxes.
- **Failure Mode `ERR-U4` (Cosmetic Suppression Illusion):** Overlay + anchor logit histogram showing `suppress` (`bias = -50`) merely shifts logits by a constant additive offset (recoverable in `10` gradient steps!), whereas `EAU` collapses spatial peak structure on forgotten regions to match `gold`.

---

## 7. Generality Suite (`RQ5`), Reproducibility Levels (`R1`–`R4`) & Q1 Manuscript OS

### 7.1 Weeks 8–9 Generality Roadmap (`GS-LoRA`, `YOLOv8s`, PASCAL VOC Co-Occurrence, Shadow `LiRA`)

Per Supervisor Directive `Msg 2` (`PF17`), Weeks 8–9 transform the OPG thesis protocol into a general computer-vision + medical-imaging Q1 contribution via four targeted additions (`Stage S06`, `STEP-U21`–`STEP-U25`):

1. **Addition 1 — SOTA Parameter-Efficient Baseline (`GS-LoRA`, Zhao et al., CVPR 2024; `STEP-U21`–`STEP-U22`):**
   - Implement `odunlearn/odunlearn/gslora.py` wrapping `Conv2d` layers in neck/head (`idx >= 11`) with low-rank adapters $\Delta W_g = \frac{\alpha}{r} B_g A_g$ ($r = 8, \alpha = 16$), freezing base weights $W_0$, and optimising `EAU`/`SCRUB`-equivalent forget-ascent + retain-descent + group-sparse penalty $\lambda_{\text{gs}} \sum_g \|B_g\|_F$ under the **exact same `5`-epoch step budget, `BS=8`, and `AdamW`**.
   - Answers reviewer question: *"How does full-parameter projected unlearning (`EAU`) compare against recent CVPR-2024 group-sparse LoRA unlearning on dense detectors?"*
2. **Addition 2 — Second Detector Architecture (`YOLOv8s`; `STEP-U23`):**
   - Repeat OPG benchmark with `study.weights: yolov8s.pt` (`C2f` CSP blocks instead of `YOLO11s`'s `C3k2` + `C2PSA` attention neck) using identical `study_opg_yolov8s.yaml`.
   - Proves `EAU` (`RawHead`, `_voting_anchor_mask`, `StyleBank`, `RetainProjector`, `_MaskedBCE`) is **architecture-agnostic across anchor-free multi-scale FPN/PAN detectors**.
3. **Addition 3 — Non-Dental Natural-Scene Co-Occurrence Benchmark (`PASCAL VOC 2007+2012`; `STEP-U24`):**
   - Construct deterministic `5`-class high-co-occurrence benchmark (`person, chair, diningtable, bottle, pottedplant` — indoor scenes where `person` co-occurs with `chair/bottle/diningtable` in `> 65%` of images!) plus `3` synthetic acquisition/photometric "sites" (clean digital, warm low-light gamma/noise, cool compressed contrast) with realistic partial-label masks (`configs/study_voc.yaml`).
   - Run `3` seeds across `site`, `class-person` / `class-bottle`, and `sample-0.1` requests (`< 10 GPU hrs` total at `640px`).
   - Eliminates the #1 CV/PR rejection reason (*"Method only tested on dental X-rays"*).
4. **Addition 4 — Shadow-Model `LiRA` Calibration Check (`STEP-U25`, Optional per GPU Headroom):**
   - Train `8–16` `640px` shadow detectors on `sample-0.1-s0` (`runs/lira_shadow/`) and compare per-image Gaussian `LiRA` scores against `gold_cal` loss difference (`mia.py`).

---

### 7.2 Q1 Target Journal Matrix & Scope Fit Analysis

Evaluated formally at **`GATE2` (`STEP-U20`, `DEC-U12`)** once 3-seed OPG empirical trends lock:

| Tier / Option | Journal Title (Publisher) | Quartile / IF | Why `EAU` Fits Scope | Specific Reviewer Expectations Satisfied by This OS |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Track A1** | ***Medical Image Analysis (MedIA)*** (Elsevier) | **Q1** (`IF ~10.7`) | Flagship methodological + multi-center clinical imaging venue; loves multi-hospital domain shift (`6` countries), partial labels, and rigorous statistical/ablation design. | Exact `30` gold models, `6` international clinics, `GroupID` paired bootstrap + `Friedman/Nemenyi`, `YOLOv8s` + `VOC` generality, `CLAIM-2024` checklist, honest `H3a`/`H4` reporting. |
| **Primary Track A2** | ***IEEE Transactions on Medical Imaging (IEEE TMI)*** (IEEE) | **Q1** (`IF ~8.9`) | Premier mathematical + algorithmic medical imaging journal; prizes clean equations (`_MaskedBCE`, `GPM`, voting mask, `DP1–DP5`) and tight page-budget density. | Concise 10–12 page IEEE double-column math rigor + rich supplementary proofs/tables + open code reproducibility. |
| **Primary Track B1** | ***Pattern Recognition*** (Elsevier) | **Q1** (`IF ~7.5`) | Ideal if framing foregrounds **general dense object detector unlearning** (`YOLO11s` + `YOLOv8s` + `PASCAL VOC` + `6-site OPG` + `GS-LoRA` + `Friedman CD` diagrams). | Broad CV + medical benchmark diversity, `Demšar (2006)` `Friedman + Nemenyi` CD plots (`FIG-U07`), exhaustive 5-component ablation study. |
| **Strong Q1 Backups** | ***IEEE JBHI*** / ***Computerized Medical Imaging and Graphics (CMIG)*** / ***Computers in Biology and Medicine (CBM)*** | **Q1** (`IF ~6.5–7.0`) | Fast review cycles, strong appetite for multi-center dental/radiographic AI governance, privacy (`GDPR`), and MLOps lifecycle unlearning. | Ready-to-submit Elsevier/IEEE formatting, complete license & ethics custody (`PF23`). |

---

### 7.3 Reproducibility Maturity Ladder (`R1`–`R4`) & Clean-Room Verification

| Level | Maturity Name | Concrete Verification Criterion | Target Gate |
| :---: | :--- | :--- | :---: |
| **`R1`** | **Custody & Test Determinism** | `harmonise_audit.json = PASS` (`34/34`), `real_requests_audit.json` (`9/9`), `pytest` (`12/12` pass), `check_git_custody.py = PASS` (`0` forbidden tracked files). | **Achieved in Steps 3–5!** |
| **`R2`** | **Pre-Registered Config Lock** | `study_opg.yaml` frozen with `SHA-256` in `00_Protocol/gate1_config_freeze.json` after Site-A-val-only calibration (`Rule 1` & `Rule 2`). | `GATE1` (`STEP-U14`) |
| **`R3`** | **Multi-Seed Gold-Backed Execution** | All `results.jsonl` rows across `seeds [0, 1, 2]` trace to logged checkpoint `SHA-256`s in `compute_ledger.csv` with zero manual edits and unmodified `stats.py` `summary.json` (`Rule 4`). | `GATE2` (`STEP-U20`) & `GATE3` (`STEP-U25`) |
| **`R4`** | **Clean-Room End-to-End Regeneration** | Fresh virtual environment regenerates every manuscript table (`TAB-U01`–`TAB-U07`), vector figure (`FIG-U01`–`FIG-U08`), `summary.json`, and `friedman_nemenyi_report.json` from tracked `results.jsonl` in `< 2 minutes` with `0` discrepancies. | `GATE4` (`STEP-U28`) |

---

### 7.4 Publication Figure (`FIG-U01`–`FIG-U08`) & Table (`TAB-U01`–`TAB-U07`) Specifications

All publication figures are generated programmatically as crisp vector `.svg` and `.pdf` files (`300+ DPI` for any embedded `CC-BY-4.0` radiograph raster) via `scripts_opg/build_publication_figures.py`:
- **`FIG-U01` (Conceptual & Architectural Teaser):** Three entanglement modes in multi-site dense detectors (Object Co-Occurrence on OPG, Scanner/BN Shift across 6 clinics, Neck/Head Parameter Subspace) + `EAU` 3-stage pipeline diagram (`bn_recal` -> `RetainProjector` -> Voting-Mask / `StyleBank` Distillation).
- **`FIG-U02` (Pareto Frontier: Forget Parity `|dF|` vs Retain Utility `R` vs Compute `Speedup`):** 3-panel scatter/error-bar plot across Site (`6`), Class (`2`), and Sample (`1`) requests comparing `EAU`, `GS-LoRA`, `SCRUB`, `SalUn`, `GradAscent`, `Finetune`, and `Gold`.
- **`FIG-U03` (`H2` Spatial Co-Occurrence Surgery Plot):** Paired slope/bar chart of `Fc` (forgotten class AP) vs `Fr` (co-occurring retained lesion AP on the **exact same test radiographs**) for `HC01_Caries` (`327` OPGs) and `HC05_Implant` (`47` OPGs), highlighting `EAU` vs `eau@no_decouple`, `GradAscent`, and `SCRUB`.
- **`FIG-U04` (`H3a` & `H3` Site Scanner & BatchNorm Disentanglement):** Per-site (`A`–`F`) breakdown of `original` -> `probe_style` (`0`-step) -> `bn_recal` -> `eau@target_clean` -> `eau` relative to `gold`, alongside calibrated `MIA` `AUC_goldcal` and `TPR@1%FPR`.
- **`FIG-U05` (`H4` & `H5` Adversarial Relearning Curves & Negative Control):** Epoch `0, 1, 2, 3` forget-AP recovery trajectories (`max_images = 400`) comparing `Gold`, `EAU`, `SCRUB`, `SalUn`, `Suppress` (`bias = -50`), plus `DEC-U08` backbone-projection diagnostic curve.
- **`FIG-U06` (Qualitative Clinical Radiograph Overlays — `CC-BY-4.0` Strictly):** Multi-row visual comparison (`Ground Truth`, `Original`, `Gold`, `GradAscent`, `SCRUB`, `Suppress`, `EAU`) on `Site A` (`DS0001`), `Site C` (`DS0003`), and `Site E` (`DS0005`) radiographs illustrating surgical `HC01_Caries` / `HC05_Implant` removal with intact adjacent `HC02_Periapical` / `HC03_Impacted` detections.
- **`FIG-U07` (Demšar Critical Difference `CD` Diagrams):** Non-parametric `Friedman + Nemenyi` average-rank `CD` plots (`alpha = 0.05`) across all `27` OPG `(request x seed)` blocks and extended `OPG + VOC + YOLOv8s` blocks.
- **`FIG-U08` (Cross-Architecture & Natural-Scene Generality):** Side-by-side comparison of `YOLO11s` vs `YOLOv8s` on OPG and `YOLO11s` on `PASCAL VOC` co-occurring scenes.

**Mandatory Publication Tables (`TAB-U01`–`TAB-U07`):**
- **`TAB-U01`:** Systematic Literature Comparison & Gap Matrix (`UGAP01`–`UGAP06`).
- **`TAB-U02`:** **The Five Smoke-Discovered Engineering Design Points (`DP1`–`DP5`)** — Naive Failure Mode, Mathematical Cause, Fix, and Empirical Ablation Delta (`PF11`).
- **`TAB-U03`:** Main 3-Seed OPG Benchmark Table (`Site`, `Class`, `Sample` averages + `95%` `GroupID` CIs across `F, dF, R, dR, AUC_goldcal, TPR@1%FPR, KL_forget, Speedup` for all methods including `GS-LoRA`).
- **`TAB-U04`:** Per-Site (`A`–`F`) & Co-Occurring Class (`Fc`, `Fr`) Granular Breakdown + Ablation Study (`eau` vs `5` ablations).
- **`TAB-U05`:** Mechanical Pre-Registered Hypothesis Verdicts (`H1`–`H5` from unmodified `stats.py`) + `Friedman` $F_F$, Nemenyi `CD`, and Holm-corrected Wilcoxon $p$-values.
- **`TAB-U06`:** Relearning Durability (`Epochs 1–3`, `d_relearn`) & Negative-Control (`Suppress`) Audit Table (+ Optional Shadow `LiRA` correlation).
- **`TAB-U07`:** Cross-Architecture (`YOLOv8s`) & Cross-Domain (`PASCAL VOC`) Generality Table.

---

### 7.5 CLAIM-2024, NeurIPS/CVPR Checklist, Authorship (`CRediT`) & `CC-BY-NC-SA` License Law

1. **Dual Reporting Checklists (`STEP-U29`):** Complete item-by-item **CLAIM-2024** (Checklist for Artificial Intelligence in Medical Imaging, `Tejani et al., Radiology: AI 2024`) AND **NeurIPS/CVPR Paper Reproducibility Checklist** with exact manuscript page/section pointers stored in `05_Paper_Writing/checklists/`.
2. **`CRediT` Authorship & Division of Labor:**
   - **Akhtaruzzaman Anik:** Data Curation, Software (Data Custody, Masking/Bundle Pipeline, Training Infrastructure), Investigation (Base/Gold Detector Training, Architecture Scaling), Validation, Reproducibility Engineering, Writing – Original Draft (§3 Data/System, §4 Compute/Generality).
   - **Mahajub Al Shabah:** Methodology (Literature Gap Synthesis, `GS-LoRA` Baseline, Unlearning Execution), Formal Analysis (`stats.py`, Bootstrap, `Friedman + Nemenyi`, `MIA`/`Relearn`), Visualization (`FIG-U01`–`FIG-U08`), Writing – Original Draft (§1–§2 Related Work, §4–§5 Experiments/Discussion).
   - **Israt Jahan:** Supervision, Validation, Project Administration, Writing – Review & Editing.
   - **Ms Faiza Feroz:** Conceptualization, Methodology (`EAU` Protocol & Reference Architecture), Supervision, Formal Pre-Registration Governance, Writing – Review & Editing (Corresponding Author).
3. **Strict License Compliance (`PF23`):** Manuscript Ethics & Data Availability section must cite all `6` primary source dataset publications (`DS0001`–`DS0006`), state explicitly that all data are public retrospective de-identified secondary cohorts exempt from new human-subjects IRB recruitment, enforce the `CC-BY-4.0` figure-pixel whitelist (`DEC-U16`), and distribute code/scripts cleanly (`MIT`) without redistributing `CC-BY-NC-SA` raw images.

---

## 8. Compute Budget Governance, Three-Tier Storage & Daily Research Operations

### 8.1 GPU-Hour Accounting Model (`1280px` vs `640px`, Dual-Account Coordination)

Both Anik and Shabah have independent Kaggle accounts (`~30 GPU hours/week` each on NVIDIA `Tesla T4 16 GB` = **`~60 GPU hours/week` combined team capacity**, or **`~360 GPU hours` across Weeks 3–8**):

| Workload Component | Run Count | Est. T4 Time (`1280px`, `patience=20`) | Est. T4 Time (`640px` fallback) | Assigned Lead | Schedule Window |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `STEP-U09` 2-Epoch Real OPG Smoke (`amp=False` vs `amp=True`) | `2` short runs | `0.4` GPU hrs | `0.2` GPU hrs | Anik | Week 2 |
| `STEP-U11` Seed `0` `original` + `6` Site Golds (`A..F`) | `7` base trainings | `10.5`–`15.5` GPU hrs | `4.5`–`6.5` GPU hrs | Anik | Week 3 |
| `STEP-U12`–`U13` Site-A-val Calibration + 6-Site `probe_style` (`GATE1`) | `0` trainings (eval only) | `0.8` GPU hrs | `0.4` GPU hrs | Shabah & Anik | Week 3–4 |
| `STEP-U15` Seed `0` Class (`2`) + Sample (`1`) Golds | `3` base trainings | `5.0`–`7.5` GPU hrs | `2.0`–`3.0` GPU hrs | Anik | Week 4 |
| `STEP-U16` Seed `0` All `15` Methods + `MIA` + `Relearn` (`9` requests) | `~115` short runs | `2.5`–`4.0` GPU hrs | `1.2`–`2.0` GPU hrs | Shabah | Week 4–5 |
| `STEP-U18` Seeds `1 & 2` Base/Gold Trainings (`2 x 10 = 20` models) | `20` base trainings | `30.0`–`44.0` GPU hrs | `13.0`–`18.0` GPU hrs | Anik (`Seed 1`) + Shabah (`Seed 2`) | Weeks 5–6 |
| `STEP-U19` Seeds `1 & 2` Unlearning + `MIA` + `Relearn` | `~230` short runs | `5.0`–`8.0` GPU hrs | `2.5`–`4.0` GPU hrs | Shabah | Week 6–7 |
| `STEP-U22` `GS-LoRA` (`9` requests x `3` seeds) | `27` short runs | `1.5`–`2.5` GPU hrs | `1.0` GPU hr | Shabah | Week 8 |
| `STEP-U23` `YOLOv8s` Second Architecture (`12` to `30` base + unlearn) | `12`–`30` base + unlearn | `18.0`–`45.0` GPU hrs | `10.0`–`18.0` GPU hrs | Anik & Shabah | Week 8–9 |
| `STEP-U24` `PASCAL VOC` Co-Occurrence (`3` seeds at `640px`) | `15`–`18` fast runs | `7.0`–`10.0` GPU hrs (`640px`) | `7.0`–`10.0` GPU hrs | Anik & Shabah | Week 9 |
| `STEP-U25` Optional `8–16` Shadow `LiRA` (`sample-0.1-s0` at `640px`) | `8`–`16` fast runs | `6.0`–`11.0` GPU hrs (`640px`) | `6.0`–`11.0` GPU hrs | Shabah | Week 9 |
| **TOTAL PROJECT COMPUTE** | **Full Q1 Suite** | **`~87`–`148` GPU hrs** | **`~48`–`74` GPU hrs** | **Well inside `360` GPU-hr 6-week dual-Kaggle quota!** | **Weeks 2–9** |

---

### 8.2 Kaggle 12-Hour Session Handoff, Bundle Mounting & `results.jsonl` Sync Protocol

1. **Private Kaggle Dataset Setup (`One-Time Upload`):** Anik uploads `data/odunlearn_opg_canonical_7457.zip` (`6.014 GB`, `SHA-256: caf2f463...`) as a **Private Kaggle Dataset** (`opg-canonical-7457`) shared solely with collaborator Shabah (`PF23` non-public raw data protection). Kaggle automatically extracts the archive at `/kaggle/input/opg-canonical-7457/`, placing `opg_manifest.csv` directly at `/kaggle/input/opg-canonical-7457/opg_manifest.csv` so all relative image paths resolve automatically (`data.py:39`).
2. **Session Batch Sizing:** Never schedule more than **`3`–`4` `1280px` gold trainings per Kaggle notebook run** (`~6–8 hours`, safely under Kaggle's `12-hour` hard timeout).
3. **Checkpoint Persistence & SHA-256 Handoff:** At the end of each Kaggle session:
   - Export `<workdir>/models/<tag>/weights/best.pt` (`~19 MB` per `YOLO11s` checkpoint; `30` models = `~570 MB` total!), `<workdir>/results.jsonl`, and training CSV curves.
   - Verify `SHA-256` of downloaded `.pt` checkpoints locally in `E:\OPG_Unlearning\runs\opg_yolo11s\models\`, append session metrics to `01_Project_Management/compute_ledger.csv`, and merge disjoint `(seed, request, method)` rows cleanly into tracked `runs/opg_yolo11s/results.jsonl`.

---

### 8.3 Three-Tier Storage Architecture & Backup Cadence

- **Tier 1 (Git-Tracked Source & Scientific Ledger — `< 50 MB`):** `E:\OPG_Unlearning\` Git repo (`code`, `configs`, `00_Protocol`, `01_Project_Management`, `02_Literature` metadata/summaries, `03_Data_Custody` CSV/JSONs, `runs/*/results.jsonl` & `summary.json`, `04_Analysis_Figures`, `05_Paper_Writing`). Committed after every completed `STEP-Uxx`.
- **Tier 2 (Local Heavy Research Storage — `~15–20 GB`, Git-Ignored):** `E:\OPG_Unlearning\data\canonical_opg\` (`6.01 GB`), `odunlearn_opg_canonical_7457.zip` (`6.01 GB`), `runs/*/models/*.pt` (`~1.2 GB` across `YOLO11s` + `YOLOv8s` + `VOC`), and `runs/*/preds/*.pkl`.
- **Tier 3 (Off-Machine Redundant Backup — Private Cloud / Private Kaggle Dataset Artifact):** Weekly encrypted/private backup of `runs/*/models/*.pt` (`~1.2 GB`) and `results.jsonl` to institutional Google Drive + private Kaggle Dataset `eau-checkpoints-v1` so hardware failure on `E:\` never forces `100`-hour GPU retraining!

---

### 8.4 Daily Start-of-Session, Mid-Session & End-of-Session Operational Checklists

- **Start of Session (`3 min`):**
  1. Confirm active working directory is `E:\OPG_Unlearning\` (and `git -C "e:\Thesis Phase 1" status -s` is empty).
  2. Read `01_Project_Management/dashboard.md` and verify all prerequisites & blocking `DEC-Uxx` / `GATEx` items for today's `STEP-Uxx` are `LOCKED` / `PASS`.
  3. Activate `E:\OPG_Unlearning\.venv\Scripts\python.exe`.
- **During Session:**
  - Execute strictly the single authorized `STEP-Uxx` procedure from `EAU_PROJECT_EXECUTION_BLUEPRINT.md`. Never tune hyperparameters on held-out test metrics (`Rule 1`).
- **End of Session (`5 min`):**
  1. Run `python scripts_opg/check_git_custody.py` (`tracked_forbidden_count == 0`) and `python scripts_opg/validate_eau_repo.py`.
  2. Update `01_Project_Management/dashboard.md` and `compute_ledger.csv` (if GPU used).
  3. Commit clean tracked artifacts to local `main` in `E:\OPG_Unlearning\`.

---

## 9. Quality Gate Matrix (`GATE0`–`GATE5`), Risk Register & Failure Recovery Protocols

### 9.1 Six-Gate Governance Matrix (`GATE0`–`GATE5`)

No downstream stage may start until its entry gate transitions from `NOT ASSESSED` to `PASS` in [`01_Project_Management/gates.csv`](file:///E:/OPG_Unlearning/01_Project_Management/gates.csv) with a written review artifact in `01_Project_Management/reviews/GATE<n>_review.md`:

| Gate ID | Gate Name & Timing | Blocking Entry For | Quantitative & Procedural Pass Criteria | Sign-Off Authority |
| :---: | :--- | :--- | :--- | :--- |
| **`GATE0`** | **Readiness, Literature Search & Real-Data T4 Smoke Gate** (`End of Stage S02 / STEP-U10`, Week 2) | `Stage S03` (`STEP-U11` Seed 0 Base Training) | 1. Steps 1–6 custody & repo validation `PASS` (`34/34` classes, `9/9` requests, `12/12` `pytest`).<br>2. Systematic unlearning search (`STEP-U07`–`U08`) complete (`Rule 5`, `>= 25` core summaries, `GS-LoRA` spec verified).<br>3. `2`-epoch Kaggle T4 real-OPG smoke (`STEP-U09`) verifies `_MaskedBCE` loss finite, VRAM `< 15 GB`, epoch time measured, and `DEC-U01, DEC-U02, DEC-U03` `LOCKED`. | Anik, Shabah & Ms Faiza Feroz |
| **`GATE1`** | **Style Calibration, `H3a` Probe & Pre-Registration Config Freeze Gate** (`End of Stage S03 / STEP-U14`, Week 4) | `Stage S04` (`STEP-U15`–`U16` Full Seed 0 Study) | 1. Seed `0` `original` + `6` site golds (`A..F`) trained & SHA-256 verified.<br>2. `StyleBank` calibrated **strictly on Site A `val` (`214` OPGs)** (`Rule 2`, `DEC-U06` `LOCKED`).<br>3. Zero-training 6-site `probe_style` (`H3a`) evaluated & `DEC-U07` documented.<br>4. **`study_opg.yaml` cryptographically frozen (`Rule 1`)** in `00_Protocol/gate1_config_freeze.json`. | **Ms Faiza Feroz (Mandatory Co-Sign)** |
| **`GATE2`** | **3-Seed Primary OPG Completion, `H1`–`H5` Mechanical Audit & Venue Framing Lock** (`End of Stage S05 / STEP-U20`, Week 7) | `Stage S06` (`STEP-U21` Weeks 8–9 Generality Suite) | 1. All `30` `YOLO11s` base/gold models + all `3` seeds of `15` unlearning rows complete (`runs/opg_yolo11s/results.jsonl` 100% populated, `0` NaN/missing cells).<br>2. Unmodified `stats.py` (`Rule 4`) emits `summary.json` verdicts for `H1`–`H5`.<br>3. `DEC-U08` (`H4` diagnostic), `DEC-U10` (`YOLOv8s` scope), `DEC-U11` (`VOC` config), and `DEC-U12` (Target Q1 Journal) `LOCKED`. | Ms Faiza Feroz, Israt Jahan, Anik & Shabah |
| **`GATE3`** | **Generality & Extended SOTA Completion Gate** (`End of Stage S06 / STEP-U25`, Week 9) | `Stage S07` (`STEP-U26` Final Stats & Manuscript) | 1. `GS-LoRA` unit-tested (`pytest`) and evaluated across 3-seed OPG.<br>2. `YOLOv8s` second-architecture study & `PASCAL VOC` co-occurrence benchmark complete (`results.jsonl` + `summary.json` verified).<br>3. Optional shadow `LiRA` (`DEC-U13`) completed or formally dispositioned. | Anik & Shabah |
| **`GATE4`** | **Clean-Room Reproducibility (`R4`), Statistical & License Audit Gate** (`STEP-U28`, Week 11) | `STEP-U30` Final Submission | 1. Clean-room regeneration of all `TAB-U01`–`U07` and `FIG-U01`–`U08` from `results.jsonl` succeeds with `0` numerical discrepancies.<br>2. `FIG-U06` verified `100%` free of `DS0002`/`DS0004` pixels (`DEC-U16`).<br>3. `tracked_forbidden_count == 0` verified; CLAIM-2024 & Repro checklists `100%` populated. | Both Leads |
| **`GATE5`** | **Supervisor Defense & Q1 Journal Submission Gate** (`STEP-U30`, Week 12) | Manuscript Submission & Archive Tag `v1.0.0-submission` | 1. Full manuscript, supplement, cover letter, `CRediT` (`DEC-U15`), and data/code availability statements approved in writing by **Ms Faiza Feroz & Israt Jahan**.<br>2. Zero discrepancies between prose numbers and `summary.json` / `friedman_nemenyi_report.json`. | **Ms Faiza Feroz & Israt Jahan** |

---

### 9.2 Fifteen-Item Technical & Scientific Risk Register (`RISK-U01`–`RISK-U15`)

Tracked live in [`01_Project_Management/risk_register.csv`](file:///E:/OPG_Unlearning/01_Project_Management/risk_register.csv):

| Risk ID | Risk Category & Description | Likelihood | Impact | Pre-Built Mitigation & Early Trigger | Fallback / Recovery Action |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `RISK-U01` | **FP32 (`amp=False`) VRAM OOM or `>3 hr` runtime at `1280px` on `16 GB` T4** | Medium | High | Test in `STEP-U09` (`2`-epoch T4 smoke) before any full training starts. | Lock `amp=True` uniformly for all `original` + `gold` runs (`DEC-U02`, `DEV-0002`) or `batch=4` with LR linear scaling. |
| `RISK-U02` | **`StyleBank` Overshoot on Real Clinical Scanners (`H3a` `dF << -0.03`)** | Medium | Medium | Toy smoke flagged `-0.15` overshoot (`PF13`). Calibrate perturbation bounds strictly on **Site A `val` (`214` OPGs)** in `STEP-U12` (`Rule 2`). | Narrow `gamma`/`blur`/`noise` intervals so `probe_style` stays conservative; compare against `eau@target_clean`. |
| `RISK-U03` | **`H3a` Null Result on Real OPGs (Site Memorisation Not Pixel-Photometric)** | Medium | Low (Scientific!) | Pre-registered `eau@target_clean` and `eau@no_bnrecal` ablations isolate BN vs pixel style (`DEC-U07`). | Report `H3a = FAIL` verbatim (`Rule 3`) as a high-value clinical finding that hospital memorisation lives in deeper anatomical/pathology priors rather than scanner contrast! |
| `RISK-U04` | **Rapid 1-Epoch Relearning (`H4` Fragility) Due to Intact Backbone Features** | High | Medium | Anticipated in Protocol §6 (`PF13`) because `proj_from=11` leaves `model.0..10` unprojected/unscrubbed. | Report `H4` honestly (`Rule 3`), plot full 3-epoch curves (`FIG-U05`), and execute `DEC-U08` (`STEP-U17`) diagnostic row varying projection/scrubbing depth to reveal the **Utility–Durability trade-off**. |
| `RISK-U05` | **Majority-Cohort Removal Breakdown on `site-D` (`|D_f|=2,707 > |D_r|=2,399`)** | Medium | Medium | `site-D` removes `53.0%` of training images (`PF16`), testing extreme regime where approximate unlearning assumptions strain. | Analyze `site-D` both inside aggregate `H1` and in stratified small/medium-site (`A,B,C,E,F`) vs majority-site (`D`) sub-analysis (`TAB-U04`). |
| `RISK-U06` | **Small Test Denominator Variance (`Site F = 24`, `Site C = 33`, `HC05 = 47`)** | High | Medium | Single-site test sets have wide marginal CIs. | Use `paired_gap_ci` (`GroupID`-paired bootstrap cancelling image difficulty) + 27-block `Friedman + Nemenyi` rank aggregation. |
| `RISK-U07` | **Kaggle `12-Hour` Kernel Timeout Mid-Training** | Medium | Low | Cap every Kaggle notebook batch at `<= 3–4` models (`~6–8 hrs`); `train.py` auto-skips existing `best.pt`. | Download completed `best.pt` weights, delete partial incomplete folder, and resume remaining tags cleanly. |
| `RISK-U08` | **Silent `results.jsonl` Duplicate or Out-of-Sync Merge Across Dual Accounts** | Medium | High | Anik (`Seed 1`) and Shabah (`Seed 2`) run on separate Kaggle accounts. | Partition work strictly by **disjoint `seed` or `workdir`**, validate via `validate_eau_repo.py` checking unique `(seed, request, method)` keys and checkpoint `SHA-256`s. |
| `RISK-U09` | **Partial-Label False-Negative Leakage on `PASCAL VOC` or `GS-LoRA`** | Low | High | Custom baseline (`gslora.py`) or `VOC` config might bypass `_MaskedBCE`. | Enforce `test_gslora.py` unit test verifying `_MaskedBCE` active and zero gradient on masked channels (`STEP-U21`). |
| `RISK-U10` | **Commercial Publisher Copyright Violation via `DS0002` / `DS0004` Figure Pixels** | Low | Critical | `DS0002` (`CC-BY-NC-SA`) & `DS0004` (`CC-BY-NC`) forbid commercial sublicensing (`PF23`). | `DEC-U16` hardcodes whitelist `{DS0001, DS0003, DS0005, DS0006}` in `build_publication_figures.py` (`GATE4` check). |
| `RISK-U11` | **Accidental Git Commit of `.pt`, `.pkl`, `.jpg`, or `.zip` Artifacts** | Low | High | Large binaries bloat Git history and risk raw patient radiograph exposure. | `.gitignore` + mandatory `scripts_opg/check_git_custody.py` execution at every step close (`tracked_forbidden_count == 0`). |
| `RISK-U12` | **Accidental Modification of Frozen Phase 1 Workspace (`e:\Thesis Phase 1\`)** | Low | Critical | IDE workspace points to `e:\Thesis Phase 1\`. | Dual-Workspace Isolation Law (`§2.4`): scripts assert `OPG_Unlearning` root; check `git -C "e:\Thesis Phase 1" status -s` at step close. |
| `RISK-U13` | **Ultralytics Version Drift Across Local `.venv` and Kaggle Kernels** | Medium | High | Newer Ultralytics versions alter `v8DetectionLoss` or `C3k2` module attribute names (`cv2`/`cv3`/`dfl`). | Pin **`ultralytics==8.4.216`** identically in every Kaggle setup cell (`pip install ultralytics==8.4.216`) matching Step 4 `.venv`! |
| `RISK-U14` | **Streisand Over-Unlearning on `GradAscent` / `SCRUB` Causing `NaN` Losses** | Low | Low | Unbounded ascent explodes detector logits. | Already mitigated in `methods.py` via `ascent_cap = 5.0`, `kl_cap = 2.0`, and `clip_grad_norm_(10.0)`. |
| `RISK-U15` | **Reviewer Critique That `gold_cal` MIA Uses Only `1` Reference Gold Model** | Medium | Medium | Privacy specialists often ask how `1`-gold loss calibration relates to `N`-shadow `LiRA`. | Execute `STEP-U25` (`8–16` shadow models at `640px` on `sample-0.1-s0`) + report `TPR@1%FPR` & `TPR@5%FPR` everywhere. |

---

### 9.3 Pre-Registered Gate Failure & Hypothesis Outcome Playbooks

1. **Playbook A — If `GATE0` T4 Smoke Shows `1280px` FP32 (`amp=False`) Exceeds `16 GB` VRAM or `2.5 hrs/model`:**
   - Do **not** drop image resolution to `640px` first; test `amp=True` (`FP16` mixed precision) on the exact `2`-epoch real-OPG smoke (`STEP-U09`). If `amp=True` cuts runtime by `~45%` and VRAM to `< 9 GB` with clean convergence, lock `DEC-U02 = Opt B (amp=True)` across **all** `original` and `gold` models before `STEP-U11` and record `DEV-0002` in `00_Protocol/deviation_log.md`.
2. **Playbook B — If `GATE1` (`STEP-U13`) Shows `H3a` (`probe_style`) Is Weak or Null Even After Site-A-Val Calibration:**
   - **Never** tune `StyleBank` on Sites `B`–`F` or `test` (`Rule 2`). Freeze the Site-A-val-calibrated `study_opg.yaml` (`Rule 1`), proceed into `Stage S04`, and frame §4.3 around the **contrast between `H3a` (zero-step pixel photometry) and `H3` (`bn_recal` + `eau@target_clean` + `eau`)**, quantifying exactly how much hospital memorisation is BatchNorm/feature-structural vs pixel-photometric.
3. **Playbook C — If `STEP-U17` / `GATE2` Shows `EAU` Fails `H4` (`d_relearn > 0.10`) Due to 1-Epoch Backbone Recovery:**
   - Report `H4: FAIL` cleanly in `TAB-U05` (`Rule 3` & `Rule 4`). Add the pre-registered diagnostic row (`DEC-U08`, e.g., `eau@deep_proj` / `proj_from=2` or feature-norm regularisation on forget anchors) in `STEP-U17` to demonstrate mathematically *why* shallow head/neck unlearning preserves `R` at the cost of faster `1`-epoch relearning while deeper backbone scrubbing slows relearning at the cost of `R`. Reviewers in *MedIA* / *IEEE TMI* / *Pattern Recognition* consistently praise mechanistic explanations of fundamental Pareto trade-offs!

---

## 10. Operational Template Library (`TU01`–`TU18`)

All operational logs, literature cards, gate reviews, and deviation records created during `STEP-U06`–`STEP-U30` must instantiate the standardized templates below:

- **`TU01` — Formal Protocol Deviation Entry (`00_Protocol/deviation_log.md`):**
  ```markdown
  ### DEV-XXXX — <Concise Title>
  - **Date:** YYYY-MM-DD | **Step:** STEP-UXX | **Author:** <Name>
  - **Affected File(s):** `<path:lines>`
  - **Original Protocol / Snapshot Behavior:** <Exact baseline>
  - **Deviation Applied:** <Exact change>
  - **Scientific Impact Assessment:** <Semantic vs Non-Semantic; effect on H1–H5 fairness>
  - **Verification Evidence:** `<pytest / audit JSON / hash>`
  - **Supervisor Approval:** <Approved / Pending Gate X>
  ```
- **`TU02` — Literature Extraction Card (`02_Literature/unlearning_systematic_search/summaries/UPAPxxxx.md`):**
  ```markdown
  # UPAPxxxx — <FirstAuthor et al. (Year)>: <Title>
  - **Venue & DOI/arXiv:** <Venue> | `<DOI>`
  - **Task & Granularity:** <Classification / Detection / Seg> | <Sample / Class / Site>
  - **Core Mathematical Objective:** <Equations & trainable parameters>
  - **Entanglement Handling:** Object (`UGAP01`): <...> | Partial-Label (`UGAP03`): <...> | Scanner/BN (`UGAP04`): <...>
  - **Evaluation Protocol:** Gold Retrain? <Y/N> | Calibrated MIA / Low-FPR? <Y/N> | Relearn Attack? <Y/N>
  - **Positioning vs EAU:** <2-3 rigorous sentences for Manuscript §2>
  ```
- **`TU03` — PRISMA-2020 Search Log Entry (`02_Literature/unlearning_systematic_search/search_log.md`):** Records `Database`, `UTC Timestamp`, `Exact Query String`, `Filters`, `Raw Hits`, `Deduplicated Added`, and `Executor`.
- **`TU04` — Kaggle T4 Execution & Checksum Receipt (`01_Project_Management/compute_ledger.csv` row):** Captures `RunID`, `Account` (`Anik`/`Shabah`), `GPU` (`Tesla T4`), `StepID`, `ConfigHash`, `ModelTag`, `EpochsCompleted`, `WallClockHours`, `BestValMetric`, `CheckpointSHA256`, `SyncedToLocal` (`TRUE`/`FALSE`).
- **`TU05` — Site-A-Val Style Calibration Report (`01_Project_Management/reviews/STEP_U12_style_calibration.md`):** Logs candidate perturbation grids tested strictly on `Site A val (214 OPGs)`, `F_val(original)`, `F_val(gold)`, `F_val(probe_style)`, `dF_val`, and confirms `0` test/other-site reads (`Rule 2`).
- **`TU06` — Gate 1 Cryptographic Config Freeze Manifest (`00_Protocol/gate1_config_freeze.json`):** JSON recording `frozen_at_utc`, `study_opg_yaml_sha256`, `harmonise_opg_yaml_sha256`, `classes_csv_sha256`, `bundle_zip_sha256`, `git_commit_sha`, and `approved_by`.
- **`TU07` — Formal Gate Review Packet (`01_Project_Management/reviews/GATE<n>_review.md`):** Checklist of every criterion from `§9.1`, attached JSON/CSV evidence links, open risk review, `DEC-Uxx` lock confirmations, verdict (`PASS` / `CONDITIONAL` / `BLOCKED`), and supervisor sign-off block.
- **`TU08` — Interrupted Kaggle Run Quarantine & Resume Note:** Documents deleted partial `.pt`/`.pkl` paths, verified intact lines in `results.jsonl`, and resumed `cli.py` invocation.
- **`TU09` — `GS-LoRA` Adapter Parity Specification (`01_Project_Management/reviews/STEP_U21_gslora_spec.md`):** Maps Zhao et al. (CVPR 2024) equations to `YOLO11s` `model.11..22` `Conv2d` modules, parameter count (`trainable %`), group-lasso $\lambda_{\text{gs}}$, and equal-step-budget proof.
- **`TU10` — `PASCAL VOC` Co-Occurrence & Synthetic Site Manifest (`03_Data_Custody/voc_manifest_audit.json`):** Records `5` VOC classes, co-occurrence matrix (`%` images with `>=2` classes), `3` synthetic domain transforms, masks, and split counts.
- **`TU11` — Shadow `LiRA` Calibration Report (`runs/lira_shadow/lira_vs_goldcal_summary.json`):** Logs `N_shadows`, per-image Gaussian `LiRA` AUC, `TPR@1%FPR`, and Spearman $\rho$ / Pearson $r$ vs `gold_cal`.
- **`TU12` — Non-Parametric Statistical Report (`04_Analysis_Figures/tables/friedman_nemenyi_report.json`):** Stores $N_{\text{blk}}$, $k$, mean ranks $R_j$, $\chi_F^2$, Iman–Davenport $F_F$, $p$-value, $\text{CD}_{0.05}$, and Holm-adjusted pairwise Wilcoxon table.
- **`TU13` — Qualitative Radiograph License Verification Manifest (`04_Analysis_Figures/figures/figure_license_audit.json`):** Lists every `ImageID`, `DatasetID`, `Site`, and `License` (`CC-BY-4.0` asserted) rendered in `FIG-U01` and `FIG-U06`.
- **`TU14` — Claim-to-Artifact Traceability Matrix (`05_Paper_Writing/checklists/claim_traceability.csv`):** Maps every numerical claim in Abstract, Intro, Results, and Conclusion to `JSONFile`, `JSONKey`, `ScriptGenerator`, and `VerifiedValue`.
- **`TU15` — CLAIM-2024 Medical Imaging Checklist (`05_Paper_Writing/checklists/CLAIM_2024_checklist.md`)**: Complete 42-item radiology AI reporting table.
- **`TU16` — NeurIPS / CVPR Reproducibility Checklist (`05_Paper_Writing/checklists/ML_repro_checklist.md`)**: Complete compute, seed, error-bar, asset-license, and code-release audit.
- **`TU17` — Supervisor Weekly Sync Brief (`01_Project_Management/reviews/weekly_sync_Wxx.md`)**: Concise 1-page progress, GPU hours burned, `H1`–`H5` telemetry, and decisions needing Ms Faiza Feroz / Israt Jahan sign-off.
- **`TU18` — Clean-Room Reproduction Script (`scripts_opg/reproduce_tables_and_figures.ps1` / `.sh`)**: Single command regenerating `summary.json`, `friedman_nemenyi_report.json`, `TAB-U01`–`U07`, and `FIG-U01`–`U08` from `results.jsonl`.

---

## Appendix A: Canonical Identifier Catalog

| Prefix | Entity Type | Format & Range | Authoritative Registry / Location |
| :--- | :--- | :--- | :--- |
| `PF01`–`PF25` | Source-Grounded Protocol/Code/Custody Fact | `PF\d{2}` | `EAU_RESEARCH_OPERATING_SYSTEM.md` §1.2 |
| `RQ1`–`RQ5` | Research Question | `RQ[1-5]` | `EAU_RESEARCH_OPERATING_SYSTEM.md` §1.3 |
| `H1, H2, H3a, H3, H4, H5` | Pre-Registered Statistical Hypothesis | Exact Protocol ID | `odunlearn/stats.py` & OS §6.4 |
| `DP1`–`DP5` | Detector Unlearning Engineering Design Point | `DP[1-5]` | `EAU_RESEARCH_OPERATING_SYSTEM.md` §5.3 & `TAB-U02` |
| `S01`–`S07` | Execution Stage | `S0[1-7]` | `EAU_PROJECT_EXECUTION_BLUEPRINT.md` |
| `STEP-U01`–`STEP-U30` | Granular Sequential Execution Step | `STEP-U\d{2}` | `EAU_PROJECT_EXECUTION_BLUEPRINT.md` |
| `GATE0`–`GATE5` | Quality & Pre-Registration Governance Gate | `GATE[0-5]` | `01_Project_Management/gates.csv` |
| `DEC-U01`–`DEC-U16` | Engineering / Framing Decision | `DEC-U\d{2}` | `01_Project_Management/decisions.csv` |
| `RISK-U01`–`RISK-U15` | Technical / Scientific / Legal Risk | `RISK-U\d{2}` | `01_Project_Management/risk_register.csv` |
| `DEV-0001`+ | Logged Protocol / Codebase Deviation | `DEV-\d{4}` | `00_Protocol/deviation_log.md` |
| `UPAP0001`+ | Systematic Unlearning Literature Record | `UPAP\d{4}` | `02_Literature/unlearning_systematic_search/papers.csv` |
| `UGAP01`–`UGAP06` | Methodological Literature Gap | `UGAP0[1-6]` | `EAU_RESEARCH_OPERATING_SYSTEM.md` §3.4 |
| `HC01`–`HC05` | Shared Harmonised OPG Pathology Concept | `HC0[1-5]_*` | `odunlearn/configs/harmonise_opg.yaml` |
| `FIG-U01`–`FIG-U08` | Publication Vector Figure | `FIG-U0[1-8]` | `04_Analysis_Figures/figures/` |
| `TAB-U01`–`TAB-U07` | Publication Statistical/Synthesis Table | `TAB-U0[1-7]` | `04_Analysis_Figures/tables/` |
| `TU01`–`TU18` | Standardized Operational Template | `TU\d{2}` | `EAU_RESEARCH_OPERATING_SYSTEM.md` §10 |

---

## Appendix B: Configuration & Artifact Versioning Policy

1. **Semantic Versioning (`MAJOR.MINOR.PATCH`)** governs `EAU_RESEARCH_OPERATING_SYSTEM.md` and `EAU_PROJECT_EXECUTION_BLUEPRINT.md`:
   - `PATCH` (`1.0.x`): Typo fixes, completed step status updates, checksum logging.
   - `MINOR` (`1.x.0`): Resolution of an `OPEN` `DEC-Uxx` decision at a scheduled gate (`GATE0`, `GATE1`, `GATE2`).
   - `MAJOR` (`2.0.0`): Any post-Gate-1 structural modification to pre-registered hypotheses or frozen `study_opg.yaml` (requires supervisor co-signature + `DEV-xxxx` record).
2. **Immutable SHA-256 Pinning:** Every `.yaml` configuration executed on GPU must have its `SHA-256` recorded in `compute_ledger.csv` and `run_manifest.json`.

---

## Appendix C: Universal Definition of Done (`DoD`)

No execution step `STEP-Uxx` in `EAU_PROJECT_EXECUTION_BLUEPRINT.md` may be marked `COMPLETED` until **all eight conditions** hold simultaneously:
1. Every expected file output listed in Field `8` of `STEP-Uxx` exists on disk and is non-empty.
2. Every verification checkbox `[x]` in Field `16` of `STEP-Uxx` has been executed via CLI/script and passed (`exit code 0`).
3. `pytest -q odunlearn/tests` passes `100%` (`>= 12 passed`, `0 failed`).
4. `python scripts_opg/check_git_custody.py` returns `PASS` (`tracked_forbidden_count == 0`).
5. `python scripts_opg/validate_eau_repo.py` returns `PASS` (`0` broken links or malformed CSV registries).
6. `git -C "e:\Thesis Phase 1" status --porcelain` returns empty (`0` modifications to frozen Phase 1 repo).
7. Relevant registries (`dashboard.md`, `gates.csv`, `decisions.csv`, `compute_ledger.csv`, `deviation_log.md`) are updated synchronously.
8. All tracked changes are committed cleanly to `E:\OPG_Unlearning\` (`main` branch) before advancing to `STEP-U(xx+1)`.

---

## Appendix D: Complete CSV Registry Schemas

1. **`01_Project_Management/gates.csv`:**
   `GateID,GateName,Stage,BlockingFor,TargetStep,Status,AssessedDate,ReviewArtifact,SignOffBy,Notes`
2. **`01_Project_Management/decisions.csv`:**
   `DecisionID,Title,Category,RecommendedOption,ChosenOption,Owner,BlockingGate,Status,LockedDate,EvidenceArtifact`
3. **`01_Project_Management/risk_register.csv`:**
   `RiskID,Category,Description,Likelihood,Impact,TriggerStep,Mitigation,Fallback,Owner,Status`
4. **`01_Project_Management/compute_ledger.csv`:**
   `SessionID,DateUTC,Executor,Platform,GPUModel,StepID,Workdir,ModelOrRunTag,ImgSz,AMP,EpochsRun,WallClockHours,CheckpointSHA256,ResultsSynced,Notes`
5. **`02_Literature/unlearning_systematic_search/papers.csv`:**
   `PaperID,FirstAuthor,Year,Title,Venue,DOI_or_ArXiv,QuerySource,TaskDomain,UnlearningGranularity,ScreeningStatus,SummaryFile`
6. **`02_Literature/unlearning_systematic_search/screening.csv`:**
   `PaperID,Reviewer1,Reviewer2,Stage1Decision,Stage2Decision,ExclusionCode,ConsensusNotes`

---

## Appendix E: Glossary & Mathematical Notation Table

| Symbol / Term | Meaning in `EAU` & `odunlearn` |
| :--- | :--- |
| $\mathcal{D}_{\text{train}}, \mathcal{D}_f, \mathcal{D}_r$ | Full pooled training set (`5,106` OPGs), forget subset, and retain subset for a request $r$. |
| $m(s_i) \in \{0, 1\}^5$ | Binary concept-annotation mask for clinic/site $s_i \in \{A,\dots,F\}$ stored in `<stem>.mask.npy`. |
| `_MaskedBCE` | Partial-label binary cross-entropy module (`masking.py`) zeroing unannotated site channels. |
| $f_{\theta_0}, f_{\theta_{\text{gold}}}, f_{\theta_U}$ | Original pooled detector, retrained-from-scratch gold oracle, and approximate unlearned detector. |
| $V_m(x) \in \{0, 1\}$ | Dual-criterion **voting anchor mask** (`center in GT box OR teacher decoded box IoU >= 0.30`). |
| $\mathcal{D}_{\text{PL}}(z_s, z_t; W)$ | Weighted Bernoulli KL + `SmoothL1` logit-matching divergence (`logit_weight = 1.0`). |
| `StyleBank` ($\mathcal{T}_{\text{style}}$) | Empirical retain-luminance + stochastic gamma/contrast/blur/noise transformer (`style.py`, $K=2$). |
| `RetainProjector` ($P_l = U_l U_l^\top$) | SVD subspace capturing $\ge 95\%$ retain input-channel activation energy (`proj_from = 11`); updates projected via $G_l - (G_l U_l)U_l^\top$. |
| `F, N, R, Fc, Fr` | Forget `mAP@50`, Non-member `mAP@50`, Retain `mAP@50`, Forget-class `AP@50`, and Co-occurring Retain `mAP@50` on forget-class test radiographs. |
| `A` (`auc_gold_cal`), `TPR@1%FPR` | Gold-calibrated membership inference ROC AUC on $s_{\text{cal}}(x) = \ell(\theta_{\text{gold}}, x) - \ell(\theta_U, x)$ and true positive rate at `1%` false positive rate. |
| `d_relearn` | Mean normalized `3`-epoch adversarial fine-tuning divergence between $\theta_U$ and $\theta_{\text{gold}}$ (`max_images = 400`). |
| `GS-LoRA` | Group-Sparse Low-Rank Adaptation (`Zhao et al., CVPR 2024`) baseline adapted to YOLO neck/head convolutions (`STEP-U21`). |
| `CD` (`Critical Difference`) | Demšar (2006) post-hoc Nemenyi rank difference threshold following a significant Iman–Davenport `Friedman` omnibus test. |
