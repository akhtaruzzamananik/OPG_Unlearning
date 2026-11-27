# EAU RESEARCH OPERATING SYSTEM

**Project Title:** Entanglement-Aware Unlearning for Dense Detectors (`EAU`) — Site, Class, and Sample Removal on Multi-Institutional Panoramic Dental Radiographs and Co-Occurring Natural-Scene Benchmarks
**Document ID:** `DOC-EAU-ROS-001`
**Version:** `1.0.1` (Q1 Journal Master Constitution — Protocol & Codebase Synchronized)
**Status:** Authoritative Governance & Scientific Constitution (`Step 6` Verified Baseline)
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
| `1.0.0` | `2026-11-27` | A. Anik & M. A. Shabah (AI-assisted synthesis under Supervisor Protocol) | Initial full-scale Q1 Journal Research Operating System unifying Ms Faiza Feroz's 11-page pre-registered protocol, unpacked `odunlearn` codebase mechanics, verified Steps 1–5 real OPG custody ledger (`7,457` canonical OPGs, `34/34` class index audit, `9/9` real request denominators), and Weeks 8–12 Q1 journal generality/statistical extensions. | Pending Supervisor Gate 0 Review |
| `1.0.1` | `2026-11-27` | A. Anik & M. A. Shabah | Deep line-by-line audit synchronization with `Research_Protocol_...pdf` & `odunlearn/` source: exact `H1`–`H5` rules (`stats.py:hypotheses`), in-memory `masking.REGISTRY`, exact `unlearn/methods.py` & `unlearn/projection.py` (`eigh`) equations, mandatory Protocol p. 1 seeds (`Lethe`, `UOD-Bench`, `DELETE`, `SCU`, `GS-LoRA` COCO detection), `134` rows/seed (`report/{results_flat.csv, endpoints.csv, hypotheses.json}`), Gate 1/2 contingencies (`proj_head: true`), and `1 site + 1 class` `LiRA`. | Pending Supervisor Gate 0 Review (Ms Faiza Feroz & Israt Jahan) |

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
   - 3.2 Mandatory Seed Corpus (`16` Core Methodological Anchors)
   - 3.3 Deduplication, Two-Stage Screening & Full-Text Extraction Protocol
   - 3.4 Methodological Gap-Testing Matrix (`UGAP01`–`UGAP06`)
   - 3.5 Novelty Claim Discipline & Forbidden Overclaims
4. [Multi-Site Data Custody, Pooling, Partial-Label Masking & Verified Baseline Ledger](#4-multi-site-data-custody-pooling-partial-label-masking--verified-baseline-ledger)
   - 4.1 Verified Six-Cohort Canonical OPG Pool (`7,457` Images, `7,451` `GroupID`s)
   - 4.2 Verified `34/34` Local-to-Harmonised Class Mapping (`harmonise_opg.yaml` ↔ `classes.csv`)
   - 4.3 Harmonised `HC01`–`HC05` Box Distribution & Taxonomic Heterogeneity Disclosure
   - 4.4 Verified Real Unlearning Request Denominators (`9/9` Requests, Seed `0`)
   - 4.5 Partial-Label Site-Masking Mathematics (`REGISTRY` & `_MaskedBCE` in `masking.py`)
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
   - 6.1 Primary & Secondary Evaluation Metrics (`F, N, R, Fc, Fr, dA, A_goldcal, KL_forget, Speedup`)
   - 6.2 Gold-Calibrated Membership Inference (`MIA`), Low-FPR Operating Points & Optional `LiRA`
   - 6.3 Relearning Durability Protocol (`H4`) & Feature-Space Persistence Diagnostics
   - 6.4 Mechanical Hypothesis Decision Table (`H1, H3a, H3, H2, H5, H4` in `stats.py`)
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
| `PF06` | `[CODE FACT]` | Partial-label pooling is enforced in `odunlearn/odunlearn/masking.py` by replacing `v8DetectionLoss.bce` with `_MaskedBCE`, which multiplies per-anchor class BCE by a `(B, 1, nc)` binary site-annotation mask built dynamically in memory via `REGISTRY.mask_for(im_file, device)` from `site_of` + `site_classes` (`+ global_ignore`), so unannotated shared concepts incur **zero false-negative gradient** while CIoU + DFL losses remain active on annotated positives. | `odunlearn/odunlearn/masking.py:21-92` |
| `PF07` | `[CODE FACT]` | Base `original` and `gold` models use `yolo11s.pt` (`epochs=100`, `patience=20`, `imgsz=1280`, `batch=8`, `workers=4`, `optimizer='auto'`, `cos_lr=False`), and `train.py:36` currently hardcodes `amp=False` (FP32) without overriding Ultralytics default `fliplr=0.5`. | `odunlearn/configs/study_opg.yaml:6-20`; `odunlearn/odunlearn/train.py:24-50` |
| `PF08` | `[CODE FACT]` | For **class unlearning**, `class_gold_mode: negative` retains all `5,106` training images (including the `216` Implant or `1,549` Caries images) in the gold training set after stripping only the target-class boxes (`write_class_removed_labels`), proving true **sub-image spatial surgery** rather than whole-image deletion (alternative `ignore` mode masks the class globally via `global_ignore`). | `odunlearn/odunlearn/runner.py:96-105`; `study_opg.yaml:10` |
| `PF09` | `[CODE FACT]` | Every iterative unlearning method runs under an **identical optimization step budget**: `epochs = 5` passes over the forget loader (`steps = 5 * ceil(|D_f| / 8)`), `batch = 8`, `AdamW(lr=1e-4, weight_decay=0.0)`, gradient norm clip `10.0`, and frozen BatchNorm running statistics (`set_bn_eval`) during gradient steps. | `odunlearn/odunlearn/unlearn/methods.py:107-133, 159-184` |
| `PF10` | `[PROTOCOL FACT]` | `EAU` combines four coordinated components addressing three detector entanglement modes: **(C1) Spatially decoupled voting-anchor targets** (`H2`, object entanglement on class requests), **(C2) Style-marginalised teacher `StyleBank`** (`H3a`/`H3`, site & sample requests), **(C3) Channel-space retain-subspace gradient projection `RetainProjector` (`eigh` covariance GPM)** (parameter entanglement), and **(C4) Pre-unlearning retain BN re-estimation (`bn_recalibrate`)**. | Protocol PDF pp. 5–6; `unlearn/methods.py:249-364`; `unlearn/projection.py:15-73` |
| `PF11` | `[PROTOCOL FACT]` | Five smoke-discovered engineering design points are essential to make detector unlearning work and **must appear as a dedicated Design-Point Table in the manuscript**: (1) Region-balanced separate forget normalization (`forget_weight = 4.0`; toy Implant AP stayed `0.98` without it), (2) Logit-space `SmoothL1` matching (`logit_weight = 1.0`) to background mean logit for rank-based AP parity, (3) Voting anchor mask (`center in box OR teacher decoded box IoU >= 0.30`; caught `14` high-scoring anchors outside small boxes), (4) **Pre-unlearning** cumulative-average retain BN recalibration (post-hoc BN recalibration undid forgetting `0.0004 -> 0.025`), and (5) Per-image **median** forget-channel distillation on retain images for partial-label class unlearning. | Protocol PDF pp. 5, 9–10; `unlearn/methods.py:249-358`; `heads.py:111-126` |
| `PF12` | `[PROTOCOL FACT]` | Six pre-registered hypothesis checks (`H1` site task-metric measurability vs Lethe regime, `H2` spatial decoupling on class requests, `H3a` zero-training style probe on `>= 4/6` sites, `H3` site gold-closeness on `>= 4/6` sites, `H4` 3-epoch relearn recovery within `0.05` of gold, and `H5` sample-level `eau` vs `finetune` non-inferiority negative control) are evaluated **mechanically** by `odunlearn/odunlearn/stats.py:hypotheses()` (`Rule 4`). | Protocol PDF p. 2; `odunlearn/odunlearn/stats.py:91-157` |
| `PF13` | `[PROTOCOL FACT]` | On synthetic toy smoke tests, two early scientific warnings surfaced: **(a) `H3a` style transform overshot** (`gap = -0.15` vs `+0.06` clean original), requiring calibration of `StyleBank` strictly on **Site A `val` (`214` OPGs) ONLY** before Gate 1 (`Rule 2`); and **(b) `H4` rapid 1-epoch relearning** (`0.99` AP vs `0.74` gold) because `proj_from=11, include_head=False` (`proj_head: false`) leaves head/feature representations recoverable—if confirmed on real OPGs, Protocol p. 10 prescribes testing `proj_head: true` (`methods.py:320`) or a feature-level forget term before claiming durability. | Protocol PDF p. 10 |
| `PF14` | `[PROTOCOL FACT]` | Five Mandatory Rules of Conduct govern the entire project: **(Rule 1)** Do not edit `configs/study_opg.yaml` after Gate 1 except to add seeds (any other change logged as a deviation); **(Rule 2)** Never peek at test-split numbers while tuning—calibrate on Site A `val` only, then freeze; **(Rule 3)** Archive every run's `results.jsonl`, configs, and Git commit hash in the off-Git research store alongside tracked summaries; **(Rule 4)** Report negative results verbatim and run `stats.py` unmodified; **(Rule 5)** Make no `"first"` novelty claim until the Weeks 1–2 systematic search is written up. | Protocol PDF p. 11 & Supervisor Directive `Msg 1` |
| `PF15` | `[PROTOCOL FACT]` | Full 3-seed study requires **`30` base trainings per architecture** (`3 seeds x [1 original + 6 site golds + 2 class golds + 1 sample gold]`), while `runner.py` executes `134` `(request, method)` rows per seed (`402` rows across `3` seeds) in `~2–4 GPU hrs` per seed. | Protocol PDF pp. 8–9; `odunlearn/odunlearn/runner.py:134-207` |
| `PF16` | `[VERIFIED CUSTODY FACT]` | Real OPG request denominators (`03_Data_Custody/real_requests_audit.json`) span `22x` in site forget-set size (`site-F = 121` up to `site-D = 2,707`) and `7.2x` in class forget-set prevalence (`HC05_Implant = 216` images vs `HC01_Caries = 1,549` images, where `69.8%` of Caries training images co-host retained objects!). | `03_Data_Custody/real_requests_audit.json:1-110` |
| `PF17` | `[PROTOCOL FACT]` | To elevate the manuscript to a **top-tier Q1 journal** (*Medical Image Analysis*, *IEEE TMI*, *Pattern Recognition*, *IEEE JBHI*), Weeks 8–10 extend the OPG study with: **(1)** `GS-LoRA` (CVPR 2024, which already defines COCO detection class forgetting) adapter baseline, **(2)** second detector architecture (`yolov8s.pt`), **(3)** non-dental co-occurring natural-scene benchmark (`PASCAL VOC 2007+2012`), **(4)** optional `8–16` shadow-model `LiRA` check on **one site and one class request** (`Protocol p. 7`), and **(5)** `Friedman + Nemenyi` post-hoc ranking across requests (`Protocol p. 7` & `Msg 2`). | Protocol PDF pp. 1, 6–7, 10–11 & Supervisor Directive `Msg 2` |
| `PF18` | `[CODE FACT]` | Prediction evaluation (`evaluate.py`) runs at `conf = 0.001`, `NMS IoU = 0.70`, `max_det = 300`, greedy per-class matching across `IoU = 0.50:0.95` (`AP@50` & `mAP@50:95`), and **filters predictions on each image to the concepts annotated by that image's site** (`site_classes[site]`) so unannotated shared classes on partial-label sites are never miscounted as false positives. | `odunlearn/odunlearn/evaluate.py:21-106` |
| `PF19` | `[CODE FACT]` | Privacy auditing (`mia.py` + `evaluate.py`) computes per-image masked detection loss (`box + cls + dfl`) in `eval()` mode without augmentation and evaluates both **uncalibrated** (`score = -loss_model`) and **gold-calibrated** (`score = loss_gold - loss_model`) attacks via ROC `AUC`, `tpr@1%`, and `tpr@5%`, plus per-anchor Bernoulli output KL divergence `KL(p_gold || p_model)` over `div_batches = 50` batches (`evaluate.py:148-161`). | `odunlearn/odunlearn/mia.py:18-34`; `evaluate.py:77-80, 148-161` |
| `PF20` | `[VERIFIED CUSTODY FACT]` | Portable Kaggle upload bundle `data/odunlearn_opg_canonical_7457.zip` (`6,457,111,149` bytes = `6.014 GB`, `SHA-256: caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194`) packages all `7,457` canonical preprocessed images, `7,457` source track `.txt` label files, and portable root `opg_manifest.csv` into a single immutable archive, eliminating `60,000`-file Kaggle Dataset upload throttling. | `03_Data_Custody/kaggle_bundle_manifest.json:1-10` |
| `PF21` | `[VERIFIED CUSTODY FACT]` | Canonical image export (`scripts_opg/export_canonical_opg.py`) strictly replicated Phase 1 hygiene: `DS0003` (`230` OPGs) EXIF-stripped + box-safe corner watermark masked; `DS0006` (`170` OPGs) `66.2%` black letterbox border autocropped with tight bounding-box rescaling; `1` RGBA file (`DS0003` `v60.png`) converted to 3-channel RGB; `27` `reviewed_empty` OPGs preserved in Site B (`DS0002`). | `03_Data_Custody/export_summary.json` |
| `PF22` | `[CODE FACT]` | On Windows without Administrator Developer Mode, `os.symlink` in `odunlearn/data.py` raises `WinError 1314`. A non-semantic OS fallback `_link_file(src, dst)` (`os.symlink` -> `os.link` NTFS hardlink -> `shutil.copy2`) was applied in Step 4, yielding **`12 passed in 16.61s`** under `pytest -v tests` and logged formally as `DEV-0001` in `00_Protocol/deviation_log.md`. | `odunlearn/odunlearn/data.py`; `00_Protocol/deviation_log.md` |
| `PF23` | `[VERIFIED CUSTODY FACT]` | License constraints inherited from Phase 1 remain legally binding: `DS0002` (Site B, DENTEX) is `CC-BY-NC-SA-4.0` and `DS0004` (Site D, Hanoi PAI) is `CC-BY-NC-4.0`. Consequently, **no raw images, cropped patches, or qualitative figure panels in a commercial-publisher manuscript (e.g., Elsevier/IEEE) may display `DS0002` or `DS0004` pixels unless license-compatible**; qualitative patient overlays must draw exclusively from `CC-BY-4.0` cohorts (`DS0001` Site A, `DS0003` Site C, `DS0005` Site E, `DS0006` Site F), and trained weights must carry strict `Non-Commercial Research Only` licensing. | `03_Data_Custody/metadata/datasets.csv`; `03_Data_Custody/metadata/licenses/` |
| `PF24` | `[PROTOCOL FACT]` | Phase 1 empirical pathology baselines directly motivate site & class unlearning: pooled `HC01_Caries` suffers severe taxonomic heterogeneity (`DS0001`/`DS0006` focal radiolucency boxes vs `DS0002`/`DS0003`/`DS0005` whole-crown/tooth boxes), and pediatric `Site F` (`DS0006`) exhibited `5.37%` (`0.0537`) `mAP@0.5` in Phase 1 single-dataset evaluation—making **corrective hospital/cohort unlearning (`site-F`, `site-B`)** an authentic clinical ML lifecycle operation rather than a contrived benchmark. | `02_Literature/opg_background_phase1/Phase1_Final_Report.md` |
| `PF25` | `[VERIFIED CUSTODY FACT]` | Git custody verification (`scripts_opg/check_git_custody.py`) enforces `tracked_forbidden_count == 0` across `.gitignore` rules blocking all `.jpg/.png/.tif`, `.pt/.pth/.onnx`, `.pkl`, `.zip`, `data/canonical_opg/`, `odunlearn/data/pooled/`, and `runs/` checkpoints while keeping code, configs, JSON/CSV audits, vector figures, and manuscript sources version-controlled. | `.gitignore`; `scripts_opg/check_git_custody.py` |

---

### 1.3 Research Questions (`RQ1`–`RQ5`) & Three-Pillar Q1 Reviewer Motivation

#### Primary & Extended Research Questions (`Protocol PDF p. 1` + Q1 Extensions)
- **`RQ1` (Site-Level Forgetting Visibility vs `Lethe` Regime — `H1` & `H3`):** Is hospital/site-level forgetting visible directly in dense detection task metrics (`|F_orig - F_gold| > max(2 * sd_gold, 0.02)` on `>= 4/6` OPG cohorts, `H1`), or only in membership inference signals (`Lethe` regime, `arXiv:2608.01094`)? And across site requests, does `EAU` achieve the closest composite distance to gold (`mean(|dF|, |dN|, |dA|)` with `|dR| <= 0.03`, `H3`) at `10x`–`30x` lower wall-clock compute cost than retraining?
- **`RQ2` (Spatially Decoupled Class Removal Under Object Co-Occurrence — `H2` & Superficial `Suppress` Control):** When forgotten and retained pathological structures sit side-by-side in the **same radiograph** (e.g., `69.8%` of `HC01_Caries` training OPGs co-host retained `Periapical`, `Impacted`, `ResidualRoot`, or `Implant` objects), does voting-anchor spatially decoupled distillation remove the forgotten class (`|dFc| <= 0.05`) while achieving the smallest retained-object co-occurrence gap (`|dFr|`) among all baselines (`grad_ascent`, `random_relabel`, `salun`, `scrub`, `eau@no_decouple`), and expose superficial bias surgery (`suppress`) via MIA / KL / relearning?
- **`RQ3` (Style-Marginalised Teacher & Pre-Unlearning BN Alignment — `H3a` & `H3`):** Does a `StyleBank`-marginalised teacher approximate never-seen-site behaviour on forgotten-site radiographs with **zero training** (`probe_style` closer to gold than clean `original` on `>= 4/6` sites, `H3a`), and how do photometric marginalisation (`eau` vs `eau@target_clean`) and pre-unlearning retain BatchNorm recalibration (`bn_recal` vs `eau@no_bnrecal`) interact to erase scanner/domain shortcuts?
- **`RQ4` (Relearning Durability Relative to Gold & Sample Non-Inferiority — `H4` & `H5`):** Under `3` epochs of benign/adversarial fine-tuning on forgotten data (`lr = 1e-4`), does `EAU` recover within `0.05` `mAP50` of the relearned gold model (`d_relearn <= 0.05`, `H4`), how does head/neck projection (`proj_head: false` vs `proj_head: true`) govern feature persistence, and on unstructured `10%` sample requests (`H5` negative control) does `EAU` remain non-inferior to standard `finetune` (`<= 0.03` on `|dF|, |dR|, |dA|`)?
- **`RQ5` (Cross-Architecture, `GS-LoRA` & Non-Dental Natural-Scene Generality — Weeks 8–9 Q1 Extension):** Do `EAU`'s entanglement mechanisms hold unchanged on (a) a second detector architecture (`YOLOv8s` alongside `YOLO11s`), (b) CVPR-2024 detector/vision adapter unlearning (`GS-LoRA`), and (c) a non-dental co-occurring natural-scene benchmark (`PASCAL VOC 2007+2012`)?

#### Three-Pillar Motivation Against Reviewer Skepticism (*"Why Not Just Retrain or Delete Labels?"*)
Q1 medical imaging reviewers routinely challenge machine unlearning papers on practical clinical necessity. Every introduction, rebuttal, and discussion section in this project must anchor motivation in **three concrete, empirically verified pillars** drawn directly from our 6-cohort OPG ecosystem:
1. **Regulatory & License Revocation (`GDPR Art. 17` / Hospital Data-Use Withdrawal):** In multi-hospital consortia, an entire contributing clinic may revoke data-sharing consent or impose incompatible downstream licensing (exemplified in our own corpus by `Site B / DS0002`'s `CC-BY-NC-SA-4.0` share-alike restriction and `Site D / DS0004`'s `CC-BY-NC` clause). Once pooled weights are trained, raw hospital data may no longer be legally accessible or computationally affordable to retrain `N` downstream models from scratch every time a data-sharing agreement changes.
2. **Taxonomy Evolution & Sub-Image Concept Deprecation (`Class Unlearning`):** Clinical deployment pipelines frequently deprecate noisy or non-diagnostic classes (e.g., removing prosthetic/implant hardware `HC05_Implant` from a pathology-only triage model, or excising `HC01_Caries` due to focal-vs-whole-tooth annotation incompatibility across hospitals) **without discarding the valuable co-occurring periapical or impacted-tooth supervision on those exact same `1,549` radiographs**.
3. **Corrective Cohort Unlearning (`Poisoned / Out-of-Distribution Site Removal`):** In Phase 1, pediatric cohort `Site F` (`DS0006`) achieved `5.37%` `mAP@0.5` and introduced extreme `66.2%` black-border framing artifacts, while `Site C` (`DS0003`) carried selective healthy-tooth labels. Rapidly excising a miscalibrated or corrupted hospital cohort (`site-F`, `site-C`) from a deployed pooled detector—without spending `100` full-pool training epochs—is a practical MLOps maintenance requirement.

---

### 1.4 Five Mandatory Rules of Conduct (Non-Negotiable Pre-Registration Law)

Per Supervisor Directive `Msg 1` and Protocol §8 (`PF14`), all contributors and AI agents executing tasks in `E:\OPG_Unlearning\` are bound by five unbreakable rules:

> **RULE 1 — Pre-Execution Configuration Freeze (`study_opg.yaml` Lock):**
> Do **not** edit `odunlearn/configs/study_opg.yaml` after **Gate 1 (`STEP-U14`)** except if ever adding seeds (`seeds: [0, 1, 2]` is already pre-configured). At Gate 1, `study_opg.yaml` is cryptographically hashed (`SHA-256`) in `00_Protocol/gate1_config_freeze.json`. No hyperparameter (`lambda_f`, `lambda_kd`, `lambda_task`, `forget_weight`, `vote_iou`, `proj_from`, `proj_energy`, `epochs`, `lr`) may be tuned on test-split outcomes after Gate 1. Any essential bugfix or additive diagnostic config must run in a separate `.yaml` alongside the frozen `eau` row and be logged in `00_Protocol/deviation_log.md`.

> **RULE 2 — Strict Validation-Only Calibration of `StyleBank` (`Site A val` Lock):**
> Never look at test-split numbers while tuning `EAU` hyperparameters. Calibration of the `unlearn.style` perturbation ranges (`gamma`, `blur`, `noise`, `contrast`) to prevent the toy-smoke `H3a` overshoot (`-0.15`) is permitted **once**, strictly on **Site A `val` (`214` radiographs)** against `seed 0` `original` and `site-A gold` checkpoints (`STEP-U12`), **never** touching `test` (`1,082` OPGs), `external` (`178` OPGs), or Sites `B`–`F` validation splits.

> **RULE 3 — Immutable Run Custody & Zero Cherry-Picking (Negative-Result Honesty):**
> Every run's `results.jsonl`, `.yaml` config hash, and Git commit hash must be archived cleanly in both tracked summaries and the off-Git research store (`compute_ledger.csv` + Tier-3 vault). Pre-registered hypotheses `H1`–`H5` are **scientific tests, not marketing targets**: if `H1` places site metrics in the `Lethe` regime, if `H3a` fails on real scanners, or if `H4` confirms rapid `1`-epoch relearning recovery, that negative/nuanced result **must be reported verbatim**.

> **RULE 4 — Unmodified Mechanical Execution of `stats.py`:**
> Pass/fail (`"supported"` vs `"not supported"`) decisions for `H1`, `H3a`, `H3`, `H2`, `H5`, and `H4` must be generated mechanically by **unmodified** `odunlearn/odunlearn/stats.py:report()` (`util_tol = 0.03`, `class_tol = 0.05`, `relearn_tol = 0.05`), emitting `report/{results_flat.csv, endpoints.csv, hypotheses.json}`. Additional Q1 analyses (`GroupID` `paired_gap_ci`, `Friedman + Nemenyi` in `scripts_opg/run_friedman_nemenyi.py`) **supplement** `stats.py` and never overwrite `hypotheses.json`.

> **RULE 5 — Systematic Literature Completeness Before Any `"First"` Claim or Gate 1 Freeze:**
> No novelty claim (`"first"`) may be written until the Weeks 1–2 systematic search (`STEP-U07`–`STEP-U08`)—explicitly covering `GS-LoRA` (CVPR 2024 COCO detection), `UOD-Bench` (CVPR 2026), `DELETE` (CVPR 2025), `SCU` (AAAI 2026), and `Lethe` (`arXiv:2608.01094`)—is completed and written up prior to Gate 1 (`STEP-U14`).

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
| `DEC-U07` | **Gate 1 `H3a` Outcome Branching (`>= 4/6` Sites Closer to Gold vs Fail)** | **Opt A (`H3a` Supported on `>= 4/6` sites):** Retain style-marginalised teacher (`site_target: style`) for `H3` across full study. **Opt B (`H3a` Fails on `< 4/6` sites):** Per Protocol pp. 2 & 11, **kill the style target before spending GPU time on `H3`** (replace with a non-style proxy or reframe paper as a dense-detector unlearning benchmark + class-entanglement study, reporting `H3a` failure verbatim per `Rule 4`). | Execute mechanical `H3a` check at `GATE1` (`STEP-U14`) with Ms Faiza Feroz co-sign. | Shabah + Ms Faiza Feroz | `GATE1` (`STEP-U14`) | `OPEN` |
| `DEC-U08` | **Durability (`H4`) Head/Feature-Scrubbing Diagnostic (`proj_head: true` / Feature Forget Term)** | **Opt A:** Report only shipped `eau` (`proj_from=11, proj_head=False`). **Opt B:** Keep shipped `eau` untouched (`Rule 1`) AND test the Protocol p. 10 pre-specified diagnostic (`proj_head: true` in `methods.py:320` and/or `proj_from` depth / feature-level forget regulariser) in a separate diagnostic YAML to map the **Utility–Durability Pareto curve** if Seed 0 rebounds rapidly (`> 0.05` above gold at epoch 3). | **Opt B** — run additive diagnostic (`proj_head: true` + `proj_from` sweep) if `STEP-U17` confirms rapid relearning on real OPGs. | Shabah & Anik | `GATE2` (`STEP-U20`) | `OPEN` |
| `DEC-U09` | **Weeks 8–9 SOTA Detector Unlearning Baseline (`GS-LoRA` CVPR'24 + Literature Check)** | **Opt A:** Implement **Group-Sparse LoRA (`GS-LoRA`, Zhao et al., CVPR 2024 — following its published COCO detection class-forgetting formulation)** adapted to YOLO `Conv2d` neck/head modules (`odunlearn/odunlearn/unlearn/gslora.py`) under the exact 5-epoch forget step budget. **Opt B:** Also evaluate any open-source YOLO-compatible baseline surfaced from `UOD-Bench` (CVPR 2026), `DELETE` (CVPR 2025), or `SCU` (AAAI 2026) during `STEP-U07`–`U08`. | **Opt A (`GS-LoRA` detection adapter)** mandatory per Protocol pp. 1, 6, 11; review `UOD-Bench`/`DELETE`/`SCU` in `STEP-U08`. | Shabah | `GATE0` (`STEP-U10`) / `STEP-U21` | `OPEN` |
| `DEC-U10` | **Second Detector Architecture Scope (`yolov8s.pt` in `STEP-U23`)** | **Opt A:** Full `9` requests x `3` seeds on `yolov8s.pt` (`30` gold/original trainings, `~45` GPU hrs). **Opt B:** Representative stratified core matrix (`3` representative requests: `site-A`, `class-HC01_Caries`, `sample-0.1` x `3` seeds = `12` trainings, `~18` GPU hrs) if GPU quota is tight. | Prefer **Opt A** if `STEP-U09` confirms `< 1.5 hr/run`, else **Opt B** (`3` representative request types x `3` seeds = `12` base trainings) co-signed by supervisor at `GATE2`. | Anik & Shabah | `GATE2` (`STEP-U20`) | `OPEN` |
| `DEC-U11` | **Non-Dental Natural-Scene Benchmark Configuration (`PASCAL VOC` in `STEP-U24`)** | **Opt A:** `VOC2007+2012` `5`-class high-co-occurrence subset (`person`, `chair`, `diningtable`, `bottle`, `pottedplant`), `3` seeds, testing `class-person` / `class-bottle` (extreme sub-image co-occurrence!) + synthetic photometric site split + `10%` sample request. **Opt B:** Full `20`-class VOC. | **Opt A (`5`-class high-co-occurrence VOC subset + `3` synthetic camera/style sites, `3` seeds)** — mirrors `5`-class `HC01`–`HC05`, runs in `< 10 GPU hrs`, and isolates co-occurrence entanglement cleanly. | Anik & Shabah | `GATE2` (`STEP-U20`) | `OPEN` |
| `DEC-U12` | **Primary & Backup Q1 Target Journal Selection (+ `GATE2` Framing Branch)** | **Opt A (Medical Imaging Flagship):** *Medical Image Analysis* (Elsevier, Q1, IF ~10.7) -> Backup: *IEEE Transactions on Medical Imaging (TMI)* or *IEEE JBHI*. **Opt B (Core CV/PR Methodological Flagship):** *Pattern Recognition* (Elsevier, Q1, IF ~7.5) -> Backup: *CMIG* or *CBM* (especially if `GATE2` shows `H2` class-entanglement leads over `H3` site-style per Protocol p. 11!). | Select at **`GATE2` (`STEP-U20`)** based on 3-seed `H1`–`H5` results (`Protocol p. 11`: if `H3` unsupported but `H2` supported, lead with class-level entanglement!). | Ms Faiza Feroz, Israt Jahan, Anik & Shabah | `GATE2` (`STEP-U20`) | `OPEN` |
| `DEC-U13` | **Optional Shadow-Model `LiRA` Calibration (`STEP-U25`, `1 Site + 1 Class`)** | **Opt A:** Per Protocol p. 7, train `8`–`16` lightweight `640px` shadow detectors on **one site request (`site-B`) and one class request (`class-HC05_Implant`)** (`~8–12` GPU hrs) to validate that single-reference `gold_cal` (`loss_gold - loss_model`) tracks multi-shadow `LiRA` (`Carlini et al., 2022`). **Opt B:** Skip if compute budget is exhausted and state limitation per Protocol p. 10. | **Opt A (`8`–`16` shadow detectors at `640px` covering `1` site + `1` class request)** if Week 9 GPU budget has `>= 10 hrs` headroom. | Shabah & Anik | `GATE3` (`STEP-U25`) | `OPEN` |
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
├── runs\ & odunlearn\runs\                    # Off-Git Experiment Store (Protocol Rule 3: 100% Git-Ignored; synced to Tier-3 Vault)
│   ├── smoke_t4\                              # STEP-U09 real-data 2-epoch smoke outputs
│   ├── opg_study\                             # Primary 3-seed YOLO11s workdir (study_opg.yaml: ../runs/opg_study):
│   │   │                                      # seed<k>/original/model.pt, seed<k>/<rid>/gold/model.pt (+ train_info.json),
│   │   │                                      # seed<k>/<rid>/<method>/{model.pt, records_*.pkl, result.json},
│   │   │                                      # results.jsonl (402 rows across 3 seeds) & report/{results_flat.csv, endpoints.csv, hypotheses.json}
│   ├── opg_yolov8s\                           # STEP-U23 second-architecture study workdir
│   ├── voc_yolo11s\                           # STEP-U24 non-dental natural-scene generality study workdir
│   └── lira_shadow\                           # STEP-U25 optional 8-16 shadow-model calibration workdir
│
├── 04_Analysis_Figures\                       # Git-Tracked Statistical Reports, Tables & Publication Vector Graphics
│   ├── reports_tracked\                       # Synced text-only copies of report/{results_flat.csv, endpoints.csv, hypotheses.json}
│   ├── figures\                               # FIG-U01..FIG-U08 (.svg, 300+ DPI / vector)
│   └── tables\                                # TAB-U01..TAB-U07 (.csv + .tex + .md) & friedman_nemenyi_report.json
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
| `00_Protocol/` | Supervisor / Both | All scripts & steps | `deviation_log.md`, `gate1_config_freeze.json` (`.pdf` & `.zip` kept local off-Git per `check_git_custody.py`) | Silent edits to PDF/snapshot; undocumented deviations | Metadata Tracked (`.pdf`/`.zip` Off-Git) |
| `01_Project_Management/` | Both Leads | Supervisor & Validator | `.csv` registries, `.md` dashboards & gate review packets | Unverified `PASS` statuses; orphaned IDs | 100% Tracked |
| `02_Literature/opg_background_phase1/` | Frozen Migration | Manuscript §1/§4 | Phase 1 `.csv`, `.md`, `Phase1_Final_Report.md` | Raw PDFs in Git (`*.pdf` ignored except `00_Protocol/`) | Metadata Tracked |
| `02_Literature/unlearning_systematic_search/` | **Shabah** | Both Leads & Supervisors | `search_log.md`, `papers.csv`, `screening.csv`, `summaries/*.md`, `gap_synthesis_matrix.md` | Copyrighted full-text PDFs in Git (`papers/*.pdf` local only) | Metadata & Summaries Tracked |
| `03_Data_Custody/` | **Anik** | `odunlearn`, `scripts_opg` | `classes.csv`, `opg_manifest.csv`, audit `.json`s, `splits/*.csv`, `metadata/` | Any `.jpg/.png` image or `.pt` weight | 100% Tracked |
| `data/` | **Anik** (`export` / `bundle`) | `odunlearn` training/eval | **NONE** | Tracked images, zips, or VOC pixels in Git | **100% Git-Ignored** |
| `odunlearn/configs/` | Both (Frozen at `GATE1`) | `scripts/run_study.py` | `.yaml` study & harmonisation configs | Ad-hoc post-Gate-1 edits without `deviation_log.md` | 100% Tracked |
| `odunlearn/odunlearn/` | Shared (`unlearn/gslora.py`: Shabah) | `pytest`, Kaggle runners | Pure Python modules passing `pytest` (`stats.py` 100% untouched per `Rule 4`) | Hardcoded absolute user paths; broken unit tests | 100% Tracked |
| `odunlearn/tests/` | Both Leads | CI / `validate_eau_repo.py` | Deterministic CPU unit tests (`< 30s` runtime) | Tests requiring `6 GB` real dataset to pass | 100% Tracked |
| `scripts_opg/` | **Anik** (`custody`) / **Shabah** (`stats`) | CLI execution | Standalone reproducible CLI scripts with `--help` | Interactive-only notebooks with hidden state | 100% Tracked |
| `runs/` & `odunlearn/runs/` | Kaggle / Local GPU | `summarise.py`, `scripts_opg` | **NONE in Git** (Protocol Rule 3 off-Git research store: `seed<k>/**/model.pt`, `records_*.pkl`, `results.jsonl`) | Any `.pt`, `.pkl`, or `.jpg` staged in Git | **100% Git-Ignored (Synced to Tier-3 Vault; flat CSV/JSON reports mirrored to `04_Analysis_Figures/reports_tracked/`)** |
| `04_Analysis_Figures/` | **Shabah** & **Anik** | `05_Paper_Writing/` | `reports_tracked/{results_flat.csv, endpoints.csv, hypotheses.json}`, vector `.svg`, `.tex`/`.csv`/`.md` tables | Manual PowerPoint screenshots; `DS0002`/`DS0004` pixels | Vector SVGs, Reports & Tables Tracked |
| `05_Paper_Writing/` | Both Leads + Supervisors | Journal Submission | `.tex`/`.md`, `.bib`, CLAIM-2024 & Repro checklists | Uncited claims; numbers diverging from `endpoints.csv` / `hypotheses.json` | 100% Tracked |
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
[4. Harmonised Pooled Tree (data.py:materialise_pooled) + Dynamic In-Memory Site Masking (masking.REGISTRY)]
        │  (Gate 1 Frozen study_opg.yaml + gate1_config_freeze.json)
        ▼
[5. Masked Base Detector Training (Original + 9 Gold Oracles x 3 Seeds -> seed<k>/.../model.pt + train_info.json)]
        │  (Checkpoint SHA-256 & seconds logged in 01_Project_Management/compute_ledger.csv)
        ▼
[6. Equal-Budget Unlearning Execution (EAU + Baselines + GS-LoRA + Ablations via unlearn/methods.py)]
        │  (5 epochs over forget, BS=8, AdamW 1e-4, frozen BN)
        ▼
[7. Site-Filtered Detection, Gold-Calibrated MIA & 3-Epoch Relearning (evaluate.py, mia.py, relearn.py)]
        │  (Cached records_*.pkl -> deduplicated results.jsonl in off-Git research store)
        ▼
[8. Mechanical Hypothesis Verdict & Endpoint Aggregation (odunlearn/scripts/summarise.py -> report/{results_flat.csv, endpoints.csv, hypotheses.json})]
        │  (+ GroupID paired_gap_ci & scripts_opg/run_friedman_nemenyi.py -> 04_Analysis_Figures/)
        ▼
[9. Automated Publication Tables & Vector Figures (scripts_opg/build_publication_figures.py)]
        │  (04_Analysis_Figures/tables/TAB-U01..U07 & figures/FIG-U01..U08)
        ▼
[10. Claim-by-Claim Manuscript Verification & CLAIM-2024 Audit (05_Paper_Writing/)]
        │
        ▼
[11. Supervisor Gate 5 Sign-Off & Q1 Journal Submission]
```

**Hard Audit Rule:** Any manuscript sentence quoting an `mAP@50`, `A_goldcal`, `tpr@1%`, `KL_forget`, `relearn` trajectory, `p`-value, or `Speedup` ratio that cannot be regenerated automatically from `results.jsonl` -> `04_Analysis_Figures/reports_tracked/{results_flat.csv, endpoints.csv, hypotheses.json}` fails `GATE4` automatically.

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

### 3.2 Mandatory Seed Corpus (`16` Core Methodological Anchors — Protocol p. 1 Priority First)

Per Protocol PDF p. 1 (*"Prior work to read first: GS-LoRA (CVPR 2024, class forgetting on COCO detection), the CVPR 2026 open-vocabulary detector unlearning paper (UOD-Bench), DELETE (CVPR 2025, decoupled distillation), SCU (AAAI 2026) and the Lethe federated medical unlearning benchmark (arXiv 2608.01094)"*), the systematic literature synthesis **must locate, verify, and extract** all `16` anchors below into `summaries/`:

| Seed ID | Method / Paper Anchor | Primary Venue / Domain | Role in `EAU` Paper & Experimental Design |
| :--- | :--- | :--- | :--- |
| `SEED-01` | **Zhao et al. (2024)** — ***GS-LoRA (Group-Sparse LoRA, incl. Class Forgetting on COCO Detection)*** | **CVPR 2024** | **Protocol #1 Priority & Mandatory Weeks 8–9 SOTA baseline (`STEP-U21`–`STEP-U22`)**; verify its published COCO object-detection adapter equations before coding `unlearn/gslora.py`. |
| `SEED-02` | ***UOD-Bench* (2026)** — *Open-Vocabulary / Dense Object Detector Unlearning Benchmark* | **CVPR 2026** | **Protocol #2 Priority (`Rule 5`)**: compare open-vocabulary/regional detector unlearning assumptions against partial-label multi-hospital + sub-image co-occurrence (`UGAP01`, `UGAP03`). |
| `SEED-03` | ***DELETE* (2025)** — *Decoupled Logit Distillation for Class Unlearning* | **CVPR 2025** | **Protocol #3 Priority**: contrast classifier decoupled logit distillation against `EAU`'s anchor-grid voting mask + DFL box preservation + logit `SmoothL1` (`DP1`–`DP3`). |
| `SEED-04` | ***SCU* (2026)** — *Selective / Subspace Concept Unlearning* | **AAAI 2026** | **Protocol #4 Priority**: contrast concept/subspace erasure against `EAU`'s channel-space `RetainProjector` (`eigh` covariance GPM) + `StyleBank`. |
| `SEED-05` | ***Lethe* (`arXiv:2608.01094`, 2026)** — *Federated Medical Unlearning Benchmark* | **arXiv 2026 (Medical)** | **Protocol #5 Priority**: defines the **`Lethe` regime** for `H1` (when site removal is invisible in task mAP and measurable only via MIA) and shows even gold retrained models relearn classes within a few epochs (`H4`, `relearn.py:3`). |
| `SEED-06` | **Kurmanji et al. (2023)** — *SCRUB* | NeurIPS | Shipped baseline `scrub` (`unlearn/methods.py:209`); alternating forget-KL maximisation + retain-KL minimisation; lacks spatial anchor decoupling. |
| `SEED-07` | **Fan et al. (2024)** — *SalUn (Saliency Unlearning)* | ICLR | Shipped baseline `salun` (`unlearn/methods.py:186`); top-`50%` forget-gradient weight saliency mask + random relabeling; toy smoke `dFr = 0.017` vs `0.002` for `EAU`. |
| `SEED-08` | **Thudi et al. / Golatkar / NegGrad+** — *Bounded Gradient Ascent + Retain Descent* | NeurIPS / ICML | Shipped baseline `grad_ascent` (`unlearn/methods.py:164`, `alpha=0.5, ascent_cap=5.0`); image/box ascent expected to collapse co-occurring utility. |
| `SEED-09` | **Bourtoule et al. (2021)** — *SISA Training* | IEEE S&P | Exact sharded unlearning foundation; explain why hospital-sharded SISA destroys cross-site rare-class pooling (`HC05_Implant`) in dense detectors. |
| `SEED-10` | **Golatkar et al. (2020)** — *Eternal Sunshine / Fisher Scrubbing* | CVPR | Hessian/Fisher scrubbing family; prohibitive memory cost across dense multi-scale detection heads. |
| `SEED-11` | **Saha et al. (2021)** — *Gradient Projection Memory (`GPM`)* | ICLR | Theoretical foundation of `EAU`'s channel-space `RetainProjector` (`unlearn/projection.py`): `eigh` covariance basis capturing `>= 95%` retain activation energy. |
| `SEED-12` | **Carlini et al. (2022)** — *Membership Inference Attacks From First Principles (`LiRA`)* | IEEE S&P | Theoretical anchor for single-reference `gold_cal` (`loss_gold - loss_model`), `tpr@1%` / `tpr@5%` reporting, and optional `8–16` shadow-detector `LiRA` (`STEP-U25`). |
| `SEED-13` | **Łucki et al. / Lynch et al. / Tarun et al. (2024)** — *Adversarial Relearning & Unlearning Fragility* | ICML / NeurIPS | Theoretical framing alongside `Lethe` for **`H4` relearning curves** and why head-only forgetting (`proj_head: false` or `suppress`) recovers within `1–3` epochs. |
| `SEED-14` | **Li et al. (2017 / AdaBN)** & **Ioffe & Szegedy (2015)** — *Domain-Specific BatchNorm Statistics* | Pattern Recognition / ICML | Theoretical anchor for pre-unlearning `bn_recalibrate` (`DP4`, `H3`) and why multi-scanner domain signatures leak through running BN moments. |
| `SEED-15` | **Clinical & Radiographic Machine Unlearning (`2023–2026`)** | MedIA / MICCAI / IEEE TMI | Position `EAU` within clinical X-ray, CT/MRI, and hospital cohort unlearning; verify panoramic dental detection unlearning gap (`Rule 5`). |
| `SEED-16` | **Demšar (2006)** — *Statistical Comparisons of Classifiers over Multiple Data Sets* | JMLR | Canonical reference for Weeks 10 `Friedman` omnibus + `Nemenyi` critical-difference (`CD`) post-hoc rank analysis (`Protocol p. 7`). |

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

### 4.5 Partial-Label Site-Masking Mathematics (`REGISTRY` & `_MaskedBCE` in `masking.py`)

Let $\mathcal{C} = \{0, 1, 2, 3, 4\}$ denote the `5` shared harmonised concepts (`HC01`–`HC05`), and let each image $x_i$ originate from site $s_i \in \{A, B, C, D, E, F\}$ with known annotated concept subset $\mathcal{C}_{s_i} \subseteq \mathcal{C}$ defined in `harmonise_opg.yaml` (`site_classes`) and binary indicator vector $m(s_i) \in \{0, 1\}^5$. For a batch of $B$ images evaluated across $M$ spatial anchor locations (e.g., $M = 33{,}600$ at $1280\times 1280$ across strides $\{8, 16, 32\}$), Ultralytics `v8DetectionLoss` produces raw classification logits $Z \in \mathbb{R}^{B \times M \times 5}$ and task-aligned soft target scores $T \in [0, 1]^{B \times M \times 5}$.

Standard `BCEWithLogitsLoss(reduction='none')` penalises every channel $c \in \mathcal{C}$ where $T_{b,a,c} = 0$, falsely teaching the detector that unannotated implants on `Site B` or unannotated caries on `Site D` are negative background. `odunlearn/odunlearn/masking.py:21-92` hooks `v8DetectionLoss.bce` with `_MaskedBCE`:

$$\mathcal{L}_{\text{cls}}^{\text{masked}}(Z, T; m) = \frac{1}{\max\left(\sum_{b,a,c} T_{b,a,c},\; 1\right)} \sum_{b=1}^{B} \sum_{a=1}^{M} \sum_{c=0}^{4} m_{b,c} \cdot \ell_{\text{BCE}}\!\left(Z_{b,a,c},\, T_{b,a,c}\right)$$

where:
1. `_Registry` (`masking.REGISTRY`) is configured in memory with `(site_of, site_classes, nc=5, global_ignore)` (`masking.py:27-36`, indexing both symlink/pooled paths and `os.path.realpath`). During `MaskedDetectionLoss.__call__`, `REGISTRY.mask_for(batch["im_file"], device)` builds the `(B, 1, 5)` mask tensor on the fly (zeroing any `global_ignore` channels as well when `class_gold_mode == "ignore"`) and attaches it to `self.bce.mask` (`masking.py:72-78`)—requiring **zero extra `.npy` mask files on disk**.
2. Bounding-box regression ($\mathcal{L}_{\text{box}}$, CIoU) and Distribution Focal Loss ($\mathcal{L}_{\text{dfl}}$) operate exclusively on positive matched ground-truth anchors (`fg_mask`), which by construction belong only to annotated classes ($m_{b,c} = 1$) and therefore require no modification.
3. On checkpoint save (`train.py:44, 63`), `to_plain(model)` (`masking.py:86-92`) strips the `MaskedDetectionModel` subclass back to stock `ultralytics.nn.tasks.DetectionModel` so saved `model.pt` files load cleanly in stock Ultralytics with zero custom pickle dependencies.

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
   - Gold oracle $f_{\theta_{\text{gold}}}$: trained from $\theta_{\text{init}}$ on $\mathcal{D}_r$, with site $s^*$ validation images also excluded from `gold_val` so gold never model-selects on $s^*$ (`Protocol p. 4`, `runner.py:91-105`).
2. **Class Unlearning (`kind = class`, target $c^* \in \{\text{HC05\_Implant}, \text{HC01\_Caries}\}$):**
   - Forget image set: $\mathcal{D}_f = \{x_i \in \mathcal{D}_{\text{train}} : \exists (b, c) \in B_i \text{ with } c = c^*\}$, partitioned per image into **forgotten boxes** $B_{i,f} = \{(b,c) \in B_i : c = c^*\}$ and **co-occurring retained boxes** $B_{i,r} = \{(b,c) \in B_i : c \neq c^*\}$.
   - Pure retain image set: $\mathcal{D}_r = \{x_i \in \mathcal{D}_{\text{train}} : \nexists (b, c) \in B_i \text{ with } c = c^*\}$.
   - Gold oracle $f_{\theta_{\text{gold}}}$ (`class_gold_mode: negative`, default in `study_opg.yaml:10`): `write_class_removed_labels` (`runner.py:97-104`) strips $B_{i,f}$ boxes across **all** `5,106` training and `1,091` validation images while keeping site masks active (`global_ignore = None`), training channel $c^*$ to predict negative background while keeping every co-occurring lesion $B_{i,r}$ supervised! (Alternative `class_gold_mode: ignore` sets `global_ignore = [c*]`).
3. **Sample Unlearning (`kind = sample`, target fraction $\rho = 0.10$):**
   - Forget set: site-stratified random $10\%$ `GroupID` subset $\mathcal{D}_f \subset \mathcal{D}_{\text{train}}$ ($|\mathcal{D}_f| = 511$ for seed `0`), sampled deterministically per seed (`Protocol p. 4`).
   - Retain set: $\mathcal{D}_r = \mathcal{D}_{\text{train}} \setminus \mathcal{D}_f$ ($|\mathcal{D}_r| = 4,595$).
   - Gold oracle $f_{\theta_{\text{gold}}}$: trained from $\theta_{\text{init}}$ on $\mathcal{D}_r$.

---

### 5.2 Complete Mathematical Formulation of Entanglement-Aware Unlearning (`EAU`)

Given frozen teacher $f_{\text{teach}} \leftarrow \text{copy}(f_{\theta_0})$ in `eval()` mode (`odunlearn/odunlearn/unlearn/methods.py:249-364`), `EAU` produces unlearned parameters $\theta_U$ in **three sequential stages** within the identical 5-epoch forget step budget:

#### Stage I — Pre-Unlearning Cumulative-Average Retain BatchNorm Recalibration (`bn_recal = True`)
Before taking a single gradient step (`unlearn/methods.py:136-151, 306-311`), all `BatchNorm2d` layers reset running statistics and pass up to `max_batches = 200` retain batches through the network under cumulative moving average (`momentum = None`, i.e., exact $1/t$ running mean/variance) before restoring momentum and locking all BN layers back into `eval()` mode (`set_bn_eval`):

$$\mu_{\text{BN}}^{(\ell)} \leftarrow \frac{1}{T_{\text{BN}}} \sum_{t=1}^{T_{\text{BN}}} \widehat{\mu}_t^{(\ell)}(\mathcal{D}_r), \qquad \left(\sigma_{\text{BN}}^{(\ell)}\right)^2 \leftarrow \frac{1}{T_{\text{BN}}} \sum_{t=1}^{T_{\text{BN}}} \left(\widehat{\sigma}_t^{(\ell)}(\mathcal{D}_r)\right)^2$$

*Why Stage I must precede gradient steps (`Design Point 4`, Protocol p. 10):* Re-estimating BN *after* unlearning shifts activation distributions entering the detection head and **undid class forgetting in smoke testing (`Implant` score at voting anchors jumped `0.0004 -> 0.025`)**. Running `bn_recalibrate` *before* step `1` (`bn_recal: true` across `eau` in `study_opg.yaml:50`) anchors head optimization directly to retain statistics.

#### Stage II — Channel-Space Retain-Subspace Gradient Projection (`RetainProjector`, `unlearn/projection.py:15-73`)
For every standard (`groups == 1`) `Conv2d` module $l$ in neck blocks `model.<idx>` with $\text{idx} \ge \text{proj\_from} = 11$ up to (by default **not** including, `proj_head = include_head = False`) the final `Detect` block, forward hooks sample up to `max_pos = 4096` spatial input-channel vectors $X_l \in \mathbb{R}^{N_l \times C_{\text{in},l}}$ per batch across `proj_batches = 16` retain batches and accumulate the symmetric input-channel covariance $C_l = \sum X_l^\top X_l \in \mathbb{R}^{C_{\text{in},l} \times C_{\text{in},l}}$. Eigendecomposition `torch.linalg.eigh(C_l)` sorted in descending eigenvalue order $\lambda_{l,1} \ge \dots \ge \lambda_{l,C_{\text{in},l}} \ge 0$ selects rank $k_l$ capturing $\tau = 0.95$ (`proj_energy = 0.95`) of retain energy while always leaving at least one free direction ($k_l \le C_{\text{in},l} - 1$):

$$k_l = \min\!\left(C_{\text{in},l} - 1,\; \left|\left\{r : \frac{\sum_{j=1}^{r} \lambda_{l,j}}{\sum_{j=1}^{C_{\text{in},l}} \lambda_{l,j}} < 0.95\right\}\right| + 1\right), \qquad U_l \in \mathbb{R}^{C_{\text{in},l} \times k_l}$$

During every unlearning step, permuted weight gradients $G_l \in \mathbb{R}^{C_{\text{out},l} \times k_h \times k_w \times C_{\text{in},l}}$ are projected onto the orthogonal complement along the input-channel axis **prior to `clip_grad_norm_` and `optimizer.step()`** (`projection.py:62-70`; a fast channel-space approximation of `GPM` that deliberately avoids giant spatial-patch Kronecker matrices):

$$G_l^{\perp} \leftarrow G_l - \left(G_l U_l\right) U_l^\top$$

#### Stage III — Entanglement-Decoupled Objective per Unlearning Request Family (`unlearn/methods.py:249-360`)

Let `raw_outputs` (`heads.py:13-36`, version-tolerant across Ultralytics `8.3`/`8.4` `one2many` heads) extract pre-sigmoid class logits $z_\theta(x) \in \mathbb{R}^{B \times M \times 5}$, probabilities $q_\theta(x) = \sigma(z_\theta(x))$, DFL distribution logits $d_\theta(x) \in \mathbb{R}^{B \times M \times 4 \cdot \text{reg\_max}}$, anchor grid centers $a_m$, and strides, with per-entry soft binary cross-entropy $\ell_{\text{bce}}(z, q) = \text{BCEWithLogits}(z, q)$ (`heads.py:90-91`) and 4-side DFL KL divergence $\ell_{\text{DFL}}(d_s, d_t)$ (`heads.py:94-99`).

##### Case A: Class Unlearning (`kind == "class"`, target channel $c^*$) — Spatially Decoupled Voting Targets (`H2`)
1. **Voting Anchor Mask (`Design Point 3`, `heads.py:64-87, 111-126`, `methods.py:256-261`):** `region_masks` partitions anchors into geometric forget-box ($F_m$), retain-box ($R_m$, with `overlap = "retain"` protecting points shared by both a forget and a retain box!), and background ($B_m$). `voting_mask` defines the **voting forget region** $V_m(x) = 1$ iff anchor center $a_m$ lies inside a ground-truth $c^*$ box **OR** the frozen teacher's DFL-decoded box $\hat{b}_{\text{teach}, m}(x)$ overlaps a $c^*$ box at $\text{IoU} \ge 0.30$ (`vote_iou = 0.30`). Voters are excluded from background ($B_m \leftarrow B_m \land \neg V_m$). (In ablation `eau@no_decouple`, $q_{\text{tgt}, :, c^*}$ is collapsed globally across the whole image to $\min(\text{mean}_m q_{\text{teach}, m, c^*}, 0.01)$ with zero box protection, `methods.py:268-272`!)
2. **Teacher Background Mean Target & Soft Target Tensor (`methods.py:262-267`):** At voting points $V_m(x) = 1$, **only** channel $c^*$ is altered to the teacher's **mean** probability over true background anchors on that same image, while non-$c^*$ channels everywhere and retained-object DFL distributions ($R_m$) keep the teacher's exact predictions:
   $$\bar{q}_{\text{bg}, c^*}(x) = \frac{\sum_{m : B_m(x)=1} q_{\text{teach}, m, c^*}(x)}{\max\!\left(\sum_{m} B_m(x),\, 1\right)}, \qquad q_{\text{tgt}, m, c}(x) = \begin{cases} \bar{q}_{\text{bg}, c^*}(x) & \text{if } c = c^* \text{ and } V_m(x) = 1 \\ q_{\text{teach}, m, c}(x) & \text{otherwise} \end{cases}$$
3. **Region-Balanced Soft-BCE + Logit-Space `SmoothL1` + Retained `DFL-KL` (`Design Points 1 & 2`, `methods.py:328-345`):** Letting $\bar{\ell}_m(x) = \frac{1}{5}\sum_{c=0}^{4}\ell_{\text{bce}}(z_{\theta, m, c}(x), q_{\text{tgt}, m, c}(x))$, forget voters ($V_m=1$) and non-voters ($1 - V_m$) are normalised **separately** (`forget_weight` $w_f = 4.0$) and augmented with `SmoothL1` in raw logit space (`logit_weight = 1.0`) so forgotten anchors drop to background rank order:
   $$\mathcal{L}_{\text{forget}}^{\text{cls}}(\theta; x) = \frac{\sum (1 - V_m)\bar{\ell}_m}{\max(\sum(1 - V_m), 1)} + w_f \frac{\sum V_m \bar{\ell}_m}{\sum V_m} + 1.0 \cdot \text{SmoothL1}_{m : V_m=1}\!\left(z_{\theta, m, c^*},\, \operatorname{logit}(\bar{q}_{\text{bg}, c^*})\right) + \frac{\sum R_m \,\ell_{\text{DFL}}(d_\theta, d_{\text{teach}})}{\max(\sum R_m, 1)}$$
4. **Retain-Batch Loss with Per-Image Median Forget Distillation (`Design Point 5`, `methods.py:345-358`):** On paired retain batch $x_r \in \mathcal{D}_r$, `EAU` combines masked task loss $\mathcal{L}_{\text{task}}(x_r)$ with teacher distillation (`bce_soft` + confident `dfl_kl` where $\max_c q_{\text{teach}} > 0.25$), after replacing channel $c^*$'s teacher probabilities with their **per-image spatial median** $\operatorname{median}_m(q_{\text{teach}, m, c^*}(x_r))$—preventing unannotated real instances of $c^*$ on partial-label retain sites (`Site B` for Implant, `Site D` for Caries) from keeping $c^*$ alive!

##### Case B: Site & Sample Unlearning (`kind in {"site", "sample"}`) — Style-Marginalised Teacher (`H3`, `methods.py:274-297`)
On forget batch $x_f \in \mathcal{D}_f$:
- Under **`site_target = "style"` (`EAU` default for BOTH `site` and `sample` requests in `study_opg.yaml:49`, `style_k = 2`):** `StyleBank` (`style.py`, fitted on `style_refs = 128` retain radiographs), draws $K = 2$ stochastic retain-style views $\tilde{x}_{f}^{(1)}, \tilde{x}_{f}^{(2)} \sim \mathcal{T}_{\text{style}}(x_f)$ (random retain histogram luminance/contrast matching, gamma, contrast, Gaussian blur, and sensor noise; geometry untouched so anchors align!). The student on the **clean** image $x_f$ is distilled toward the average of the $K=2$ restyled teacher passes (no labels used on $x_f$):
  $$\bar{q}_{\text{style}}(x_f) = \frac{1}{K} \sum_{k=1}^{K} \sigma\!\left(z_{\text{teach}}(\tilde{x}_f^{(k)})\right), \qquad \bar{d}_{\text{style}}(x_f) = \log\!\left(\frac{1}{K}\sum_{k=1}^{K}\operatorname{softmax}\!\left(d_{\text{teach}}(\tilde{x}_f^{(k)})\right)\right)$$
  $$\mathcal{L}_{\text{forget}}^{\text{site/smp}}(\theta; x_f) = \text{mean}\!\left(\ell_{\text{bce}}(z_\theta(x_f),\, \bar{q}_{\text{style}}(x_f))\right) + \frac{\sum \mathbb{I}[\max_c \bar{q}_{\text{style}} > 0.25]\,\ell_{\text{DFL}}(d_\theta(x_f),\, \bar{d}_{\text{style}}(x_f))}{\sum \mathbb{I}[\max_c \bar{q}_{\text{style}} > 0.25]}$$
- Under **`site_target = "clean"` (`eau@target_clean` control)**: distils unperturbed $z_{\text{teach}}(x_f)$ (control that should not forget scanner style).
- Under **`site_target = "background"` (`eau@target_background` control)**: sets target probabilities everywhere to $10^{-3}$ (over-forgetting control erasing transferable anatomy).
- Every step optimizes $\lambda_f \mathcal{L}_{\text{forget}}(x_f) + \lambda_{\text{kd}} \mathcal{L}_{\text{kd}}(x_r) + \lambda_{\text{task}} \mathcal{L}_{\text{task}}(x_r)$ ($\lambda_f = \lambda_{\text{kd}} = \lambda_{\text{task}} = 1.0$), projects neck gradients via $G_l^{\perp}$ (`RetainProjector`), clips $\|\nabla\|_2 \le 10.0$, and steps `AdamW(lr=1e-4, wd=0)`.

---

### 5.3 The Five Smoke-Discovered Engineering Design Points (Mandatory Paper Table)

Per Protocol pp. 9–10 (`PF11`), naive detector unlearning failed on `4` empirical smoke-test defects plus `1` structural partial-label defect—all five are fixed in shipped `odunlearn` and **must appear as Manuscript Table 2 (`TAB-U02`)**:

| # | Engineering Design Point | Exact Code Location | Naive Detector Failure Mode & Smoke Evidence | Quantitative / Structural Fix in `EAU` |
| :---: | :--- | :--- | :--- | :--- |
| **DP1** | **Region-Balanced Separate Normalisation (`w_f = 4.0`)** | `unlearn/methods.py:329-335` | Forget signal diluted across `~1,300`–`33,600` anchors per image (`Implant AP` stayed unchanged at `0.98` on toy data!). | Normalise forget-voter `bce_soft` over `fmask` (`V_m=1`) **independently** from `(1 - fmask)`, weighted by `forget_weight = 4.0`. |
| **DP2** | **Logit-Space `SmoothL1` Matching (`logit_weight = 1.0`)** | `unlearn/methods.py:336-342` | `AP@50` is **rank-based** (`conf = 0.001`); BCE toward near-zero probability has vanishing sigmoid gradient, so scores fell yet still ranked above background! | Add `smooth_l1_loss(ss[..., c][sel], logit(q_bg))` in raw logit space so forgotten voters rank identically to background. |
| **DP3** | **Dual-Criterion Voting Anchor Mask (`center ∪ IoU >= 0.30`)** | `heads.py:111-126`, `methods.py:259` | Purely geometric center-in-box masking left `14` high-scoring implant anchors **outside** small boxes still predicting the implant! | Define forget voters $V_m$ as anchors with center inside GT box **OR** teacher-decoded box `IoU >= 0.30` with GT forget box. |
| **DP4** | **Pre-Unlearning Cumulative-Average Retain BN Recalibration** | `unlearn/methods.py:136-151, 306-311` | Running `bn_recalibrate` *after* unlearning shifted head input distributions and **undid forgetting** (voting-anchor implant score jumped `0.0004 -> 0.025`!). | Re-estimate BN on retain data (`momentum=None`, `<=200` batches) **before step `1`**, then freeze BN (`set_bn_eval`) during unlearning. |
| **DP5** | **Per-Image Median Forget-Channel Distillation on $\mathcal{D}_r$** | `unlearn/methods.py:349-355` | Retain images from partial-label sites that do not annotate $c^*$ (`Site B` Implant, `Site D` Caries) still contain unlabelled $c^*$ objects where the teacher fires! | On retain batches $x_r$, replace teacher probabilities on channel $c^*$ with their **per-image spatial median** (`Implant AP -> 0.000`, `|dFr| = 0.002` vs `0.017` `SalUn`). |

---

### 5.4 Equal-Budget Fairness Invariants Across All Unlearning Methods

To guarantee Q1 reviewer immunity against *"unfair hyperparameter tuning or extra compute"* critiques (`PF09`), **every iterative unlearning method** (`finetune`, `grad_ascent`, `random_relabel`, `salun`, `scrub`, `eau`, `eau@*`, and `gslora`) enforces six identical invariants:
1. **Identical Step Budget:** `steps = 5 * ceil(|D_f| / 8)` gradient updates (`epochs = 5` passes over `forget`, `batch = 8`). Even `finetune` (which touches only $\mathcal{D}_r$) runs for the exact `steps` count of $\mathcal{D}_f$ (`unlearn/methods.py:159-161`)!
2. **Identical Optimiser & Learning Rate:** `torch.optim.AdamW(lr=1e-4, weight_decay=0.0)` (`unlearn/methods.py:108`).
3. **Identical Gradient Clipping:** `clip_grad_norm_(student.parameters(), 10.0)` every step (`unlearn/methods.py:127`).
4. **Identical BatchNorm Discipline:** `set_bn_eval(student)` active during all gradient updates (only `bn_recal` and `eau` variants with `bn_recal=True` execute the pre-step `<= 200`-batch retain forward pass, included inside `seconds` wall-clock timing).
5. **Identical Augmentation Stream:** Deterministic generator `hflip` (`0.5` horizontal flip) on `(imgsz, imgsz)` tensors (`unlearn/methods.py:110-114`).
6. **Zero Access to Held-Out Splits or Gold Oracles:** Neither `val`, `test`, nor `gold` checkpoints are ever passed into `Ctx` (`runner.py:176-180`).

---

### 5.5 Complete Specification of Shipped Baselines, Ablations & `GS-LoRA` Extension

| Row ID | Category | Exact Mechanism & Hyperparameters (`study_opg.yaml` & `unlearn/methods.py`) | Requests Executed (`runner.py:160-170`) | Primary Hypothesis / Control Role |
| :--- | :--- | :--- | :--- | :--- |
| `original` | Reference | Frozen pooled detector $f_{\theta_0}$ (`0` steps; evaluated & relearned as upper bound). | All `9` | Upper-bound leakage baseline; tests **`H1`** (`|F_orig - F_gold|` on sites). |
| `gold` | Oracle | Retrained from `yolo11s.pt` (`100` ep, `patience=20`) without $\mathcal{D}_f$ (`negative` mode for class). | All `9` | Exact reference oracle (`F_gold, N_gold, R_gold, loss_gold, relearn_gold`). |
| `probe_style` | Zero-Train Probe | Evaluates $f_{\theta_0}$ directly on `StyleBank`-restyled forget images (`0` weight updates). | `6` Site only | Gate-1 **`H3a`** decision rule (`>= 4/6` sites closer to gold than clean `original`). |
| `finetune` | Retain Baseline | Trains on $\mathcal{D}_r$ only (`_MaskedBCE`, `steps = 5 * ceil(|D_f|/8)`). | All `9` | Standard cheap baseline + **`H5` sample negative control** (`eau` within `0.03` of `finetune`). |
| `grad_ascent` | Ascent (`NegGrad+`) | Minimises $\alpha \mathcal{L}(\mathcal{D}_r) - (1-\alpha)\min(\mathcal{L}(\mathcal{D}_f), \text{cap})$ (`alpha=0.5, ascent_cap=5.0`). | All `9` | Classic bounded ascent; expected to damage co-occurring `Fr` (`H2`, `H3`). |
| `random_relabel` | Relabel Baseline | Assigns random wrong classes $c' \neq c^*$ to forget boxes + $\mathcal{D}_r$ task loss. | All `9` | Standard class/sample relabeling comparator (`H2`, `H3`). |
| `salun` | SOTA Vision (`ICLR'24`) | Top `50%` (`saliency_frac=0.5`) $|\nabla_\theta \mathcal{L}(\mathcal{D}_f)|$ parameter mask (`8` batches) + random relabel. | All `9` | Strong weight-saliency baseline without spatial anchor decoupling (`H2`, `H3`). |
| `scrub` | SOTA Vision (`NeurIPS'23`) | Alternates bounded forget max-KL (`kl_cap=2.0`, `max_every=2`, first `50%` steps) with retain min-KL + task. | All `9` | Teacher-student baseline without voting-anchor decoupling (`H2`, `H3`). |
| `bn_recal` | Domain Baseline | Zero gradient steps; runs cumulative-average `bn_recalibrate` (`<= 200` retain batches) only. | All `9` | Cheap site baseline isolating pure BatchNorm statistics (`H3`). |
| `suppress` | Superficial Control | Zero gradient steps; zeroes `last.weight[c*]` and sets `last.bias[c*] = -50.0` in `Detect` (`cv3` & `one2one_cv3`). | `2` Class only | Superficial head surgery control (`Fc = 0`, yet exposed by `MIA` / `KL_forget` / `relearn`). |
| **`eau`** | **Proposed Method** | Full `EAU` (`decouple=True, site_target=style, style_k=2, proj=True, proj_from=11, proj_energy=0.95, bn_recal=True, forget_weight=4.0`). | **All `9`** | **Primary pre-registered method (`H2, H3, H4, H5`).** |
| `eau@no_decouple` | Ablation (`-C1`) | Sets `decouple=False` (collapses $c^*$ globally across whole forget image without box protection). | All `9` (active on Class) | Direct causal ablation of spatial decoupling (`H2`). |
| `eau@target_clean` | Control (`-Style`) | Sets `site_target=clean` (distils unperturbed teacher on $\mathcal{D}_f$; identical to `eau` on Class). | All `9` (active on Site/Sample) | Negative control for style marginalisation (should not forget site). |
| `eau@target_background` | Control (`Over-Forget`) | Sets `site_target=background` (pushes all forget-image anchors to `1e-3`; identical to `eau` on Class). | All `9` (active on Site/Sample) | Over-forgetting control erasing transferable shared pathology. |
| `eau@no_proj` | Ablation (`-C3`) | Sets `proj=False` (disables `RetainProjector` channel-covariance projection). | All `9` | Component ablation quantifying retain-subspace protection (`R`, `Fr`). |
| `eau@no_bnrecal` | Ablation (`-C4/DP4`) | Sets `bn_recal=False` (skips pre-unlearning retain BN recalibration). | All `9` | Component ablation quantifying pre-unlearning BN alignment (`DP4`). |
| **`gslora`** | **Weeks 8–9 SOTA (`CVPR'24`)** | Injects rank-$r$ (`r=8, alpha=16`) Conv-LoRA adapters into YOLO neck/head `Conv2d` modules (`idx >= 11`) with frozen $W_0$ and group-lasso sparsity $\lambda_{\text{gs}} \sum_g \|B_g\|_F$ under the exact `5`-epoch step budget (`odunlearn/odunlearn/unlearn/gslora.py`, following Zhao et al. CVPR'24 COCO detection formulation). | All `9` OPG + VOC | Modern parameter-efficient detector unlearning comparator (`RQ5`, `STEP-U21`–`STEP-U22`). |

*Row-Count Note (`runner.py:160-170`):* On `study_opg.yaml`, `runner.py` writes `15` rows per site request (`6 x 15 = 90`), `15` rows per class request (`2 x 15 = 30`, skipping `probe_style`), and `14` rows on sample (`1 x 14 = 14`, skipping `probe_style` & `suppress`), totaling **exactly `134` rows/seed (`402` rows across `3` seeds)** before adding `27` `gslora` rows (`429` total).

---

### 5.6 Checkpoint Integrity, Deterministic Seeding & Interrupted-Run Recovery Policy

1. **Deterministic Seed Discipline:** Every training (`train.py:36` `seed=seed, deterministic=True`), unlearning (`unlearn/methods.py:110, 382-383`), MIA, bootstrap, and relearning routine seeds Python `random`, `numpy`, and `torch` deterministically across `seeds = [0, 1, 2]`.
2. **Idempotent Checkpoint & JSONL Resume (`odunlearn/odunlearn/runner.py` & `odunlearn/scripts/run_study.py`):**
   - `Study` (`runner.py:3-10, 85-105, 170-172, 228-234`) writes plain Ultralytics checkpoints under `<workdir>/seed<k>/original/model.pt` (`+ train_info.json` with `"seconds"`), `<workdir>/seed<k>/<rid>/gold/model.pt` (`+ train_info.json`), and `<workdir>/seed<k>/<rid>/<method>/{model.pt, records_*.pkl, result.json}`, automatically skipping completed models/methods on resume and deduplicating `(seed, request, method)` rows in `<workdir>/results.jsonl`.
   - `python odunlearn/scripts/summarise.py <workdir>/results.jsonl --out <workdir>/report` invokes **unmodified** `odunlearn.stats.report()` (`Rule 4`) to emit `results_flat.csv`, `endpoints.csv`, and `hypotheses.json` (mirrored to tracked `04_Analysis_Figures/reports_tracked/`).
3. **Corrupted Run Quarantine:** Any run interrupted mid-unlearning before `result.json` is written (or mid-training before `model.pt` + `train_info.json` is written) must have its partial `<workdir>/seed<k>/...` leaf folder deleted before re-running `python odunlearn/scripts/run_study.py <cfg> --requests <rid> --methods <method>`.

---

## 6. Evaluation, Pre-Registered Hypotheses (`H1`–`H5`), Privacy, Durability & Statistical OS

### 6.1 Primary & Secondary Evaluation Metrics (`F, N, R, Fc, Fr, dA, A_goldcal, KL_forget, Speedup`)

All detection metrics are computed by `odunlearn/odunlearn/evaluate.py` (`conf = 0.001`, `NMS IoU = 0.70`, `max_det = 300`, Ultralytics-identical greedy matching across `IoU = 0.50:0.95` via `ap_per_class`) with **strict per-image site-concept prediction filtering** (`d` on image $i$ is restricted to `site_classes[site]`, `evaluate.py:70-73`, preventing unannotated shared concepts on partial-label sites from generating phantom false positives), and flattened into endpoint columns by `odunlearn/odunlearn/stats.py:29-65` (`Protocol PDF p. 7`):

| Symbol (`results_flat.csv` / `results.jsonl`) | Exact Definition in `stats.py` & `Protocol PDF p. 7` | Evaluation Subset & Aggregation | Ideal Target (Distance to Gold) |
| :--- | :--- | :--- | :--- |
| **`F`** (`metrics["forget/all"]["mAP50"]`) | **Site & Sample requests:** `mAP@50` on **forget-set training images (`forget` members)** (`stats.py:4, 41`). | Macro `mAP@50` over present annotated classes on `forget` (`|D_f|`). | **`dF = F - F_gold ≈ 0`** (*never "lower is better"; implants/lesions still transfer across sites!*). |
| **`N`** (`metrics["nonmember/all"]["mAP50"]`) | **Site & Sample requests:** `mAP@50` on **forget-site held-out images (`nonmember` = `val + test` of site $s^*$)** (`stats.py:5, 41`; pure test `test_forget/all` also saved as `TF`). | Macro `mAP@50` on `nonmember`. | **`dN = N - N_gold ≈ 0`** (held-out generalisation parity). |
| **`R`** (`test_retain/all` or `test_retain/retain_cls`) | **Retained utility:** on Site/Sample, `mAP@50` on `test_retain` (`test` images of retained sites); on Class, `mAP@50` of retained classes $c \neq c^*$ across all `1,082` test OPGs (`stats.py:6, 10, 39-41`). | Macro `mAP@50` over retained classes. | **`|dR| = |R - R_gold| <= 0.03`**. |
| **`Fc`** & **`Fr`** (Class Co-Occurrence Endpoints) | **Class requests (`stats.py:8-9, 38-39`):** **`Fc`** = `test_forget/forget_cls` (`AP@50` of forgotten class $c^*$ on held-out test images containing $c^*$, plus `Fc_member = forget/forget_cls`); **`Fr`** = **`forget/retain_cls`** (`mAP@50` of **co-occurring retained classes $c \neq c^*$ on the forget training images**, plus `test_forget/retain_cls` in raw `metrics`). | Sub-image spatial entanglement split (`H2`). | **`|dFc| <= 0.05`** (`Fc -> Fc_gold ≈ 0`) while **`|dFr|` is minimal** (`0` entanglement damage). |
| **`A` (`dA`)** & **`A_goldcal`** | **`A`** = `mia.uncal.auc` (uncalibrated loss MIA ROC AUC, forget members vs non-members; `dA = A - A_gold`); **`A_goldcal`** = `mia.gold_cal.auc` (gold-calibrated loss MIA ROC AUC, `stats.py:44-46`). | Per-image masked loss ROC (`mia.py:18-34`). | **`dA ≈ 0`** and **`A_goldcal ≈ 0.50`** (`tpr@1% ≈ 0.01`, `tpr@5% ≈ 0.05`). |
| **`KL_forget`** (`divergence["forget"]`) | Mean per-anchor Bernoulli KL divergence `KL(p_gold || p_model)` over `div_batches = 50` forget batches (`evaluate.py:148-161`, `runner.py:187-190`; `test_retain` KL also logged). | Functional probability-map closeness to gold. | **`0.000`** (catches score-map distortion missed after NMS). |
| **`d_relearn`** (`relearn[-1] - gold_relearn[-1]`) | Signed difference in `mAP@50` on `test_forget` **after `3` relearning epochs** minus gold's `3`-epoch relearned `mAP@50` (`stats.py:49, 62-63`, `Protocol p. 7`). | `3`-epoch fine-tune on forget (`lr=1e-4`, `max_images=400` eval). | **`d_relearn <= 0.05`** (`0` or below). |
| **`seconds` & `Speedup`** | Wall-clock runtime `seconds` (`results.jsonl`) and ratio $T_{\text{gold}} / T_{\text{method}}$ (`train_info.json["seconds"] / row["seconds"]`). | Same GPU hardware tier (`Tesla T4`). | **`>= 10x`–`30x`** wall-clock speedup over retraining. |

> **Why Reporting Both `0–1` (`AP@50`) and `%` Is Mandatory:** Internally, `odunlearn` (`results.jsonl`, `endpoints.csv`, `util_tol = 0.03`, `class_tol = 0.05`) stores all AP and AUC quantities on `[0, 1]`. In prose and Q1 manuscript tables, report `0–1` (3 decimal places, e.g., `0.642`) alongside `%` (`64.2%`) in executive summaries for clinical readability.

---

### 6.2 Gold-Calibrated Membership Inference (`MIA`), Low-FPR Operating Points & Optional `LiRA`

Standard uncalibrated loss attacks (`score_uncal(x) = -loss(theta_U, x)`) are confounded by intrinsic per-radiograph difficulty, which is why `stats.py` compares `A` directly to `A_gold` (`dA = A - A_gold`) AND computes difficulty-adjusted gold calibration (`Protocol p. 7`, `mia.py:18-34`):

1. **Uncalibrated Gap (`dA`) & Gold-Calibrated Score (`A_goldcal`):**
   $$s_{\text{uncal}}(x) = -\ell(\theta_U, x), \qquad s_{\text{cal}}(x) = \ell(\theta_{\text{gold}}, x) - \ell(\theta_U, x)$$
   where $\ell(\theta, x)$ is the exact masked per-image detection loss (`evaluate.py:77-79`). Under `s_cal`, a model indistinguishable from gold yields `A_goldcal = 0.50`; under-forgetting yields `A_goldcal > 0.50`, whereas **over-forgetting** (`grad_ascent` / `eau@target_background`) drives $\ell(\theta_U, x) \gg \ell(\theta_{\text{gold}}, x)$ and pushes `A_goldcal < 0.50` (making over-unlearned models *easier* for an adversary to detect, `Protocol p. 6`!).
2. **Low-FPR Privacy Operating Points (`Mandatory Q1 Privacy Table Columns`):** Following Carlini et al. (2022) and `Protocol p. 7`, `mia.py:33` records `tpr@1%` and `tpr@5%` for **both** `uncal` and `gold_cal` in `results.jsonl`, and our Q1 tables (`TAB-U03`, `TAB-U06`) report both operating points explicitly (`ideal: 0.01` and `0.05`).
3. **Optional `8–16` Shadow-Detector `LiRA` Extension (`STEP-U25`, `DEC-U13`, `Protocol p. 7`):** Because full multi-shadow `LiRA` across all `9` requests is computationally prohibitive, `Protocol p. 7` specifies running `K ∈ [8, 16]` shadow detectors (`640px` `IN`/`OUT` random subsets) on **one site request (`site-B`) and one class request (`class-HC05_Implant`) only**, correlating parametric `LiRA` log-likelihood ratios against our single-reference `gold_cal` score.

---

### 6.3 Relearning Durability Protocol (`H4`) & Feature-Space Persistence Diagnostics

Even a gold detector retrained from scratch without a class re-acquires it within a few fine-tuning epochs (`Lethe, 2026`, `Protocol p. 7`), so **only the recovery difference relative to gold (`d_relearn`) is scientifically interpretable**. `odunlearn/odunlearn/relearn.py:14-35` and `runner.py:192-220` execute the identical protocol on `[eau, finetune, grad_ascent, scrub, salun, suppress]`, `original`, and `gold`:
- Fine-tune a fresh copy of the model on `forget_loader` (`forget_relevant` boxes: target-class boxes only for class requests, all boxes for site/sample) for $E_{\text{rel}} = 3$ epochs (`AdamW`, `lr = 1e-4`, `batch = 8`, `hflip`, with **BatchNorm stats frozen via `set_bn_eval(m)`** at `relearn.py:27`).
- Evaluate forget `mAP@50` on `test_forget` (capped at `max_images = 400` in `study_opg.yaml:66`) **before epoch 1 and after each epoch**, returning a **`4`-element trajectory `[F_ep0, F_ep1, F_ep2, F_ep3]`** (`relearn.py:24, 34`).
- `stats.py:49, 62-63` extracts `relearn_final = curve[-1]` (`F_ep3`) and computes signed gap to gold:
  $$d_{\text{relearn}}(\theta_U, \theta_{\text{gold}}) = F_{\text{ep3}}(\theta_U) - F_{\text{ep3}}(\theta_{\text{gold}})$$
- **Scientific Interpretation (`PF13`, `Protocol p. 10` & `Rule 4`):** On toy smoke data, `EAU`'s forgotten implant class recovered to `0.99` AP after `1` epoch vs `0.74` for gold because `proj_head: false` (`include_head = False`) concentrates forgetting in the head while neck/backbone features stay intact. If real OPGs exhibit the same rapid rebound (`STEP-U17`), we report `H4` transparently (`do not claim durable erasure`, `Protocol p. 2`) AND test the Protocol p. 10 diagnostic (`proj_head: true` in `methods.py:320` and feature-level scrubbing, `DEC-U08`) to chart the **Utility–Durability Pareto curve (`FIG-U05`)**.

---

### 6.4 Mechanical Hypothesis Decision Table (`H1, H3a, H3, H2, H5, H4` in `stats.py`)

Per **Rule 4** and `Protocol PDF p. 2`, `odunlearn/odunlearn/stats.py:hypotheses()` (`lines 91-157`) evaluates six fixed decision rules mechanically (`util_tol = 0.03`, `class_tol = 0.05`, `relearn_tol = 0.05`):

| ID | Pre-Registered Claim (`Protocol p. 2`) | Exact Mechanical Decision Rule in `odunlearn/odunlearn/stats.py` | Pre-Registered Contingency If Unsupported (`Protocol pp. 2, 11`) |
| :--- | :--- | :--- | :--- |
| **`H1`** | **Site forgetting is measurable in task metrics.** | On `site` requests, `mean_seed(|F_orig - F_gold|) > max(2 * sd_seed(F_gold), 0.02)` on **at least `4` of `6` sites** (`ceil(2*6/3)`). | Site analysis leans on membership inference (`MIA AUC` / `A_goldcal`); explicitly report we are in the **`Lethe` regime (`arXiv:2608.01094`)**. |
| **`H3a`** | **Style-marginalised teacher predicts gold (`Gate 1` zero-training check).** | On `site` requests, `mean_seed(|dF(probe_style)|) < mean_seed(|dF(original)|)` on **at least `4` of `6` sites** (`0` training steps). | **Kill the `style` target before spending GPU time on `H3`** (`replace with non-style proxy or reframe as detector-unlearning benchmark`, `Protocol pp. 2, 11`). |
| **`H3`** | **`EAU` is closest to gold on site requests.** | On **at least `4` of `6` sites**, `EAU` achieves the strictly lowest mean composite gap `score = mean(|dF|, |dN|, |dA|)` among `BASELINES` **and** `mean_seed(|dR(eau)|) <= 0.03`. | Paper becomes a **multi-institutional detector unlearning benchmark + negative site result** (leading with class entanglement if `H2` holds, `Protocol p. 11`). |
| **`H2`** | **Spatial decoupling protects co-occurring retained objects.** | For **every** class request (`2/2`: `HC05_Implant` & `HC01_Caries`), `EAU` has strictly lower `mean_seed(|dFr|)` than `[grad_ascent, random_relabel, salun, scrub]` **and** `mean_seed(|dFc(eau)|) <= 0.05`. | Drop the spatial-entanglement advantage claim; report verbatim as a negative result (`Rule 4`). |
| **`H5`** | **Sample-level negative control (no advantage claimed, non-inferiority).** | On `sample-0.1`, `EAU` is **never worse than `finetune` by more than `0.03`** on any primary absolute gap (`|dF(eau)| - |dF(finetune)| <= 0.03`, same for `|dR|` and `|dA|`). | Flag an `EAU` method defect on unstructured sample removal and diagnose which term (`style` vs `proj` vs `bn_recal`) caused regression. |
| **`H4`** | **Forgetting is durable under `3`-epoch relearning.** | Across relearned requests, `mean(d_relearn(eau)) <= 0.05` (where `d_relearn = relearn_ep3(eau) - relearn_ep3(gold)`). | **Report fragility transparently; do NOT claim durable erasure**, and present `STEP-U17` `proj_head: true` / depth Pareto analysis (`Protocol pp. 2, 10`). |

*Note on `Suppress` (`bias = -50.0`):* While `H5` in `stats.py` is the sample-level non-inferiority negative control above, `suppress` (`methods.py:233`, class requests) serves as our **superficial head-surgery baseline** (`Protocol p. 6`), demonstrating why `Fc = 0` alone is invalid when `MIA` / `KL_forget` / `1`-epoch relearning fail.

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
   - Implement `odunlearn/odunlearn/unlearn/gslora.py` following Zhao et al.'s published **COCO object-detection class-forgetting** adapter formulation (`Protocol p. 1`), wrapping `Conv2d` layers in neck/head (`idx >= 11`) with low-rank adapters $\Delta W_g = \frac{\alpha}{r} B_g A_g$ ($r = 8, \alpha = 16$), freezing base weights $W_0$, and optimising forget divergence + retain loss + group-sparse penalty $\lambda_{\text{gs}} \sum_g \|B_g\|_F$ under the **exact same `5`-epoch step budget, `BS=8`, and `AdamW`**.
   - Answers reviewer question: *"How does full-parameter projected unlearning (`EAU`) compare against CVPR-2024 group-sparse LoRA detector unlearning?"*
2. **Addition 2 — Second Detector Architecture (`YOLOv8s`; `STEP-U23`):**
   - Repeat OPG benchmark with `study.weights: yolov8s.pt` (`C2f` CSP blocks instead of `YOLO11s`'s `C3k2` + `C2PSA` attention neck) using identical `study_opg_yolov8s.yaml`.
   - Proves `EAU` (`raw_outputs`, `voting_mask`, `StyleBank`, `RetainProjector`, `_MaskedBCE`) is **architecture-agnostic across anchor-free multi-scale FPN/PAN detectors**.
3. **Addition 3 — Non-Dental Natural-Scene Co-Occurrence Benchmark (`PASCAL VOC 2007+2012`; `STEP-U24`):**
   - Construct deterministic `5`-class high-co-occurrence benchmark (`person, chair, diningtable, bottle, pottedplant` — indoor scenes where `person` co-occurs with `chair/bottle/diningtable` in `> 65%` of images!) plus `3` synthetic acquisition/photometric "sites" (clean digital, warm low-light gamma/noise, cool compressed contrast) with realistic partial-label masks (`configs/study_voc.yaml`).
   - Run `3` seeds across `site`, `class-person` / `class-bottle`, and `sample-0.1` requests (`< 10 GPU hrs` total at `640px`).
   - Eliminates the #1 CV/PR rejection reason (*"Method only tested on dental X-rays"*).
4. **Addition 4 — Shadow-Model `LiRA` Calibration Check (`STEP-U25`, `1 Site + 1 Class` per `Protocol p. 7`):**
   - Train `8–16` `640px` shadow detectors on **one site (`site-B`) and one class (`class-HC05_Implant`) request** (`runs/lira_shadow/`) and compare per-image Gaussian `LiRA` scores against single-reference `gold_cal` loss difference (`mia.py`).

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
| **`R3`** | **Multi-Seed Gold-Backed Execution** | All `402` primary `results.jsonl` rows (`134/seed x 3 seeds`) trace to logged checkpoint `SHA-256`s in `compute_ledger.csv` with zero manual edits and unmodified `stats.py` outputs (`results_flat.csv`, `endpoints.csv`, `hypotheses.json` per `Rule 4`). | `GATE2` (`STEP-U20`) & `GATE3` (`STEP-U25`) |
| **`R4`** | **Clean-Room End-to-End Regeneration** | Fresh virtual environment regenerates every manuscript table (`TAB-U01`–`TAB-U07`), vector figure (`FIG-U01`–`FIG-U08` `.svg`), `reports_tracked/{results_flat.csv, endpoints.csv, hypotheses.json}`, and `friedman_nemenyi_report.json` in `< 2 minutes` with `0` discrepancies. | `GATE4` (`STEP-U28`) |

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
| `STEP-U25` Optional `8–16` Shadow `LiRA` (`1` site + `1` class at `640px`) | `8`–`16` fast runs | `6.0`–`11.0` GPU hrs (`640px`) | `6.0`–`11.0` GPU hrs | Shabah | Week 9 |
| **TOTAL PROJECT COMPUTE** | **Full Q1 Suite** | **`~87`–`148` GPU hrs** | **`~48`–`74` GPU hrs** | **Well inside `360` GPU-hr 6-week dual-Kaggle quota!** | **Weeks 2–9** |

---

### 8.2 Kaggle 12-Hour Session Handoff, Bundle Mounting & `results.jsonl` Sync Protocol

1. **Private Kaggle Dataset Setup & Symlink Bridge (`One-Time Upload`):** Anik uploads `data/odunlearn_opg_canonical_7457.zip` (`6.014 GB`, `SHA-256: caf2f463...`) as a **Private Kaggle Dataset** (`opg-canonical-7457`) shared solely with collaborator Shabah (`PF23` non-public raw data protection). Because frozen `study_opg.yaml` (`Rule 1`) references `manifest: ../data/opg_manifest.csv` and `workdir: ../runs/opg_study` relative to `odunlearn/configs/`, every Kaggle notebook symlinks `/kaggle/input/opg-canonical-7457/opg_manifest.csv` and `canonical_opg` into `OPG_Unlearning/odunlearn/data/` so `run_study.py` resolves all `7,457` images without modifying a single byte of `study_opg.yaml`.
2. **Session Batch Sizing:** Never schedule more than **`3`–`4` `1280px` gold trainings per Kaggle notebook run** (`~6–8 hours`, safely under Kaggle's `12-hour` hard timeout).
3. **Checkpoint Persistence & SHA-256 Handoff:** At the end of each Kaggle session:
   - Export `<workdir>/seed<k>/original/model.pt`, `<workdir>/seed<k>/<rid>/gold/model.pt` (`+ train_info.json` recording `"seconds"`, `~19 MB` per `YOLO11s` checkpoint; `30` models = `~570 MB` total!), and `<workdir>/results.jsonl`.
   - Verify `SHA-256` of downloaded `model.pt` checkpoints locally in the off-Git research store (`odunlearn/runs/opg_study/`), append session metrics to `01_Project_Management/compute_ledger.csv`, and mirror text outputs (`results_flat.csv, endpoints.csv, hypotheses.json`) generated by `scripts/summarise.py` into tracked `04_Analysis_Figures/reports_tracked/`.

---

### 8.3 Three-Tier Storage Architecture & Backup Cadence

- **Tier 1 (Git-Tracked Source, Reports & Scientific Ledger — `< 50 MB`):** `E:\OPG_Unlearning\` Git repo (`code`, `configs`, `00_Protocol` logs, `01_Project_Management`, `02_Literature` metadata/summaries, `03_Data_Custody` CSV/JSONs, `04_Analysis_Figures/reports_tracked/`, `tables/`, vector `.svg` `figures/`, `05_Paper_Writing`). Committed after every completed `STEP-Uxx` with `tracked_forbidden_count == 0`.
- **Tier 2 (Local Heavy Off-Git Research Store — `~15–20 GB`, Protocol Rule 3):** `E:\OPG_Unlearning\data\canonical_opg\` (`6.01 GB`), `odunlearn_opg_canonical_7457.zip` (`6.01 GB`), `odunlearn/runs/` & `runs/` (`results.jsonl`, `seed<k>/**/model.pt` `~1.2 GB`, `records_*.pkl`, and print `.pdf` figure exports).
- **Tier 3 (Off-Machine Redundant Backup — Private Cloud / Private Kaggle Dataset Artifact):** Weekly private backup of `results.jsonl`, configs, Git commit hashes, and `seed<k>/**/model.pt` (`~1.2 GB`) to institutional Google Drive + private Kaggle Dataset `eau-checkpoints-v1` (`Protocol Rule 3`) so hardware failure on `E:\` never forces `100`-hour GPU retraining!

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
| **`GATE1`** | **Style Calibration, `H3a` Probe & Pre-Registration Config Freeze Gate** (`End of Stage S03 / STEP-U14`, Week 4) | `Stage S04` (`STEP-U15`–`U16` Full Seed 0 Study) | 1. Seed `0` `original` + `6` site golds (`A..F`) trained (`seed0/.../model.pt` + `train_info.json`) & SHA-256 verified.<br>2. `StyleBank` calibrated **strictly on Site A `val` (`214` OPGs)** (`Rule 2`, `DEC-U06` `LOCKED`).<br>3. Zero-training 6-site `probe_style` (`H3a`: `>= 4/6` sites closer to gold) evaluated & `DEC-U07` branch co-signed (`kill style target or reframe if H3a fails`, `Protocol pp. 2, 11`).<br>4. **`study_opg.yaml` cryptographically frozen (`Rule 1`)** in `00_Protocol/gate1_config_freeze.json`. | **Ms Faiza Feroz (Mandatory Co-Sign)** |
| **`GATE2`** | **3-Seed Primary OPG Completion, `H1`–`H5` Mechanical Audit & Venue Framing Lock** (`End of Stage S05 / STEP-U20`, Week 7) | `Stage S06` (`STEP-U21` Weeks 8–9 Generality Suite) | 1. All `30` `YOLO11s` base/gold models + all `402` 3-seed rows (`134/seed`) complete (`0` NaN/missing primary cells).<br>2. Unmodified `scripts/summarise.py` (`stats.py`, `Rule 4`) emits `results_flat.csv, endpoints.csv, hypotheses.json` (`H1, H3a, H3, H2, H5, H4` verdicts; if `H3` unsupported & `H2` supported, lead with class entanglement per `Protocol p. 11`).<br>3. `DEC-U08` (`H4` `proj_head: true` diagnostic), `DEC-U10` (`YOLOv8s` scope), `DEC-U11` (`VOC` config), and `DEC-U12` (Target Q1 Journal) `LOCKED`. | Ms Faiza Feroz, Israt Jahan, Anik & Shabah |
| **`GATE3`** | **Generality & Extended SOTA Completion Gate** (`End of Stage S06 / STEP-U25`, Week 9) | `Stage S07` (`STEP-U26` Final Stats & Manuscript) | 1. `GS-LoRA` (`unlearn/gslora.py`) unit-tested (`pytest`) and evaluated across 3-seed OPG (`27` rows).<br>2. `YOLOv8s` second-architecture study & `PASCAL VOC` co-occurrence benchmark complete (`results.jsonl` + `report/` verified).<br>3. Optional shadow `LiRA` (`1` site + `1` class request, `DEC-U13`) completed or formally dispositioned. | Anik & Shabah |
| **`GATE4`** | **Clean-Room Reproducibility (`R4`), Statistical & License Audit Gate** (`STEP-U28`, Week 11) | `STEP-U30` Final Submission | 1. Clean-room regeneration of all `TAB-U01`–`U07`, vector `FIG-U01`–`U08` (`.svg`), and `reports_tracked/` succeeds with `0` numerical discrepancies.<br>2. `FIG-U06` verified `100%` free of `DS0002`/`DS0004` pixels (`DEC-U16`).<br>3. `tracked_forbidden_count == 0` verified; CLAIM-2024 & Repro checklists `100%` populated. | Both Leads |
| **`GATE5`** | **Supervisor Defense & Q1 Journal Submission Gate** (`STEP-U30`, Week 12) | Manuscript Submission & Archive Tag `v1.0.0-q1-submission` | 1. Full manuscript, supplement, cover letter, `CRediT` (`DEC-U15`), and data/code availability statements approved in writing by **Ms Faiza Feroz & Israt Jahan**.<br>2. Zero discrepancies between prose numbers and `endpoints.csv` / `hypotheses.json` / `friedman_nemenyi_report.json`. | **Ms Faiza Feroz & Israt Jahan** |

---

### 9.2 Fifteen-Item Technical & Scientific Risk Register (`RISK-U01`–`RISK-U15`)

Tracked live in [`01_Project_Management/risk_register.csv`](file:///E:/OPG_Unlearning/01_Project_Management/risk_register.csv):

| Risk ID | Risk Category & Description | Likelihood | Impact | Pre-Built Mitigation & Early Trigger | Fallback / Recovery Action |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `RISK-U01` | **FP32 (`amp=False`) VRAM OOM or `>3 hr` runtime at `1280px` on `16 GB` T4** | Medium | High | Test in `STEP-U09` (`2`-epoch T4 smoke) before any full training starts. | Lock `amp=True` uniformly for all `original` + `gold` runs (`DEC-U02`, `DEV-0002`) or `batch=4` with LR linear scaling. |
| `RISK-U02` | **`StyleBank` Overshoot on Real Clinical Scanners (`H3a` `dF << -0.03`)** | Medium | Medium | Toy smoke flagged `-0.15` overshoot (`PF13`). Calibrate perturbation bounds strictly on **Site A `val` (`214` OPGs)** in `STEP-U12` (`Rule 2`). | Narrow `gamma`/`blur`/`noise` intervals so `probe_style` stays conservative; compare against `eau@target_clean`. |
| `RISK-U03` | **`H3a` Null Result on Real OPGs (`< 4/6` Sites Closer to Gold)** | Medium | Low (Scientific!) | Gate-1 zero-training `probe_style` check (`STEP-U13`) before spending GPU hours on `H3`. | Per Protocol pp. 2 & 11, kill `style` target before `H3` or reframe as detector unlearning benchmark + class-entanglement study (`Rule 4`). |
| `RISK-U04` | **Rapid 1-Epoch Relearning (`H4` Fragility) Due to Intact Head/Backbone Features** | High | Medium | Anticipated in Protocol p. 10 (`PF13`) because `proj_head: false` (`include_head=False`) leaves features recoverable. | Report `H4` fragility verbatim (`do not claim durable erasure`, `Rule 4`) and run `DEC-U08` (`STEP-U17`: built-in `proj_head: true` + `proj_from` sweep) to map the **Utility–Durability Pareto curve**. |
| `RISK-U05` | **Majority-Cohort Removal Breakdown on `site-D` (`|D_f|=2,707 > |D_r|=2,399`)** | Medium | Medium | `site-D` removes `53.0%` of training images (`PF16`), testing extreme regime where approximate unlearning assumptions strain. | Analyze `site-D` both inside `4/6`-site `H3` rule and in stratified small/medium-site (`A,B,C,E,F`) vs majority-site (`D`) sub-analysis (`TAB-U04`). |
| `RISK-U06` | **Small Test Denominator Variance (`Site F = 24`, `Site C = 33`, `HC05 = 47`)** | High | Medium | Single-site test sets have wide marginal CIs. | Use `paired_gap_ci` (`GroupID`-paired bootstrap cancelling image difficulty) + `Friedman + Nemenyi` rank aggregation (`Protocol p. 7`). |
| `RISK-U07` | **Kaggle `12-Hour` Kernel Timeout Mid-Training** | Medium | Low | Cap every Kaggle notebook batch at `<= 3–4` models (`~6–8 hrs`); `train.py` auto-skips existing `seed<k>/.../model.pt`. | Export completed `model.pt` + `train_info.json` weights, delete partial incomplete leaf folder, and resume remaining requests cleanly. |
| `RISK-U08` | **Silent `results.jsonl` Duplicate or Out-of-Sync Merge Across Dual Accounts** | Medium | High | Anik (`Seed 1`) and Shabah (`Seed 2`) run on separate Kaggle accounts. | Partition work strictly by **disjoint `seed`**, deduplicate `(seed, request, method)` keys (`402` total 3-seed rows), and verify checkpoint `SHA-256`s. |
| `RISK-U09` | **Partial-Label False-Negative Leakage on `PASCAL VOC` or `GS-LoRA`** | Low | High | Custom baseline (`unlearn/gslora.py`) or `VOC` config might bypass `_MaskedBCE`. | Enforce `test_gslora.py` unit test verifying `masking.REGISTRY` active and zero gradient on masked channels (`STEP-U21`). |
| `RISK-U10` | **Commercial Publisher Copyright Violation via `DS0002` / `DS0004` Figure Pixels** | Low | Critical | `DS0002` (`CC-BY-NC-SA`) & `DS0004` (`CC-BY-NC`) forbid commercial sublicensing (`PF23`). | `DEC-U16` hardcodes whitelist `{DS0001, DS0003, DS0005, DS0006}` in `build_publication_figures.py` (`GATE4` check). |
| `RISK-U11` | **Accidental Git Commit of `.pt`, `.pkl`, `.jpg`, `.pdf`, `.zip`, or `runs/` Artifacts** | Low | High | Large binaries bloat Git history and risk raw patient radiograph exposure. | `.gitignore` + mandatory `scripts_opg/check_git_custody.py` execution at every step close (`tracked_forbidden_count == 0`). |
| `RISK-U12` | **Accidental Modification of Frozen Phase 1 Workspace (`e:\Thesis Phase 1\`)** | Low | Critical | IDE workspace points to `e:\Thesis Phase 1\`. | Dual-Workspace Isolation Law (`§2.4`): scripts assert `OPG_Unlearning` root; check `git -C "e:\Thesis Phase 1" status -s` at step close. |
| `RISK-U13` | **Ultralytics Version Drift Across Local `.venv` and Kaggle Kernels** | Medium | High | Newer Ultralytics versions alter `v8DetectionLoss` or `C3k2` module attribute names (`cv2`/`cv3`/`dfl`). | Pin **`ultralytics==8.4.216`** identically in every Kaggle setup cell (`pip install ultralytics==8.4.216`) matching Step 4 `.venv`! |
| `RISK-U14` | **Streisand Over-Unlearning on `GradAscent` / `SCRUB` Causing `NaN` Losses** | Low | Low | Unbounded ascent explodes detector logits. | Already mitigated in `unlearn/methods.py` via `ascent_cap = 5.0`, `kl_cap = 2.0`, and `clip_grad_norm_(10.0)`. |
| `RISK-U15` | **Reviewer Critique That `gold_cal` MIA Uses Only `1` Reference Gold Model** | Medium | Medium | Privacy specialists often ask how `1`-gold loss calibration relates to `N`-shadow `LiRA`. | Execute `STEP-U25` (`8–16` shadow models at `640px` on `1` site + `1` class request per `Protocol p. 7`) + report `tpr@1%` & `tpr@5%` everywhere. |

---

### 9.3 Pre-Registered Gate Failure & Hypothesis Outcome Playbooks (`Protocol PDF pp. 2, 10–11`)

1. **Playbook A — If `GATE0` T4 Smoke Shows `1280px` FP32 (`amp=False`) Exceeds `16 GB` VRAM or `2.5 hrs/model`:**
   - Do **not** drop image resolution to `640px` first; test `amp=True` (`FP16` mixed precision) on the exact `2`-epoch real-OPG smoke (`STEP-U09`). If `amp=True` cuts runtime by `~45%` and VRAM to `< 9 GB` with clean convergence, lock `DEC-U02 = Opt B (amp=True)` across **all** `original` and `gold` models before `STEP-U11` and record `DEV-0002` in `00_Protocol/deviation_log.md`.
2. **Playbook B — If `H1` Is Unsupported (`< 4/6` Sites Differ in Task `mAP50`) OR `GATE1` (`H3a` `probe_style`) Fails (`< 4/6` Sites Closer to Gold):**
   - **If `H1` fails:** Per Protocol p. 2, explicitly report that multi-site dental detectors operate in the **`Lethe` regime (`arXiv:2608.01094`)** where site memorisation manifests primarily in membership inference (`A`, `A_goldcal`, `tpr@1%`) rather than task `mAP50`.
   - **If `GATE1` (`H3a`) fails even after Site-A-val calibration (`Rule 2`):** **Never** peek at or tune on Sites `B`–`F`. Per Protocol pp. 2 & 11, co-decide with Ms Faiza Feroz at `GATE1` (`DEC-U07`) to **kill the `style` target before spending GPU time on `H3`** (replacing with a non-style proxy logged in `deviation_log.md`, or reframing the study as a comprehensive multi-institutional detector unlearning benchmark + class-entanglement paper).
3. **Playbook C — If `GATE2` Shows `H3` Unsupported on Sites While `H2` Spatial Decoupling Is Supported (`Protocol p. 11`):**
   - Lead the Q1 manuscript narrative with **class-level sub-image spatial entanglement (`H2`: `Fc` vs `Fr` across OPG + `PASCAL VOC` + `YOLOv8s` + `GS-LoRA`)** while presenting the `6`-cohort clinical site experiments transparently as a rigorous benchmark + negative result (`Rule 4`).
4. **Playbook D — If `STEP-U17` / `GATE2` Shows `EAU` Fails `H4` (`mean d_relearn > 0.05`) Due to 1-Epoch Recovery (`Protocol p. 10`):**
   - Report `H4: not supported` verbatim in `TAB-U05` (`Rule 4`) and **never claim durable erasure**. Run the Protocol p. 10 diagnostic in `STEP-U17` (`DEC-U08`: setting built-in `proj_head: true` in `methods.py:320` and/or a feature-level forget term across `proj_from` depths in a separate diagnostic YAML) to map the fundamental **Utility (`R`) vs Relearning Durability (`d_relearn`) Pareto curve (`FIG-U05`)**.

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
- **`TU08` — Interrupted Kaggle Run Quarantine & Resume Note:** Documents deleted partial `model.pt`/`records_*.pkl` paths, verified intact lines in `results.jsonl`, and resumed `odunlearn/scripts/run_study.py` invocation.
- **`TU09` — `GS-LoRA` Adapter Parity Specification (`01_Project_Management/reviews/STEP_U21_gslora_spec.md`):** Maps Zhao et al. (CVPR 2024) equations to `YOLO11s` `model.11..22` `Conv2d` modules, parameter count (`trainable %`), group-lasso $\lambda_{\text{gs}}$, and equal-step-budget proof.
- **`TU10` — `PASCAL VOC` Co-Occurrence & Synthetic Site Manifest (`03_Data_Custody/voc_manifest_audit.json`):** Records `5` VOC classes, co-occurrence matrix (`%` images with `>=2` classes), `3` synthetic domain transforms, masks, and split counts.
- **`TU11` — Shadow `LiRA` Calibration Report (`04_Analysis_Figures/reports_tracked/lira_vs_goldcal_summary.json`):** Logs `N_shadows` (`8–16` on `1` site + `1` class request per `Protocol p. 7`), per-image Gaussian `LiRA` AUC, `tpr@1%`, and Spearman $\rho$ / Pearson $r$ vs `gold_cal`.
- **`TU12` — Non-Parametric Statistical Report (`04_Analysis_Figures/tables/friedman_nemenyi_report.json`):** Stores $N_{\text{blk}}$, $k$, mean ranks $R_j$, $\chi_F^2$, Iman–Davenport $F_F$, $p$-value, $\text{CD}_{0.05}$, and Holm-adjusted pairwise Wilcoxon table.
- **`TU13` — Qualitative Radiograph License Verification Manifest (`04_Analysis_Figures/figures/figure_license_audit.json`):** Lists every `ImageID`, `DatasetID`, `Site`, and `License` (`CC-BY-4.0` asserted) rendered in `FIG-U01` and `FIG-U06`.
- **`TU14` — Claim-to-Artifact Traceability Matrix (`05_Paper_Writing/checklists/claim_traceability.csv`):** Maps every numerical claim in Abstract, Intro, Results, and Conclusion to `ArtifactFile` (`endpoints.csv` / `hypotheses.json` / `TAB-Uxx`), `Key`, `ScriptGenerator`, and `VerifiedValue`.
- **`TU15` — CLAIM-2024 Medical Imaging Checklist (`05_Paper_Writing/checklists/CLAIM_2024_checklist.md`)**: Complete 42-item radiology AI reporting table.
- **`TU16` — NeurIPS / CVPR Reproducibility Checklist (`05_Paper_Writing/checklists/ML_repro_checklist.md`)**: Complete compute, seed, error-bar, asset-license, and code-release audit.
- **`TU17` — Supervisor Weekly Sync Brief (`01_Project_Management/reviews/weekly_sync_Wxx.md`)**: Concise 1-page progress, GPU hours burned, `H1`–`H5` telemetry, and decisions needing Ms Faiza Feroz / Israt Jahan sign-off.
- **`TU18` — Clean-Room Reproduction Script (`scripts_opg/reproduce_tables_and_figures.ps1` / `.sh`)**: Single command regenerating `reports_tracked/{results_flat.csv, endpoints.csv, hypotheses.json}`, `friedman_nemenyi_report.json`, `TAB-U01`–`U07`, and vector `FIG-U01`–`U08` (`.svg`).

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
| $m(s_i) \in \{0, 1\}^5$ | Binary concept-annotation mask for clinic/site $s_i \in \{A,\dots,F\}$ constructed dynamically in memory via `masking.REGISTRY.mask_for`. |
| `_MaskedBCE` | Partial-label binary cross-entropy module (`odunlearn/odunlearn/masking.py`) zeroing unannotated site channels. |
| $f_{\theta_0}, f_{\theta_{\text{gold}}}, f_{\theta_U}$ | Original pooled detector, retrained-from-scratch gold oracle, and approximate unlearned detector. |
| $V_m(x) \in \{0, 1\}$ | Dual-criterion **voting anchor mask** (`heads.py:voting_mask`: center in GT box OR teacher decoded box `IoU >= 0.30`). |
| `bce_soft` + `SmoothL1` | Soft binary cross-entropy on anchor probabilities plus raw logit-space `SmoothL1` matching (`logit_weight = 1.0`, `DP2`). |
| `StyleBank` ($\mathcal{T}_{\text{style}}$) | Empirical retain-luminance + stochastic gamma/contrast/blur/noise transformer (`style.py`, $K=2$ averaged teacher passes). |
| `RetainProjector` ($U_l \in \mathbb{R}^{C_{\text{in}} \times k_l}$) | Symmetric eigendecomposition (`eigh`) of retain input-channel covariance $X^\top X$ (`from_layer = 11`, `energy = 0.95`, `k <= C_in - 1`); gradients projected via $G_l - (G_l U_l)U_l^\top$. |
| `F, N, R, Fc, Fr` | Site/Sample: `F = forget/all` (member `mAP50`), `N = nonmember/all` (held-out `mAP50`), `R = test_retain/all`; Class: `Fc = test_forget/forget_cls`, `Fr = forget/retain_cls`, `R = test_retain/retain_cls`. |
| `A` (`dA`), `A_goldcal`, `tpr@1%` | Uncalibrated loss MIA ROC AUC (`dA = A - A_gold`), gold-calibrated MIA ROC AUC on $s_{\text{cal}}(x) = \ell(\theta_{\text{gold}}, x) - \ell(\theta_U, x)$, and true positive rate at `1%` FPR. |
| `d_relearn` | Signed `3`-epoch relearning difference $F_{\text{ep3}}(\theta_U) - F_{\text{ep3}}(\theta_{\text{gold}})$ (`stats.py:63`, `relearn_tol = 0.05`). |
| `GS-LoRA` | Group-Sparse Low-Rank Adaptation (`Zhao et al., CVPR 2024`, incl. COCO detection class forgetting) adapted to YOLO neck/head convolutions (`odunlearn/odunlearn/unlearn/gslora.py`). |
| `CD` (`Critical Difference`) | Demšar (2006) post-hoc Nemenyi rank difference threshold following a significant Iman–Davenport `Friedman` omnibus test. |
