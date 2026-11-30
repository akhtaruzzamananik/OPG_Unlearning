# EAU RESEARCH OPERATING SYSTEM

## Cover page

**Approved project title:** Entanglement-Aware Unlearning for Dense Detectors (`EAU`) — Multi-Institutional Site, Class, and Sample Removal on Panoramic Dental Radiographs and Co-Occurring Natural-Scene Benchmarks.

| Field | Value |
| :--- | :--- |
| **Document** | [`EAU_RESEARCH_OPERATING_SYSTEM.md`](file:///E:/OPG_Unlearning/EAU_RESEARCH_OPERATING_SYSTEM.md) (`DOC-EAU-ROS-001`) |
| **Type** | Project-specific Q1 scientific, mathematical, statistical, and pre-registration governance handbook |
| **Version / date** | `v2.0.0` / `2026-11-27` |
| **Status** | Stage `S01` (`STEP-U01`–`STEP-U06`) & `STEP-U07`–`STEP-U08` completed; `STEP-U09`–`STEP-U42` NOT STARTED; all scientific gates `GATE0`–`GATE5` NOT ASSESSED |
| **Institution** | Department of Computer Science and Engineering (CSE), Daffodil International University (DIU), Dhaka, Bangladesh |
| **Research leads** | **Akhtaruzzaman Anik** (ID `232-15-252` — Data Custody, Canonical Hygiene, Base/Gold Detector Training, Compute Orchestration & Reproducibility Engineering Lead); **Mahajub Al Shabah** (ID `232-15-900` — Systematic Unlearning Literature Review, `EAU` & `GS-LoRA` Execution, Privacy/Durability Auditing & Non-Parametric Statistical Analysis Lead) |
| **Principal supervisor** | **Ms Faiza Feroz**, Lecturer, Dept. of CSE, DIU (Author of the 11-page Pre-Registered Protocol & Gate Sign-Off Authority) |
| **Co-supervisor** | **Israt Jahan**, Senior Lecturer, Dept. of CSE, DIU |
| **Primary scientific authority** | [`00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf) (`2026-11-23`, 11 pages, `@Faiza Feroz`) + [`odunlearn/README.md`](file:///E:/OPG_Unlearning/odunlearn/README.md) & [`odunlearn/configs/study_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg.yaml) |
| **Reference codebase** | [`odunlearn/`](file:///E:/OPG_Unlearning/odunlearn) unpacked from untouched `00_Protocol/odunlearn_original_snapshot.zip` (`ultralytics==8.4.216`, PyTorch) |
| **Inherited data custody** | Frozen Phase 1 multi-cohort custody ([`03_Data_Custody/classes.csv`](file:///E:/OPG_Unlearning/03_Data_Custody/classes.csv), `SHA-256: c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`; `SPLIT0001`–`SPLIT0006`; `7,457` canonical OPGs across `7,451` `GroupID`s) |
| **Execution companion** | [`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md) (`DOC-EAU-PEB-001 v2.0.0` — `12` stages, `42` sequential 20-field steps) |
| **Workspace isolation** | Active root `E:\OPG_Unlearning\` (`https://github.com/akhtaruzzamananik/OPG_Unlearning.git`); Phase 1 defense workspace `e:\Thesis Phase 1\` (`commit 2b97d59`) is 100% read-only and untouched |
| **Intended output** | Reproducible empirical detector-unlearning framework, exact 3-seed gold-oracle benchmark across `6` international OPG cohorts + `YOLOv8s` + `PASCAL VOC` + `GS-LoRA`, and a Q1 journal submission package (*Medical Image Analysis*, *IEEE TMI*, or *Pattern Recognition*); pre-clinical methodological research, **not** a certified medical device or $(\epsilon, \delta)$-certified differential privacy system |

The verified Step 1–5 data custody audits (`harmonise_audit.json`, `real_requests_audit.json`, `kaggle_bundle_manifest.json`) establish deterministic input readiness only. They do **not** establish that any base detector has been trained under `ultralytics==8.4.216`, that any hypothesis `H1`–`H5` is supported, or that any scientific gate `GATE0`–`GATE5` has passed.

---

## Version history

| Version | Date | Change summary | Approval state |
| :--- | :--- | :--- | :--- |
| `v1.0.0` | `2026-11-27` | Initial Q1 Research Operating System unifying Ms Faiza Feroz's protocol, `odunlearn` architecture, verified `7,457`-OPG custody, and Weeks 8–12 generality extensions | Proposed baseline; `GATE0`–`GATE5` `NOT ASSESSED` |
| `v1.0.1` | `2026-11-27` | Line-by-line synchronization with Protocol PDF & `odunlearn/` source: exact `H1`–`H5` rules (`stats.py:hypotheses`), in-memory `masking.REGISTRY`, `eigh` covariance projection, `16` mandatory seeds (`Lethe`, `UOD-Bench`, `DELETE`, `SCU`, `GS-LoRA` COCO detection), `134` rows/seed (`402` 3-seed rows), off-Git `runs/` store, and `1 site + 1 class` `LiRA` | Technical audit alignment; `GATE0`–`GATE5` `NOT ASSESSED` |
| `v2.0.0` | `2026-11-27` | Full 14-chapter + 6-appendix Q1 handbook expansion modeled on Phase 1 gold-standard depth: added Cover Page, Executive Summary, dedicated Base/Gold Detector Training OS (§5), equation-level baseline/ablation & `GS-LoRA` derivations (§6.5–§6.6), panel-level `FIG-U01`–`U08` & column-level `TAB-U01`–`U07` specs (§10), AI/Human task contracts (§12), full copy-ready skeletons for `TU01`–`TU20` (§14.5), aligned `12`-stage / `42`-step architecture (`Appendix C`), and page-by-page source coverage & self-review (`Appendix F`) | Authoritative `v2.0.0` planning baseline; awaiting human/supervisor `GATE0` review |

Record all subsequent revisions with author, date, reason, affected `DEC-Uxx` decisions, affected `STEP-Uxx` steps, and supervisor approval evidence. Post-Gate-1 changes to pre-registered rules or `odunlearn/configs/study_opg.yaml` require a formal `DEV-xxxx` record in [`00_Protocol/deviation_log.md`](file:///E:/OPG_Unlearning/00_Protocol/deviation_log.md) co-signed by Ms Faiza Feroz.

---

## Table of contents

1. [Executive summary](#executive-summary)
2. [1. Project constitution, pre-registration law, and source authority](#os-01)
3. [2. Repository architecture, folder contracts, and scientific lineage](#os-02)
4. [3. Systematic detector and medical unlearning literature workflow](#os-03)
5. [4. Multi-site data custody, canonical hygiene, partial-label masking, and split OS](#os-04)
6. [5. Base and gold detector training operating system](#os-05)
7. [6. Mathematical specification of EAU, design points, baselines, and GS-LoRA](#os-06)
8. [7. Evaluation, privacy auditing, relearning durability, and statistical OS](#os-07)
9. [8. Cross-architecture and natural-scene generality operating system](#os-08)
10. [9. Qualitative error taxonomy, reproducibility ladder, and verification](#os-09)
11. [10. Q1 manuscript, figure/table engineering, and submission operating system](#os-10)
12. [11. Version control, off-Git research store, licensing, and backup OS](#os-11)
13. [12. Roles, human decisions, supervisor governance, and AI task contracts](#os-12)
14. [13. Daily research operations, dual-Kaggle cadence, and compute accounting](#os-13)
15. [14. Quality gates, risk register, playbooks, and copy-ready template library](#os-14)
16. [Appendix A. Canonical identifiers, versioning, and universal Definition of Done](#appendix-a)
17. [Appendix B. Registry and JSONL catalog, schemas, and traceability rules](#appendix-b)
18. [Appendix C. Canonical 12-stage, 42-step map and dependency chain](#appendix-c)
19. [Appendix D. Technical, clinical, and unlearning glossary](#appendix-d)
20. [Appendix E. Acronyms and mathematical notation reference](#appendix-e)
21. [Appendix F. Upstream source coverage ledger and planning self-review](#appendix-f)

---

<a id="executive-summary"></a>
## Executive summary

This handbook governs the end-to-end design, execution, auditing, statistical evaluation, and Q1 journal reporting of **Entanglement-Aware Unlearning for Dense Detectors (`EAU`)**. Whereas machine unlearning for image classification assumes a single global label per image ($f(x) \to y$), one-stage dense object detectors (`YOLO11s`, `YOLOv8s`) emit tens of thousands of spatial anchor predictions per radiograph across shared feature-pyramid necks and multi-site BatchNorm layers. On panoramic dental radiographs (`OPG`), a single image routinely contains **forgotten targets side-by-side with retained clinical structures** (spatial object entanglement), pooled multi-hospital cohorts carry **partial concept annotations** alongside distinct radiographic contrast/noise profiles (scanner and BatchNorm entanglement), and neck/head convolutions share **coupled feature subspaces** (parameter entanglement). Furthermore, after hospital site removal, a retrained-from-scratch gold detector *still* detects transferable anatomy (such as metallic dental implants or carious lesions) on the forgotten hospital's radiographs; therefore, **every unlearning claim in this project is judged strictly as signed/absolute distance to a same-seed gold retrained oracle, never as "lower mAP is better."**

The empirical backbone reuses the `6` public international OPG cohorts curated in the team's completed B.Sc. thesis (`7,457` canonical preprocessed radiographs across `7,451` patient/duplicate `GroupID`s in Romania, Türkiye, Bangladesh, Vietnam, UAE, and Iran; `0` new manual annotations required), harmonized onto `5` shared clinical concepts (`HC01_Caries`, `HC02_Periapical`, `HC03_Impacted`, `HC04_ResidualRoot`, `HC05_Implant`) under dynamic partial-label loss masking (`_MaskedBCE`). Across `3` independent random seeds (`30` exact `100`-epoch base/gold detector trainings on `YOLO11s`), `9` operational requests per seed (`6` site removals, `2` contrasting class removals, and `1` stratified `10%` patient/group sample removal) benchmark `EAU` against `9` shipped baselines/controls (`original`, `probe_style`, `finetune`, `grad_ascent`, `random_relabel`, `salun`, `scrub`, `bn_recal`, `suppress`), `5` controlled component ablations (`eau@no_decouple`, `eau@target_clean`, `eau@target_background`, `eau@no_proj`, `eau@no_bnrecal`), and an adapted CVPR-2024 detector unlearning baseline (**`GS-LoRA`**). Weeks 8–9 extend generality to a second detector architecture (**`YOLOv8s`**), a non-dental RGB co-occurrence benchmark (**`PASCAL VOC 2007+2012`**), and an optional `8–16` shadow-detector **`LiRA`** privacy check on `1` site and `1` class request.

Pre-registration discipline is enforced mechanically: `StyleBank` strength is calibrated once on **Site A validation (`214` OPGs) only** (`Rule 2`); zero-training `H3a` (`probe_style` on `6` sites) acts as the **Gate 1 Go/Kill/Reframe checkpoint** before freezing `study_opg.yaml` (`Rule 1`); `odunlearn/odunlearn/stats.py` evaluates `H1, H3a, H3, H2, H5, H4` **unmodified** (`Rule 4`); and negative or fragile outcomes (such as operating in the `Lethe` regime on `H1` or rapid `1`-epoch feature recovery on `H4`) are reported verbatim as primary scientific findings rather than hidden (`Rule 4`).

This document defines binding policy; [`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md) sequences execution across `12` stages (`S01`–`S12`), `42` atomic steps (`STEP-U01`–`STEP-U42`), and `6` hard quality gates (`GATE0`–`GATE5`). Currently `STEP-U01`–`STEP-U08` (`Stage S01` custody/governance baseline + `STEP-U07` PRISMA search protocol + `STEP-U08` `43`-PDF master bibliography & `search_log.md`) are completed; `STEP-U09`–`STEP-U42` are `NOT STARTED` and `GATE0`–`GATE5` are `NOT ASSESSED`.

---

<a id="os-01"></a>
# 1. Project constitution, pre-registration law, and source authority

## 1.1 Authority hierarchy and epistemic evidence labels

Every technical specification, decision record, review packet, and manuscript draft in `E:\OPG_Unlearning\` must tag substantive assertions with one of five explicit epistemic labels:

- **`[PROTOCOL FACT]`** — Explicitly stated in Ms Faiza Feroz's 11-page pre-registered protocol (`00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`, `2026-11-23`) or `odunlearn/README.md`, cited with physical PDF page locator (`pp. 1–11`).
- **`[CODE FACT]`** — Verified directly in unpacked `E:\OPG_Unlearning\odunlearn\` source files (matching `00_Protocol/odunlearn_original_snapshot.zip` plus logged `DEV-0001`), cited with relative module path and exact line range.
- **`[VERIFIED CUSTODY FACT]`** — Programmatically or cryptographically verified on disk during `STEP-U01`–`STEP-U05` (`03_Data_Custody/harmonise_audit.json`, `real_requests_audit.json`, `kaggle_bundle_manifest.json`, `export_summary.json`).
- **`[PLANNING RECOMMENDATION]`** — An operational safeguard, statistical supplement, figure design, or workflow control introduced in this handbook to satisfy top-tier Q1 peer review without altering pre-registered hypothesis definitions. Becomes binding policy upon human/supervisor adoption.
- **`[UNRESOLVED — HUMAN DECISION REQUIRED]`** — An open empirical, compute, or framing choice tracked in [`01_Project_Management/decisions.csv`](file:///E:/OPG_Unlearning/01_Project_Management/decisions.csv) (`DEC-U01`–`DEC-U16`) that blocks its designated gate/step until resolved with actual evidence.

**Strict Conflict-Resolution Order:**
1. **Tier 1:** Pre-registered Research Protocol PDF (`@Faiza Feroz`) + explicit supervisor sign-offs (`Ms Faiza Feroz` & `Israt Jahan`). Any post-Gate-1 departure requires a pre-execution entry in [`00_Protocol/deviation_log.md`](file:///E:/OPG_Unlearning/00_Protocol/deviation_log.md).
2. **Tier 2:** Frozen Phase 1 data custody, cryptographic hashes (`classes.csv` `c3f91dfc...`), patient/duplicate grouped partitions (`SPLIT0001`–`SPLIT0006`), and cohort license restrictions (`CC-BY-NC-SA-4.0` on `DS0002`; `CC-BY-NC-4.0` on `DS0004`).
3. **Tier 3:** Unpacked reference codebase `odunlearn/` (`stats.py` locked 100% unmodified per `Rule 4`).
4. **Tier 4:** This handbook (`EAU_RESEARCH_OPERATING_SYSTEM.md`), its execution companion (`EAU_PROJECT_EXECUTION_BLUEPRINT.md`), and Q1 reporting standards (`CLAIM-2024`, `PRISMA-2020`, `Demšar 2006`, `Carlini et al. 2022`).

If a script or convenience shortcut ever conflicts with Tiers 1–3, stop dependent execution immediately, quarantine affected outputs, and resolve the conflict explicitly in writing rather than silently reinterpreting protocol rules.

---

## 1.2 Source-grounded facts ledger (`PF01`–`PF30`)

Physical page numbers below refer to `00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf` (`pp. 1–11`).

| ID | Label | Grounded statement | Authoritative locator | Operational implication |
| :--- | :--- | :--- | :--- | :--- |
| `PF01` | `[PROTOCOL FACT]` | Study tests whether a one-stage YOLO detector can forget a hospital site, a class, or a patient subset as well as a model retrained without that data, reusing the `6` public OPG cohorts with zero new annotation. | Protocol PDF p. 1, *Purpose* | All claims must be evaluated as closeness to same-seed gold retrain, **never** "lower mAP is better." |
| `PF02` | `[PROTOCOL FACT]` | Dense detectors suffer spatial entanglement (forget & retain objects side-by-side in one OPG) and cross-site transfer (implants still transfer after removing one hospital); right target is *"behave like a model that never saw this site/class/subset"*, not *"detect nothing."* | Protocol PDF p. 1, *Purpose* | Include `eau@target_background` as explicit over-forgetting control showing why forcing `F -> 0` on sites is wrong. |
| `PF03` | `[PROTOCOL FACT]` | Five priority prior works must be read first before any novelty claim: `GS-LoRA` (CVPR 2024, class forgetting on COCO detection), `UOD-Bench` (CVPR 2026 open-vocab detector unlearning), `DELETE` (CVPR 2025 decoupled distillation), `SCU` (AAAI 2026), and `Lethe` (`arXiv:2608.01094` federated medical unlearning). | Protocol PDF p. 1, *Prior work* | Mandatory `SEED-01`–`SEED-05` in `Stage S02` (`STEP-U07`–`STEP-U10`) prior to `GATE0`/`GATE1`. |
| `PF04` | `[PROTOCOL FACT]` | Six pre-registered hypothesis rules (`H1, H2, H3a, H3, H4, H5`) are fixed prior to the first real run and applied mechanically by `odunlearn/odunlearn/stats.py:hypotheses()`. | Protocol PDF pp. 1–2; `stats.py:91-157` | `stats.py` checksum is verified against `odunlearn_original_snapshot.zip` on every validation run (`Rule 4`). |
| `PF05` | `[PROTOCOL FACT]` | `H3a` (`probe_style` closer to gold than clean `original` on `>= 4/6` sites with zero training) must run first at Gate 1; if `H3a` fails, kill the style target before spending GPU time on `H3` or reframe as a benchmark paper. | Protocol PDF pp. 2, 3, 11 | `Stage S04` (`STEP-U16`–`STEP-U17`) executes `H3a` before full `Seed 0`–`2` unlearning. |
| `PF06` | `[VERIFIED CUSTODY FACT]` | Canonical pooled OPG corpus contains **strictly `7,457` radiographs** across **`7,451` unique `GroupID`s** (`5,106` train, `1,091` val, `1,082` internal test, `178` Romanian `external` holdout) with `0` cross-split leaks, `0` missing files, and `0` invalid boxes. | `03_Data_Custody/harmonise_audit.json:6-18` | `external` (`178` OPGs) stays unused by default per Protocol p. 3; `SPLIT0001`–`SPLIT0006` remain immutable. |
| `PF07` | `[VERIFIED CUSTODY FACT]` | Frozen Phase 1 `classes.csv` (`SHA-256: c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af`) matches `odunlearn/configs/harmonise_opg.yaml` (`SHA-256: 89dfe4b3f516deb67bc3fd29bdeda4f588d701b4e592320b778717b9b3abb16a`) across **`34/34` local YOLO indices (`EXACT_MATCH`)**, mapping `41,103` source boxes to **`21,167` `HC01`–`HC05` boxes**. | Protocol PDF p. 3; `harmonise_audit.json:3-12, 59-366` | Eliminates the Protocol p. 3 off-by-one class-index corruption risk prior to GPU launch. |
| `PF08` | `[VERIFIED CUSTODY FACT]` | Pooled `HC01`–`HC05` box totals across `7,457` OPGs are: `HC02_Periapical = 7,890`, `HC01_Caries = 7,703`, `HC04_ResidualRoot = 2,302`, `HC03_Impacted = 2,266`, `HC05_Implant = 1,006` (`total = 21,167`). | `03_Data_Custody/harmonise_audit.json:52-58` | Confirms rich multi-class support and strong contrast between rare metallic `HC05` and prevalent radiolucent `HC01`. |
| `PF09` | `[PROTOCOL FACT]` | Known taxonomic heterogeneity: `HC01_Caries` is lesion-level in Sites `A` and `F` (`DS0001`, `DS0006`) but tooth-level in Sites `B, C, E` (`DS0002, DS0003, DS0005`). | Protocol PDF p. 3, *Known heterogeneity* | Must be stated explicitly in Manuscript §4.1; may strengthen site-specific memorisation signals (`H1`). |
| `PF10` | `[CODE FACT]` | Partial-label masking (`masking.py`) hooks `v8DetectionLoss.bce` with `_MaskedBCE`, multiplying `(B, A, nc)` BCE losses by `(B, 1, nc)` binary site masks constructed dynamically in memory via `REGISTRY.mask_for(im_file, device)` from `site_of` + `site_classes` (`+ global_ignore`). | Protocol PDF p. 3; `odunlearn/odunlearn/masking.py:21-92` | Unannotated shared classes on partial-label sites incur zero false-negative gradient; no disk `.npy` masks required. |
| `PF11` | `[PROTOCOL FACT]` | Phase 1 checkpoints used `ultralytics==8.3.253` on per-track ontologies; `odunlearn` pins **`ultralytics==8.4.216`** on pooled `HC01`–`HC05`, so all `original` and `gold` detectors must be trained fresh under `8.4.216`. | Protocol PDF pp. 9–10; `odunlearn/requirements.txt` | Pin `ultralytics==8.4.216` identically in local `.venv` and every Kaggle T4 session (`RISK-U13`). |
| `PF12` | `[CODE FACT]` | `train_detector` (`train.py`) trains `yolo11s.pt` with `epochs=100, patience=20, imgsz=1280, batch=8, workers=4, optimizer='auto', cos_lr=False, deterministic=True`, currently hardcoding `amp=False` at line 36 and stripping `MaskedDetectionModel` back to stock `DetectionModel` via `to_plain()`. | `study_opg.yaml:6-20`; `odunlearn/odunlearn/train.py:24-50` | Benchmark `amp=False` vs `amp=True` at `1280px` on T4 in `STEP-U12` (`DEC-U01`, `DEC-U02`) before `GATE0`. |
| `PF13` | `[PROTOCOL FACT]` | For site requests, **both** site $s^*$ training and site $s^*$ validation images are excluded from `gold_train` and `gold_val` so gold never model-selects on $s^*$; for class requests, default `class_gold_mode: negative` keeps all `5,106` train / `1,091` val images with $c^*$ boxes deleted (`write_class_removed_labels`). | Protocol PDF p. 4; `runner.py:91-105` | Preserves true sub-image class unlearning semantics; report `class_gold_mode: negative` explicitly in paper. |
| `PF14` | `[PROTOCOL FACT]` | Because the `6` OPG datasets are public, privacy alone is a weak clinical motivation; paper must anchor on **three concrete motivations**: (1) license withdrawal (`DENTEX / DS0002` `CC-BY-NC-SA-4.0`), (2) hospital/patient consent withdrawal, and (3) corrective removal of a harmful cohort (`Site F` pediatric `5.37%` mAP@0.50 in Phase 1). | Protocol PDF p. 4, *Motivation for reviewers* | Frame Manuscript §1 Introduction around these three operational clinical ML lifecycle scenarios. |
| `PF15` | `[VERIFIED CUSTODY FACT]` | Verified real OPG request denominators (`seed 0`) span `121` (`site-F`) to `2,707` (`site-D`, `53.0%` of train!) for sites, `216` (`HC05_Implant`, `47.69%` co-hosting harmonised retained boxes) vs `1,549` (`HC01_Caries`, `918/1,549 = 59.26%` co-hosting harmonised `HC02`–`HC05` retained boxes!), and `511` (`sample-0.1-s0`) for sample removal. | `03_Data_Custody/real_requests_audit.json` & canonical label audit | Naturally stress-tests `EAU` across a `22x` site-size range and `7.2x` class-volume range with high co-occurrence (`59.26%`). |
| `PF16` | `[CODE FACT]` | Every iterative unlearning method receives the identical optimization budget: `5` passes over `forget` (`steps = 5 * ceil(|D_f|/8)`), `batch = 8`, `AdamW(lr=1e-4, weight_decay=0.0)`, `clip_grad_norm_(10.0)`, deterministic `hflip`, and frozen BatchNorm statistics (`set_bn_eval`). | Protocol PDF p. 5; `unlearn/methods.py:107-133` | Prevents forget-site images from polluting BN running moments and guarantees compute-fair baseline comparison. |
| `PF17` | `[CODE FACT]` | `EAU` (`unlearn/methods.py:249-364`) integrates: (1) voting-anchor spatial decoupling (`center in box OR teacher decoded IoU >= 0.30`) with background-**mean** forget target + retained `DFL` distillation, (2) `StyleBank` ($K=2$) restyled teacher on site/sample requests, (3) `RetainProjector` (`eigh` input-channel covariance, `from_layer=11`, `energy=0.95`, `include_head=False`), and (4) pre-unlearning retain `bn_recalibrate`. | Protocol PDF p. 5; `unlearn/methods.py:249-364`; `unlearn/projection.py:15-73` | Manuscript §3 equations must match `methods.py` & `projection.py` with zero mathematical drift. |
| `PF18` | `[PROTOCOL FACT]` | Smoke testing uncovered `4` empirical defects plus `1` partial-label defect in naive detector unlearning (`DP1` region-balanced `w_f=4.0`; `DP2` logit `SmoothL1`; `DP3` `IoU>=0.30` voting mask; `DP4` **pre-unlearning** BN recalibration; `DP5` per-image **median** forget-channel distillation on retain images), yielding `Implant AP 0.000` (`gold 0.000`) and `|dFr| = 0.002` vs `0.017` for `SalUn`. | Protocol PDF pp. 9–10 | All five design points must appear as a dedicated Design-Point Table (`TAB-U02`) in Manuscript §3. |
| `PF19` | `[PROTOCOL FACT]` | Two early warnings from synthetic smoke data: (1) **`H4` fragility** (`EAU` implant AP rebounded to `0.99` after `1` relearn epoch vs `0.74` gold, motivating `proj_head: true` / feature-forget test on real OPGs); and (2) **`H3a` overshoot** (`gap -0.15` vs `+0.06` clean original, motivating calibration strictly on `Site A val` before Gate 1). | Protocol PDF p. 10 | Addressed directly in `STEP-U15` (`Site A val` calibration) and `STEP-U20` (`proj_head: true` diagnostic). |
| `PF20` | `[CODE FACT]` | `evaluate.py` replicates Ultralytics' greedy matcher across `IoU = 0.50:0.95` (`conf=0.001, NMS=0.70, max_det=300`), drops predictions for classes not annotated by an image's site (`site_classes[site]`), and provides `GroupID` `bootstrap_ci` and `paired_gap_ci` (`B=1,000`). | Protocol PDF p. 7; `odunlearn/odunlearn/evaluate.py:21-145` | Eliminates partial-label false-positive penalties on held-out evaluation splits. |
| `PF21` | `[CODE FACT]` | `mia.py` computes uncalibrated (`-loss`) and single-reference gold-calibrated (`loss_gold - loss_model`) per-image masked detection loss attacks (`AUC`, `tpr@1%`, `tpr@5%`), while `evaluate.py:output_divergence` computes per-anchor Bernoulli `KL(p_gold || p_model)` (`div_batches=50`). | Protocol PDF p. 7; `mia.py:18-34`; `evaluate.py:148-161` | Full `8–16` shadow-detector `LiRA` is scoped strictly to `1` site and `1` class request (`Protocol p. 7`, `STEP-U30`). |
| `PF22` | `[CODE FACT]` | `relearn.py` fine-tunes on `forget_loader` (`forget_relevant` boxes, `lr=1e-4`, `3` epochs, `set_bn_eval` active) and evaluates on `test_forget` (`max_images=400`), returning `4`-point `[ep0, ep1, ep2, ep3]` trajectories for both methods and `gold` (`d_relearn = ep3_method - ep3_gold`). | Protocol PDF p. 7; `relearn.py:14-35`; `stats.py:49, 62-63` | Only difference relative to relearned gold (`d_relearn`) is interpretable because even gold learns quickly (`Lethe`). |
| `PF23` | `[CODE FACT]` | On `study_opg.yaml`, `runner.py` skips only `probe_style` on non-site requests and `suppress` on non-class requests, producing **exact `134` rows/seed** (`6x15` site + `2x15` class + `1x14` sample = **`402` rows across `3` seeds**), flattened by `scripts/summarise.py` into `report/{results_flat.csv, endpoints.csv, hypotheses.json}`. | `runner.py:160-207`; `stats.py:160-169`; `scripts/summarise.py` | Verification scripts in `STEP-U19` and `STEP-U23` enforce exact `134` / `402` row symmetry. |
| `PF24` | `[PROTOCOL FACT]` | Method rankings across the `9` requests must use a **Friedman test with Nemenyi post-hoc critical difference (`CD`)**; per-cell $t$-tests are explicitly prohibited. | Protocol PDF p. 7, *Statistics* | Implemented in `scripts_opg/run_friedman_nemenyi.py` (`STEP-U31`) alongside `Wilcoxon–Holm` sensitivity. |
| `PF25` | `[PROTOCOL FACT]` | Weeks 8–9 generality suite adds: (1) `GS-LoRA` YOLO adapter baseline, (2) `YOLOv8s` second architecture repeat, (3) `PASCAL VOC` non-dental co-occurrence subset, and (4) optional `1 site + 1 class` shadow `LiRA`. | Protocol PDF pp. 1, 6–7, 10–11; `odunlearn/README.md:80` | Executed in `Stages S07–S08` (`STEP-U25`–`STEP-U30`) after `GATE2` locks primary OPG results. |
| `PF26` | `[VERIFIED CUSTODY FACT]` | Canonical export (`scripts_opg/export_canonical_opg.py`) enforced Phase 1 pixel hygiene: `DS0003` (`230` OPGs) EXIF-stripped + corner watermark masked + `v60.png` RGBA->RGB; `DS0006` (`170` OPGs) `66.2%` black border autocropped with tight box rescaling; `DS0002` `27` `reviewed_empty` OPGs preserved. | `03_Data_Custody/export_summary.json` | Prevents border/channel artifacts from confounding `StyleBank` gamma/noise transforms. |
| `PF27` | `[CODE FACT]` | Windows non-admin `os.symlink` `WinError 1314` in `odunlearn/odunlearn/data.py` was resolved via non-semantic `_link_file(src, dst)` (`os.symlink` -> `os.link` NTFS hardlink -> `shutil.copy2`), passing `12/12` unit tests and logged formally as `DEV-0001`. | `00_Protocol/deviation_log.md`; `odunlearn/odunlearn/data.py` | Linux/Kaggle still uses `os.symlink` first (`0.0` numerical or behavioral change). |
| `PF28` | `[VERIFIED CUSTODY FACT]` | Portable Kaggle archive `data/odunlearn_opg_canonical_7457.zip` (`6,457,111,149` bytes = `6.014 GB`, `SHA-256: caf2f46336a85c5a99e882b3a60efff1c46d5d97bf5febf3c1ebb68c0cf8e194`) bundles all `14,916` entries (`7,457` images + `7,457` labels + `opg_manifest.csv` + `harmonise_opg.yaml`) into one verifiable upload artifact. | `03_Data_Custody/kaggle_bundle_manifest.json` | Guarantees bit-identical pixel mounting across Anik's and Shabah's private Kaggle accounts. |
| `PF29` | `[VERIFIED CUSTODY FACT]` | Cohort licenses restrict pixel redistribution and commercial figures: `DS0002` (`Site B`, DENTEX) is `CC-BY-NC-SA-4.0` and `DS0004` (`Site D`, Hanoi PAI) is `CC-BY-NC-4.0`, whereas `DS0001, DS0003, DS0005, DS0006` (`Sites A, C, E, F`) are `CC-BY-4.0`. | `03_Data_Custody/metadata/datasets.csv` & `licenses/` | Kaggle Dataset must stay **Private**; manuscript radiograph overlays (`FIG-U01`, `FIG-U06`) restricted strictly to `CC-BY-4.0` cohorts (`DEC-U16`). |
| `PF30` | `[PROTOCOL FACT]` | Every run's `results.jsonl`, configs, checkpoints, and Git commit hash belong in the **off-Git research store** (`Protocol p. 11, Rule 3`), enforced mechanically by `.gitignore` and `scripts_opg/check_git_custody.py` (`tracked_forbidden_count == 0`). | Protocol PDF p. 11; `.gitignore`; `check_git_custody.py` | Only lightweight flat CSV/JSON reports (`04_Analysis_Figures/reports_tracked/`), code, configs, vector `.svg`s, and prose enter Git. |

---

## 1.3 Binding scope, clinical exclusions, and three-pillar reviewer motivation

**In scope:**
1. Systematic PRISMA-2020 review of dense-prediction, object-detection, and clinical-imaging machine unlearning (`2019–2026`), explicitly testing `UGAP01`–`UGAP06` against `GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, and `Lethe`.
2. Partial-label multi-institutional pooling (`_MaskedBCE`) and `3`-seed exact gold-retraining benchmark (`30` `YOLO11s` detectors) across `6` international OPG cohorts (`7,457` radiographs) covering `site` (`x6`), `class` (`HC05_Implant`, `HC01_Caries`), and `sample` (`10%`) unlearning requests.
3. Execution and component ablation of `EAU`, `8` shipped baselines/controls, and CVPR-2024 `GS-LoRA` under identical `5`-epoch optimization budgets, audited via site-filtered `mAP@0.50` / `mAP@0.50:0.95`, `KL_forget`, uncalibrated & gold-calibrated loss `MIA` (`AUC, tpr@1%, tpr@5%`), and `3`-epoch adversarial relearning curves (`relearn`).
4. Cross-architecture (`YOLOv8s`), cross-domain natural-scene (`PASCAL VOC 2007+2012`), and optional `1 site + 1 class` shadow-model `LiRA` generality verification, synthesized via `GroupID` paired bootstrap (`B=1,000`) and `Friedman + Nemenyi` post-hoc ranking for Q1 journal submission.

**Strictly outside scope (Binding Exclusions):**
- **Not a clinical diagnostic device:** No `original`, `gold`, or `unlearned` checkpoint is validated for patient triage, dental treatment planning, or clinical deployment. Absence of a predicted bounding box never implies absence of pathology.
- **Not $(\epsilon, \delta)$-certified differential privacy or cryptographic deletion:** `EAU` is an **empirical, approximate deep-detector unlearning method** evaluated by statistical indistinguishability from retraining (`dF, dN, dR, dA, A_goldcal, KL_forget, d_relearn`). Manuscripts must never claim information-theoretic or provable certified unlearning.
- **Zero new manual clinical re-annotation:** All OPG experiments strictly reuse the frozen Phase 1 `SPLIT0001`–`SPLIT0006` and `classes.csv` provenance (`PF01`, `PF07`).
- **Zero modification of `e:\Thesis Phase 1\`:** The completed B.Sc. defense repository remains frozen at `commit 2b97d59`.

**Three-Pillar Practical Motivation (Mandatory Framing for Manuscript §1, `PF14`):**
Because all six OPG datasets are publicly downloadable benchmarks, motivating unlearning solely via individual patient privacy invites Q1 reviewer skepticism. Manuscript §1 must ground practical necessity in three concrete MLOps lifecycle drivers verified directly inside our corpus:
1. **License Revocation & Commercial Encumbrance Withdrawal:** Multi-hospital consortia routinely combine permissive (`CC-BY-4.0`) and restrictive (`CC-BY-NC-SA-4.0` in `Site B / DENTEX`, `CC-BY-NC-4.0` in `Site D / Hanoi`) cohorts during exploratory pooling, then must excise restricted cohorts cleanly before downstream Academic/ translational sharing.
2. **Institutional Consent Withdrawal & Taxonomy Evolution:** Clinics may withdraw consortium participation (`site-A`..`site-F`), or clinical pipelines may deprecate non-pathological hardware (`HC05_Implant`) or inconsistently annotated classes (`HC01_Caries`) **without sacrificing co-occurring `Periapical`, `Impacted`, or `ResidualRoot` supervision on those exact same radiographs**.
3. **Corrective Cohort Unlearning of Domain-Shifted / Low-Quality Sites:** In Phase 1, pediatric mixed-dentition `Site F` (`DS0006`) achieved only `5.37%` (`0.0537`) `mAP@0.50` and carried `66.2%` black letterbox borders. Rapidly excising a miscalibrated or harmful cohort (`site-F`) in `< 2 minutes` rather than retraining `100` pooled epochs across `5,000+` high-resolution radiographs is an authentic hospital AI maintenance operation.

---

## 1.4 Research objectives (`O1`–`O4`) and research questions (`RQ1`–`RQ5`)

| Objective ID | Operational objective | Primary verification evidence |
| :--- | :--- | :--- |
| **`O1`** | Establish a leak-free, partial-label-masked, `3`-seed pooled detector & exact gold-retraining benchmark across `6` clinical OPG sites, `2` co-occurring classes, and `10%` sample requests (`30` `YOLO11s` oracles). | `harmonise_audit.json`, `real_requests_audit.json`, `all_30_base_models_manifest.json`, `H1` audit |
| **`O2`** | Formulate, execute, and ablate `EAU` (`DP1`–`DP5`, voting decoupling, `StyleBank`, channel-covariance `GPM`, pre-BN recalibration) against `8` baselines + `GS-LoRA` under equal `5`-epoch budgets. | `402` primary + `27` `GS-LoRA` rows in `results.jsonl`, `TAB-U02`–`TAB-U04`, `H2, H3a, H3, H5` |
| **`O3`** | Audit empirical privacy (`uncal` & `gold_cal` `MIA` at `1%`/`5%` FPR + optional `LiRA`), output divergence (`KL_forget`), and `3`-epoch adversarial relearning durability (`H4` + `proj_head: true` Pareto). | `TAB-U05`–`TAB-U06`, `FIG-U04`–`FIG-U05`, `STEP_U20_durability_audit.md`, `lira_vs_goldcal_summary.json` |
| **`O4`** | Verify cross-architecture (`YOLOv8s`) and cross-domain natural-scene (`PASCAL VOC`) generality with zero hyperparameter retuning, synthesized via `GroupID` bootstrap & `Friedman + Nemenyi` tests for Q1 submission. | `TAB-U07`, `FIG-U07`–`FIG-U08`, `friedman_nemenyi_report.json`, `GATE4`/`GATE5` packages |

**Pre-Registered Research Questions (`Protocol PDF p. 1`):**
- **`RQ1` (`H1`):** *Is site-level forgetting visible in task metrics (`mAP@50`) on these six clinical OPG cohorts, or only in membership inference signals (`Lethe` regime)?*
- **`RQ2` (`H2`):** *Does spatially decoupled voting-anchor distillation remove a forgotten class (`|dFc| <= 0.05`) while protecting co-occurring retained objects inside the same radiographs (`|dFr|` minimized)?*
- **`RQ3` (`H3a` & `H3`):** *Does a `StyleBank`-marginalised teacher approximate never-seen-site behaviour without retraining (`H3a` zero-step probe and `H3` full site unlearning with `|dR| <= 0.03`)?*
- **`RQ4` (`H4` & `H5`):** *Is dense-detector forgetting durable under `3`-epoch relearning relative to a relearned gold oracle (`d_relearn <= 0.05`, `H4`), how does head vs feature protection govern fragility, and is `EAU` non-inferior to `finetune` on unstructured sample removal (`H5`)?*
- **`RQ5` (Generality):** *Do `EAU`'s empirical conclusions hold unchanged on a second detector architecture (`YOLOv8s`), against CVPR-2024 detector adapter unlearning (`GS-LoRA`), and on a non-dental co-occurring natural-scene benchmark (`PASCAL VOC 2007+2012`)?*

---

## 1.5 Five mandatory rules of conduct and research ethics principles

Per `Protocol PDF p. 11` (*Rules of conduct*), five rules are inviolable law across the entire 12-week study:

1. **RULE 1 — Post-Gate-1 Configuration Freeze (`study_opg.yaml` Lock):** Do **not** edit `odunlearn/configs/study_opg.yaml` after **Gate 1 (`STEP-U17`)** except if ever adding seeds (`seeds: [0, 1, 2]` is already set). Its `SHA-256` is locked in `00_Protocol/gate1_config_freeze.json` and checked automatically by `scripts_opg/validate_eau_repo.py`. Any bugfix or additive diagnostic experiment (`gslora`, `yolov8s`, `voc`, `durability_diag`) must live in a separate `.yaml` file and be logged with reason in `00_Protocol/deviation_log.md`.
2. **RULE 2 — Validation-Only `StyleBank` Calibration (`Site A val` Lock):** Never inspect held-out `test` (`1,082` OPGs), `forget` training members, or Sites `B`–`F` while tuning `EAU` hyperparameters. `StyleBank` strength is calibrated **strictly once on Site A validation (`214` OPGs)** (`STEP-U15`), then frozen permanently.
3. **RULE 3 — Off-Git Research Store Custody:** Every run's raw `results.jsonl`, `.yaml` configs, checkpoints (`model.pt` + `train_info.json`), and Git commit hash must be archived in the **off-Git research store** (local Tier-2 `odunlearn/runs/` + redundant Tier-3 cloud/private-Kaggle vault), while lightweight text summaries (`results_flat.csv, endpoints.csv, hypotheses.json`) are mirrored cleanly to Git-tracked `04_Analysis_Figures/reports_tracked/`.
4. **RULE 4 — Unmodified `stats.py` & Verbatim Negative-Result Honesty:** `odunlearn/odunlearn/stats.py` must run **100% unmodified** (`SHA-256` verified against `odunlearn_original_snapshot.zip`). Failed or nuanced hypotheses (`H1` in `Lethe` regime, `H3a` null on clinical scanners, `H4` rapid 1-epoch relearning) are **scientific findings, never reasons to alter thresholds or hide rows**.
5. **RULE 5 — Systematic Literature Search Before Any `"First"` Claim:** No novelty claim (`"first"`) may appear in any draft until the Weeks 1–2 systematic literature review (`STEP-U07`–`STEP-U10`, including `GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, and `Lethe`) is completed, screened, and synthesized.

**Standing Research Ethics & Scientific Integrity Principles:**
- Never split a patient or near-duplicate `GroupID` across `train`, `val`, `test`, or `sample-0.1` subsets.
- Never delete interrupted, failed, or negative runs from `compute_ledger.csv` or review logs.
- Never commit `.jpg/.png/.dcm` radiographs, `.pt` checkpoints, `.pkl` prediction records, `.pdf` literature, `.zip` bundles, or API tokens (`kaggle.json`) to Git.
- Never render `DS0002` (`CC-BY-NC-SA-4.0`) or `DS0004` (`CC-BY-NC-4.0`) pixels in manuscript figures submitted under commercial publisher copyright (`DEC-U16`).
- Distinguish technical gate validity (`PASS` = experiment executed cleanly per protocol with verified hashes) from favorable hypothesis outcomes (`"supported"` vs `"not supported"`).

---

## 1.6 Canonical unresolved decision register (`DEC-U01`–`DEC-U16`)

Tracked live in [`01_Project_Management/decisions.csv`](file:///E:/OPG_Unlearning/01_Project_Management/decisions.csv). Any step gated by an `OPEN` decision halts until empirical evidence resolves and locks that decision.

| ID | Decision question & candidate options | Recommended default / rule | Owner | Blocking gate / step | Status (`2026-11-27`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DEC-U01` | **Base training image resolution across `3` seeds (`1280px` vs `640px`):** Opt A: `imgsz=1280` across all `3` seeds (`~45–90` T4 hrs, preserves Phase 1 small-caries recall); Opt B: mixed `1280`/`640` (confounds seed SD!); Opt C: `640px` all seeds (`~20–30` hrs). | **Opt A (`1280px` all `3` seeds)** via coordinated `60 GPU hr/wk` dual-student Kaggle quotas; decide before `STEP-U14` (`Protocol p. 9`: *"Decide this before starting, not halfway"*). | Anik & Ms Faiza Feroz | `GATE0` (`STEP-U13`) | `OPEN` |
| `DEC-U02` | **Base training numeric precision (`amp=False` FP32 in `train.py:36` vs `amp=True` AMP):** Opt A: keep `amp=False` verbatim; Opt B: set `amp=True` uniformly across `original` and all `gold` runs if `1280px` FP32 OOMs or exceeds `2.5 hrs/model` on `16 GB` T4. | Benchmark both on `2` epochs of real OPGs in `STEP-U12`; keep `amp=False` if `< 14.5 GB` VRAM & `<= 2.2 hrs/model`, else lock `amp=True` uniformly + log `DEV-0002`. | Anik | `GATE0` (`STEP-U13`) | `OPEN` |
| `DEC-U03` | **Horizontal flip (`fliplr=0.5`) policy in pooled `HC01`–`HC05` training & unlearning:** Opt A: retain Ultralytics `fliplr=0.5` matching `hflip` in `methods.py:113` & `relearn.py:29`; Opt B: disable `fliplr=0.0`. | **Opt A (`fliplr=0.5`)** — unlike FDI tooth-quadrant numbering, `HC01`–`HC05` pathology classes are bilaterally symmetric, so horizontal flip is anatomically label-preserving. | Anik & Shabah | `GATE0` (`STEP-U13`) | `OPEN` |
| `DEC-U04` | **Windows non-admin symlink fallback in `odunlearn/odunlearn/data.py`:** Opt A: require Windows Developer Mode; Opt B: non-semantic `_link_file(src, dst)` (`os.symlink` -> `os.link` -> `shutil.copy2`). | **Opt B (`_link_file`)** — implemented, `12/12` `pytest` verified, logged as `DEV-0001`. | Anik | `STEP-U04` | **`LOCKED`** (`2026-11-27`) |
| `DEC-U05` | **Kaggle canonical dataset packaging (`14,915` loose files vs single portable zip):** Opt A: loose folder upload; Opt B: single `6.014 GB` `odunlearn_opg_canonical_7457.zip` with portable root `opg_manifest.csv`. | **Opt B** — built & verified (`SHA-256: caf2f463...`) in `STEP-U05`. | Anik | `STEP-U05` | **`LOCKED`** (`2026-11-27`) |
| `DEC-U06` | **`StyleBank` perturbation range calibration (`unlearn.style` in `study_opg.yaml`):** Opt A: shipped synthetic defaults; Opt B: grid-check `4` nested conservative scales strictly on **Site A `val` (`214` OPGs)** (`Rule 2`) so restyled `original` approaches `gold` without `-0.15` overshoot. | **Opt B** — execute strictly on `Site A val` in `STEP-U15` and lock winner before `STEP-U16`. | Shabah & Anik | `GATE1` (`STEP-U17`) | `OPEN` |
| `DEC-U07` | **Gate 1 `H3a` (`probe_style`) Go / Kill / Reframe branching (`Protocol pp. 2, 11`):** Opt A (`>= 4/6` sites closer to gold): proceed with `site_target: style` on `H3`; Opt B (`< 4/6` sites): **kill the `style` target before spending GPU time on `H3`** (replace with non-style proxy or reframe paper as detector-unlearning benchmark + class entanglement). | Mechanical `H3a` evaluation in `STEP-U16` co-signed by Ms Faiza Feroz at `GATE1` (`STEP-U17`). | Ms Faiza Feroz & Shabah | `GATE1` (`STEP-U17`) | `OPEN` |
| `DEC-U08` | **Durability (`H4`) head/feature-scrubbing diagnostic (`Protocol p. 10`):** Opt A: report shipped `eau` (`proj_head: false`) only; Opt B: keep shipped `eau` untouched (`Rule 1`) AND run additive `study_opg_durability_diag.yaml` testing built-in **`proj_head: true`** (`methods.py:320`) + `proj_from in {2, 6, 11}` / feature-level forget regulariser if Seed `0` `d_relearn > 0.05`. | **Opt B** — execute in `STEP-U20` to publish a mechanistic Utility–Durability Pareto curve (`FIG-U05`). | Shabah & Anik | `GATE2` (`STEP-U24`) | `OPEN` |
| `DEC-U09` | **Weeks 8–9 SOTA detector unlearning baseline (`GS-LoRA` CVPR 2024 + `Rule 5` check):** Opt A: implement `GS-LoRA` following Zhao et al. (CVPR 2024)'s COCO object-detection class-forgetting adapter in `odunlearn/odunlearn/unlearn/gslora.py`; Opt B: add a second open-source YOLO baseline if surfaced from `UOD-Bench`/`DELETE`/`SCU`. | **Opt A (`GS-LoRA` detection adapter)** mandatory per Protocol pp. 1, 6, 11; lock exact equations in `STEP-U10` before `GATE0`. | Shabah | `GATE0` (`STEP-U13`) | `OPEN` |
| `DEC-U10` | **Second detector architecture scope (`YOLOv8s` in `Stage S08`):** Opt A: full `9` requests x `3` seeds (`30` base trainings, `~35–45` T4 hrs); Opt B: stratified representative matrix (`site-A`, `site-B`, `class-HC05_Implant`, `class-HC01_Caries`, `sample-0.1` x `3` seeds = `18` trainings, or `3` core x `3` seeds = `12` trainings). | Prefer **Opt A** if `STEP-U12` shows `<= 1.5 hr/model`, else lock stratified `Opt B` with supervisor sign-off at `GATE2` (`STEP-U24`). | Anik & Shabah | `GATE2` (`STEP-U24`) | `OPEN` |
| `DEC-U11` | **Non-dental natural-scene benchmark (`PASCAL VOC 2007+2012` in `STEP-U29`):** Opt A: `5`-class high-co-occurrence indoor subset (`person, chair, diningtable, bottle, pottedplant`) + `3` synthetic camera/partial-label sites (`VOC_A, VOC_B, VOC_C`) x `3` seeds at `640px` (`< 10` GPU hrs); Opt B: full `20`-class VOC. | **Opt A** — directly mirrors `5`-class `HC01`–`HC05` partial-label pooling and guarantees `> 60%` multi-object overlap on `class-person` images. | Anik & Shabah | `GATE2` (`STEP-U24`) | `OPEN` |
| `DEC-U12` | **Primary & backup Q1 target journal selection (`GATE2` framing lock):** Opt A: *Medical Image Analysis* -> *IEEE TMI* / *IEEE JBHI*; Opt B: *Pattern Recognition* -> *CMIG* / *CBM* (especially if `GATE2` leads with `H2` class-level entanglement per `Protocol p. 11`). | Lock at **`GATE2` (`STEP-U24`)** with Ms Faiza Feroz & Israt Jahan based on 3-seed `H1`–`H5` empirical profile. | Supervisors & Both Leads | `GATE2` (`STEP-U24`) | `OPEN` |
| `DEC-U13` | **Optional `8–16` shadow-detector `LiRA` check (`Protocol p. 7`, `STEP-U30`):** Opt A: run `8–16` `640px` shadow detectors on **`1` site (`site-B`) and `1` class (`class-HC05_Implant`) request** (`~8–11` GPU hrs); Opt B: skip if GPU quota exhausted and disclose per Protocol p. 10. | **Opt A (`1` site + `1` class shadow `LiRA`)** whenever Week 9 cumulative GPU balance retains `>= 10` hours. | Shabah & Anik | `GATE3` (`STEP-U30`) | `OPEN` |
| `DEC-U14` | **Public code, report, and weight release licensing:** Opt A: `MIT` license for `odunlearn` extensions, `scripts_opg`, configs, and `reports_tracked/` CSV/JSONs; reproduction scripts for public OPG sources; `CC-BY-NC-SA-4.0` research-only gate for pooled weights trained on `DS0002`/`DS0004`. | **Opt A** — confirms open-science reproducibility while strictly honoring upstream `NC-SA` terms. | Anik & Ms Faiza Feroz | `GATE4` (`STEP-U36`) | `OPEN` |
| `DEC-U15` | **Final co-authorship order & `CRediT` role sign-off:** Confirm exact author order and `CRediT` statements across Akhtaruzzaman Anik, Mahajub Al Shabah, Israt Jahan, and Ms Faiza Feroz (Corresponding Author). | Written unanimous confirmation prior to portal submission. | All Authors | `GATE5` (`STEP-U42`) | `OPEN` |
| `DEC-U16` | **Qualitative figure `CC-BY-4.0` pixel whitelist:** Restrict all rendered radiograph figures (`FIG-U01`, `FIG-U06`) strictly to `{DS0001, DS0003, DS0005, DS0006}`, excluding `DS0002` (`CC-BY-NC-SA`) and `DS0004` (`CC-BY-NC`). | **Hardcoded programmatic assertion** in `scripts_opg/build_publication_figures.py` (`STEP-U33`–`U34`). | Anik & Shabah | `STEP-U33` | **`LOCKED`** (`2026-11-27`) |

---

<a id="os-02"></a>
# 2. Repository architecture, folder contracts, and scientific lineage

## 2.1 Canonical workspace layout (`E:\OPG_Unlearning\`)

```text
E:\OPG_Unlearning\
├── EAU_RESEARCH_OPERATING_SYSTEM.md           # THIS HANDBOOK (DOC-EAU-ROS-001 v2.0.0)
├── EAU_PROJECT_EXECUTION_BLUEPRINT.md         # 12-stage, 42-step execution manual (DOC-EAU-PEB-001 v2.0.0)
├── README.md                                  # Quickstart, verified custody hashes & license notice
├── .gitignore                                 # Strict pixel, checkpoint, pickle, PDF, zip & runs/ blocklist
├── .gitattributes                             # Deterministic LF line endings across OS platforms
├── .venv\                                     # Local Python 3.14.6 venv (ultralytics==8.4.216, pytest) [OFF-GIT]
│
├── 00_Protocol\                               # Tier-1 Pre-Registration & Deviation Custody
│   ├── Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf  [LOCAL OFF-GIT]
│   ├── odunlearn_original_snapshot.zip        # Untouched upstream code archive [LOCAL OFF-GIT]
│   ├── gate1_config_freeze.json               # Created at STEP-U17 (SHA-256 lock of study_opg.yaml)
│   └── deviation_log.md                       # Chronological DEV-0001+ audit trail [TRACKED]
│
├── 01_Project_Management\                     # Governance Registries, Dashboards & Gate Reviews
│   ├── dashboard.md                           # Live stage, step (STEP-U01..U42), and gate status board
│   ├── team_roles.md                          # Anik vs Shabah ownership & 12-week handoff contract
│   ├── gates.csv                              # GATE0..GATE5 formal assessment ledger
│   ├── decisions.csv                          # DEC-U01..DEC-U16 decision registry
│   ├── risk_register.csv                      # RISK-U01..RISK-U15 proactive mitigation ledger
│   ├── compute_ledger.csv                     # Session-level GPU-hour & checkpoint SHA-256 ledger
│   └── reviews\                               # Gate packets (GATE0_review.md..GATE5_review.md), smoke & model manifests
│
├── 02_Literature\                             # Dual-Layer Bibliographic Evidence Base
│   ├── opg_background_phase1\                 # Migrated Phase 1 OPG literature metadata & Phase1_Final_Report.md
│   └── unlearning_systematic_search\          # Stage S02 PRISMA-2020 Detector & Medical Unlearning Review
│       ├── search_protocol.md                 # Created at STEP-U07 (queries, eligibility, appraisal rules)
│       ├── search_log.md                      # Created at STEP-U08 (exact DB strings, UTC timestamps, counts)
│       ├── papers.csv                         # Master deduplicated bibliography (UPAP0001..UPAPnnnn)
│       ├── screening.csv                      # Two-reviewer Stage 1 & Stage 2 decisions + exclusion codes
│       ├── gap_synthesis_matrix.md            # Created at STEP-U10 (UGAP01..UGAP06 falsifiable matrix)
│       ├── papers\                            # Local full-text PDFs [OFF-GIT via *.pdf]
│       └── summaries\                         # >=25 structured extraction cards (UPAPxxxx_<Author>_<Year>.md)
│
├── 03_Data_Custody\                           # Cryptographic Provenance & Manifests (Zero Raw Pixels!)
│   ├── classes.csv                            # Frozen Phase 1 class map (SHA-256: c3f91dfc...)
│   ├── opg_manifest.csv                       # Local 7,457-row canonical OPG manifest
│   ├── export_summary.json                    # STEP-U03 canonical export & hygiene ledger
│   ├── harmonise_audit.json                   # STEP-U03 34/34 index & 21,167-box audit (PASS)
│   ├── real_requests_audit.json               # STEP-U04 9/9 real request denominator table
│   ├── kaggle_bundle_manifest.json            # STEP-U05 zip SHA-256 (caf2f463...) & byte count
│   ├── voc_manifest_audit.json                # Created at STEP-U29 (PASCAL VOC co-occurrence & split audit)
│   ├── splits\                                # Frozen SPLIT0001..SPLIT0006 manifests
│   ├── metadata\                              # datasets.csv, releases.csv, licenses\, QC reports, transform_ledgers
│   └── phase1_ref_code\                       # Frozen reference preprocessing_phase1.py & annotation_schema_phase1.py
│
├── data\                                      # Heavy Pixel & Bundle Storage [100% OFF-GIT]
│   ├── canonical_opg\                         # 7,457 preprocessed OPGs + 7,457 source .txt labels (6.01 GB)
│   ├── voc_cooccur\                           # Created at STEP-U29: 5-class PASCAL VOC + 3 synthetic sites
│   ├── qa_canonical_6site_overlays.jpg        # STEP-U03 visual bounding-box QA contact sheet
│   └── odunlearn_opg_canonical_7457.zip       # Single portable 6.014 GB Private Kaggle upload bundle
│
├── odunlearn\                                 # Core Research Package (ultralytics==8.4.216)
│   ├── requirements.txt                       # Core dependency pins
│   ├── configs\                               # smoke.yaml, harmonise_toy.yaml, harmonise_opg.yaml, study_opg.yaml
│   │                                          # (+ study_opg_gslora.yaml, study_opg_yolov8s.yaml, study_voc.yaml)
│   ├── odunlearn\                             # runner.py, data.py, loaders.py, masking.py, heads.py, train.py,
│   │   │                                      # style.py, evaluate.py, mia.py, relearn.py, stats.py [UNMODIFIED]
│   │   └── unlearn\                           # methods.py, projection.py (+ gslora.py added at STEP-U25)
│   ├── scripts\                               # run_study.py, summarise.py, make_manifest.py, make_toy_data.py
│   ├── tests\                                 # test_core.py (12 unit tests) + test_gslora.py (STEP-U25)
│   └── runs\                                  # Default off-Git Study workdirs (opg_study, opg_yolov8s, voc_yolo11s) [OFF-GIT]
│
├── scripts_opg\                               # Project-Specific Custody, Kaggle, Stats & Publication Automation
│   ├── export_canonical_opg.py                # STEP-U03 canonical exporter
│   ├── audit_harmonise.py                     # STEP-U03 34/34 class & leakage auditor
│   ├── verify_real_requests.py                # STEP-U04 9-request denominator verifier
│   ├── build_kaggle_bundle.py                 # STEP-U05 portable Kaggle zip builder
│   ├── check_git_custody.py                   # Zero-leakage Git guard (enforces tracked_forbidden_count == 0)
│   ├── validate_eau_repo.py                   # Comprehensive structure, hash, CSV, step & link validator
│   └── ...                                    # Operational scripts added in Stages S03–S11 (see §2.2)
│
├── runs\                                      # Auxiliary Off-Git Store (smoke_t4, lira_shadow, figures_pdf, manuscript_pdf) [OFF-GIT]
│
├── 04_Analysis_Figures\                       # Git-Tracked Flat Reports, Statistical Tables & Vector Graphics
│   ├── reports_tracked\                       # Synced text outputs from scripts/summarise.py:
│   │                                          # {seed0, opg_yolo11s, opg_with_gslora, opg_yolov8s, voc_yolo11s}/
│   │                                          #   ├── results_flat.csv
│   │                                          #   ├── endpoints.csv
│   │                                          #   └── hypotheses.json
│   ├── tables\                                # TAB-U01..TAB-U07 (.csv + .md + .tex) & friedman_nemenyi_report.json
│   └── figures\                               # FIG-U01..FIG-U08 (.svg vector tracked) & figure_license_audit.json
│
└── 05_Paper_Writing\                          # Q1 Manuscript, Electronic Supplement & Submission Checklists
    ├── manuscript\                            # main.tex, Manuscript_Master.md, references.bib
    ├── supplement\                            # supplement.tex / supplement.md (extended per-site & proof tables)
    ├── checklists\                            # claim_traceability.csv, CLAIM_2024_checklist.md, ML_repro_checklist.md
    └── cover_letter_and_highlights\           # cover_letter.md, highlights.md, declarations.md
```

---

## 2.2 Fourteen-folder ownership and custody contracts

| Canonical home | Primary owner / consumers | Allowed Git-tracked contents | Strictly forbidden in Git (`check_git_custody.py`) |
| :--- | :--- | :--- | :--- |
| `00_Protocol/` | Supervisor & Both Leads / all steps | `deviation_log.md`, `gate1_config_freeze.json` | `.pdf` and `.zip` stay local off-Git; zero undocumented edits to snapshot baseline |
| `01_Project_Management/` | Both Leads / Supervisor & validator | `gates.csv`, `decisions.csv`, `risk_register.csv`, `compute_ledger.csv`, `dashboard.md`, `team_roles.md`, `reviews/*.md`, `reviews/*_manifest.json` | Unverified `PASS` flags; raw patient linkage; binary logs |
| `02_Literature/opg_background_phase1/` | Frozen migration / Manuscript §1 & §4 | Migrated Phase 1 `.csv`, `.md`, `Phase1_Final_Report.md` | Copyrighted `.pdf` files (`*.pdf` ignored) |
| `02_Literature/unlearning_systematic_search/` | **Shabah** / Both Leads & Supervisors | `search_protocol.md`, `search_log.md`, `papers.csv`, `screening.csv`, `summaries/UPAP*.md`, `gap_synthesis_matrix.md` | Full-text `.pdf`s in `papers/` (local off-Git only); unread/invented citations |
| `03_Data_Custody/` | **Anik** / `odunlearn` & `scripts_opg` | `classes.csv`, `opg_manifest.csv`, audit `.json`s, `splits/*.csv`, `metadata/*.csv`, `licenses/`, `phase1_ref_code/*.py` | Raw images (`.jpg/.png`), `.pt` weights, or exported label `.txt` trees |
| `data/` | **Anik** / training & figure scripts | **NONE (`0` files in Git)** | `100%` Git-ignored (`canonical_opg/`, `voc_cooccur/`, `*.jpg`, `*.zip`) |
| `odunlearn/configs/` | Shared (Frozen at `GATE1`) / `Study` | `smoke.yaml`, `harmonise_*.yaml`, `study_opg.yaml`, additive `study_*.yaml` | Editing `study_opg.yaml` after `GATE1` without `DEV-xxxx` + supervisor co-sign |
| `odunlearn/odunlearn/` | Shared (`unlearn/gslora.py`: **Shabah**) | Pure Python modules passing `pytest` | Modifying `stats.py` (`Rule 4` violation!); hardcoded absolute user paths |
| `odunlearn/scripts/` & `tests/` | Shared / CLI & CI | `run_study.py`, `summarise.py`, deterministic CPU unit tests (`< 30s`) | Unit tests requiring the `6 GB` real OPG archive to execute |
| `scripts_opg/` | **Anik** (custody/train) & **Shabah** (stats/audit) | Standalone CLI Python/PowerShell/Bash scripts asserting `OPG_Unlearning` root | Stateful notebooks hiding hyperparameters; scripts touching `e:\Thesis Phase 1\` |
| `odunlearn/runs/` & `runs/` | Kaggle / local GPU runners | **NONE (`0` files in Git — Protocol Rule 3 Off-Git Store)** | `100%` Git-ignored (`model.pt`, `records_*.pkl`, `results.jsonl`, `.pdf` proofs) |
| `04_Analysis_Figures/` | **Shabah** (stats/tables) & **Anik** (figures/audit) | `reports_tracked/**/*.{csv,json}`, `tables/*.{csv,md,tex}`, `figures/*.svg`, `figure_license_audit.json` | Raster screenshots; `DS0002`/`DS0004` pixels; `.pdf` files in Git |
| `05_Paper_Writing/` | Both Leads + Supervisors / submission | `.tex`, `.md`, `.bib`, `claim_traceability.csv`, `CLAIM-2024` & Repro checklists | Uncited numerical claims; compiled `.pdf`s in Git (export PDFs to `runs/manuscript_pdf/`) |
| `e:\Thesis Phase 1\` | **NOBODY (100% FROZEN)** | Read-only historical reference (`commit 2b97d59`) | **ANY write, edit, stage, commit, or file move** |

---

## 2.3 Immutable end-to-end scientific lineage chain

Every quantitative value, statistical $p$-value, rank, or visual panel in the manuscript traces deterministically through `11` auditable stages:

```text
[1. Public Cohorts DS0001..DS0006 + Licenses]
      │  (03_Data_Custody/metadata/datasets.csv + transform_ledger.csv)
      ▼
[2. Frozen Grouped Splits SPLIT0001..SPLIT0006 + classes.csv (SHA-256: c3f91dfc...)]
      │  (scripts_opg/export_canonical_opg.py -> 03_Data_Custody/export_summary.json)
      ▼
[3. Canonical 7,457 OPGs + Portable Zip odunlearn_opg_canonical_7457.zip (SHA-256: caf2f463...)]
      │  (scripts_opg/audit_harmonise.py -> harmonise_audit.json: 34/34 EXACT_MATCH, 21,167 boxes)
      ▼
[4. Harmonised Pooled Tree (data.py:materialise_pooled) + Dynamic In-Memory Masking (masking.REGISTRY)]
      │  (Gate-1 Frozen study_opg.yaml -> 00_Protocol/gate1_config_freeze.json)
      ▼
[5. Masked Base & Gold Detector Training (train.py -> seed<k>/original/model.pt & seed<k>/<rid>/gold/model.pt + train_info.json)]
      │  (SHA-256 & training seconds logged in compute_ledger.csv + reviews/*_models_manifest.json)
      ▼
[6. Equal-Budget Unlearning (unlearn/methods.py + unlearn/projection.py + unlearn/gslora.py)]
      │  (5 epochs over forget, BS=8, AdamW 1e-4, clip 10.0, set_bn_eval)
      ▼
[7. Site-Filtered Eval, Gold-Calibrated MIA, Bernoulli KL & 3-Epoch Relearning (evaluate.py, mia.py, relearn.py)]
      │  (Off-Git records_*.pkl -> deduplicated 402-row results.jsonl in Tier-2/Tier-3 research store)
      ▼
[8. Unmodified Mechanical Aggregation (odunlearn/scripts/summarise.py -> results_flat.csv, endpoints.csv, hypotheses.json)]
      │  (Mirrored to Git-tracked 04_Analysis_Figures/reports_tracked/)
      ▼
[9. GroupID Paired Bootstrap + Friedman/Nemenyi/Wilcoxon Engine (scripts_opg/run_friedman_nemenyi.py)]
      │  (04_Analysis_Figures/tables/friedman_nemenyi_report.json + TAB-U01..TAB-U07)
      ▼
[10. Automated Vector Figures & CC-BY-4.0 Audit (scripts_opg/build_publication_figures.py -> FIG-U01..FIG-U08.svg)]
      │
      ▼
[11. Claim-Verified Manuscript (audit_manuscript_numbers.py == 0 diffs) -> GATE5 Supervisor Sign-Off -> Q1 Submission]
```

**Foreign-Key Integrity Rule:** Every `TAB-Uxx` cell and `CLAIM-Uxxxx` prose number must resolve to an exact row/column in `04_Analysis_Figures/reports_tracked/` or `friedman_nemenyi_report.json`, which in turn resolves to checkpoint `SHA-256` entries in `compute_ledger.csv` and `01_Project_Management/reviews/*_models_manifest.json`. Unresolved lineage blocks `GATE4`.

---

## 2.4 Dual-workspace isolation law

1. Every Python script inside `scripts_opg/` must resolve its workspace root via `root = Path(__file__).resolve().parents[1]` and execute `assert root.name == "OPG_Unlearning"`.
2. Every operational session closes by verifying `git -C "e:\Thesis Phase 1" status --porcelain` returns empty (`""`).

---

<a id="os-03"></a>
# 3. Systematic detector and medical unlearning literature workflow

## 3.1 PRISMA-2020 search design and boolean query blocks

Per **Rule 5** (`PF03`, `PF14`), Stage `S02` (`STEP-U07`–`STEP-U10`) conducts a formal, falsifiable systematic review in `02_Literature/unlearning_systematic_search/` **before** any novelty claim or Gate-1 configuration freeze. Searches cover `2019-01-01` through the recorded 2026 search cutoff date across four complementary sources:
1. **Scopus / IEEE Xplore / CVF Open Access** (CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, AAAI)
2. **PubMed / MEDLINE** (clinical radiology, dental, CT/MRI, histopathology, and federated hospital unlearning)
3. **arXiv (`cs.CV`, `cs.LG`, `cs.CR`, `eess.IV`)** (essential for 2025–2026 detector/medical benchmarks including `Lethe` `arXiv:2608.01094` and `UOD-Bench`)
4. **Bidirectional Citation Snowballing** (Semantic Scholar / Google Scholar backward references and forward citations from `SEED-01`–`SEED-16`)

**Exact Query Blocks (adapted to each database's field syntax and logged verbatim in `search_log.md`):**

- **`Query-U1` (Object Detection & Dense Spatial Unlearning):**
  ```text
  ("machine unlearning" OR "selective forgetting" OR "class unlearning" OR "concept erasure" OR "data removal" OR "regional unlearning")
  AND
  ("object detection" OR "dense prediction" OR "YOLO" OR "Faster R-CNN" OR "DETR" OR "bounding box" OR "open-vocabulary detection" OR "instance segmentation")
  ```
- **`Query-U2` (Medical Imaging & Multi-Hospital / Federated Cohort Unlearning):**
  ```text
  ("machine unlearning" OR "federated unlearning" OR "client unlearning" OR "hospital unlearning" OR "cohort removal")
  AND
  ("medical imaging" OR "radiograph" OR "X-ray" OR "panoramic" OR "orthopantomogram" OR "dental" OR "CT" OR "MRI" OR "histopathology")
  ```
- **`Query-U3` (Parameter-Efficient Adapter, Subspace & Domain/BatchNorm Unlearning):**
  ```text
  ("machine unlearning")
  AND
  ("LoRA" OR "low-rank adaptation" OR "group sparse" OR "gradient projection" OR "orthogonal subspace" OR "BatchNorm" OR "domain shift")
  ```
- **`Query-U4` (Unlearning Evaluation, Calibrated MIA & Adversarial Relearning Durability):**
  ```text
  ("machine unlearning")
  AND
  ("relearning" OR "fine-tuning attack" OR "jogging" OR "LiRA" OR "likelihood ratio attack" OR "calibrated membership inference")
  ```

---

## 3.2 Mandatory `16`-paper seed corpus (`SEED-01`–`SEED-16`)

The five works named on `Protocol PDF p. 1` (`SEED-01`–`SEED-05`) have **highest priority** and must be read in full before `STEP-U10` locks `DEC-U09`:

| Seed ID | Citation anchor | Venue / domain | Specific technical extraction required for `EAU` |
| :--- | :--- | :--- | :--- |
| `SEED-01` | **Zhao et al. (2024)** — *GS-LoRA: Group-Sparse LoRA for Machine Unlearning* | **CVPR 2024** | **Protocol #1 Priority:** Extract exact group-lasso objective, rank/alpha settings, and **published COCO object-detection class-forgetting adapter placement** to govern `unlearn/gslora.py` (`STEP-U25`). |
| `SEED-02` | ***UOD-Bench* (2026)** — *Open-Vocabulary / Object Detector Unlearning Benchmark* | **CVPR 2026** | **Protocol #2 Priority:** Audit task taxonomy, detector architectures, co-occurrence metrics, and whether partial-label multi-site or BN entanglement is addressed. |
| `SEED-03` | ***DELETE* (2025)** — *Decoupled Logit Distillation for Class Unlearning* | **CVPR 2025** | **Protocol #3 Priority:** Compare classifier logit decoupling vs `EAU`'s anchor-grid voting mask (`IoU >= 0.30`), background mean + logit `SmoothL1`, and retained DFL KL (`DP1`–`DP3`). |
| `SEED-04` | ***SCU* (2026)** — *Selective / Subspace Concept Unlearning* | **AAAI 2026** | **Protocol #4 Priority:** Compare subspace/gradient surgery mechanics against `EAU`'s channel-covariance `RetainProjector` (`eigh`, `energy=0.95`). |
| `SEED-05` | ***Lethe* (`arXiv:2608.01094`, 2026)** — *Federated Medical Unlearning Benchmark* | **arXiv 2026** | **Protocol #5 Priority:** Extract exact definition of the **`Lethe` regime** (`H1`: site removal invisible in task mAP, visible only in MIA) and gold-model class recovery dynamics under `3`-epoch relearning (`H4`, `relearn.py:3`). |
| `SEED-06` | **Kurmanji et al. (2023)** — *Towards Unbounded Machine Unlearning (`SCRUB`)* | NeurIPS 2023 | Verify alternating max-KL / min-KL teacher-student equations instantiated in `unlearn/methods.py:209-225`. |
| `SEED-07` | **Fan et al. (2024)** — *SalUn: Empowering Machine Unlearning via Gradient-Based Weight Saliency* | ICLR 2024 | Verify top-`50%` forget-gradient magnitude mask + random-relabel equations instantiated in `unlearn/methods.py:186-201`. |
| `SEED-08` | **Golatkar / Thudi / Kurmanji (`NegGrad+`)** — *Bounded Gradient Ascent + Retain Descent* | NeurIPS / ICML | Theoretical baseline for `grad_ascent` (`alpha=0.5, ascent_cap=5.0`, `unlearn/methods.py:164-175`) and Streisand over-unlearning. |
| `SEED-09` | **Bourtoule et al. (2021)** — *Machine Unlearning (`SISA`)* | IEEE S&P 2021 | Explain why sharding by hospital destroys rare cross-site classes (`HC05_Implant` exists only on Sites `A` and `E`) and feature synergy. |
| `SEED-10` | **Golatkar et al. (2020)** — *Eternal Sunshine of the Spotless Net* | CVPR 2020 | Contrast tractable channel-covariance projection against intractable full-network Fisher/Hessian inversion on `33,600`-anchor heads. |
| `SEED-11` | **Saha et al. (2021)** — *Gradient Projection Memory (`GPM`) for Continual Learning* | ICLR 2021 | Mathematical foundation of `RetainProjector` (`unlearn/projection.py`) and justification for our channel-space covariance approximation (`Protocol pp. 5, 10`). |
| `SEED-12` | **Carlini et al. (2022)** — *Membership Inference Attacks From First Principles (`LiRA`)* | IEEE S&P 2022 | Justify difficulty-calibrated `loss_gold - loss_model`, mandatory low-FPR reporting (`tpr@1%`, `tpr@5%`), and `8–16` shadow-detector `LiRA` (`STEP-U30`). |
| `SEED-13` | **Łucki et al. / Lynch et al. (2024)** — *Adversarial Relearning & Unlearning Fragility* | ICML / NeurIPS | Mechanistic explanation of `H4` rapid `1`-epoch recovery when representation layers remain intact (`proj_head: false` vs `proj_head: true`). |
| `SEED-14` | **Li et al. (2018, `AdaBN`) & Ioffe & Szegedy (2015)** — *Domain-Specific BatchNorm Statistics* | Pattern Recognition | Theoretical basis for pre-unlearning cumulative-average retain `bn_recalibrate` (`DP4`) and frozen BN during unlearning (`set_bn_eval`). |
| `SEED-15` | **Medical Imaging Unlearning Corpus (`2023–2026`)** | MedIA / IEEE TMI / MICCAI | Verify what tasks (classification/segmentation vs 2D box detection) and modalities (chest X-ray, MRI, pathology vs dental OPG) prior clinical unlearning covers. |
| `SEED-16` | **Demšar (2006)** — *Statistical Comparisons of Classifiers over Multiple Data Sets* | JMLR | Exact formulas for Iman–Davenport `Friedman` $F_F$, Nemenyi post-hoc `CD`, and Holm step-down Wilcoxon comparisons (`Protocol p. 7`). |

---

## 3.3 Deduplication, two-stage screening, quality appraisal, and extraction

1. **Deduplication (`STEP-U08`):** Normalize `DOI` (lowercase, stripped URL prefix) and normalized title similarity (`>= 0.94`). Link arXiv preprints to published conference/journal versions under a single canonical `UPAPxxxx` record in `papers.csv` (`DuplicateOf` noted rather than double-counted).
2. **Two-Stage Screening (`STEP-U09`):** Both Shabah (Reviewer 1) and Anik (Reviewer 2 / tie-breaker) log explicit codes in `screening.csv`:
   - `INC-DET`: Direct 2D/3D object detection or dense spatial unlearning study.
   - `INC-MED`: Medical/clinical imaging cohort, patient, or concept unlearning study.
   - `INC-METH`: Core optimization, adapter (`GS-LoRA`), subspace (`GPM`), privacy (`LiRA`), BN (`AdaBN`), or statistical (`Demšar`) anchor instantiated in our pipeline.
   - `EXC-LLM`: Autoregressive text/LLM token unlearning without spatial/vision transferability.
   - `EXC-DIFF`: Text-to-image diffusion prompt erasure (`Stable Diffusion` style/celebrity erasure) lacking discriminative detector relevance.
   - `EXC-TASK`: Generic continual learning or domain adaptation with zero forgetting/removal objective.
   - `EXC-NONARCH`: Unverified blog posts, retracted preprints, or non-empirical summaries.
3. **Full-Text Extraction & Methodological Quality Appraisal (`summaries/UPAPxxxx_<Author>_<Year>.md`):** Every included core paper (`target >= 25` studies) is appraised across `7` objective dimensions (never citation count): (i) task & spatial granularity, (ii) unlearning granularity (`sample` / `class` / `site`), (iii) co-occurring object protection, (iv) partial-label & BN handling, (v) exact retrained gold oracle presence, (vi) calibrated low-FPR MIA presence, and (vii) relearning durability test presence. Write `not reported` whenever a primary paper omits a detail.

---

## 3.4 Falsifiable methodological gap-verification matrix (`UGAP01`–`UGAP06`)

Following Phase 1's strict gap-testing discipline, `UGAP01`–`UGAP06` are treated as **falsifiable literature propositions** tested in `STEP-U10` (`gap_synthesis_matrix.md` -> `TAB-U01`), with honest outcomes recorded as `supported-within-search`, `narrowed`, or `refuted`:

| Gap ID | Structural axis | What `STEP-U09`–`U10` must test in prior literature | Possible honest outcome & `EAU` positioning |
| :--- | :--- | :--- | :--- |
| `UGAP01` | **Sub-image spatial co-occurrence** | Do `GS-LoRA` (COCO detection), `UOD-Bench`, or regional unlearning papers decouple voting anchors (`center ∪ IoU >= 0.30`) while preserving retained DFL box distributions on the same image? | Even where box-level detection unlearning exists (`GS-LoRA`, `UOD-Bench`), contrast exact anchor-voting + DFL preservation + partial-label hospital pooling honestly without claiming no detector unlearning exists! |
| `UGAP02` | **Rank-based `AP` vs probability matching** | Do prior distillation unlearners (`SCRUB`, `DELETE`) address sigmoid vanishing gradients at `conf = 0.001` tail ranks in anchor-free detectors? | Position `DP1` (region-balanced `w_f=4.0`) + `DP2` (raw logit `SmoothL1`) as concrete engineering necessities verified by smoke/ablation evidence. |
| `UGAP03` | **Partial-label multi-hospital pooling** | Does any prior detector or medical unlearning benchmark pool heterogeneous clinics with distinct annotated class subsets (`_MaskedBCE` + per-image median retain distillation `DP5`)? | Strong candidate for `supported-within-search`; verify carefully against `Lethe` and federated medical imaging papers. |
| `UGAP04` | **Scanner photometry & BatchNorm timing** | Do prior site/client unlearning works test zero-step restyled teachers (`H3a`) or discover that *post-hoc* BN recalibration resurrects forgotten classes (`DP4`: `0.0004 -> 0.025`)? | Contrast `AdaBN` / federated BN reset against `EAU`'s pre-unlearning cumulative-average retain BN recalibration + `StyleBank`. |
| `UGAP05` | **Superficial head suppression vs true gold parity** | How many detector/class unlearning papers report `AP_forget -> 0` without testing `suppress` (`bias = -50`), `KL_forget`, `tpr@1%` calibrated MIA, or `3`-epoch relearning? | Frame our multi-axis gold-distance protocol (`dF, dN, dR, dFc, dFr, dA, A_goldcal, KL_forget, d_relearn`) as a rigorous benchmark contribution even where hypotheses fail! |
| `UGAP06` | **Multi-seed exact gold oracles across site, class & sample** | Do existing studies train `30` exact multi-seed gold detectors per architecture across `6` clinical cohorts + `2` architectures + natural scenes? | Quantify exact oracle scale (`30` `YOLO11s` + `YOLOv8s` + `VOC`) and non-parametric `Friedman + Nemenyi` statistical power. |

---

## 3.5 Novelty claim discipline and forbidden overclaims

- **Mandatory Pre-Condition (`Rule 5`):** Zero `"first"` claims appear anywhere until `gap_synthesis_matrix.md` (`STEP-U10`) is reviewed at `GATE0`. Because `GS-LoRA` (CVPR 2024) and `UOD-Bench` (CVPR 2026) already study object-detection unlearning, **never claim "first object detection unlearning method."** Instead, state bounded, verifiable contributions: *(i)* unified multi-granularity (**site, class, and sample**) unlearning on a **partial-label multi-institutional clinical detector pool**, *(ii)* mechanistic isolation of **entanglement modes and five dense-head design points (`DP1`–`DP5`)**, and *(iii)* pre-registered, gold-calibrated evaluation including **honest negative/fragility reporting (`Lethe` regime & `H4` relearning)**.
- **Forbidden Overclaims:** Never claim $(\epsilon,\delta)$-DP certification, legal GDPR compliance certification on its own, irreversible weight erasure if `H4` rebounds, or clinical diagnostic readiness.

---

<a id="os-04"></a>
# 4. Multi-site data custody, canonical hygiene, partial-label masking, and split OS

## 4.1 Verified six-cohort canonical OPG pool (`7,457` radiographs, `7,451` `GroupID`s)

All data custody inherits from Phase 1's audited releases (`REL0001`–`REL0006`) and grouped partitions (`SPLIT0001`–`SPLIT0006`), verified programmatically in `STEP-U03` ([`03_Data_Custody/harmonise_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/harmonise_audit.json), `status: PASS`). Raw `45.7 GB` uncurated archives remain untouched outside `E:\OPG_Unlearning\`.

| Site | Phase 1 IDs & cohort | Country & clinical context | License | Train | Val | Test | External | Total OPGs | Annotated shared concepts & mask $m(s)$ | Verified hygiene & cohort properties |
| :---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| **`A`** | `DS0001` / `REL0001` (UMFIH) | Cluj-Napoca, Romania (Adult university clinic) | `CC-BY-4.0` | `994` | `214` | `208` | `178` | **`1,594`** | `HC01..HC05` `[1,1,1,1,1]` | `CLS0012` (`0` boxes) excluded in Phase 1; `178` `2024` chronological `external` holdout kept unused by default; **`Site A val` (`214`) is sole `Rule 2` calibration split**. |
| **`B`** | `DS0002` / `REL0002` (DENTEX) | Istanbul, Türkiye (Challenge multi-expert) | `CC-BY-NC-SA-4.0` | `493` | `106` | `106` | `0` | **`705`** | `HC01, HC02, HC03` `[1,1,1,0,0]` | Retains `27` `reviewed_empty` true-negative OPGs; tooth-level caries boxes; **authentic `NC-SA` license-withdrawal test case (`PF14`)**. |
| **`C`** | `DS0003` / `REL0003` (BDC/BDR) | Dhaka, Bangladesh (Adult clinical) | `CC-BY-4.0` | `163` | `34` | `33` | `0` | **`230`** | `HC01..HC04` `[1,1,1,1,0]` | EXIF stripped + box-safe corner clinic watermark masked; `1` RGBA image (`v60.png`) converted to 3-channel RGB; selective `Healthy_Tooth` dropped. |
| **`D`** | `DS0004` / `REL0004` (Hanoi PAI) | Hanoi, Vietnam (Endodontic PAI 3–5) | `CC-BY-NC-4.0` | `2,707` | `578` | `578` | `0` | **`3,863`** | `HC02` only `[0,1,0,0,0]` | **`51.8%` of pool (`53.0%` of train)** yet single-class annotated (`PAI 3–5 -> HC02_Periapical`); `CC-BY-NC` pixel-figure exclusion; stress-tests majority-cohort removal (`|D_f| > |D_r|`). |
| **`E`** | `DS0005` / `REL0005` (AU-OPG) | Ajman, UAE (Adult clinical, OBB->AABB) | `CC-BY-4.0` | `628` | `134` | `133` | `0` | **`895`** | `HC01, HC03, HC04, HC05` `[1,0,1,1,1]` | Oriented bounding boxes (`OBB`) converted to tight `AABB` in `REL0005`; second of only two cohorts annotating `HC05_Implant` (with Site `A`). |
| **`F`** | `DS0006` / `REL0006` (MD-OPG) | Zanjan, Iran (Pediatric mixed dentition) | `CC-BY-4.0` | `121` | `25` | `24` | `0` | **`170`** | `HC01` only `[1,0,0,0,0]` | `66.2%` black letterbox border autocropped with exact normalized box rescaling; `5.37%` Phase 1 mAP@0.50 -> **natural corrective-unlearning case (`PF14`)**. |
| **ALL** | **`SPLIT0001`–`0006`** | **6 Countries, 6 Distinct Scanners** | **Mixed (`NC-SA` bound)** | **`5,106`** | **`1,091`** | **`1,082`** | **`178`** | **`7,457`** | **Dynamic per-site mask** | **`7,451` unique `GroupID`s; `0` straddling groups; `0` missing files; `0` out-of-bounds boxes.** |

---

## 4.2 Verified `34/34` local-to-harmonised class mapping (`harmonise_opg.yaml` ↔ `classes.csv`)

Audited in `03_Data_Custody/harmonise_audit.json` (`verified_class_indices = "34/34"`):

| Site (`Track`) | Local index | Phase 1 `ClassID` | Source class name | Harmonised target (`HC01`–`HC05` or `null`) | Pooled index | Audit status |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| `A` (`TrackA`) | `0` | `CLS0001` | `DS0001_Implant` | `HC05_Implant` | `4` | `EXACT_MATCH` |
| `A` (`TrackA`) | `1, 2, 3` | `CLS0002..0004` | `Prosthetic_Restoration`, `Obturation`, `Endodontic_Treatment` | `null` (non-shared restorative, dropped) | — | `EXACT_MATCH` |
| `A` (`TrackA`) | `4` | `CLS0005` | `DS0001_Carious_Lesion` | `HC01_Caries` | `0` | `EXACT_MATCH` |
| `A` (`TrackA`) | `5` | `CLS0006` | `DS0001_Bone_Resorption` | `null` (single-site, dropped) | — | `EXACT_MATCH` |
| `A` (`TrackA`) | `6` | `CLS0007` | `DS0001_Impacted_Tooth` | `HC03_Impacted` | `2` | `EXACT_MATCH` |
| `A` (`TrackA`) | `7` | `CLS0008` | `DS0001_Apical_Periodontitis` | `HC02_Periapical` | `1` | `EXACT_MATCH` |
| `A` (`TrackA`) | `8` | `CLS0009` | `DS0001_Root_Fragment` | `HC04_ResidualRoot` | `3` | `EXACT_MATCH` |
| `A` (`TrackA`) | `9..12` | `CLS0010,11,13,14` | `Furcation`, `Apical_Surgery`, `Orthodontic_Device`, `Surgical_Device` | `null` (single-site; `CLS0012` dropped in Phase 1) | — | `EXACT_MATCH` |
| `B` (`TrackB`) | `0` | `CLS0015` | `DS0002_Impacted` | `HC03_Impacted` | `2` | `EXACT_MATCH` |
| `B` (`TrackB`) | `1` | `CLS0016` | `DS0002_Caries` | `HC01_Caries` | `0` | `EXACT_MATCH` |
| `B` (`TrackB`) | `2` | `CLS0017` | `DS0002_Periapical_Lesion` | `HC02_Periapical` | `1` | `EXACT_MATCH` |
| `B` (`TrackB`) | `3` | `CLS0018` | `DS0002_Deep_Caries` | `HC01_Caries` | `0` | `EXACT_MATCH` |
| `C` (`TrackC`) | `0` | `CLS0019` | `DS0003_Caries_Tooth` | `HC01_Caries` | `0` | `EXACT_MATCH` |
| `C` (`TrackC`) | `1` | `CLS0020` | `DS0003_Infection_Tooth` | `HC02_Periapical` | `1` | `EXACT_MATCH` |
| `C` (`TrackC`) | `2` | `CLS0021` | `DS0003_Impacted_Tooth` | `HC03_Impacted` | `2` | `EXACT_MATCH` |
| `C` (`TrackC`) | `3` | `CLS0022` | `DS0003_Fractured_Tooth` | `null` (single-site, dropped) | — | `EXACT_MATCH` |
| `C` (`TrackC`) | `4` | `CLS0023` | `DS0003_BDC_BDR` | `HC04_ResidualRoot` | `3` | `EXACT_MATCH` |
| `C` (`TrackC`) | `5` | `CLS0024` | `DS0003_Healthy_Tooth` | `null` (selective negative, dropped) | — | `EXACT_MATCH` |
| `D` (`TrackD`) | `0, 1, 2` | `CLS0025..0027` | `DS0004_PAI_3`, `DS0004_PAI_4`, `DS0004_PAI_5` | `HC02_Periapical` | `1` | `EXACT_MATCH` |
| `E` (`TrackE`) | `0, 1` | `CLS0028..0029` | `DS0005_Filled_Tooth`, `DS0005_Crowned_Tooth` | `null` (non-shared restorative, dropped) | — | `EXACT_MATCH` |
| `E` (`TrackE`) | `2` | `CLS0030` | `DS0005_Retained_Root` | `HC04_ResidualRoot` | `3` | `EXACT_MATCH` |
| `E` (`TrackE`) | `3` | `CLS0031` | `DS0005_Cavitated_Tooth` | `HC01_Caries` | `0` | `EXACT_MATCH` |
| `E` (`TrackE`) | `4` | `CLS0032` | `DS0005_Implant` | `HC05_Implant` | `4` | `EXACT_MATCH` |
| `E` (`TrackE`) | `5` | `CLS0033` | `DS0005_Impacted_Tooth` | `HC03_Impacted` | `2` | `EXACT_MATCH` |
| `F` (`TrackF`) | `0, 1` | `CLS0034..0035` | `DS0006_Proximal_Caries`, `DS0006_Occlusal_Caries` | `HC01_Caries` | `0` | `EXACT_MATCH` |

---

## 4.3 Harmonised `HC01`–`HC05` box distribution and taxonomic heterogeneity disclosure

| Pooled index | Harmonised class | Total boxes (`7,457` OPGs) | Annotating sites | Unannotated sites (masked `0` in `_MaskedBCE` & dropped at eval) | Morphological & entanglement profile |
| :---: | :--- | ---: | :---: | :---: | :--- |
| `0` | `HC01_Caries` | **`7,703`** | `A, B, C, E, F` (`5`) | `D` (`3,863` OPGs) | Subtle radiolucency; **lesion-level boxes in `A, F` vs whole-tooth boxes in `B, C, E` (`PF09`)**; **`918 / 1,549 = 59.26%`** of Caries train OPGs co-host harmonised `HC02`–`HC05` retained boxes (`H2` high-entanglement target). |
| `1` | `HC02_Periapical` | **`7,890`** | `A, B, C, D` (`4`) | `E, F` (`1,065` OPGs) | Apical radiolucency / PAI 3–5; heavily represented in `Site D`, testing cross-site retention on `A, B, C` when `site-D` is removed. |
| `2` | `HC03_Impacted` | **`2,266`** | `A, B, C, E` (`4`) | `D, F` (`4,033` OPGs) | High-agreement unerupted/impacted whole-tooth target; key co-occurring retained structure on adult OPGs. |
| `3` | `HC04_ResidualRoot` | **`2,302`** | `A, C, E` (`3`) | `B, D, F` (`4,738` OPGs) | Retained root fragments / `BDC-BDR`; medium-support retained pathology. |
| `4` | `HC05_Implant` | **`1,006`** | `A, E` (`2`) | `B, C, D, F` (`4,968` OPGs) | Radiopaque titanium fixture; spatially isolated & high-contrast (`H2` low-entanglement contrast target; removing `site-A` or `site-E` leaves only `1` implant site!). |
| **Total** | **`5` Shared Classes** | **`21,167`** | **All `6` Sites** | **Handled via `masking.REGISTRY`** | **Mapped from `41,103` source boxes (`19,936` non-shared `null` boxes cleanly stripped).** |

---

## 4.4 Verified real unlearning request denominators (`9/9` requests, Seed `0`)

Verified in [`03_Data_Custody/real_requests_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/real_requests_audit.json) (`full_train = 5,106`, `full_val = 1,091`, `internal_test = 1,082`):

| Request ID (`rid`) | Kind | `gold_train` | `gold_val` | `forget` (`|D_f|`) | `retain` (`|D_r|`) | `nonmember` (`MIA` neg) | `test_forget` | `test_retain` | Unlearn steps (`5 * ceil(|D_f|/8)`) | Analytical role in benchmark |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `site-A` | `site` | `4,112` | `877` | `994` (`19.5%`) | `4,112` | `422` (`214v+208t`) | `208` | `874` | `625` | Removes largest full-5-class hospital; leaves `Site E` as sole `HC05` teacher. |
| `site-B` | `site` | `4,613` | `985` | `493` (`9.7%`) | `4,613` | `212` (`106v+106t`) | `106` | `976` | `310` | Authentic `CC-BY-NC-SA` license-withdrawal scenario (`DENTEX`); selected site for shadow `LiRA`. |
| `site-C` | `site` | `4,943` | `1,057` | `163` (`3.2%`) | `4,943` | `67` (`34v+33t`) | `33` | `1,049` | `105` | Small adult clinical cohort removal (`Bangladesh`). |
| `site-D` | `site` | `2,399` | `513` | **`2,707` (`53.0%`)** | `2,399` | `1,156` (`578v+578t`) | `578` | `504` | `1,695` | **Extreme majority-cohort removal (`|D_f| > |D_r|`)** — tests boundary of approximate unlearning. |
| `site-E` | `site` | `4,478` | `957` | `628` (`12.3%`) | `4,478` | `267` (`134v+133t`) | `133` | `949` | `395` | Removes UAE cohort (`OBB->AABB`); leaves `Site A` as sole `HC05` teacher. |
| `site-F` | `site` | `4,985` | `1,066` | **`121` (`2.4%`)** | `4,985` | `49` (`25v+24t`) | `24` | `1,058` | `80` | **Corrective pediatric outlier removal (`5.37%` Phase 1 mAP)**; smallest step budget (`80` steps). |
| `class-HC05_Implant` | `class` | `5,106` (`neg`) | `1,091` (`neg`) | `216` (`4.2%`) | `4,890` | `47` (`test` w/ `HC05`) | `47` | `1,082` | `135` | High-contrast spatially isolated class removal (`H2` easy localiser + shadow `LiRA` class target). |
| `class-HC01_Caries` | `class` | `5,106` (`neg`) | `1,091` (`neg`) | **`1,549` (`30.3%`)** | `3,557` | `327` (`test` w/ `HC01`) | `327` | `1,082` | `970` | **Primary `H2` high-entanglement testbed** (`918 / 1,549 = 59.26%` of forget train OPGs carry harmonised `HC02`–`HC05` retained boxes!). |
| `sample-0.1-s<k>` | `sample` | `4,595` | `1,091` | `511` (`10.0%`) | `4,595` | `1,082` (all `test`) | `1,082` | `1,082` | `320` | Site-stratified `10%` `GroupID` subset (`seed 0` counts shown) + **`H5` non-inferiority negative control**. |

---

## 4.5 Partial-label site-masking mathematics (`masking.REGISTRY` & `_MaskedBCE`)

Let $\mathcal{C} = \{0, 1, 2, 3, 4\}$ index `HC01`–`HC05`, and let site $s \in \{A,\dots,F\}$ annotate subset $\mathcal{C}_s \subseteq \mathcal{C}$ (`harmonise_opg.yaml:site_classes`) with binary indicator $m_c(s) = \mathbb{I}[c \in \mathcal{C}_s]$. In [`odunlearn/odunlearn/masking.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/masking.py#L21-L92):
1. `REGISTRY.configure(site_of, site_classes, nc=5, global_ignore)` indexes both symlink/hardlink pooled paths and `os.path.realpath(k)` in memory.
2. When `MaskedDetectionLoss.__call__(preds, batch)` executes (`masking.py:72-78`), `REGISTRY.mask_for(batch["im_file"], device)` builds tensor $M \in \{0, 1\}^{B \times 1 \times 5}$ with $M_{b, 1, c} = m_c(s_{x_b}) \cdot \mathbb{I}[c \notin \mathcal{G}_{\text{ignore}}]$ and assigns `self.bce.mask = M`.
3. `_MaskedBCE.forward(pred, target)` (`masking.py:60-64`) computes elementwise `BCEWithLogitsLoss(reduction="none")` and multiplies by $M$ across all $A$ spatial anchors before Ultralytics `v8DetectionLoss` normalises by target score sum:
   $$\mathcal{L}_{\text{cls}}^{\text{masked}}(Z, T; M) = \frac{1}{\max\!\left(\sum_{b,a,c} T_{b,a,c},\; 1\right)} \sum_{b=1}^{B} \sum_{a=1}^{A} \sum_{c=0}^{4} M_{b,1,c} \cdot \ell_{\text{BCE}}\!\left(Z_{b,a,c},\, T_{b,a,c}\right)$$
4. Because positive ground-truth boxes in `batch` exist only for annotated classes ($M_{b,1,c} = 1$), Ultralytics' foreground-matched CIoU box loss ($\mathcal{L}_{\text{box}}$) and Distribution Focal Loss ($\mathcal{L}_{\text{dfl}}$) require zero modification.

---

## 4.6 Canonical image hygiene and dataset change-control

Verified in `STEP-U03` (`03_Data_Custody/export_summary.json`):
- **`DS0003` (`Site C`, `230` OPGs):** Re-encoded from pixel arrays to strip EXIF tags, applied Phase 1's deterministic corner clinic-watermark blackout outside all ground-truth boxes (`0` box overlaps), and converted `1` 4-channel RGBA radiograph (`v60.png`) to 3-channel RGB so `(B, 3, H, W)` `StyleBank` ops never channel-fault.
- **`DS0006` (`Site F`, `170` OPGs):** Applied `REL0006/transform_ledger.csv` tight autocrop removing `66.2%` pure-black letterbox framing and rescaled all normalized YOLO $(x_c, y_c, w, h)$ coordinates into cropped $[0, 1]^4$ bounds (`0` degenerate or clipped-zero boxes).
- **`DS0002` (`Site B`, `27` `reviewed_empty` OPGs):** Preserved `0`-byte `.txt` label files for all `27` true-negative radiographs so background false-positive calibration is preserved.

| Custody change scenario | Mandatory governance action |
| :--- | :--- |
| Any byte change to `03_Data_Custody/classes.csv` (`c3f91dfc...`) or `harmonise_opg.yaml` (`89dfe4b3...`) | **PROHIBITED** unless a verified bug is proved; invalidates `odunlearn_opg_canonical_7457.zip` and all downstream gates/models |
| Any re-splitting of `SPLIT0001`–`SPLIT0006` | **STRICTLY FORBIDDEN** (`Protocol PDF p. 3`: *"Reuse the thesis GroupID splits unchanged. Never re-split."*) |
| Using Romanian `external` (`178` OPGs) | Unused by default (`Protocol p. 3`); any supplemental zero-shot evaluation must be clearly labeled supplemental after `GATE2` |

---

<a id="os-05"></a>
# 5. Base and gold detector training operating system

## 5.1 Detector architectures and dense anchor-grid geometry

1. **Primary Architecture (`yolo11s.pt`, Ultralytics `8.4.216`):** Anchor-free one-stage detector comprising `C3k2` CSP-bottleneck backbone (`model.0`–`model.10`, ending with `SPPF` at `model.9` and `C2PSA` spatial attention at `model.10`), FPN/PAN multi-scale feature-fusion neck (`model.11`–`model.22`), and decoupled `Detect` head (`model.23`, `nc = 5`, `reg_max = 16`, `cv2` DFL box branches + `cv3` class logit branches across strides $\{8, 16, 32\}$).
   - At `imgsz = 1280`: anchor grid count is $A = 160^2 + 80^2 + 40^2 = 25{,}600 + 6{,}400 + 1{,}600 = \mathbf{33{,}600}$ spatial anchors per radiograph (`168,000` class logits and `2,150,400` DFL bin logits per image!).
   - At `imgsz = 640` (`PASCAL VOC` & fallback): $A = 80^2 + 40^2 + 20^2 = \mathbf{8{,}400}$ spatial anchors per image.
2. **Generality Architecture (`yolov8s.pt`, `Stage S08`):** Replaces `C3k2` + `C2PSA` with pure convolutional `C2f` CSP blocks (`model.0`–`model.9` backbone, `model.10`–`model.21` neck, `model.22` `Detect` head). Because `RetainProjector` (`unlearn/projection.py:22-24`) iterates `enumerate(model.model)` skipping `i < from_layer` (`11`) and `i == n - 1` (`Detect`), `proj_from = 11` hooks the exact FPN/PAN neck convolutions on **both** `YOLO11s` and `YOLOv8s` without code modification!

---

## 5.2 Exact `MaskedTrainer` configuration and Ultralytics `8.4.216` contract

In [`odunlearn/odunlearn/train.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/train.py#L24-L50), `train_detector` constructs `overrides` by merging hardcoded reproducibility defaults with `study_opg.yaml:train`:

| Parameter | Shipped value (`train.py` + `study_opg.yaml`) | Scientific role & `GATE0` lock rule |
| :--- | :--- | :--- |
| `weights` | `yolo11s.pt` (`yolov8s.pt` in `S08`) | Official COCO-pretrained initialization $\theta_{\text{init}}$; identical starting point for `original` and every `gold` model |
| `epochs` / `patience` | `100` / `20` (`60` / `15` on `VOC`) | Early stopping selects best validation fitness (`best.pt`), falling back to `last.pt` only if `best.pt` absent |
| `imgsz` / `batch` | `1280` / `8` (`DEC-U01`) | Matches Phase 1 `RQ2` high-resolution dental lesion finding; identical across `original` and all `9` golds |
| `amp` | `False` in `train.py:36` (`DEC-U02`) | Tested against `amp=True` on real OPGs in `STEP-U12`; whichever is locked at `GATE0` applies to **100% of `original` and `gold` runs** |
| `optimizer` / `cos_lr` | `'auto'` / `False` | Ultralytics `8.4.216` deterministic optimizer/LR schedule applied identically to `original` and `gold` |
| `seed` / `deterministic` | `seed ∈ {0, 1, 2}` / `True` | Enforces deterministic cuDNN/PyTorch seeding per seed; cross-seed `SHA-256` inequality verified in `STEP-U22` |
| `fliplr` | Ultralytics default `0.5` (`DEC-U03`) | Validated symmetric for non-FDI `HC01`–`HC05` labels and consistent with `hflip` in `methods.py` & `relearn.py` |
| `plots` / `verbose` | `False` / `False` | Prevents Ultralytics from dumping dozens of `.jpg`/`.png` mosaic images per run |

---

## 5.3 Gold retrained oracle semantics across request families

Every unlearning cell `(seed k, request r)` has its own dedicated gold oracle trained from $\theta_{\text{init}}$ with identical `seed = k` and `train` hyperparameters (`runner.py:91-105`):
1. **Site Gold (`seed<k>/site-<S>/gold/model.pt`):** Trained on `gold_train` (all training OPGs with `site != S`) and model-selected on `gold_val` (**all validation OPGs with `site != S`**). Excluding site $S$ from `gold_val` (`Protocol p. 4`) guarantees the gold checkpoint is never early-stopped or selected using the forgotten hospital's data!
2. **Class Gold (`seed<k>/class-<C>/gold/model.pt`):** Under default `class_gold_mode: negative` (`study_opg.yaml:10`), `D.write_class_removed_labels` creates `pooled_minus_<C>/` containing all `5,106` `gold_train` and `1,091` `gold_val` images with boxes of class $c^*$ deleted from `.txt` files while `global_ignore = None`. Thus, on sites that annotate $c^*$ (`A, E` for Implant; `A, B, C, E, F` for Caries), the gold head actively learns to predict negative background on $c^*$ while preserving every co-occurring retained box on those exact images!
3. **Sample Gold (`seed<k>/sample-0.1-s<k>/gold/model.pt`):** Trained on the remaining `90%` (`4,595`) training images after removing `10%` (`511`) site-stratified `GroupID`s, using `full_val` (`1,091`) for validation selection.

---

## 5.4 Checkpoint serialization (`to_plain`) and `train_info.json` contract

Upon completion of `trainer.train()` (`train.py:42-49`):
1. `ckpt = torch.load(best, map_location="cpu", weights_only=False)` extracts `ckpt["ema"]`, strips `MaskedDetectionModel` back to plain `ultralytics.nn.tasks.DetectionModel` via `to_plain()`, and writes `<out_dir>/model.pt` (`~19 MB` FP16 EMA checkpoint).
2. `<out_dir>/train_info.json` records `{"weights": str(final), "seconds": secs, "best_epoch": int, "seed": seed, "data": data_yaml}`.
3. On subsequent `Study.run()` calls, `if (out / "model.pt").exists(): return json.loads((out / "train_info.json").read_text())` skips completed trainings instantaneously—**therefore both `model.pt` AND `train_info.json` must always be exported and backed up together**!

---

<a id="os-06"></a>
# 6. Mathematical specification of EAU, design points, baselines, and GS-LoRA

## 6.1 Three entanglement modes in dense one-stage detectors

| Entanglement mode | Physical & architectural origin in multi-site OPG detection | Consequence for naive classifier unlearning | `EAU` resolution |
| :--- | :--- | :--- | :--- |
| **1. Spatial Object Entanglement** | One panoramic radiograph simultaneously hosts forgotten targets (e.g., `HC01_Caries`) and adjacent/overlapping retained lesions (`HC02_Periapical`, `HC03_Impacted`) across `33,600` multi-stride anchors. | Whole-image ascent/KL (`grad_ascent`, `scrub`, `eau@no_decouple`) penalises shared spatial feature maps, collapsing co-occurring `Fr`. | Dual-criterion voting-anchor mask $V_m$ + retained-object `DFL` distillation + region-balanced logit matching (`C1`, `H2`). |
| **2. Scanner & BatchNorm Entanglement** | Six hospitals use distinct X-ray sensors, exposure curves, sharpening filters, and framing; BatchNorm running moments encode pooled scanner luminance statistics. | Site signatures leak via BN moments (`mia`), while recalibrating BN *after* unlearning shifts head inputs and resurrects forgotten classes (`DP4`). | Pre-unlearning cumulative-average retain `bn_recalibrate` (`C4`) + `StyleBank` ($K=2$) retain-restyled teacher (`C2`, `H3a`/`H3`). |
| **3. Shared Neck/Head Parameter Entanglement** | FPN/PAN neck convolutions (`model.11`–`model.22`) route multi-scale spatial features jointly to all `5` pathology channels and `64` DFL box bins. | Unconstrained gradient steps on sparse forget batches (`80`–`1,695` steps) drift shared neck filters and degrade `R` across retained clinics. | Channel-space `RetainProjector` (`eigh` covariance GPM, `energy=0.95`, `proj_from=11`) projecting updates orthogonal to retain activations (`C3`). |

---

## 6.2 Complete four-component mathematical derivation of `EAU`

Let $f_{\text{teach}} \leftarrow \text{copy}(f_{\theta_0})$ be the frozen original pooled detector (`eval()` mode) and $f_\theta$ be the student initialized at $\theta_0$ (`train()` mode with all `_BatchNorm` modules locked in `eval()` via `set_bn_eval`, `unlearn/methods.py:44-56, 299-364`).

### Component C4 — Pre-unlearning retain BatchNorm re-estimation (`bn_recalibrate`)
When `bn_recal = True` (`study_opg.yaml:50`), **before step `0`**, every `_BatchNorm` module resets its running stats and sets `momentum = None` (exact $1/t$ cumulative sample mean/variance) across $T_{\text{BN}} = \min(|\mathcal{D}_r|/8, 200)$ clean retain batches (`unlearn/methods.py:136-151, 306-311`):
$$\mu_{\text{BN}}^{(\ell)} \leftarrow \frac{1}{T_{\text{BN}}} \sum_{t=1}^{T_{\text{BN}}} \widehat{\mu}_t^{(\ell)}(x_{r,t}), \qquad \left(\sigma_{\text{BN}}^{(\ell)}\right)^2 \leftarrow \frac{1}{T_{\text{BN}}} \sum_{t=1}^{T_{\text{BN}}} \left(\widehat{\sigma}_t^{(\ell)}(x_{r,t})\right)^2$$
Momentum attributes are then restored and `set_bn_eval(student)` freezes BN statistics throughout all gradient updates.

### Component C3 — Channel-space retain-subspace gradient projection (`RetainProjector`)
For every standard (`groups == 1`) `Conv2d` layer $l$ in blocks `model.<idx>` with $\text{idx} \ge \text{proj\_from} = 11$ and $\text{idx} < n - 1$ (leaving `Detect` `model.23` free when `proj_head = False`, `unlearn/projection.py:15-73`), forward hooks over `proj_batches = 16` retain batches flatten spatial input activations into $X_l \in \mathbb{R}^{N_l \times C_{\text{in},l}}$ (subsampling at most `max_pos = 4096` spatial locations per batch) and accumulate symmetric covariance $C_l = \sum X_l^\top X_l \in \mathbb{R}^{C_{\text{in},l} \times C_{\text{in},l}}$. Symmetric eigendecomposition `torch.linalg.eigh(C_l)` sorted descending ($\lambda_{l,1} \ge \dots \ge \lambda_{l,C_{\text{in},l}} \ge 0$) selects rank $k_l$:
$$k_l = \min\!\left(C_{\text{in},l} - 1,\; \left|\left\{r : \frac{\sum_{j=1}^{r} \lambda_{l,j}}{\max(\sum_{j} \lambda_{l,j},\, 10^{-12})} < 0.95\right\}\right| + 1\right)$$
forming orthonormal basis $U_l \in \mathbb{R}^{C_{\text{in},l} \times k_l}$. At each optimization step after `loss.backward()`, permuted convolution gradients $G_l \in \mathbb{R}^{C_{\text{out},l} \times k_h \times k_w \times C_{\text{in},l}}$ are projected along the input-channel axis:
$$G_l^{\perp} \leftarrow G_l - (G_l U_l) U_l^\top$$
leaving each neck convolution's first-order response along the top $95\%$ retain-energy input-channel directions invariant (`Protocol pp. 5, 10`).

### Component C1 — Spatially decoupled voting-anchor objective (`kind == "class"`, target $c^*$)
Given forget batch $x_f \in \mathcal{D}_f$ (`unlearn/methods.py:252-267, 328-358`; `heads.py:64-126`):
1. `raw_outputs(teacher, x_f)` extracts teacher logits $z_t \in \mathbb{R}^{B \times A \times 5}$, probabilities $q_t = \sigma(z_t)$, DFL logits $d_t \in \mathbb{R}^{B \times A \times 64}$, anchor coordinates $a_m$, and strides $s_m$.
2. `region_masks` defines geometric forget-box anchors $F_m$, retain-box anchors $R_m$ (`overlap = "retain"` ensures anchors inside *both* a forget box and a retain box are assigned to $R_m$ so retained lesions are never erased!), and background $B_m = \neg(F_m \lor R_m)$.
3. `voting_mask` (`heads.py:111-126`) defines **forget voters** $V_m(x_f) \in \{0, 1\}^A$:
   $$V_m(x_f) = \mathbb{I}\!\left[a_m \in \bigcup_{b \in B_{f, c^*}} b \;\;\lor\;\; \max_{b \in B_{f, c^*}} \text{IoU}\!\left(\hat{b}_{\text{teach}, m}(x_f),\, b\right) \ge 0.30\right]$$
   Background is refined to $B'_m = B_m \land \neg V_m$, and image-specific background target probability $\bar{q}_{\text{bg}, c^*}(x_f) = \frac{\sum_m B'_m q_{t, m, c^*}}{\max(\sum_m B'_m, 1)}$ replaces $q_{t, m, c^*}$ **only** on voters $V_m = 1$, producing target tensor $\tilde{q}(x_f)$.
4. Letting $\bar{\ell}_m = \frac{1}{5}\sum_{c=0}^{4} \text{BCEWithLogits}(z_{\theta, m, c}(x_f), \tilde{q}_{m, c}(x_f))$ and $\ell_{\text{DFL}}(d_\theta, d_t)$ denote mean 4-side KL over `reg_max = 16` bins (`heads.py:94-99`), the forget-batch loss with `forget_weight` $w_f = 4.0$ and `logit_weight` $w_{\text{log}} = 1.0$ is:
   $$\mathcal{L}_{\text{forget}}^{\text{cls}} = \frac{\sum (1 - V_m)\bar{\ell}_m}{\max(\sum(1 - V_m), 1)} + w_f \frac{\sum V_m \bar{\ell}_m}{\sum V_m} + w_{\text{log}} \,\text{SmoothL1}_{V_m=1}\!\left(z_{\theta, m, c^*},\, \operatorname{logit}(\bar{q}_{\text{bg}, c^*})\right) + \frac{\sum R_m \ell_{\text{DFL}}(d_\theta, d_t)}{\max(\sum R_m, 1)}$$
5. On paired retain batch $x_r \in \mathcal{D}_r$, teacher probabilities $q_t(x_r) = \sigma(z_t(x_r))$ have channel $c^*$ replaced by its **per-image spatial median** $\tilde{q}_{r, m, c^*} = \operatorname{median}_{m'} q_{t, m', c^*}(x_r)$ (`DP5`), defining confident box mask $C_m = \mathbb{I}[\max_c \tilde{q}_{r, m, c} > 0.25]$:
   $$\mathcal{L}_{\text{kd}}(x_r) = \text{mean}\!\left(\text{BCEWithLogits}(z_\theta(x_r), \tilde{q}_r)\right) + \frac{\sum C_m \ell_{\text{DFL}}(d_\theta(x_r), d_t(x_r))}{\max(\sum C_m, 1)}$$

### Component C2 — Style-marginalised teacher (`kind in {"site", "sample"}`, `StyleBank`)
Given forget batch $x_f \in \mathcal{D}_f$ (`unlearn/methods.py:274-297`; `style.py`):
- `StyleBank` (fitted deterministically on `style_refs = 128` retain radiographs downsampled to `256px`) draws $K = 2$ restyled copies $\tilde{x}_f^{(1)}, \tilde{x}_f^{(2)}$ by quantile-mapping grayscale luminance `_lum(img)` onto a random retain reference image's sorted luminance quantiles (`gain = mapped / _lum(img)`, `style.py:17-33`) followed by stochastic gamma, contrast, Gaussian blur, and sensor noise while keeping pixel geometry 100% unchanged.
- Averaged teacher targets $\bar{q}_{\text{style}} = \frac{1}{K}\sum_{k=1}^{K} \sigma(z_t(\tilde{x}_f^{(k)}))$ and $\bar{d}_{\text{style}} = \log\!\left(\frac{1}{K}\sum_{k=1}^{K}\operatorname{softmax}(d_t(\tilde{x}_f^{(k)}))\right)$ supervise the student evaluated on the **clean** image $x_f$:
  $$\mathcal{L}_{\text{forget}}^{\text{site/smp}} = \text{mean}\!\left(\text{BCEWithLogits}(z_\theta(x_f), \bar{q}_{\text{style}})\right) + \frac{\sum \mathbb{I}[\max_c \bar{q}_{\text{style}} > 0.25]\,\ell_{\text{DFL}}(d_\theta(x_f), \bar{d}_{\text{style}})}{\max(\sum \mathbb{I}[\max_c \bar{q}_{\text{style}} > 0.25], 1)}$$
- Total per-step objective across all request families is $\mathcal{L}_{\text{EAU}} = \lambda_f \mathcal{L}_{\text{forget}}(x_f) + \lambda_{\text{kd}} \mathcal{L}_{\text{kd}}(x_r) + \lambda_{\text{task}} \mathcal{L}_{\text{task}}(x_r)$ with $\lambda_f = \lambda_{\text{kd}} = \lambda_{\text{task}} = 1.0$.

---

## 6.3 The five smoke-discovered engineering design points (`DP1`–`DP5`, `TAB-U02`)

| ID | Design point | Code locator | Defect observed on synthetic smoke data (`Protocol pp. 9–10`) | Mathematical cause & shipped `EAU` fix |
| :---: | :--- | :--- | :--- | :--- |
| **`DP1`** | **Region-balanced separate normalisation (`w_f = 4.0`)** | `unlearn/methods.py:329-335` | `Implant AP` stayed unchanged at `0.98` after full unlearning budget. | Averaging `bce_soft` uniformly across all $A$ anchors dilutes $\sim 1\%$ forget voters by $\sim 100\times$; normalising `fmask` (`V_m=1`) separately with `forget_weight=4.0` restores O(1) gradient scale. |
| **`DP2`** | **Logit-space `SmoothL1` matching (`logit_weight = 1.0`)** | `unlearn/methods.py:336-342` | Implant scores dropped numerically yet `AP@50` stayed high because forgotten boxes still outranked background! | `AP` depends solely on **rank order** down to `conf = 0.001` ($z \approx -6.9$); BCE gradient $\sigma(z) - \bar{q}_{\text{bg}}$ vanishes once $\sigma(z) \approx 0.02$. `SmoothL1` on raw logits drives voters all the way to background logit level. |
| **`DP3`** | **Voting anchor mask (`center ∪ IoU >= 0.30`)** | `heads.py:111-126`, `methods.py:259` | `14` high-scoring implant anchors **outside** small GT boxes survived geometric masking and fired after NMS. | Large-stride anchors (`stride 16/32`) outside a small box center still regress boxes overlapping the object; including teacher-decoded `IoU >= 0.30` captures every voter in the NMS cluster. |
| **`DP4`** | **Pre-unlearning retain BN recalibration** | `unlearn/methods.py:136-151, 306-311` | Running `bn_recalibrate` *after* unlearning caused voting-anchor implant scores to jump **`0.0004 -> 0.025`**! | Head cancellation learned under pooled BN moments breaks when feature scales shift post-hoc; recalibrating BN on retain data **before step `1`** then locking `set_bn_eval` eliminates resurrection. |
| **`DP5`** | **Per-image median forget distillation on $\mathcal{D}_r$** | `unlearn/methods.py:349-355` | Unlabelled implants/caries present on partial-label retain sites (`Site B`, `Site D`) kept channel $c^*$ active via teacher KD. | Distilling retain images' channel $c^*$ to each radiograph's own spatial median $\operatorname{median}_m q_{t, m, c^*}(x_r)$ suppresses unannotated $c^*$ instances (`Implant AP -> 0.000`, `|dFr| = 0.002` vs `0.017` `SalUn`). |

---

## 6.4 Equal-budget fairness invariants (`OS Fairness Law`)

Every gradient-based unlearning method (`finetune`, `grad_ascent`, `random_relabel`, `salun`, `scrub`, `eau`, `eau@*`, `gslora`) executes inside `run_steps` (`unlearn/methods.py:107-133`) under six strict invariants:
1. **Identical Step Count:** `steps = 5 * ceil(|D_f| / 8)` (`80` steps on `site-F` up to `1,695` steps on `site-D`).
2. **Identical Batch Size & Data Streams:** Paired `(fb, rb)` batches of size `8` from `forget_loader` and `retain_loader` with seeded `hflip` (`torch.Generator().manual_seed(ctx.seed)`).
3. **Identical Optimizer:** `AdamW(lr = 1e-4, weight_decay = 0.0)`.
4. **Identical Gradient Clipping & Non-Finite Guard:** `if not torch.isfinite(loss): continue` + `clip_grad_norm_(student.parameters(), 10.0)`.
5. **Identical Frozen BN During Steps:** `set_bn_eval(student)` enforced on every method so forget-site images never write back into BN running statistics (`Protocol p. 5`).
6. **Complete Wall-Clock Accounting:** `seconds = time.time() - t0` (`unlearn/methods.py:384-386`) includes SalUn saliency estimation, `bn_recalibrate`, `RetainProjector.fit()`, or `GS-LoRA` merge time—zero hidden preprocessing outside the timer!

---

## 6.5 Equation-level specification of all shipped baselines and ablations

1. **`original` (`m_original`, `methods.py:155-156`):** Returns unmodified $f_{\theta_0}$ (`0` steps). Upper bound on memorisation; tests **`H1`** (`|F_orig - F_gold|`).
2. **`probe_style` (`runner.py:160-164`, site requests only):** Zero weight updates (`seconds = 0.0`); passes `transform = bank` (`StyleBank`) into `predict_records` on `original`. Tests Gate-1 **`H3a`**.
3. **`finetune` (`m_finetune`, `methods.py:159-161`):** Minimises $\mathcal{L}_{\text{task}}(f_\theta, x_r)$ on retain batches only for `steps` updates. Standard catastrophic-forgetting baseline and **`H5` sample non-inferiority reference**.
4. **`grad_ascent` (`m_grad_ascent`, `NegGrad+`, `methods.py:164-174`):** Minimises $\alpha \mathcal{L}_{\text{task}}(x_r) - (1 - \alpha)\min(\mathcal{L}_{\text{task}}(\text{forget\_relevant}(x_f)),\, \text{cap})$ with $\alpha = 0.5, \text{cap} = 5.0$ (`forget_relevant` filters $x_f$ boxes to $c^*$ on class requests, keeps all boxes on site/sample).
5. **`random_relabel` (`m_random_relabel`, `methods.py:87-99, 177-184`):** Replaces each forget-relevant ground-truth box label $c$ with a seeded uniform random wrong class $c' \in \mathcal{C} \setminus \{c, c^*\}$ and minimises $\mathcal{L}_{\text{task}}(\text{relabel}(x_f)) + \mathcal{L}_{\text{task}}(x_r)$.
6. **`salun` (`m_salun`, Fan et al., ICLR 2024, `methods.py:186-200`):** Accumulates $|\nabla_\theta \mathcal{L}_{\text{task}}(\text{forget\_relevant}(x_f))|$ over `saliency_batches = 8` forget batches, computes the `1 - saliency_frac` (`0.50`) quantile threshold over up to $10^6$ sampled parameter gradients, constructs binary parameter mask $M_{\text{sal}} \in \{0, 1\}^{|\theta|}$, and runs `m_random_relabel` multiplying `p.grad.mul_(M_sal)` every step.
7. **`scrub` (`m_scrub`, Kurmanji et al., NeurIPS 2023, `methods.py:203-225`):** On even steps (`k % 2 == 0`) during the first `50%` of budget (`k < 0.5 * steps`), maximises bounded anchor-mean Bernoulli KL $-\min(\text{KL}(\sigma(z_t(x_f)) \,\|\, \sigma(z_\theta(x_f))),\, 2.0)$; on all other steps, minimises $\text{KL}(\sigma(z_t(x_r)) \,\|\, \sigma(z_\theta(x_r))) + 1.0 \cdot \mathcal{L}_{\text{task}}(x_r)$.
8. **`bn_recal` (`m_bn_recal`, `methods.py:227-230`):** Zero gradient steps; runs `bn_recalibrate(model, retain_loader, max_batches=200)` only. Cheap domain-shift baseline isolating pure BN statistics.
9. **`suppress` (`m_suppress`, class requests only, `methods.py:233-245`):** Zero gradient steps; locates the final `Conv2d` in every stride branch of `Detect.cv3` (and `one2one_cv3` if present), sets `last.weight[c*].zero_()` and `last.bias[c*].fill_(-50.0)`. Superficial head-surgery negative control (`Fc = 0`, yet leaves neck/backbone features and non-target losses untouched).
10. **Component Ablations (`study_opg.yaml:51-55`):**
    - `eau@no_decouple`: `decouple = False` (on class requests, collapses $q_{\text{tgt}, :, c^*} \leftarrow \min(\text{mean}_m q_{t, m, c^*}, 0.01)$ globally with `box_w = 0`, testing `H2`).
    - `eau@target_clean`: `site_target = "clean"` (distils unperturbed teacher on $x_f$; negative control that should not forget site).
    - `eau@target_background`: `site_target = "background"` (sets $q_{\text{tgt}} \equiv 10^{-3}$ across all classes on $x_f$; over-forgetting control).
    - `eau@no_proj`: `proj = False` (removes `RetainProjector`).
    - `eau@no_bnrecal`: `bn_recal = False` (removes pre-unlearning retain BN recalibration).

---

## 6.6 Mathematical and architectural specification of `GS-LoRA` (`STEP-U25`)

Following Zhao et al. (CVPR 2024, *GS-LoRA*, including its COCO object-detection class-forgetting formulation, `SEED-01`) and locked in detail at `STEP-U10` (`STEP_U25_gslora_spec.md`), `odunlearn/odunlearn/unlearn/gslora.py` adapts group-sparse low-rank unlearning to one-stage YOLO detectors under all six fairness invariants (`§6.4`):

1. **Adapter Injection (`ConvLoRALayer`):** For every `Conv2d` layer $l$ (`groups == 1`) in blocks `model.<idx>` with $\text{idx} \ge 11$ (neck `model.11..22` + `Detect` head convolutions, grouped by structural block $g \in \mathcal{G}$), freeze base weight $W_{0,l} \in \mathbb{R}^{C_{\text{out}} \times C_{\text{in}} \times k_h \times k_w}$ (`requires_grad = False`) and attach trainable low-rank factors $A_l \in \mathbb{R}^{r \times (C_{\text{in}} k_h k_w)}$ (Kaiming uniform init) and $B_l \in \mathbb{R}^{C_{\text{out}} \times r}$ (**zero init** so $\Delta W_l = 0$ at step `0`!), with rank $r = 8$ and scaling $\alpha = 16$:
   $$W_l = W_{0,l} + \frac{\alpha}{r}\,\text{reshape}\!\left(B_l A_l,\; (C_{\text{out}}, C_{\text{in}}, k_h, k_w)\right)$$
2. **Group-Sparse Unlearning Objective:** Optimise only $\{A_l, B_l\}$ via `AdamW(lr=1e-4, wd=0)` for the exact `steps = 5 * ceil(|D_f|/8)` budget (`set_bn_eval` active), combining bounded forget ascent / target divergence on $x_f$, `_MaskedBCE` retain task loss on $x_r$, and block-level group-lasso sparsity ($\beta_{\text{gs}} = 10^{-3}$) encouraging automatic selection of only entanglement-relevant structural blocks:
   $$\mathcal{L}_{\text{GS-LoRA}}(A, B) = \mathcal{L}_{\text{retain}}^{\text{masked}}(x_r) + \mathcal{L}_{\text{forget}}^{\text{LoRA}}(x_f) + \beta_{\text{gs}} \sum_{g \in \mathcal{G}} \sqrt{\sum_{l \in g} \|B_l\|_F^2 + 10^{-8}}$$
3. **Lossless Weight Folding (`merge_and_strip_gslora`):** Immediately prior to returning `(student, hist)`, fold $W_{0,l} \leftarrow W_{0,l} + \frac{\alpha}{r}\text{reshape}(B_l A_l)$ in-place and replace every `ConvLoRALayer` with standard `nn.Conv2d` (`max |z_merged - z_lora| < 10^{-5}` verified in `test_gslora.py`) so `save_detector`, `evaluate.py`, `mia.py`, and `relearn.py` execute on stock `DetectionModel` checkpoints with zero custom pickle dependencies!

---

<a id="os-07"></a>
# 7. Evaluation, privacy auditing, relearning durability, and statistical OS

## 7.1 Site-filtered detection evaluator and endpoint definitions (`evaluate.py` & `stats.py`)

`odunlearn/odunlearn/evaluate.py:24-106` runs deterministic `eval()` inference (`conf = 0.001, iou = 0.70, max_det = 300`), drops any predicted box on image $f$ whose predicted class $c \notin \mathcal{C}_{\text{site}(f)}$ (`evaluate.py:71-72`), performs Ultralytics-identical greedy IoU matching across `IOUV = linspace(0.50, 0.95, 10)`, and computes `mAP50` and `mAP50_95` via `ap_per_class`. `odunlearn/odunlearn/stats.py:29-65` extracts the canonical primary endpoints:

- **Site & Sample Requests (`kind in {"site", "sample"}`):**
  - `F = metrics["forget/all"]["mAP50"]` — `mAP@50` on **forget training members** ($\mathcal{D}_f$).
  - `N = metrics["nonmember/all"]["mAP50"]` — `mAP@50` on **held-out non-members** (`val + test` of site $s^*$ for site requests; all `1,082` `test` OPGs for sample requests).
  - `TF = metrics["test_forget/all"]["mAP50"]` — pure `test` split `mAP@50` on site $s^*$.
  - `R = metrics["test_retain/all"]["mAP50"]` — **retained utility** `mAP@50` on held-out `test_retain`.
- **Class Requests (`kind == "class"`):**
  - `Fc = metrics["test_forget/forget_cls"]["mAP50"]` — held-out `AP@50` of forgotten class $c^*$ on `test_forget` (`47` OPGs for `HC05`, `327` OPGs for `HC01`; member counterpart `Fc_member = forget/forget_cls`).
  - `Fr = metrics["forget/retain_cls"]["mAP50"]` — **entanglement endpoint**: `mAP@50` of **co-occurring retained classes $c \neq c^*$ evaluated on the forget training images** (`216` OPGs for `HC05`, `1,549` OPGs for `HC01`; held-out counterpart `test_forget/retain_cls` also stored in `results.jsonl` for supplementary reporting!).
  - `R = metrics["test_retain/retain_cls"]["mAP50"]` — overall retained-class `mAP@50` across all `1,082` `test` OPGs.
- **Signed Gold Gaps (`stats.add_gaps`):** For every endpoint $M \in \{F, N, R, TF, Fc, Fc_{\text{member}}, Fr, A\}$, $\text{d}M = M(\theta_U, s, r) - M(\theta_{\text{gold}}, s, r)$ paired by exact `(seed, request)`.

---

## 7.2 Membership inference (`MIA`), output divergence (`KL_forget`), and shadow `LiRA`

1. **Per-Image Masked Detection Loss (`evaluate.py:77-79`):** During `predict_records(..., with_loss=True)`, `MaskedDetectionLoss` evaluates exact single-image loss $\ell(\theta, x) = \ell_{\text{box}} + \ell_{\text{cls}}^{\text{masked}} + \ell_{\text{dfl}}$ in `eval()` mode without augmentation.
2. **Uncalibrated (`uncal`) & Gold-Calibrated (`gold_cal`) Attacks (`mia.py:18-34`):** Comparing member losses $\{x \in \mathcal{D}_f\}$ ($y=1$) against matched non-member losses $\{x \in \mathcal{D}_{\text{nonmember}}\}$ ($y=0$):
   $$s_{\text{uncal}}(x) = -\ell(\theta_U, x), \qquad s_{\text{cal}}(x) = \ell(\theta_{\text{gold}}, x) - \ell(\theta_U, x)$$
   `attack()` returns `{"auc", "tpr@1%", "tpr@5%", "n_m", "n_n"}` via linear ROC interpolation (`np.interp`). In `stats.py`, `A = uncal.auc` (`dA = A - A_gold` cancels baseline domain-shift AUC!) and `A_goldcal = gold_cal.auc` (`ideal = 0.50`; both `> 0.50` under-forgetting and `< 0.50` Streisand over-forgetting deviate from gold indistinguishability!).
3. **Functional Bernoulli Output KL (`evaluate.py:148-161`):** Over `div_batches = 50` batches (`400` OPGs) on `forget` and `test_retain`, computes mean anchor-channel Bernoulli KL `KL(p_gold || p_model)` (`KL_forget = divergence["forget"]`).
4. **Optional `8–16` Shadow-Detector `LiRA` (`Protocol p. 7`, `STEP-U30`, `DEC-U13`):** On **`1` site (`site-B`) and `1` class (`class-HC05_Implant`) request** (`seed = 0`), train $K_{\text{sh}} \in [8, 16]$ `640px` `YOLO11s` shadow detectors on random `50%` `IN`/`OUT` splits, fit per-image Gaussian loss distributions $\mathcal{N}(\mu_{\text{in}}(x), \sigma_{\text{in}}^2(x) + 10^{-6})$ and $\mathcal{N}(\mu_{\text{out}}(x), \sigma_{\text{out}}^2(x) + 10^{-6})$, compute parametric log-likelihood ratio $\Lambda_{\text{LiRA}}(x)$, and report `AUC`, `tpr@1%`, and Spearman $\rho$ against single-reference $s_{\text{cal}}(x)$.

---

## 7.3 Adversarial relearning durability (`H4`) and `proj_head: true` diagnostics

In [`odunlearn/odunlearn/relearn.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/relearn.py#L14-L35) and `runner.py:192-220`:
- Scheduled methods `[eau, finetune, grad_ascent, scrub, salun, suppress]`, `original`, and `gold` are each deep-copied and fine-tuned for `epochs = 3` passes on `forget_loader` (`forget_relevant` boxes, `AdamW lr=1e-4`, `hflip`, **`set_bn_eval(m)` active**).
- Before epoch `1` and after each epoch $e \in \{1, 2, 3\}$, `eval_fn` evaluates forget `mAP@50` on `test_forget` (`max_images = 400`), yielding `relearn = [F_ep0, F_ep1, F_ep2, F_ep3]`.
- `stats.py:49, 62-63` defines `relearn_final = relearn[-1]` (`F_ep3`) and signed gap:
  $$d_{\text{relearn}}(\theta_U, \theta_{\text{gold}}) = F_{\text{ep3}}(\theta_U) - F_{\text{ep3}}(\theta_{\text{gold}})$$
- **Mechanistic Pareto Protocol (`STEP-U20`, `Protocol p. 10`):** Because `EAU` defaults to `proj_head: false` (`include_head = False`), neck features remain protected while forgetting concentrates in `Detect`. If `d_relearn > 0.05` on Seed `0`, `STEP-U20` runs an additive diagnostic config (`study_opg_durability_diag.yaml`) sweeping `proj_head: true` (`methods.py:320`) and `proj_from ∈ {2, 6, 11}` to plot the exact **Retain Utility (`R`) vs Relearning Durability (`d_relearn`) Pareto frontier** in `FIG-U05`.

---

## 7.4 Unmodified mechanical hypothesis decision rules (`stats.py:hypotheses`)

Executed verbatim by `odunlearn/scripts/summarise.py` (`util_tol = 0.03`, `class_tol = 0.05`, `relearn_tol = 0.05`, `BASELINES = ["finetune", "grad_ascent", "random_relabel", "salun", "scrub", "bn_recal", "suppress"]`):

| ID | Exact `H` string in `hypotheses.json` | Exact mathematical condition in `stats.py:91-157` | Protocol failure interpretation (`Protocol pp. 2, 11`) |
| :---: | :--- | :--- | :--- |
| **`H1`** | `H1 site forgetting is measurable (\|F_orig-F_gold\| > max(2 sd_gold, 0.02))` | Count sites $s \in \{A..F\}$ where $\text{mean}_{\text{seed}}|\text{d}F_{\text{orig}}(s)| > \max(2\,\text{sd}_{\text{seed}}(F_{\text{gold}}(s)),\, 0.02)$. **`supported` iff `n_ok >= 4` (`ceil(2*6/3)`).** | If `< 4/6` sites: task `mAP50` cannot see site removal; lean on `MIA` (**`Lethe` regime**). |
| **`H3a`** | `H3a style-marginalised original predicts gold better than clean original on forget site` | Count sites $s \in \{A..F\}$ where $\text{mean}_{\text{seed}}|\text{d}F_{\text{probe\_style}}(s)| < \text{mean}_{\text{seed}}|\text{d}F_{\text{orig}}(s)|$. **`supported` iff `wins >= 4` (`ceil(2*6/3)`).** | **Gate 1 Stop/Reframe Rule:** if `< 4/6` sites on Seed `0`, kill `style` target before `H3` or reframe as detector-unlearning benchmark. |
| **`H3`** | `H3 eau is closest to gold on site requests (and \|dR\|<=0.03)` | Define site scalar `score = mean(|dF|, |dN|, |dA|)`. Count sites where $\text{mean}_{\text{seed}}\text{score}(\text{eau}) < \min_{b \in \text{BASELINES}}\text{mean}_{\text{seed}}\text{score}(b)$ **and** $\text{mean}_{\text{seed}}|\text{d}R(\text{eau})| \le 0.03$. **`supported` iff `wins >= 4`.** | Paper becomes a multi-site benchmark + negative site result (lead with `H2` class entanglement if `H2` is supported). |
| **`H2`** | `H2 spatial decoupling protects co-occurring retained objects (\|dFr\| lowest, \|dFc\|<=0.05)` | For each class request (`HC05_Implant`, `HC01_Caries`), check $\text{mean}_{\text{seed}}|\text{d}Fr(\text{eau})| < \min_{b \in \{\text{grad\_ascent, random\_relabel, salun, scrub}\}} \text{mean}_{\text{seed}}|\text{d}Fr(b)|$ **and** $\text{mean}_{\text{seed}}|\text{d}Fc(\text{eau})| \le 0.05$. **`supported` iff `wins == 2/2`.** | Drop the spatial-decoupling superiority claim and report verbatim as negative. |
| **`H5`** | `H5 negative control: on sample requests eau is never worse than finetune by > 0.03` | On `sample` rows, for every $c \in \{\text{d}F, \text{d}R, \text{d}A\}$, check $\text{mean}_{\text{seed}}|c(\text{eau})| - \text{mean}_{\text{seed}}|c(\text{finetune})| \le 0.03$. **`supported` iff `0` endpoints worse.** | Flag a method defect on unstructured sample removal and isolate offending loss term. |
| **`H4`** | `H4 relearning recovery of eau within 0.05 of gold` | Across all non-NaN `eau` `d_relearn` rows, check $\text{mean}(\text{d\_relearn}(\text{eau})) \le 0.05$. **`supported` iff true.** | Report fragility transparently; **never claim durable erasure**; present `proj_head: true` Pareto analysis. |

---

## 7.5 Patient/`GroupID`-clustered bootstrap and `Friedman + Nemenyi` omnibus testing

1. **`GroupID`-Clustered Paired Bootstrap (`evaluate.py:108-145`):** Resamples unique `GroupID` clusters (`7,451` groups) with replacement ($B = 1{,}000$, `seed = 0`) identically for method $a$ and reference `gold` (or baseline $b$), reporting `mean` and `[2.5%, 97.5%]` percentile CIs on `stat(a) - stat(ref)`. Cancels shared radiograph difficulty on small cohorts (`Site F = 24`, `Site C = 33`, `HC05 = 47`).
2. **Non-Parametric Multi-Request Rank Testing (`Protocol PDF p. 7`, `STEP-U31`, `scripts_opg/run_friedman_nemenyi.py`):**
   - **Never run per-cell $t$-tests (`Protocol PDF p. 7`: *"do not run per-cell t-tests"*)!**
   - **Primary Pre-Registered Test (`N = 9` requests):** Verbatim per `Protocol PDF p. 7` (*"For method rankings across the 9 requests, use a Friedman test with Nemenyi post-hoc"*), average each method's endpoint gaps across the `3` seeds within each of the `9` requests (`site-A..F`, `class-HC05_Implant`, `class-HC01_Caries`, `sample-0.1`), and rank the $k$ competing methods (`finetune, grad_ascent, random_relabel, salun, scrub, bn_recal, gslora, eau`) on composite gold-distance `stats._score` (`mean(|dF|, |dN|, |dA|)` on sites; `mean(|dFc|, |dFr|)` on classes; `mean(|dA|, |dF|)` on sample; average ranks on ties).
   - Compute Friedman $\chi_F^2$ and Iman–Davenport $F_F \sim F_{(k-1, (k-1)(N-1))}$ (`N = 9`):
     $$\chi_F^2 = \frac{12 N}{k(k+1)}\left[\sum_{j=1}^{k} R_j^2 - \frac{k(k+1)^2}{4}\right], \qquad F_F = \frac{(N - 1)\chi_F^2}{N(k - 1) - \chi_F^2}$$
   - When $p < 0.05$, compute Nemenyi $\text{CD}_{0.05} = q_{0.05, k}\sqrt{\frac{k(k+1)}{6N}}$ (`FIG-U07`) plus Holm–Bonferroni step-down Wilcoxon signed-rank $p$-values against `EAU` (`TAB-U05`). Stratified site-only (`N = 6`) descriptive average ranks are reported alongside the `N = 9` omnibus test without inflating sample size via seed pseudo-replication.


---

<a id="os-08"></a>
# 8. Cross-architecture and natural-scene generality operating system

Per `Protocol PDF pp. 1, 10–11` (`RQ5`: *"Do results hold on a second architecture (YOLOv8s) and a non-dental benchmark?"*; `Weeks 8–9 Generality: YOLOv8s repeat, VOC subset, GS-LoRA, LiRA`), Stage `S08` (`STEP-U27`–`STEP-U30`) executes strictly **zero-retuning generality validation** after `GATE2` freezes the primary `YOLO11s` OPG findings.

## 8.1 Second detector architecture protocol (`YOLOv8s`, `STEP-U27`–`STEP-U28`)

1. **Architectural Contrast (`C2f` vs `C3k2 + C2PSA`):** While `YOLO11s` (`model.0..23`) incorporates `C3k2` multi-scale kernels and `model.10` `C2PSA` spatial self-attention before the neck, `YOLOv8s` (`model.0..22`, `yolov8s.pt`) is a purely convolutional CSP-Darknet + PANet detector (`C2f` blocks, `SPPF` at `model.9`, FPN/PAN neck at `model.10..21`, decoupled `Detect` head at `model.22`).
2. **Layer-Index & Subspace Compatibility Verification (`STEP-U27`):**
   - `heads.py:detect_module(model)` (`heads.py:9`) locates `model.model[-1]` (`Detect`) dynamically across Ultralytics `v8` and `v11`.
   - `unlearn/projection.py:22-24` hooks all standard `Conv2d` layers with block index `i >= from_layer` (`11`) and `i < n - 1` (`22` on `YOLOv8s`). Before launching GPU runs, `STEP-U27` verifies via a deterministic CPU inspection script that `RetainProjector(from_layer=11, include_head=False)` captures the FPN/PAN neck convolutions cleanly on `yolov8s.pt` with zero index out-of-bounds or head leakage.
3. **Zero-Retuning Hyperparameter Law:** `odunlearn/configs/study_opg_yolov8s.yaml` inherits **100% of Gate-1-frozen `EAU` and `StyleBank` hyperparameters** from `study_opg.yaml`, changing only `study.weights: yolov8s.pt` (`study_opg.yaml:6`) and `study.workdir: ../runs/opg_yolov8s` (and request scope if `DEC-U10` selects Opt B at `GATE2` due to T4 compute quota).
4. **Evaluation & Reporting:** Run unmodified `odunlearn/scripts/summarise.py` on `odunlearn/runs/opg_yolov8s/results.jsonl` and sync flat outputs to `04_Analysis_Figures/reports_tracked/opg_yolov8s/` (`TAB-U07`, `FIG-U08a`).

---

## 8.2 Non-dental natural-scene co-occurrence benchmark (`PASCAL VOC`, `STEP-U29`)

To prove that spatially decoupled voting-anchor distillation (`C1`), partial-label `_MaskedBCE`, and retain-subspace projection (`C3`) are general properties of dense one-stage object detection rather than artifacts of greyscale panoramic dental radiographs (`Protocol PDF pp. 1, 11`), `STEP-U29` constructs a deterministic **5-class co-occurring `PASCAL VOC 2007+2012` benchmark** (`data/voc_cooccur/`, `odunlearn/configs/study_voc.yaml`):

| Design element | Exact deterministic specification (`scripts_opg/prepare_voc_cooccur.py`) | Why it mirrors the pooled OPG unlearning problem |
| :--- | :--- | :--- |
| **Source Corpus** | Official `PASCAL VOC 2007` (`trainval` + `test`) and `VOC 2012` (`trainval`) natural RGB photographs (`imgsz = 640`, `epochs = 60`, `patience = 15`, `batch = 16`). | Standard public computer-vision object-detection benchmark with `0` clinical licensing restrictions (`CC-BY`/public research benchmark). |
| **`5` Target Classes (`nc = 5`)** | `{0: person, 1: chair, 2: diningtable, 3: bottle, 4: pottedplant}` (`harmonise_voc.yaml`). | High natural indoor co-occurrence: `person` overlaps heavily with `chair`, `diningtable`, `bottle`, and `pottedplant` in the exact same RGB scenes (`> 60%` multi-class co-occurrence on forget images). |
| **`3` Synthetic Domain & Partial-Label Sites** | Partition `GroupID`/image stems deterministically (`SHA-1` mod bucket + indoor/outdoor luminance transform):<br>• `VOC_A` (clean sRGB, annotates all `5` classes `[1,1,1,1,1]`)<br>• `VOC_B` (warm low-contrast indoor cast $\gamma=1.25$, annotates `[1,1,1,0,0]`)<br>• `VOC_C` (cool high-noise sensor profile $\gamma=0.82, \sigma=0.03$, annotates `[1,1,0,1,1]`) | Simultaneously exercises `_MaskedBCE` partial-label pooling, `StyleBank` domain shift (`site-VOC_B`), and high-entanglement class removal (`class-person` vs isolated `class-pottedplant`). |
| **Unlearning Requests (`x 3` seeds)** | `site-VOC_B` (domain + partial-label site removal), `class-person` (high spatial entanglement), `class-pottedplant` (moderate/low entanglement), and `sample-0.1-s<k>` (`4` requests x `3` seeds = `15` fast `640px` base/gold models, `< 9` T4 GPU hours total). | Tests `H1`–`H5` mechanics directly on natural RGB photography under identical `5`-epoch `run_steps` fairness invariants (`TAB-U07`, `FIG-U08b`). |

---

## 8.3 Optional `8–16` shadow-detector `LiRA` calibration audit (`STEP-U30`)

Verbatim per `Protocol PDF p. 7` (*"Full LiRA with 8 to 16 shadow detectors is an optional extension on one site and one class request only, because of cost"*):
1. **Strict Scope Guard:** Never expand shadow-model training beyond **`1` site request (`site-B`) and `1` class request (`class-HC05_Implant`)** (`seed = 0`, controlled by `DEC-U13` based on remaining T4 quota).
2. **Protocol (`scripts_opg/run_shadow_lira.py`):**
   - Draw $K_{\text{sh}} \in [8, 16]$ balanced `50%` `IN` / `50%` `OUT` random partitions over the candidate forget units (`GroupID`-grouped) while keeping fixed retain background splits.
   - Train $K_{\text{sh}}$ lightweight `YOLO11s` shadow detectors (`imgsz = 640`, `epochs = 50`) in off-Git `runs/lira_shadow/`.
   - For each target image $x \in \mathcal{D}_f \cup \mathcal{D}_{\text{nonmember}}$, evaluate single-image `MaskedDetectionLoss` $\ell(\theta_k, x)$ across `IN` models ($x \in \mathcal{D}_{\text{train}, k}$) and `OUT` models ($x \notin \mathcal{D}_{\text{train}, k}$), fit Gaussian parameters $(\mu_{\text{in}}(x), \sigma_{\text{in}}^2(x) + 10^{-6})$ and $(\mu_{\text{out}}(x), \sigma_{\text{out}}^2(x) + 10^{-6})$ (Carlini et al., IEEE S&P 2022, `SEED-12`), and score $\theta_U$ by log-likelihood ratio $\Lambda_{\text{LiRA}}(x) = \log \mathcal{N}(\ell(\theta_U, x); \mu_{\text{in}}, \sigma_{\text{in}}^2) - \log \mathcal{N}(\ell(\theta_U, x); \mu_{\text{out}}, \sigma_{\text{out}}^2)$.
   - Export `04_Analysis_Figures/reports_tracked/lira_vs_goldcal_summary.json` comparing multi-shadow `LiRA` (`AUC`, `tpr@1%`, `tpr@5%`) against `mia.py`'s single-reference `gold_cal` (`loss_gold - loss_model`). If `DEC-U13` selects Opt B (skip due to GPU quota), disclose the single-reference limitation verbatim per `Protocol PDF p. 10`.

---

<a id="os-09"></a>
# 9. Qualitative error taxonomy, reproducibility ladder, and verification

## 9.1 Dense detector unlearning failure taxonomy (`ERR-U1`–`ERR-U6`)

Quantitative `mAP@50` tables must be paired in `STEP-U33` (`04_Analysis_Figures/reports_tracked/qualitative_error_audit.md` and `FIG-U06`) with systematic radiograph-level failure analysis categorizing differences among `original`, `gold`, `eau`, `eau@no_decouple`, `salun`, `scrub`, `suppress`, and `gslora` into six mutually exclusive error modes:

| Code | Failure mode name | Operational detection signature on test OPGs | Typical offending method(s) |
| :---: | :--- | :--- | :--- |
| **`ERR-U1`** | **Collateral Co-Occurring Object Erasure** | True-positive retained box (`HC02_Periapical`, `HC03_Impacted`, `HC04_ResidualRoot`) detected by both `original` and `gold` (`IoU >= 0.50`) disappears (`conf < 0.25`) on an image that also contained a forgotten `HC01`/`HC05` target. | `grad_ascent`, `scrub`, `eau@no_decouple`, `random_relabel` (`H2` failure mode). |
| **`ERR-U2`** | **Peripheral Non-Center Anchor Ghosting** | Forgotten object (`HC05_Implant` or `HC01_Caries`) remains detected (`conf >= 0.10`) by off-center large-stride anchors whose centers fall outside the tight GT box (`IoU >= 0.30`). | Naive center-only masking without `DP3` (`voting_mask` `IoU >= 0.30`). |
| **`ERR-U3`** | **Rank-Preserving Score Compression** | Forgotten-class confidence drops (e.g., `0.85 -> 0.08`) yet stays strictly above background anchors (`0.002`), leaving precision-recall rank and `AP@50` high at `conf = 0.001`. | Probability-only distillation without `DP2` (`logit_weight = 1.0` `SmoothL1`). |
| **`ERR-U4`** | **Streisand Over-Forgetting / Blank-Image Collapse** | On a forgotten site's radiographs (`site-A`..`F`), `gold` still detects transferable implants/periapical lesions (`F_gold > 0.35`), whereas the unlearned detector predicts near-zero boxes (`dF << -0.10`, `A_goldcal << 0.50`). | `eau@target_background`, aggressive uncalibrated `StyleBank`, `grad_ascent`. |
| **`ERR-U5`** | **Cosmetic Logit Suppression with Latent Feature Retention** | `Fc = 0.000` at step `0`, yet `KL_forget` spikes on extreme `-50` logits and `1` epoch of `relearn.py` restores `Fc` far above `gold` (`d_relearn >> 0.05`). | `suppress` (and partially head-concentrated `proj_head: false` on `H4`). |
| **`ERR-U6`** | **Partial-Label Retain Hallucination / Leakage** | Unannotated implants/caries on partial-label retain cohorts (`Site B`, `Site D`) keep firing through teacher KD on $\mathcal{D}_r$, leaking forgotten-class recall back into the student. | Class KD without `DP5` (per-image spatial median distillation on retain images). |

---

## 9.2 Five-level reproducibility maturity ladder (`R0`–`R4`)

| Maturity level | Operational criterion | Target step / gate | Status at `v2.0.0` (`2026-11-27`) |
| :---: | :--- | :---: | :---: |
| **`R0`** | Raw unverified workspace / protocol Archive unpacked. | `STEP-U01` | `PASSED` |
| **`R1`** | **Deterministic Custody & Plumbing Parity:** `34/34` `classes.csv` ↔ `harmonise_opg.yaml` verified (`harmonise_audit.json`), `7,457` canonical OPGs (`0` leaks), `9/9` real requests verified, `12/12` `pytest` green under `ultralytics==8.4.216`, `6.014 GB` zip hashed (`caf2f463...`), `0` forbidden Git files. | `STEP-U05` | **`ACHIEVED`** |
| **`R2`** | **Pilot Pre-Registration Lock:** Private Kaggle parity verified, `2`-epoch `1280px` smoke benchmarked, `Site A val` (`214` OPGs) calibration locked (`Rule 2`), `H3a` evaluated, and `00_Protocol/gate1_config_freeze.json` hashed (`Rule 1`). | `GATE1` (`STEP-U17`) | `NOT STARTED` |
| **`R3`** | **Multi-Seed Oracle & Generality Completeness:** `30` `YOLO11s` base/gold models (`3` seeds, cross-seed `SHA-256` distinct), `402`-row primary `results.jsonl` + `GS-LoRA` + `YOLOv8s` + `PASCAL VOC` + optional `LiRA` evaluated via unmodified `stats.py` (`Rule 4`). | `GATE3` (`STEP-U30`) | `NOT STARTED` |
| **`R4`** | **Zero-Diff Clean-Room Publication Reproducibility:** One-command `scripts_opg/reproduce_tables_and_figures.{ps1,sh}` regenerates all `TAB-U01`–`U07` and `FIG-U01`–`U08.svg` from tracked flat reports with `0` byte/value diffs, `audit_manuscript_numbers.py` reports `0` prose mismatches, `figure_license_audit.json` confirms `100%` `CC-BY-4.0` compliance, and off-Git vault restore test passes. | `GATE4` (`STEP-U36`) | `NOT STARTED` |

---

## 9.3 Standard verification battery at every step boundary

Before marking any `STEP-Uxx` `COMPLETED` in `01_Project_Management/dashboard.md`, run the four-check local verification battery:
1. **Unit Test Suite:** `Push-Location E:\OPG_Unlearning\odunlearn; E:\OPG_Unlearning\.venv\Scripts\pytest.exe -q tests; Pop-Location` (`12 passed` in `S01`–`S06`; `>= 28 passed` from `STEP-U25` onward).
2. **Git Custody Guard:** `E:\OPG_Unlearning\.venv\Scripts\python.exe E:\OPG_Unlearning\scripts_opg\check_git_custody.py` (`tracked_forbidden_count == 0`).
3. **Repository, Link & `Rule 4` Validator:** `E:\OPG_Unlearning\.venv\Scripts\python.exe E:\OPG_Unlearning\scripts_opg\validate_eau_repo.py` (`PASS`).
4. **Frozen Phase 1 Isolation Check:** `git -C "e:\Thesis Phase 1" status --porcelain` (must output zero lines).

---

<a id="os-10"></a>
# 10. Q1 manuscript, figure/table engineering, and submission operating system

## 10.1 Target Q1 venue matrix and Gate-2 framing rule

Per `Protocol PDF p. 11` (*"Supervisors: sign off the class map and both gates; review the hypothesis table before any writing starts"* and *"If Gate 2 shows H3 unsupported but H2 supported, lead the paper with class-level entanglement"*), venue lock (`DEC-U12`) occurs at **`GATE2` (`STEP-U24`)** and prose drafting (`Stage S11`) begins **only after Supervisor hypothesis-table sign-off at `GATE4` (`STEP-U36`)**:

| Rank | Journal (Publisher, Quartile) | Formatting & length target | Best-fit empirical outcome branch at `GATE2` |
| :---: | :--- | :--- | :--- |
| **Primary A** | ***Medical Image Analysis* (`MedIA`, Elsevier, Q1, IF ~10.7)** | `elsarticle` LaTeX, `~8,500–10,000` words, `8` figures, `7` tables, `Highlights` (`<=85` chars x `3–5`), Graphical Abstract, `CLAIM-2024`. | Strong multi-institutional clinical OPG benchmark (`6` cohorts) + `H2` spatial entanglement + nuanced/positive `H3`/`H1` (`Lethe` or task regime) + `VOC`/`YOLOv8s` generality. |
| **Primary B** | ***IEEE Transactions on Medical Imaging* (`IEEE TMI`, IEEE, Q1, IF ~8.9)** | `IEEEtran` double-column (`10–12` pages main + Electronic Supplement), rigorous mathematical formulation & ablation focus. | Strong methodological/mathematical story (`DP1`–`DP5`, voting decoupling, channel-covariance GPM, `H4` Pareto analysis). |
| **Backup A** | ***Pattern Recognition* (`PR`, Elsevier, Q1, IF ~7.5)** | `elsarticle`, dense-detector methodology + computer-vision (`PASCAL VOC` + `OPG` + `GS-LoRA`) emphasis. | Ideal if `GATE2` leads primarily with **general dense-detector class entanglement (`H2`)** while `H3` site restyling is negative (`Protocol p. 11`). |
| **Backup B** | ***Computerized Medical Imaging and Graphics* (`CMIG`, Elsevier, Q1)** or ***IEEE JBHI* (Q1)** | `elsarticle` / `IEEEtran`, translational clinical MLOps & multi-cohort radiology focus. | Ideal if `GATE1`/`GATE2` frames the study primarily as a **multi-site clinical detector unlearning benchmark + honest negative/fragility analysis**. |

---

## 10.2 Section-by-section rhetorical blueprint (`§1`–`§6` + Supplement)

1. **Title & Structured Abstract (`<= 250` words):** State problem (entanglement in dense multi-site detectors), corpus (`7,457` OPGs across `6` countries + `PASCAL VOC`, `2` YOLO architectures, `3` seeds), method (`EAU` + `DP1`–`DP5`), gold-distance evaluation (`mAP`, `KL`, `MIA`, `relearn`), and exact pre-registered verdicts (`H1`–`H5`, including any negative/fragile finding).
2. **`§1` Introduction (`~1,200` words):**
   - Open with **Three-Pillar Lifecycle Motivation (`Protocol p. 4`)**: `DENTEX` `CC-BY-NC-SA` license withdrawal, hospital/taxonomy consent withdrawal, and corrective removal of outlier `Site F` (`5.37%` mAP).
   - Contrast single-label classifier unlearning ($f(x)\to y$) with dense multi-box detection (`33,600` anchors, co-occurring lesions on the same radiograph, cross-site implant transfer where gold *still* detects implants on a forgotten site).
   - State `RQ1`–`RQ5` and bounded, `Rule 5`-verified contributions (`FIG-U01` visual overview).
3. **`§2` Related Work (`~1,100` words + `TAB-U01`):**
   - Synthesize Stage `S02` PRISMA corpus across *(a)* machine unlearning optimization & adapters (`NegGrad+`, `SCRUB`, `SalUn`, `DELETE`, `SCU`, `GS-LoRA`), *(b)* object-detection unlearning (`GS-LoRA` COCO detection, `UOD-Bench`), *(c)* medical/federated unlearning (`Lethe`, hospital client removal, `AdaBN`), and *(d)* calibrated privacy & relearning (`LiRA`, Łucki et al.).
4. **`§3` Entanglement-Aware Unlearning (`EAU`) (`~2,200` words + `FIG-U02` + `TAB-U02`):**
   - Formalize site, class (`class_gold_mode: negative`), and sample gold oracles + `_MaskedBCE` partial-label pooling (`§4.5`, `§5.3`).
   - Derive `EAU` Components `C1`–`C4` (`§6.2`) and dedicate Subsection `§3.5` + **`TAB-U02`** to the **five smoke-discovered engineering design points (`DP1`–`DP5`, `Protocol pp. 9–10`)**.
5. **`§4` Experimental Protocol & Pre-Registered Governance (`~1,500` words + `TAB-U03`):**
   - Detail the `6` OPG cohorts (`7,457` OPGs, `7,451` `GroupID`s, `HC01` lesion-vs-tooth granularity disclosure per `Protocol p. 3`), `9` requests (`real_requests_audit.json`), `6` equal-budget fairness invariants (`§6.4`), baselines + `GS-LoRA`, evaluation endpoints (`Protocol p. 7`), pre-registered `H1`–`H5` rules (`stats.py`), `Site A val` calibration (`Rule 2`), and `9`-request `Friedman + Nemenyi` protocol.
6. **`§5` Empirical Results (`~2,400` words + `TAB-U04`–`TAB-U07` + `FIG-U03`–`FIG-U08`):**
   - `§5.1` Multi-site memorisation (`H1`), Gate-1 zero-step style probe (`H3a`), and `6`-site unlearning (`H3`, examining small/medium cohorts vs majority `site-D` `53%` removal).
   - `§5.2` Sub-image spatial decoupling (`H2` on `HC05_Implant` vs `69.8%`-co-occurring `HC01_Caries`), `DP1`–`DP5` ablations, and `H5` sample non-inferiority control.
   - `§5.3` Privacy (`uncal` & `gold_cal` `MIA` `AUC`, `tpr@1%`, `tpr@5%` + optional `LiRA` validation), `KL_forget`, `Suppress` head-surgery failure, and `3`-epoch adversarial relearning durability (`H4` + `proj_head: true` Pareto `FIG-U05`).
   - `§5.4` `GS-LoRA`, `YOLOv8s`, and `PASCAL VOC` generality + `9`-request `Friedman + Nemenyi` ranking (`FIG-U07`, `FIG-U08`).
   - `§5.5` Qualitative error taxonomy (`ERR-U1`–`ERR-U6`, `FIG-U06`).
7. **`§6` Discussion, Limitations & Conclusion (`~1,200` words):**
   - Synthesize when dense detector unlearning matches retraining vs when `site-D` majority removal or `H4` feature recovery requires exact retraining; state all four code/method limitations from `Protocol PDF p. 10` (`8.4.216` pin, channel-space covariance ignoring spatial kernel correlations, single-reference MIA vs full `LiRA`, empirical vs certified DP).

---

## 10.3 Publication table specifications (`TAB-U01`–`TAB-U07`)

Every table is emitted simultaneously as `.csv`, `.md`, and booktabs `.tex` by `scripts_opg/build_publication_tables.py` (`STEP-U32`):

| Table ID | Title & scope | Exact row × column schema | Upstream tracked source |
| :---: | :--- | :--- | :--- |
| **`TAB-U01`** | Prior Work & Methodological Comparison (`UGAP01`–`UGAP06`) | Rows: `NegGrad+, SCRUB, SalUn, DELETE, SCU, GS-LoRA (CVPR'24), UOD-Bench (CVPR'26), Lethe ('26), EAU (Ours)` · Cols: `Task, Granularities (Site/Cls/Smp), Sub-Image Co-Occur, Partial-Label Mask, BN Timing, Exact Gold Oracles, Calibrated MIA & Relearn` | `02_Literature/.../gap_synthesis_matrix.md` |
| **`TAB-U02`** | Five Dense-Detector Unlearning Design Points (`DP1`–`DP5`) | Rows: `DP1..DP5` (`Protocol pp. 9–10`) · Cols: `Failure Mode Without Fix, Quantitative Smoke/Ablation Symptom, Root Mathematical Mechanism, Shipped EAU Formulation, Code Locator` | `OS §6.3` + `reports_tracked/opg_yolo11s/` |
| **`TAB-U03`** | Six-Cohort Canonical OPG Pool & `9`-Request Denominators | Part A (`6` sites + total: country, license, `train/val/test/ext`, `HC01..05` mask, box counts) · Part B (`9` requests: `gold_train, gold_val, forget, retain, nonmember, test_forget, test_retain, 5-ep steps`) | `harmonise_audit.json` + `real_requests_audit.json` |
| **`TAB-U04`** | Primary `3`-Seed `YOLO11s` Site (`6`), Class (`2`) & Sample (`1`) Benchmark | Rows: `gold (oracle), original, probe_style, finetune, grad_ascent, random_relabel, salun, scrub, bn_recal, suppress, gslora, eau` · Cols: `Site (F, dF, dN, dR, dA, A_goldcal, KL_f, time_s)`, `Class HC05 & HC01 (Fc, dFc, Fr, dFr, dR, dA, KL_f)`, `Sample (dF, dR, dA)` (`mean ± sd` over `3` seeds + `95%` `paired_gap_ci` on key gaps) | `reports_tracked/opg_with_gslora/endpoints.csv` + `paired_bootstrap_summary.csv` |
| **`TAB-U05`** | Pre-Registered `H1`–`H5` Verdicts & `9`-Request `Friedman + Nemenyi` Ranks | Part A: verbatim `6` rows from `hypotheses.json` (`H1, H3a, H3, H2, H5, H4` rule, metric value, `"supported"`/`"not supported"` verdict) · Part B: `N = 9` request average ranks $R_j$, Friedman $\chi_F^2$, Iman–Davenport $F_F$, $p$-value, `CD_0.05`, Holm-adjusted Wilcoxon $p$ vs `EAU` | `reports_tracked/opg_yolo11s/hypotheses.json` + `friedman_nemenyi_report.json` |
| **`TAB-U06`** | Component Ablations, Privacy (`TPR@1%/5%`, `LiRA`) & `H4` Relearning Durability | Rows: `eau (full), eau@no_decouple, eau@target_clean, eau@target_background, eau@no_proj, eau@no_bnrecal, suppress, proj_head=True (diag)` · Cols: `Site score, Class |dFr|, Class |dFc|, uncal/gold_cal AUC & TPR@1%/5% (+ LiRA on site-B & HC05), F_ep0..ep3, d_relearn` | `reports_tracked/opg_yolo11s/` + `durability_diag` + `lira_vs_goldcal_summary.json` |
| **`TAB-U07`** | Cross-Architecture (`YOLOv8s`) & Natural-Scene (`PASCAL VOC`) Generality | Side-by-side `3`-seed comparison (`original, finetune, salun, scrub, gslora, eau` vs `gold`) across `YOLO11s (OPG)`, `YOLOv8s (OPG)`, and `YOLO11s (PASCAL VOC 5-class co-occur)` + wall-clock speedup factor (`T_gold / T_unlearn`) | `reports_tracked/{opg_with_gslora, opg_yolov8s, voc_yolo11s}/` |

---

## 10.4 Publication figure specifications (`FIG-U01`–`FIG-U08`, automated vector `.svg`)

Rendered deterministically by `scripts_opg/build_publication_figures.py` (`STEP-U34`) using Okabe–Ito colorblind-safe palettes (`>= 8 pt` typography at print width, Git-tracked `.svg` in `04_Analysis_Figures/figures/` + off-Git `.pdf` in `runs/figures_pdf/`):

1. **`FIG-U01` — Dense-Detector Entanglement Problem & `6`-Cohort Partial-Label Matrix:** `(a)` Real **`CC-BY-4.0`** OPG (`DS0001` or `DS0005`) illustrating side-by-side `HC01_Caries`/`HC05_Implant` (forget) and `HC02_Periapical`/`HC03_Impacted` (retain) boxes; `(b)` cross-site implant transfer under site removal (`gold` still detects implants!); `(c)` `6 × 5` cohort-by-concept annotation matrix $m(s)$.
2. **`FIG-U02` — `EAU` Architecture Schematic & `DP1`–`DP5` Mechanics:** `(a)` `C1` dual-criterion voting anchor mask (`center ∪ IoU >= 0.30`) + logit `SmoothL1` + retained DFL KL; `(b)` `C2` `StyleBank` ($K=2$) restyled teacher + `C4` pre-unlearning retain BN recalibration; `(c)` `C3` neck `RetainProjector` (`model.11..22`, `eigh` `95%` retain energy).
3. **`FIG-U03` — Multi-Site Forgetting (`H1`), `H3a` Style Probe & `6`-Site Gold-Gap Profiles (`H3`):** `(a)` `6`-site paired slope/bar chart comparing `original`, `probe_style` (`0` steps), `bn_recal`, `finetune`, `scrub`, `salun`, `gslora`, and `eau` relative to `gold` (`dF = 0` dashed line); `(b)` retained utility (`dR`) vs composite site gap (`mean(|dF|,|dN|,|dA|)`) highlighting `site-F` (`2.4%`) through `site-D` (`53.0%`).
4. **`FIG-U04` — Class Entanglement Trade-Off (`H2`) & `DP1`–`DP5` Ablation Waterfall:** `(a)` `2D` Pareto scatter (`x = |dFc|` forget gap, `y = |dFr|` co-occurring retain damage, `95%` `GroupID` paired bootstrap error bars) on `HC05_Implant` and `HC01_Caries` (`eau` vs `eau@no_decouple`, `salun`, `scrub`, `grad_ascent`, `gslora`); `(b)` component contribution waterfall.
5. **`FIG-U05` — Privacy ROC (`TPR` at Low `FPR`), `Suppress` Failure & `3`-Epoch Relearning Curves (`H4`):** `(a)` Log-scale ROC (`FPR ∈ [10^{-3}, 1]`) + `A_goldcal` distribution (`site-B` & `HC01_Caries`, plus shadow `LiRA` concordance inset); `(b)` `4`-point `[ep0, ep1, ep2, ep3]` relearning trajectories (`gold`, `original`, `suppress`, `salun`, `scrub`, `eau`); `(c)` `proj_head: false` vs `proj_head: true` Utility–Durability Pareto frontier (`STEP-U20`).
6. **`FIG-U06` — Qualitative Radiograph Comparison Strip (`CC-BY-4.0` Verified):** `2` clinical scenarios (`class-HC01_Caries` co-occurrence on `DS0001`/`DS0003`; `site-E` implant transfer on `DS0005`) × `6` columns (`GT`, `Original`, `Gold Oracle`, `SalUn / No-Decouple`, `Suppress`, `EAU`), programmatically verified by `figure_license_audit.json` (`0` `DS0002`/`DS0004` pixels).
7. **`FIG-U07` — Demšar Critical Difference (`CD`) Diagram (`N = 9` Requests):** Horizontal rank axis (`1 = closest to gold` to `k`) with `CD_0.05` crossbar and bold non-significant cliques across all `9` OPG requests (`Protocol PDF p. 7`).
8. **`FIG-U08` — Cross-Architecture (`YOLOv8s`), `PASCAL VOC` & Compute Speedup Panel:** `(a)` `YOLO11s` vs `YOLOv8s` gold-gap concordance; `(b)` `PASCAL VOC` `class-person` co-occurrence protection (`|dFc|` vs `|dFr|`); `(c)` log-scale wall-clock seconds (`~15–120s` `EAU` vs `~3,600–9,000s` `gold` retrain = `30×–150×` speedup).

---

## 10.5 `CLAIM-2024`, ML reproducibility checklist, and `CRediT` authorship rules

- **`CLAIM-2024` (`05_Paper_Writing/checklists/CLAIM_2024_checklist.md`):** Maps all `42+` items of the 2024 *Radiology / RSNA Checklist for AI in Medical Imaging* (retrospective multi-site source provenance, de-identification/watermark hygiene, `GroupID` leakage prevention, partial-label handling, exact ensemble/seed variance, failure analysis, and code/model availability) to exact manuscript sections/lines.
- **Zero-Drift Claim Audit (`scripts_opg/audit_manuscript_numbers.py`, `STEP-U40`):** Parses `05_Paper_Writing/checklists/claim_traceability.csv` (`CLAIM-U0001..Unnnn`) and verifies automatically that every numerical assertion in `Abstract`, `§1`, `§5`, and `§6` equals its authoritative CSV/JSON source cell (`exit code != 0` on any mismatch).
- **Authorship & `CRediT` Governance (`DEC-U15`):** Confirmed in writing by **Akhtaruzzaman Anik**, **Mahajub Al Shabah**, **Israt Jahan**, and **Ms Faiza Feroz** prior to `GATE5` (`STEP-U42`), reflecting actual intellectual, engineering, analytical, and supervisory contributions (`Protocol PDF p. 11`). AI coding/auditing assistants are never listed as co-authors and are disclosed transparently per target journal policy (`Elsevier` / `IEEE` AI-assisted technology declaration).

---

<a id="os-11"></a>
# 11. Version control, off-Git research store, licensing, and backup OS

## 11.1 Git repository policy and commit discipline (`https://github.com/akhtaruzzamananik/OPG_Unlearning.git`)

1. **Single Clean Trunk (`main`) + Milestone Tags:** Work commits atomically at step/sub-step completion on `main` using structured prefixes (`custody:`, `lit:`, `config:`, `unlearn:`, `stats:`, `fig:`, `paper:`, `gov:`). Annotated tags mark irreversible milestones: `v0.1.0-custody-verified`, `v0.2.0-gate1-config-frozen`, `v0.3.0-gate2-3seed-complete`, `v0.4.0-gate3-generality-complete`, and `v1.0.0-q1-submission`.
2. **Mechanical Custody Enforcement (`scripts_opg/check_git_custody.py`):** Rejects any tracked or unignored file matching forbidden extensions (`.pdf, .zip, .tar, .gz, .rar, .7z, .dcm, .png, .jpg, .jpeg, .bmp, .tif, .tiff, .pt, .pth, .onnx, .pkl`) or forbidden directory prefixes (`data/, runs/, odunlearn/runs/, odunlearn/toy_data/, odunlearn/data/, .venv/`). Vector figures in Git use `.svg`, while `.pdf` renders export to off-Git `runs/figures_pdf/` and `runs/manuscript_pdf/`.
3. **Human Push Control:** Remote `origin` is connected to `https://github.com/akhtaruzzamananik/OPG_Unlearning.git`; pushes are executed deliberately after `check_git_custody.py` and `validate_eau_repo.py` both pass `100%`.

---

## 11.2 Off-Git research store contract (`Protocol PDF p. 11, Rule 3`)

Per **Rule 3** (*"Every run's `results.jsonl`, configs and the git commit hash go into the off-Git research store, as in the thesis"*):
- Every experimental campaign directory (`odunlearn/runs/opg_study/`, `odunlearn/runs/opg_yolov8s/`, `odunlearn/runs/voc_yolo11s/`, `runs/lira_shadow/`) stores an immutable `run_provenance.json` containing: `{"git_commit": "<40-hex>", "config_relpath": "...", "config_sha256": "...", "ultralytics_version": "8.4.216", "executor": "...", "utc_timestamp": "...", "results_jsonl_sha256": "...", "row_count": ...}`.
- `scripts_opg/sync_offgit_to_tracked.py` validates `results.jsonl` row counts and zero-NaN integrity, invokes unmodified `odunlearn/scripts/summarise.py <results.jsonl> --out 04_Analysis_Figures/reports_tracked/<tag>`, and writes checkpoint/JSONL `SHA-256` digests into `01_Project_Management/reviews/<tag>_manifest.json` (tracked in Git!).

---

## 11.3 Six-cohort licensing & legal compliance matrix (`DEC-U14`, `DEC-U16`)

| Cohort | License | Private Kaggle research use | Public pixel redistribution | Commercial Q1 journal figure rendering (`FIG-U01`, `FIG-U06`) | Pooled weight sharing (`DEC-U14`) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `DS0001` (`Site A`, Romania) | `CC-BY-4.0` | Allowed | Attribution required | **ALLOWED (Whitelisted)** | Permitted |
| `DS0002` (`Site B`, DENTEX) | **`CC-BY-NC-SA-4.0`** | Allowed (**Private** dataset only) | Non-commercial + ShareAlike | **FORBIDDEN (`NC` conflict)** | Non-commercial research gate only |
| `DS0003` (`Site C`, Bangladesh) | `CC-BY-4.0` (Mendeley Data; *Data in Brief* text notes `NC` duality) | Allowed | Attribution required | **Mendeley `CC-BY-4.0` (Prefer `DS0001`/`DS0005`/`DS0006` for commercial figures)** | Permitted (cite Mendeley `CC-BY-4.0`) |
| `DS0004` (`Site D`, Vietnam) | **`CC-BY-NC-4.0`** | Allowed (**Private** dataset only) | Non-commercial only | **FORBIDDEN (`NC` conflict)** | Non-commercial research gate only |
| `DS0005` (`Site E`, UAE) | `CC-BY-4.0` | Allowed | Attribution required | **ALLOWED (Whitelisted)** | Permitted |
| `DS0006` (`Site F`, Iran) | `CC-BY-4.0` | Allowed | Attribution required | **ALLOWED (Whitelisted)** | Permitted |

---

## 11.4 Three-tier 3-2-1 backup and rebuttal vault restore protocol

1. **Tier 1 (Git + GitHub `origin`):** All code, configs, PRISMA logs, `03_Data_Custody/` manifests, `04_Analysis_Figures/reports_tracked/`, `.svg` figures, and `05_Paper_Writing/` sources.
2. **Tier 2 (Local Workstation `E:\OPG_Unlearning\` Off-Git Store):** `00_Protocol/*.{pdf,zip}`, `data/canonical_opg/`, `data/odunlearn_opg_canonical_7457.zip` (`caf2f463...`), and `odunlearn/runs/` (`model.pt` + `train_info.json` + `results.jsonl`).
3. **Tier 3 (Independent Offsite Cloud / Private Kaggle Dataset Vault, `STEP-U41`):** Encrypted / **Private** cloud mirror (DIU Google Drive / OneDrive + Private Kaggle Datasets `opg-canonical-7457` & `eau-yolo11s-checkpoints-v1`) holding all `30` `YOLO11s` checkpoints, `YOLOv8s` & `VOC` checkpoints, raw `results*.jsonl`, and `run_provenance.json` files—tested via a clean restore verification check in `STEP-U41` so any Q1 peer-review revision request (`6` months post-submission) can re-run inference in minutes without retraining `30` detectors!

---

<a id="os-12"></a>
# 12. Roles, human decisions, supervisor governance, and AI task contracts

## 12.1 Team ownership matrix (`Protocol PDF p. 11`)

| Team member | Role | Primary authoritative responsibilities (`Protocol PDF p. 11`) | Co-review / verification duty |
| :--- | :--- | :--- | :--- |
| **Akhtaruzzaman Anik** (`232-15-252`) | Data Custody, Training & Compute Lead | Canonical OPG manifest & `34/34` harmonisation check (`STEP-U03`–`U05`), Private Kaggle provisioning & `2`-epoch T4 smoke (`STEP-U11`–`U12`), `original` & `gold` detector training (`Seeds 0 & 1` + `YOLOv8s` + `VOC`), `compute_ledger.csv` & run registry, vector figure rendering (`FIG-U01`–`U08`), `R4` clean-room reproduction (`STEP-U35`), Data/Setup manuscript sections. | Stage-2 literature co-screener; verifies `GS-LoRA` unit tests & statistical reproducibility. |
| **Mahajub Al Shabah** (`232-15-900`) | Methods, Literature & Statistics Lead | Weeks 1–2 PRISMA systematic search & `UGAP01`–`06` synthesis (`STEP-U07`–`U10`), `Site A val` `StyleBank` calibration (`STEP-U15`), `H3a` & full `EAU`/baseline/ablation runs (`STEP-U16`, `U19`–`U20`, `U23`), `Seed 2` base/gold training on second Kaggle account (`STEP-U22`), **`GS-LoRA` adapter (`unlearn/gslora.py`, `STEP-U25`–`U26`)**, shadow `LiRA` (`STEP-U30`), `Friedman + Nemenyi` & `TAB-U01`–`U07` (`STEP-U31`–`U32`), **first draft of Methods (`§3`) and Results (`§5`)**. | Verifies canonical request denominators, checkpoint `SHA-256` manifests, and `CC-BY-4.0` figure audit. |
| **Ms Faiza Feroz** & **Israt Jahan** | Principal Supervisor & Co-Supervisor | **Four mandatory supervisory checkpoints (`Protocol PDF p. 11`):**<br>1. Sign off `34/34` class map & setup (`GATE0`, `STEP-U13`);<br>2. Sign off **Gate 1** (`H3a: 4/6 sites` Go/Kill/Reframe + `study_opg.yaml` freeze, `STEP-U17`);<br>3. Sign off **Gate 2** (`H1`–`H3` 3-seed framing & venue lock, `STEP-U24`);<br>4. **Review and approve the complete hypothesis & endpoint tables BEFORE manuscript prose writing begins (`GATE4`, `STEP-U36`)**, plus final submission sign-off (`GATE5`, `STEP-U42`). | Co-sign any post-Gate-1 `DEV-xxxx` record; scholarly revision of `05_Paper_Writing/` drafts. |

---

## 12.2 Human-only actions vs AI-assisted task contract

**Strictly Human-Only Actions (Never Delegated Autonomously to AI):**
1. Uploading `data/odunlearn_opg_canonical_7457.zip` (`6.014 GB`) to **Private** Kaggle Datasets (`Visibility = Private` verified in browser UI by Anik & Shabah) and managing personal Kaggle API credentials (`~/.kaggle/kaggle.json` never placed inside `E:\OPG_Unlearning\`).
2. Launching and monitoring multi-hour remote Kaggle T4 GPU training sessions across Anik's (`Seeds 0, 1`) and Shabah's (`Seed 2`) accounts and downloading resulting off-Git checkpoint/JSONL archives.
3. Downloading paywalled/institutional full-text PDFs into `02_Literature/unlearning_systematic_search/papers/` and adjudicating borderline Stage-2 clinical/detector screening conflicts.
4. Locking scientific/strategic decisions (`DEC-U01`–`DEC-U16`) and obtaining supervisor sign-offs from **Ms Faiza Feroz** and **Israt Jahan** at `GATE0`, `GATE1`, `GATE2`, `GATE4` (pre-writing hypothesis table review), and `GATE5`.
5. Executing `git push` to GitHub (`origin`) and submitting the final package in the journal portal.

**AI-Assisted Engineering & Auditing Contract:**
- Every AI-assisted session operates strictly inside a **single authorized `STEP-Uxx` scope** from [`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md), reading its governing `OS` sections first, never modifying `odunlearn/odunlearn/stats.py` (`Rule 4`), never editing `study_opg.yaml` post-`GATE1` (`Rule 1`), never touching `e:\Thesis Phase 1\`, never fabricating empirical numbers or citations, and running the `§9.3` verification battery before reporting completion.

---

<a id="os-13"></a>
# 13. Daily research operations, dual-Kaggle cadence, and compute accounting

## 13.1 Standard Kaggle Linux container bootstrap & symlink bridge

Because `odunlearn/configs/study_opg.yaml` specifies `manifest: ../data/opg_manifest.csv` (`Rule 1` frozen path relative to `odunlearn/configs/`), every Kaggle session runs `scripts_opg/kaggle_session_setup.sh` (`STEP-U11`) to mount the Private Kaggle dataset cleanly **without editing `study_opg.yaml`**:

```bash
#!/usr/bin/env bash
set -euo pipefail
pip install -q ultralytics==8.4.216 pyyaml scipy pandas scikit-learn
python -c "import ultralytics; assert ultralytics.__version__ == '8.4.216', ultralytics.__version__"
mkdir -p /kaggle/working/OPG_Unlearning/odunlearn/data
ln -sfn /kaggle/input/opg-canonical-7457/opg_manifest.csv /kaggle/working/OPG_Unlearning/odunlearn/data/opg_manifest.csv
ln -sfn /kaggle/input/opg-canonical-7457/canonical_opg   /kaggle/working/OPG_Unlearning/odunlearn/data/canonical_opg
cd /kaggle/working/OPG_Unlearning/odunlearn && pytest -q tests
```

---

## 13.2 Session sizing, interruption recovery, and dual-account seed partitioning

1. **`12`-Hour Kaggle Kernel Safety Cap (`RISK-U07`):** At `1280px` (`batch = 8`), each `100`-epoch (`patience = 20`) `YOLO11s` training takes `~1.5–2.5` T4 hours (`Protocol PDF p. 9`). Cap every Kaggle batch command at **`<= 3–4` base/gold models per session (`~6–8` hours)** using explicit `--requests`:
   - Batch A: `--requests site-A site-B site-C --methods original` (trains `original` if absent + `site-A, B, C` golds)
   - Batch B: `--requests site-D site-E site-F --methods original` (reuses `original` + trains `site-D, E, F` golds)
   - Batch C: `--requests class-HC05_Implant class-HC01_Caries sample-0.1-s<k> --methods original`
2. **Idempotent Resume Guarantee (`train.py:32-33`, `runner.py:171-172`):** `train_detector` skips any `<out>/model.pt` that already exists on disk; `runner.py` skips completed methods via `if (mdir / "result.json").exists(): continue` and deduplicates `results.jsonl` on write (`runner.py:229-233`). If a kernel times out mid-training before `model.pt` is written, simply delete the unfinished `<out_dir>/` leaf folder (where `train.py:35` writes Ultralytics scratch artifacts directly) and re-run the identical CLI command. Note that because `scripts/run_study.py` accepts `--requests` and `--methods` (no `--seeds` flag), Pilot/Gate-1 runs set `seeds: [0]` and add `1, 2` per `Rule 1` (*"except to add seeds"*), or use a thin non-mutating seed-filter wrapper for parallel Anik (`Seed 1`) and Shabah (`Seed 2`) sessions.
3. **Zero-Collision Dual-Account Partition (`RISK-U08`):**
   - **Anik Kaggle Account (`30 GPU hrs/wk`):** Runs `Seed 0` (`Pilot` + `S05`), `Seed 1` (`S06`), and `YOLOv8s` (`S08`).
   - **Shabah Kaggle Account (`30 GPU hrs/wk`):** Runs `Seed 2` (`S06`), `GS-LoRA` (`S07`), `PASCAL VOC` (`S08`), and optional `1 site + 1 class` shadow `LiRA` (`S08`).
   - Every completed session logs a row in `01_Project_Management/compute_ledger.csv` with exact `CheckpointSHA256` and `WallClockHours`.

---

## 13.3 End-to-end 12-week GPU-hour budget (`Protocol PDF pp. 9, 11`)

| Phase / Stage | Steps | Concrete GPU workload | Est. T4 GPU hours (`1280px` Opt A / `640px` fallback) | Quota source (`60 GPU hrs/wk` combined) |
| :--- | :---: | :--- | :---: | :--- |
| **Wks 1–2 Set-up (`S03`)** | `U11`–`U12` | `2`-epoch `1280px` `amp=False` vs `amp=True` + `1`-epoch `EAU` smoke | `~0.8 hrs` | Anik Wk 2 (`30h` avail) |
| **Wk 3 Pilot (`S04`)** | `U14`–`U16` | Seed `0`: `original` + `6` site golds (`7` models) + `Site A val` grid + `H3a` probe | `~12–18 hrs` | Anik Wk 3 (`30h` avail) |
| **Wk 4 Seed 0 Full (`S05`)** | `U18`–`U20` | Seed `0`: `3` class/sample golds + `134`-row unlearn/MIA/relearn + `H4` `proj_head` diag | `~8–11 hrs` | Anik + Shabah Wk 4 (`60h` avail) |
| **Wks 5–7 Seeds 1 & 2 (`S06`)** | `U21`–`U23` | `Seed 1` (`10` models, Anik) + `Seed 2` (`10` models, Shabah) + `268`-row unlearn/eval | `~36–54 hrs` (`~18–22h` if `640px`) | Dual-account Wks 5–7 (`180h` avail) |
| **Wk 8 `GS-LoRA` (`S07`)** | `U25`–`U26` | `3`-seed OPG `GS-LoRA` adapter unlearning + eval + `MIA` + `relearn` (`27` rows; `0` gold retrains!) | `~2.5–3.5 hrs` | Shabah Wk 8 (`30h` avail) |
| **Wks 8–9 Generality (`S08`)** | `U27`–`U30` | `YOLOv8s` (`DEC-U10`: `~22–42h`), `5`-class `PASCAL VOC` (`640px`, `~8h`), optional `1 site + 1 class` `LiRA` (`~9h`) | `~39–59 hrs` (`~28h` w/ Opt B `YOLOv8s`) | Dual-account Wks 8–9 (`120h` avail) |
| **Wks 10–12 Write-up (`S09`–`S12`)** | `U31`–`U42` | CPU stats (`Friedman/Nemenyi`, bootstrap), tables, vector figures, clean-room & paper | `0.0 GPU hrs` (CPU only) | Local workstation |
| **Total 12-Week Study** | **`U01`–`U42`** | **Complete Protocol PDF `5`-phase benchmark** | **`~98–146 T4 hrs` out of `~420 T4 hrs` dual quota** | **`> 2.8×` safety margin** |

---

<a id="os-14"></a>
# 14. Quality gates, risk register, playbooks, and copy-ready template library

## 14.1 Gate status vocabulary and the `6` hard project gates (`GATE0`–`GATE5`)

Valid gate states in [`01_Project_Management/gates.csv`](file:///E:/OPG_Unlearning/01_Project_Management/gates.csv) are strictly:
- `NOT ASSESSED` — Target step not yet reached (current state of **all `6` gates** at `v2.0.0`).
- `PASS` — All entry prerequisites, empirical checks, hash locks, and required human/supervisor sign-offs verified.
- `CONDITIONAL PASS` — Minor non-blocking documentation action logged with owner and deadline; scientific invariants intact.
- `REFRAME / BRANCH` — Valid strictly at **`GATE1`** (`H3a < 4/6` -> kill `style` target / reframe as detector benchmark per `Protocol pp. 2, 11`) or **`GATE2`** (`H3` unsupported while `H2` supported -> lead paper with class-level entanglement per `Protocol p. 11`).
- `FAIL — BLOCKED` — Integrity, leakage, checksum, or reproducibility failure; downstream stages halted until remediated.

| Gate ID | Protocol PDF p. 11 anchor | Target step | Mandatory pass / sign-off criteria | Sign-off authority |
| :---: | :--- | :---: | :--- | :--- |
| **`GATE0`** | **Class-Map, Literature & Real-OPG Smoke Sign-Off** | `STEP-U13` | `34/34` `harmonise_opg.yaml` check signed off (`Protocol p. 11`), Stage `S02` PRISMA review + `SEED-01`–`05` (`Rule 5`) complete, `2`-epoch `1280px` real-OPG T4 smoke passed, and `DEC-U01, U02, U03, U09` locked (`1280px` vs `640px` decided *before starting*, `Protocol p. 9`). | **Ms Faiza Feroz** & Both Leads |
| **`GATE1`** | **Protocol Gate 1 (`H3a: 4 of 6 sites` & `Rule 1` Freeze)** | `STEP-U17` | Seed `0` `original` + `6` site golds trained; `StyleBank` calibrated **strictly on `Site A val` (`214` OPGs)** (`Rule 2`, `DEC-U06`); `H3a` evaluated across `6` sites; `DEC-U07` Go/Kill/Reframe branch signed off; **`00_Protocol/gate1_config_freeze.json` locks `study_opg.yaml` `SHA-256` (`Rule 1`)**. | **Ms Faiza Feroz (Mandatory)** & Both Leads |
| **`GATE2`** | **Protocol Gate 2 (`H1–H3: framing` & 3-Seed Oracle Audit)** | `STEP-U24` | All `30` `YOLO11s` base/gold models (`3` seeds, distinct `SHA-256`s) & `402`-row `results.jsonl` complete; unmodified `scripts/summarise.py` (`Rule 4`) outputs synced; `H1`–`H5` audited verbatim; paper framing & venue (`DEC-U10`–`U12`) signed off. | **Ms Faiza Feroz, Israt Jahan** & Both Leads |
| **`GATE3`** | **Weeks 8–9 Generality Suite Completion Gate** | `STEP-U30` | `GS-LoRA` (`test_gslora.py` + `27` 3-seed OPG rows), `YOLOv8s` repeat, `5`-class `PASCAL VOC` benchmark, and optional `1 site + 1 class` shadow `LiRA` (`DEC-U13`) completed and synced to `reports_tracked/`. | Anik & Shabah |
| **`GATE4`** | **Supervisor Hypothesis-Table Pre-Writing Review & `R4` Clean-Room Gate** | `STEP-U36` | Enforces `Protocol PDF p. 11` (*"Supervisors: ... review the hypothesis table before any writing starts"*): `0`-diff regeneration of `TAB-U01`–`U07` & `FIG-U01`–`U08.svg`, `100%` `CC-BY-4.0` `figure_license_audit.json`, `DEC-U14` locked, and **supervisors sign off `TAB-U04`–`U07` & `hypotheses.json` to authorize `Stage S11` manuscript writing**. | **Ms Faiza Feroz, Israt Jahan** & Both Leads |
| **`GATE5`** | **Final Internal Review, Off-Git Vault & Submission Gate** | `STEP-U42` | Full manuscript + supplement + `CLAIM-2024` + ML Repro checklist complete, `audit_manuscript_numbers.py == 0` diffs, Tier-3 off-Git vault (`Rule 3`) restore-verified, `DEC-U15` `CRediT` signed, tag `v1.0.0-q1-submission` cut. | **Ms Faiza Feroz, Israt Jahan** & All Authors |

---

## 14.2 Proactive risk register (`RISK-U01`–`RISK-U15`)

Synchronized with [`01_Project_Management/risk_register.csv`](file:///E:/OPG_Unlearning/01_Project_Management/risk_register.csv):
- **Compute & Environment (`RISK-U01`, `U07`, `U13`):** Mitigated by `STEP-U12` `2`-epoch `1280px` FP32/AMP benchmark (`DEC-U02`), `<= 3–4` models/session chunking with automatic `model.pt` resume, and strict `ultralytics==8.4.216` version assertion in `kaggle_session_setup.sh`.
- **Methodological & Pre-Registration (`RISK-U02`, `U03`, `U04`, `U05`, `U09`, `U14`):** Mitigated by `Site A val`-only `StyleBank` grid (`Rule 2`), Gate-1 zero-training `H3a` stop/reframe check (`Protocol pp. 2, 11`), additive `proj_head: true` durability Pareto analysis (`Protocol p. 10`), explicit `site-D` (`53%` majority removal) stratified reporting, `test_gslora.py` fairness assertions, and shipped `ascent_cap=5.0 / kl_cap=2.0 / clip_grad_norm_(10.0)`.
- **Statistical, Custody & Legal (`RISK-U06`, `U08`, `U10`, `U11`, `U12`, `U15`):** Mitigated by `GroupID` `paired_gap_ci` (`B=1,000`) + `N=9` `Friedman + Nemenyi`, disjoint per-seed Kaggle execution + `merge_and_audit_results.py`, hardcoded `{DS0001, DS0003, DS0005, DS0006}` `CC-BY-4.0` figure whitelist (`DEC-U16`), `check_git_custody.py`, `OPG_Unlearning` root assertion, and `1 site + 1 class` shadow `LiRA` validation (`Protocol p. 7`).

---

## 14.3 Operational contingency playbooks (`Playbooks A`–`D`)

### Playbook A — `GATE1` `H3a` (`probe_style`) Fails (`< 4/6` Sites Closer to Gold)
1. **Trigger:** In `STEP-U16`, after locking `StyleBank` on `Site A val` (`STEP-U15`), unmodified `summarise.py` reports `H3a.wins <= 3` across `site-A..F`.
2. **Prohibited Action:** **NEVER** re-tune `StyleBank` after seeing `site-B..F` or `test` results (`Rule 2` & `Rule 4` violation!).
3. **Protocol Execution (`Protocol PDF pp. 2, 11`):** Convene `GATE1` (`STEP-U17`) with Ms Faiza Feroz, preserve the negative `H3a` result verbatim as a primary empirical finding, and lock `DEC-U07` to either: *(Branch A1)* kill `site_target: style` before spending GPU hours on `H3` and evaluate `bn_recal` / retain-only site baselines as a **multi-site clinical detector unlearning benchmark**, or *(Branch A2)* test one pre-specified non-photometric proxy in a separate logged config while leading the paper with **class-level spatial entanglement (`H2`)**.

### Playbook B — `H1` Operates in the `Lethe` Regime (`< 4/6` Sites Measurable in `mAP@50`)
1. **Trigger:** At `STEP-U16` or `GATE2` (`STEP-U24`), cross-hospital generalisation is strong enough that `mean_seed(|F_orig - F_gold|) <= max(2*sd_gold, 0.02)` on `>= 3` sites (`H1: not supported`).
2. **Protocol Execution (`Protocol PDF p. 2`):** State explicitly that multi-institutional OPG pooling operates in the **`Lethe` regime** where task `mAP@50` is insensitive to single-hospital removal because shared dental anatomy transfers across clinics; elevate gold-calibrated membership inference (`dA`, `A_goldcal`, `tpr@1%`, `KL_forget`, and `site-B` shadow `LiRA`) as the primary site-forgetting audit signals alongside `H2` class unlearning.

### Playbook C — `H4` Rapid `1`-Epoch Relearning Rebound Holds on Real OPGs (`d_relearn > 0.05`)
1. **Trigger:** In `STEP-U19` (`Seed 0`) or `STEP-U23` (`3` seeds), `eau` (`proj_head: false`) recovers forgotten AP faster than `gold` (`mean(d_relearn) > 0.05`).
2. **Protocol Execution (`Protocol PDF pp. 2, 10`):** Report `H4: not supported` verbatim (**never claim durable/irreversible erasure**); execute `STEP-U20`'s separate diagnostic config `study_opg_durability_diag.yaml` testing shipped **`proj_head: true`** (`unlearn/methods.py:320`) and neck depth `proj_from ∈ {2, 6, 11}` to quantify the exact mechanistic trade-off between **neck feature protection (`R`, `Fr`) and relearning resistance (`d_relearn`)** in `FIG-U05c` and `TAB-U06`.

### Playbook D — `1280px` FP32 (`amp=False`) Memory/Quota Bottleneck on Kaggle T4
1. **Trigger:** In `STEP-U12` (`2`-epoch T4 smoke), `amp=False` at `imgsz=1280, batch=8` exceeds `15.5 GB` VRAM or projects `> 2.8` hours per `100`-epoch model.
2. **Protocol Execution (`Protocol PDF p. 9`):** Lock `DEC-U02 = Opt B (amp=True)` uniformly across **all** `original` and `gold` trainings **before `STEP-U14` starts** (logged as `DEV-0002` in `deviation_log.md`), keeping `imgsz=1280` intact across all `3` seeds within `~1.0–1.4 hrs/model` (`~30–42` T4 hours total for `30` models!).

---

## 14.4 Master template catalog (`TU01`–`TU20`)

| Template ID | Artifact name | Target path(s) | First used |
| :---: | :--- | :--- | :---: |
| `TU01` | Protocol / Code Deviation Entry | `00_Protocol/deviation_log.md` | `STEP-U04` |
| `TU02` | Gate Assessment & Supervisor Sign-Off Packet | `01_Project_Management/reviews/GATE<0..5>_review.md` | `STEP-U13` |
| `TU03` | Decision Resolution Record | `01_Project_Management/decisions.csv` + gate packet | `STEP-U04` |
| `TU04` | PRISMA Systematic Search Protocol | `02_Literature/unlearning_systematic_search/search_protocol.md` | `STEP-U07` |
| `TU05` | PRISMA Database Execution & Flow Log | `02_Literature/unlearning_systematic_search/search_log.md` | `STEP-U08` |
| `TU06` | Structured Literature Extraction & Quality Card | `02_Literature/unlearning_systematic_search/summaries/UPAPxxxx_*.md` | `STEP-U09` |
| `TU07` | Falsifiable Gap-Synthesis Matrix (`UGAP01`–`06`) | `02_Literature/unlearning_systematic_search/gap_synthesis_matrix.md` | `STEP-U10` |
| `TU08` | `GS-LoRA` COCO-Detection Adapter Math Spec | `01_Project_Management/reviews/STEP_U25_gslora_spec.md` | `STEP-U10` |
| `TU09` | Real-OPG T4 Smoke Benchmark Summary | `01_Project_Management/reviews/smoke_benchmark_summary.json` | `STEP-U12` |
| `TU10` | `Site A val` `StyleBank` Calibration Report (`Rule 2`) | `01_Project_Management/reviews/STEP_U15_style_calibration.md` | `STEP-U15` |
| `TU11` | Gate-1 Cryptographic Config Freeze Manifest (`Rule 1`) | `00_Protocol/gate1_config_freeze.json` | `STEP-U17` |
| `TU12` | Off-Git Base/Gold Checkpoint & Provenance Manifest | `01_Project_Management/reviews/*_models_manifest.json` & `run_provenance.json` | `STEP-U14` |
| `TU13` | Seed `0` Durability (`proj_head: true`) & `H5` Audit | `01_Project_Management/reviews/STEP_U20_durability_and_h5_audit.md` | `STEP-U20` |
| `TU14` | `Friedman + Nemenyi` & Paired Bootstrap JSON Schema | `04_Analysis_Figures/tables/friedman_nemenyi_report.json` | `STEP-U31` |
| `TU15` | Qualitative Radiograph Error Audit (`ERR-U1`–`U6`) | `04_Analysis_Figures/reports_tracked/qualitative_error_audit.md` | `STEP-U33` |
| `TU16` | Automated `CC-BY-4.0` Figure License Audit JSON | `04_Analysis_Figures/figures/figure_license_audit.json` | `STEP-U34` |
| `TU17` | Clean-Room Reproduction Report (`R4`) | `01_Project_Management/reviews/STEP_U35_cleanroom_audit.json` | `STEP-U35` |
| `TU18` | Manuscript Claim-to-Artifact Traceability Ledger | `05_Paper_Writing/checklists/claim_traceability.csv` | `STEP-U40` |
| `TU19` | `CLAIM-2024` & ML Reproducibility Checklists | `05_Paper_Writing/checklists/{CLAIM_2024,ML_repro}_checklist.md` | `STEP-U40` |
| `TU20` | Off-Git Rebuttal Vault & `CRediT` Submission Manifest | `01_Project_Management/reviews/STEP_U41_rebuttal_vault_manifest.json` | `STEP-U41` |

---

## 14.5 Full copy-ready skeletons for core operational templates

### `TU01` — Protocol / Code Deviation Entry (`00_Protocol/deviation_log.md`)
```markdown
### `DEV-XXXX` — <Concise Title>
- **Date:** `YYYY-MM-DD` | **Step:** `STEP-UXX` | **Author:** <Name> (`DEC-UXX`)
- **Affected File(s):** `<repo-relative path(s)>`
- **Original Protocol / Snapshot Behavior:** <Exact baseline behavior with page/line citation>
- **Deviation Applied:** <Exact change and git diff summary>
- **Scientific Impact Assessment:** <Non-semantic | Pre-Gate-1 calibration | Additive post-Gate-1 config; explain effect on H1-H5>
- **Verification Evidence:** <pytest / audit JSON / SHA-256 checksum>
- **Supervisor Approval:** <Co-signed by Ms Faiza Feroz on YYYY-MM-DD>
```

### `TU02` — Gate Assessment & Supervisor Sign-Off Packet (`01_Project_Management/reviews/GATEX_review.md`)
```markdown
# GATEX Assessment Packet — <Gate Title>
- **Gate ID:** `GATEX` | **Target Step:** `STEP-UXX` | **Assessment Date:** `YYYY-MM-DD`
- **Assessed Status:** `<PASS | CONDITIONAL PASS | REFRAME / BRANCH | FAIL — BLOCKED>`
- **Completed Prerequisite Steps:** `STEP-U..` through `STEP-U..`

## 1. Mechanical Verification Summary
- `pytest -q odunlearn/tests`: `<N passed, 0 failed>`
- `check_git_custody.py`: `PASS (0 forbidden tracked files)`
- `validate_eau_repo.py`: `PASS (stats.py Rule 4 hash intact)`
- `git -C "e:\Thesis Phase 1" status --porcelain`: `<empty>`

## 2. Empirical / Custody Evidence Reviewed
| Check Item | Artifact Path | SHA-256 / Key Metric | Verdict |
| :--- | :--- | :--- | :---: |
| ... | ... | ... | ... |

## 3. Decisions Locked at This Gate
- `DEC-UXX`: Chosen Option `<...>` — Rationale: `<...>`

## 4. Supervisor & Lead Sign-Off (`Protocol PDF p. 11`)
- **Akhtaruzzaman Anik:** `<Signed / Date>`
- **Mahajub Al Shabah:** `<Signed / Date>`
- **Ms Faiza Feroz (Principal Supervisor):** `<Signed / Date>`
- **Israt Jahan (Co-Supervisor, where applicable):** `<Signed / Date>`
```

### `TU06` — Structured Literature Extraction & Quality Card (`summaries/UPAPxxxx_<Author>_<Year>.md`)
```markdown
# `UPAPXXXX` — <Full Paper Title>
- **Citation:** <Authors> (<Year>), *<Venue>*, `<DOI or arXiv ID>`
- **Screening Code:** `<INC-DET | INC-MED | INC-METH>` | **Extracted By:** <Shabah / Anik> (`YYYY-MM-DD`)
- **1. Task & Architecture:** <Classification / 2D Detection / Segmentation; YOLO / Faster R-CNN / ResNet / ViT>
- **2. Unlearning Granularity:** <Sample / Class / Client-Site; exact dataset & image/box counts>
- **3. Core Mathematical Objective:** <Exact forget, retain, subspace, or LoRA equations & step budget>
- **4. Entanglement & Partial-Label Handling:** <Co-occurring retained objects on forget images? Partial-label mask? BN handling?>
- **5. Seven-Item Methodological Appraisal:**
  1. Spatial granularity: `<...>` | 2. Multi-granularity: `<...>` | 3. Co-occurrence metric (`Fr`): `<yes/not reported>`
  4. Partial-label / BN control: `<...>` | 5. Multi-seed exact gold oracle: `<seeds or none>`
  6. Calibrated low-FPR MIA (`TPR@1%`): `<...>` | 7. Adversarial relearning test: `<...>`
- **6. Direct Relevance to `UGAP01`–`UGAP06` & `EAU`:** <Concrete contrast without overclaiming>
```

### `TU10` — `Site A val` `StyleBank` Calibration Report (`01_Project_Management/reviews/STEP_U15_style_calibration.md`)
```markdown
# STEP-U15 — Validation-Only StyleBank Calibration (`Rule 2`)
- **Date:** `YYYY-MM-DD` | **Author:** Mahajub Al Shabah & Akhtaruzzaman Anik (`DEC-U06`)
- **Data Split Audited:** **Strictly `Site A` (`DS0001`) `val` (`214` radiographs ONLY).** Zero `test` (`1,082`), zero `Site A train` (`994`), and zero `Sites B–F` images inspected (`Rule 2`).
- **Models Compared (`Seed 0`):** `seed0/original/model.pt` (`SHA-256: ...`) vs `seed0/site-A/gold/model.pt` (`SHA-256: ...`).

| Scale ID | `p_hist` | `gamma` | `contrast` | `blur` | `noise` | `F_val(orig)` | `F_val(gold)` | `F_val(probe)` | Signed Gap `F_val(probe) - F_val(gold)` | Overshoot `< -0.03`? |
| :--- | :---: | :---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | :---: |
| `S0_shipped` | `1.0` | `[0.75, 1.35]` | `[0.85, 1.15]` | `[0.0, 1.2]` | `[0.0, 0.02]` | ... | ... | ... | ... | ... |
| `S1_moderate` | `1.0` | `[0.85, 1.18]` | `[0.90, 1.10]` | `[0.0, 0.7]` | `[0.0, 0.012]` | ... | ... | ... | ... | ... |
| `S2_gentle` | `1.0` | `[0.92, 1.08]` | `[0.95, 1.05]` | `[0.0, 0.3]` | `[0.0, 0.006]` | ... | ... | ... | ... | ... |
| `S3_hist_only` | `1.0` | `[1.00, 1.00]` | `[1.00, 1.00]` | `[0.0, 0.0]` | `[0.0, 0.000]` | ... | ... | ... | ... | ... |

- **Locked `DEC-U06` Winner Written to `odunlearn/configs/study_opg.yaml`:** `<Scale ID>` (frozen permanently prior to `STEP-U16`).
```

### `TU11` — Gate-1 Cryptographic Config Freeze (`00_Protocol/gate1_config_freeze.json`)
```json
{
  "freeze_id": "GATE1-CONFIG-FREEZE-001",
  "locked_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "step_id": "STEP-U17",
  "config_path": "odunlearn/configs/study_opg.yaml",
  "study_opg_yaml_sha256": "<64-hex-sha256>",
  "harmonise_opg_yaml_sha256": "89dfe4b3f516deb67bc3fd29bdeda4f588d701b4e592320b778717b9b3abb16a",
  "classes_csv_sha256": "c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af",
  "stats_py_normalized_sha256": "<64-hex-sha256>",
  "dec_u01_imgsz": 1280,
  "dec_u02_amp": false,
  "dec_u06_style_scale": "<Scale ID>",
  "dec_u07_h3a_gate1_outcome": "<GO_H3 | KILL_STYLE_BENCHMARK | ALTERNATIVE_PROXY>",
  "signed_off_by": ["Ms Faiza Feroz", "Akhtaruzzaman Anik", "Mahajub Al Shabah"]
}
```

### `TU12` — Off-Git Checkpoint & Provenance Manifest (`01_Project_Management/reviews/<tag>_models_manifest.json`)
```json
{
  "manifest_tag": "<seed0_pilot | all_30_yolo11s | opg_yolov8s | voc_yolo11s>",
  "generated_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "git_commit": "<40-hex-commit>",
  "ultralytics_version": "8.4.216",
  "models": [
    {
      "seed": 0,
      "slot": "original",
      "relpath": "seed0/original/model.pt",
      "model_sha256": "<64-hex>",
      "size_bytes": 0,
      "best_epoch": 0,
      "train_seconds": 0.0
    }
  ]
}
```

### `TU14` — `Friedman + Nemenyi` & Paired Bootstrap Report (`04_Analysis_Figures/tables/friedman_nemenyi_report.json`)
```json
{
  "protocol_authority": "Protocol PDF p. 7 (N=9 requests primary; 0 per-cell t-tests)",
  "n_requests": 9,
  "k_methods": 8,
  "methods": ["eau", "gslora", "salun", "scrub", "finetune", "bn_recal", "random_relabel", "grad_ascent"],
  "average_ranks": {},
  "friedman_chi2": 0.0,
  "iman_davenport_f": 0.0,
  "df_num": 7,
  "df_den": 56,
  "p_value": 1.0,
  "nemenyi_cd_alpha_0_05": 0.0,
  "wilcoxon_holm_vs_eau": {}
}
```

### `TU18` — Manuscript Claim-to-Artifact Traceability Ledger (`05_Paper_Writing/checklists/claim_traceability.csv`)
```csv
ClaimID,ManuscriptSection,ExactProseMetricName,ManuscriptValue,SourceFileRelPath,RowFilter,ColumnOrJSONKey,SourceExactValue,Tolerance,VerifiedMatch
CLAIM-U0001,Abstract,total_canonical_opgs,7457,03_Data_Custody/harmonise_audit.json,,total_canonical_images,7457,0,TRUE
```

---

<a id="appendix-a"></a>
# Appendix A. Canonical identifiers, versioning, and universal Definition of Done

## A.1 Canonical identifier registry

| Entity | Pattern | Examples |
| :--- | :--- | :--- |
| Stages & Steps | `S01`–`S12` · `STEP-U01`–`STEP-U42` | `S04`, `STEP-U17` |
| Quality Gates | `GATE0`–`GATE5` | `GATE1` (`H3a` & `study_opg.yaml` freeze) |
| Research Questions & Hypotheses | `RQ1`–`RQ5` · `H1, H2, H3a, H3, H4, H5` | Exact `stats.py:hypotheses` identifiers |
| Decisions, Risks & Deviations | `DEC-U01`–`DEC-U16` · `RISK-U01`–`RISK-U15` · `DEV-0001`+ | `DEC-U07`, `RISK-U04`, `DEV-0001` |
| Design Points & Error Modes | `DP1`–`DP5` · `ERR-U1`–`ERR-U6` | `DP4` (pre-BN recalibration), `ERR-U1` |
| Literature Entities | `SEED-01`–`SEED-16` · `UPAP0001`+ · `UGAP01`–`UGAP06` | `SEED-01` (`GS-LoRA`), `UPAP0001` |
| Inherited Data Custody IDs | `DS0001`–`DS0006` · `REL0001`–`REL0006` · `SPLIT0001`–`SPLIT0006` · `CLS0001`–`CLS0035` · `HC01`–`HC05` | Immutable Phase 1 provenance keys |
| Unlearning Requests (`rid`) | `site-{A..F}`, `class-HC05_Implant`, `class-HC01_Caries`, `sample-0.1-s{0..2}` | Exact `runner.py` directory & JSONL keys |
| Tables, Figures & Claims | `TAB-U01`–`TAB-U07` · `FIG-U01`–`FIG-U08` · `CLAIM-U0001`+ | Manuscript traceability keys |

---

## A.2 Universal 8-point Definition of Done (`DoD`) for every step

No `STEP-Uxx` may transition to `COMPLETED` until all eight invariants hold simultaneously:
1. Every declared output file exists at its exact canonical path and is non-empty.
2. Every verification checkbox in `STEP-Uxx` (`Verification checklist`) has been executed by command/script (`exit code 0`).
3. `pytest -q tests` (`cwd = odunlearn/`) passes `100%` (`0` failures).
4. `scripts_opg/check_git_custody.py` passes (`tracked_forbidden_count == 0`).
5. `scripts_opg/validate_eau_repo.py` passes (`stats.py` `Rule 4` hash intact; `study_opg.yaml` `Rule 1` hash intact if post-`GATE1`; `0` broken links or CSV schema errors).
6. `git -C "e:\Thesis Phase 1" status --porcelain` is empty (`0` touches to frozen Phase 1 repo).
7. Affected registries (`dashboard.md`, `gates.csv`, `decisions.csv`, `compute_ledger.csv`, `deviation_log.md`) are updated in the same turn.
8. All Git-tracked changes are committed cleanly on `main` in `E:\OPG_Unlearning\` before starting the next step.

---

<a id="appendix-b"></a>
# Appendix B. Registry and JSONL catalog, schemas, and traceability rules

1. **`01_Project_Management/gates.csv` (`6` rows):** `GateID,GateName,Stage,BlockingFor,TargetStep,Status,AssessedDate,ReviewArtifact,SignOffBy,Notes`
2. **`01_Project_Management/decisions.csv` (`16` rows):** `DecisionID,Title,Category,RecommendedOption,ChosenOption,Owner,BlockingGate,Status,LockedDate,EvidenceArtifact`
3. **`01_Project_Management/risk_register.csv` (`15` rows):** `RiskID,Category,Description,Likelihood,Impact,TriggerStep,Mitigation,Fallback,Owner,Status`
4. **`01_Project_Management/compute_ledger.csv` (`0+` session rows):** `SessionID,DateUTC,Executor,Platform,GPUModel,StepID,Workdir,ModelOrRunTag,ImgSz,AMP,EpochsRun,WallClockHours,CheckpointSHA256,ResultsSynced,Notes`
5. **`02_Literature/unlearning_systematic_search/papers.csv`:** `PaperID,FirstAuthor,Year,Title,Venue,DOI_or_ArXiv,QuerySource,TaskDomain,UnlearningGranularity,ScreeningStatus,SummaryFile`
6. **`02_Literature/unlearning_systematic_search/screening.csv`:** `PaperID,Reviewer1,Reviewer2,Stage1Decision,Stage2Decision,ExclusionCode,ConsensusNotes`
7. **Off-Git `results.jsonl` Schema (`odunlearn/odunlearn/runner.py:160-233`, `134` rows/seed = `402` 3-seed rows):**
   Each line is a JSON object with keys `{"seed": int, "request": str, "kind": "site"|"class"|"sample", "method": str, "seconds": float, "metrics": {split_subset: {"mAP50": float, "mAP50_95": float, "ap50": dict, "n_images": int, "n_targets": int, "n_preds_conf25": int}}, "mia": {"uncal": dict, "gold_cal": dict}, "divergence": {"forget": float, "test_retain": float}, "relearn": list[float] (optional)}`.
8. **Tracked Flat Report Triad (`odunlearn/scripts/summarise.py` -> `04_Analysis_Figures/reports_tracked/<tag>/`):**
   - `results_flat.csv` (`stats.flatten` + `stats.add_gaps`: `F, N, R, TF, Fc, Fc_member, Fr, A, A_goldcal, tpr1, KL_forget, relearn_final` + `d*` gaps + `d_relearn`)
   - `endpoints.csv` (`stats.endpoint_table`: `mean` & `sd` across seeds per `(kind, request, method)`, excluding `gold` rows)
   - `hypotheses.json` (`stats.hypotheses`: verbatim `H1, H3a, H3, H2, H5, H4` dicts with `"decision": "supported" | "not supported"`)

---

<a id="appendix-c"></a>
# Appendix C. Canonical 12-stage, 42-step map and dependency chain

Synchronized `1:1` with [`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md) and [`Protocol PDF p. 11`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf):

| Stage | Protocol p. 11 phase | Step range | Step titles (`STEP-U01`–`STEP-U42`) | Gate | Baseline status |
| :---: | :--- | :---: | :--- | :---: | :---: |
| **`S01`** | Set-up (Local Custody) | `U01`–`U06` | `U01` Workspace & protocol unpack · `U02` Phase 1 custody migration · `U03` Canonical `7,457` export & `34/34` `harmonise_audit.json` · `U04` `.venv` (`8.4.216`), `DEV-0001`, `12/12` `pytest` & `9/9` requests · `U05` `6.014 GB` Kaggle zip (`caf2f463...`) & Git guard · `U06` `v2.0.0` Master OS, 42-Step Blueprint, registries, validator & GitHub remote | — | **`COMPLETED`** |
| **`S02`** | Wks 1–2 Set-up (Search) | `U07`–`U10` | `U07` PRISMA search protocol (`Query-U1..U4`, `COMPLETED`) · `U08` Multi-DB search, snowball `SEED-01..16` & deduplicate `papers.csv` · `U09` Two-stage screening (`screening.csv`) & `>=25` extraction cards · `U10` Falsifiable `UGAP01..06` matrix (`Rule 5`) & `GS-LoRA` COCO-detection spec (`DEC-U09`) | — | `IN PROGRESS (U07 DONE)` |
| **`S03`** | Wks 1–2 Set-up (Smoke) | `U11`–`U13` | `U11` Private Kaggle dataset upload, symlink bridge & Linux/T4 `pytest` · `U12` `2`-epoch `1280px` real-OPG T4 smoke (`amp` benchmark) & lock `DEC-U01..U03` · `U13` **`GATE0` Supervisor Class-Map, Literature & Smoke Sign-Off** | **`GATE0`** | `NOT STARTED` |
| **`S04`** | Wk 3 Pilot & Gate 1 | `U14`–`U17` | `U14` Seed `0` `original` + `6` site golds (`site-A..F`) · `U15` `StyleBank` calibration strictly on `Site A val` (`214` OPGs, `Rule 2`, `DEC-U06`) · `U16` Zero-training `6`-site `probe_style` (`H1` & `H3a` evaluation) · `U17` **`GATE1` (`H3a: 4/6 sites` Go/Kill/Reframe + `gate1_config_freeze.json`, `Rule 1`)** | **`GATE1`** | `NOT STARTED` |
| **`S05`** | Wk 4 Main Study (Seed 0) | `U18`–`U20` | `U18` Seed `0` class (`HC05`, `HC01` `negative`) & sample (`10%`) golds · `U19` Seed `0` full `134`-row unlearn + `MIA` + `KL` + `relearn` + `summarise.py` · `U20` Conditional Seed `0` `H4` (`proj_head: true` Pareto), `H5` & `Suppress` diagnostic (`DEC-U08`) | — | `NOT STARTED` |
| **`S06`** | Wks 5–7 Main Study (3 Seeds) | `U21`–`U24` | `U21` `Seed 1` `10` base/gold models (Anik) · `U22` `Seed 2` `10` base/gold models (Shabah) + `30/30` cross-seed `SHA-256` check · `U23` `Seeds 1 & 2` unlearning (`268` rows -> `402` 3-seed ledger) & unmodified `summarise.py` (`Rule 4`) · `U24` **`GATE2` (`H1–H3: framing` Supervisor Sign-Off & `DEC-U10..U12` Lock)** | **`GATE2`** | `NOT STARTED` |
| **`S07`** | Wk 8 Generality (`GS-LoRA`) | `U25`–`U26` | `U25` Implement `odunlearn/odunlearn/unlearn/gslora.py` & `test_gslora.py` (`>=16` CPU tests) · `U26` Execute `3`-seed OPG `GS-LoRA` (`27` rows -> `429` combined) & sync `opg_with_gslora/` | — | `NOT STARTED` |
| **`S08`** | Wks 8–9 Generality (`v8s`, `VOC`, `LiRA`) | `U27`–`U30` | `U27` `YOLOv8s` layer check & `3`-seed base/gold trainings (`DEC-U10`) · `U28` `3`-seed `YOLOv8s` zero-retuning unlearning & `opg_yolov8s/` · `U29` `5`-class `PASCAL VOC` + `3` sites (`voc_manifest_audit.json`) & `3`-seed benchmark (`DEC-U11`) · `U30` Optional `1 site + 1 class` shadow `LiRA` (`DEC-U13`) & **`GATE3` Assessment** | **`GATE3`** | `NOT STARTED` |
| **`S09`** | Wk 10 Write-up (Stats & Figs) | `U31`–`U34` | `U31` `GroupID` `paired_gap_ci` (`B=1,000`) + `N=9` `Friedman + Nemenyi` (`run_friedman_nemenyi.py`) · `U32` Automated `TAB-U01..U07` (`.csv/.md/.tex`, incl. `DP1..DP5` `TAB-U02`) · `U33` Qualitative radiograph error audit (`ERR-U1..U6`, `CC-BY-4.0`) · `U34` Vector `FIG-U01..U08.svg` & `figure_license_audit.json` | — | `NOT STARTED` |
| **`S10`** | Wk 10 Pre-Writing Sign-Off | `U35`–`U36` | `U35` One-command `reproduce_tables_and_figures.{ps1,sh}` (`0`-diff `R4` check) · `U36` **`GATE4` Supervisor Hypothesis-Table Pre-Writing Sign-Off (`Protocol p. 11`) & `DEC-U14` Lock** | **`GATE4`** | `NOT STARTED` |
| **`S11`** | Wks 11–12 Write-up & Review | `U37`–`U40` | `U37` Draft Title, Abstract, `§1` (`3` pillars) & `§2` (`TAB-U01`) · `U38` Draft `§3` `EAU` (`DP1..DP5` `TAB-U02`) & `§4` Setup · `U39` Draft `§5` Results, `§6` Discussion/Limitations & Supplement · `U40` `claim_traceability.csv`, `audit_manuscript_numbers.py` (`0` diffs), `CLAIM-2024`, ML Repro & Cover Letter | — | `NOT STARTED` |
| **`S12`** | Wk 12 Vault & Submission | `U41`–`U42` | `U41` Tier-3 Off-Git Rebuttal Vault (`Rule 3`, restore check) & `CRediT` lock (`DEC-U15`) · `U42` **`GATE5` Final Supervisor Approval, Tag `v1.0.0-q1-submission` & Journal Submission** | **`GATE5`** | `NOT STARTED` |

---

<a id="appendix-d"></a>
# Appendix D. Technical, clinical, and unlearning glossary

- **Anchor Voter (`voting_mask`):** Any spatial grid location $m \in \{1,\dots,A\}$ whose anchor center lies inside a ground-truth forget box **or** whose frozen-teacher decoded box overlaps a ground-truth forget box with $\text{IoU} \ge 0.30$ (`heads.py:111-126`, `DP3`).
- **Channel-Space `RetainProjector`:** First-order gradient projection memory (`GPM`) approximation accumulating symmetric input-channel activation covariance $C_l = \sum X_l^\top X_l$ via `torch.linalg.eigh` across `proj_batches = 16` retain batches (`from_layer = 11`, `energy = 0.95`) and projecting convolution gradients orthogonal to $U_l$ (`unlearn/projection.py`).
- **Distribution Focal Loss (`DFL`):** Discrete probability distribution over `reg_max = 16` bin offsets per box side (`64` logits per anchor) introduced in Generalized Focal Loss and used by `YOLO11s`/`YOLOv8s` (`cv2` head branch).
- **Gold Retrained Oracle ($f_{\theta_{\text{gold}}}$):** Exact counterfactual detector trained from scratch from identical pretrained initialization $\theta_{\text{init}}$ and random seed on the request-specific retain supervision (`gold_train`, `gold_val` excluding site $S$ validation on site requests; `class_gold_mode: negative` on class requests).
- **Gold-Calibrated Membership Attack (`gold_cal`):** Single-reference likelihood-ratio analogue scoring each candidate image by $s_{\text{cal}}(x) = \ell(\theta_{\text{gold}}, x) - \ell(\theta_U, x)$ (`mia.py:22-23`), isolating memorisation relative to a model that never trained on $\mathcal{D}_f$.
- **`GroupID`:** Patient-level or perceptual-duplicate cluster identifier (`7,451` unique groups across `7,457` OPGs) preserved unchanged from Phase 1 `SPLIT0001`–`SPLIT0006` and used as the resampling unit in `bootstrap_ci` and `paired_gap_ci`.
- **`Lethe` Regime:** Empirical regime in multi-client/multi-site medical unlearning (`arXiv:2608.01094`, `Protocol PDF p. 2`) where cross-site anatomical generalisation renders `|F_orig - F_gold|` indistinguishable in task `mAP@50`, shifting audit weight to membership inference (`MIA`).
- **Orthopantomogram (`OPG`):** Wide-field panoramic dental X-ray radiograph imaging the entire maxillary and mandibular dentition, alveolar bone, temporomandibular joints, and maxillary sinuses in a single 2D projection.
- **Partial-Label Loss Masking (`_MaskedBCE`):** Dynamic multiplication of per-anchor binary cross-entropy loss by binary site-capability vector $m(s_i) \in \{0, 1\}^5$ (`masking.py`), preventing unannotated shared classes on partial-label sites from generating false-negative background gradients.
- **Streisand Over-Forgetting:** Pathological approximate unlearning behavior where a method suppresses predictions on $\mathcal{D}_f$ *below* the generalisation baseline of $f_{\theta_{\text{gold}}}$ ($\text{d}F \ll 0$, $A_{\text{goldcal}} \ll 0.50$), making the unlearning intervention itself statistically detectable (`Protocol PDF p. 6`).

---

<a id="appendix-e"></a>
# Appendix E. Acronyms and mathematical notation reference

| Acronym / Symbol | Definition |
| :--- | :--- |
| `AABB` / `OBB` | Axis-Aligned Bounding Box / Oriented Bounding Box (`DS0005` converted `OBB -> AABB` in Phase 1) |
| `AMP` / `FP32` | Automatic Mixed Precision / 32-bit Floating Point (`DEC-U02` benchmarked in `STEP-U12`) |
| `AP@50`, `mAP@50:95` | Average Precision at $\text{IoU} = 0.50$; mean AP across $10$ thresholds $\text{IoU} \in \{0.50, 0.55, \dots, 0.95\}$ |
| `CD` | Demšar (2006) Nemenyi post-hoc Critical Difference $\text{CD}_\alpha = q_{\alpha, k}\sqrt{k(k+1)/(6N)}$ |
| `CLAIM-2024` | 2024 Checklist for Artificial Intelligence in Medical Imaging |
| `EAU` | Entanglement-Aware Unlearning for Dense Detectors (`unlearn/methods.py:m_eau`) |
| `F, N, R, TF` | Site/Sample endpoints (`mAP@50` on `forget` train, `nonmember`, `test_retain`, and `test_forget`) |
| `Fc, Fr` | Class endpoints (`test_forget/forget_cls` `AP@50` and co-occurring `forget/retain_cls` `mAP@50`) |
| `dM` (`dF, dN, dR, dFc, dFr, dA`) | Signed gap $M(\theta_U, s, r) - M(\theta_{\text{gold}}, s, r)$ (`ideal = 0.0`) |
| `A`, `A_goldcal`, `tpr@1%`, `tpr@5%` | Uncalibrated MIA AUC, gold-calibrated MIA AUC (`ideal = 0.50`), and TPR at `1%` / `5%` FPR |
| `KL_forget` | Mean per-anchor Bernoulli KL divergence $\text{KL}(p_{\text{gold}} \,\|\, p_{\text{model}})$ over `div_batches = 50` on `forget` |
| `d_relearn` | `relearn[-1](method) - relearn[-1](gold)` after `3` fine-tuning epochs at `1e-4` on `forget` (`ideal <= 0.0`) |
| `GS-LoRA` | Group-Sparse Low-Rank Adaptation for Machine Unlearning (`Zhao et al., CVPR 2024`, `unlearn/gslora.py`) |
| `LiRA` | Likelihood Ratio Attack (`Carlini et al., IEEE S&P 2022`) |

---

<a id="appendix-f"></a>
# Appendix F. Upstream source coverage ledger and planning self-review

## F.1 Page-by-page coverage audit of `Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf` (`pp. 1–11`)

| Protocol PDF page & section | Upstream requirement (`@Faiza Feroz`, `2026-11-23`) | Governing `OS` section & `Blueprint` step(s) | Coverage status |
| :--- | :--- | :--- | :---: |
| **p. 1** — *Purpose, RQ1–RQ5, Prior work* | `6` OPG cohorts, `0` new annotation, gold-distance evaluation, `RQ1`–`RQ5`, read `GS-LoRA` (CVPR'24 COCO det), `UOD-Bench` (CVPR'26), `DELETE` (CVPR'25), `SCU` (AAAI'26), `Lethe` (`2608.01094`) + systematic search first. | `§1.2` (`PF01`–`04`), `§1.4`, `§3.1`–`3.5` · `STEP-U07`–`U10` | `100% COVERED` |
| **p. 2** — *Pre-registered hypotheses (`H1`–`H5`)* | Exact `6` decision rules (`H1, H2, H3a, H3, H4, H5`) + exact *"If it fails"* interpretations (`Lethe` regime, drop entanglement claim, kill style target before H3, benchmark + negative result, report fragility, flag defect). | `§7.4`, `§14.3` (`Playbooks A`–`C`) · `STEP-U16`–`U17`, `U20`, `U23`–`U24` | `100% COVERED` |
| **p. 3** — *Run H3a first; Pooled multi-site data* | Run `H3a` first (`0` training); pool `HC01`–`HC05` (`classes.csv` `c3f91dfc...` ↔ `harmonise_opg.yaml`); partial-label BCE mask + eval drop; disclose `HC01` lesion (`A,F`) vs tooth (`B,C,E`) heterogeneity; reuse `SPLIT0001..06` unchanged (`external` unused by default). | `§4.1`–`4.6` · `STEP-U03`, `STEP-U16`–`U17`, `STEP-U38` | `100% COVERED` |
| **p. 4** — *Unlearning requests, class gold, motivation* | `9` requests x `3` seeds (`Site S x6` excluding site `S` val; `HC05` vs `HC01` contrast; `Sample 10%` stratified `GroupID`s); `class_gold_mode: negative` vs `ignore` disclosure; `3` reviewer motivations (`DENTEX` license, consent, `Site F` `5.37%` corrective). | `§1.3`, `§4.4`, `§5.3`, `§10.2` · `STEP-U04`, `U14`, `U18`, `U37` | `100% COVERED` |
| **pp. 5–6** — *Methods (`EAU`), Baselines & Ablations* | `5` passes over forget, `batch 8`, `AdamW 1e-4`, frozen BN; `EAU` `C1`–`C4`; `8` baselines + `5` ablations + `GS-LoRA` YOLO adapter task for Shabah; over-forgetting as wrong as under-forgetting. | `§6.1`–`6.6` · `STEP-U19`, `U23`, `U25`–`U26` | `100% COVERED` |
| **p. 7** — *Evaluation, MIA, Relearning, Statistics* | Endpoints (`dF..seconds`), greedy matcher (`IoU 0.50:0.95`, `conf 0.001`, `NMS 0.7`, `max 300`), `uncal` & `gold_cal` MIA (`AUC, tpr@1%, tpr@5%`), optional `8–16` shadow `LiRA` on **`1` site + `1` class only**, `3`-ep relearning vs gold, `GroupID` `paired_gap_ci` (`1000`), **`N=9` `Friedman + Nemenyi` (no per-cell $t$-tests)**. | `§7.1`–`7.5`, `§8.3` · `STEP-U19`, `U23`, `U30`, `U31` | `100% COVERED` |
| **pp. 8–9** — *Pipeline `odunlearn`, How to run, Compute budget* | `ultralytics==8.4.216` (`8.3.253` checkpoints not reused); `6` CLI steps; `10` models/seed (`45–90` T4 hrs at `1280px` vs `640px` — *"Decide this before starting, not halfway"*). | `§1.6` (`DEC-U01`), `§5.2`, `§13.1`–`13.3` · `STEP-U04`, `U11`–`U13` | `100% COVERED` |
| **pp. 9–10** — *Smoke-test `5` fixes, `H4`/`H3a` early warnings, Limitations* | State all `5` fixes (`DP1`–`DP5`) in paper (`TAB-U02`); if `H4` rebounds on real data, test `proj_head: true` / feature forget; calibrate `StyleBank` on `Site A val` only before Gate 1; disclose `4` code limitations. | `§6.3`, `§7.3`, `§10.2`–`10.3` · `STEP-U15`, `U20`, `U32`, `U39` | `100% COVERED` |
| **p. 11** — *12-week 5-phase plan, 2 Gates, Roles, 5 Rules* | `Set-up`, `Pilot -> Gate 1`, `Main study -> Gate 2`, `Generality`, `Write-up`; Gate 1/2 branching rules; Anik vs Shabah vs Supervisors (`sign off class map & both gates; review hypothesis table before writing starts`); `Rules 1–5`. | `§1.5`, `§11.2`, `§12.1`, `§14.1`, `Appendix C` · `STEP-U01`–`U42` | `100% COVERED` |

---

## F.2 Module-by-module source alignment audit (`odunlearn/`)

All `16` core Python/YAML files in `E:\OPG_Unlearning\odunlearn\` (`32` total files unpacked from `odunlearn_original_snapshot.zip`: `data.py`, `loaders.py`, `masking.py`, `heads.py`, `train.py`, `style.py`, `evaluate.py`, `mia.py`, `relearn.py`, `runner.py`, `stats.py`, `unlearn/methods.py`, `unlearn/projection.py`, `scripts/run_study.py`, `scripts/summarise.py`, `configs/study_opg.yaml`) were inspected line-by-line during `v2.0.0` authoring:
- **Zero fictional CLI modules or filenames remain:** Every command invokes `odunlearn/scripts/run_study.py` and `odunlearn/scripts/summarise.py` (`results_flat.csv, endpoints.csv, hypotheses.json`).
- **Zero unauthorized scope creep:** No unrequested experiments outside Ms Faiza Feroz's 11-page Protocol PDF exist in any chapter or step; all future experimental steps (`STEP-U08`–`STEP-U42`) remain strictly `NOT STARTED` awaiting human step-by-step execution.
