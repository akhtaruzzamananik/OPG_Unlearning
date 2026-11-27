# PRISMA-2020 Systematic Detector & Medical Unlearning Search Protocol (`STEP-U07`)

| Field | Value |
| :--- | :--- |
| **Document** | [`02_Literature/unlearning_systematic_search/search_protocol.md`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/search_protocol.md) (`Template TU04`) |
| **Project** | Entanglement-Aware Unlearning for Dense Detectors (`EAU`) |
| **Stage / Step / Gate** | Stage `S02` · `STEP-U07` · Feeds `GATE0` (`STEP-U13`) & `Rule 5` |
| **Version / Date** | `v1.0.0` / `2026-11-27` |
| **Protocol Status** | **FROZEN PRE-SEARCH PROTOCOL — Awaiting human sign-off (`Mahajub Al Shabah` & `Akhtaruzzaman Anik`) before executing `STEP-U08` database queries (`0` searches executed in `STEP-U07`)** |
| **Primary Owner** | **Mahajub Al Shabah** (`232-15-900`, Literature & Methods Lead — Reviewer 1) |
| **Co-Reviewer** | **Akhtaruzzaman Anik** (`232-15-252`, Data Custody & Reproducibility Lead — Reviewer 2 / Tie-Breaker) |
| **Supervisors** | **Ms Faiza Feroz** (Principal Supervisor & Protocol Author) & **Israt Jahan** (Co-Supervisor), Dept. of CSE, DIU |
| **Governing Authorities** | [`00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf) (`pp. 1, 11`), [`EAU_RESEARCH_OPERATING_SYSTEM.md`](file:///E:/OPG_Unlearning/EAU_RESEARCH_OPERATING_SYSTEM.md) (`§1.2 PF03`, `§1.5 Rule 5`, `§3.1`–`§3.5`, `§14.4 TU04`), [`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md) (`STEP-U07`) |

> **Pre-registration & Gate Notice:** Per `OS §1.5` (**Rule 5**: *"No novelty claim ('first') until the systematic search in weeks 1-2 is written up"*) and `OS §14.1`, all scientific gates (`GATE0`–`GATE5`) remain **`NOT ASSESSED`**. Freezing this search protocol *prior* to executing `STEP-U08` queries guarantees transparent PRISMA-2020 eligibility rules and prevents post-hoc cherry-picking of competing detector or medical unlearning papers.

---

## 1. Purpose, Research Questions, and Falsifiable Gap Propositions (`UGAP01`–`UGAP06`)

This systematic review investigates the intersection of **machine unlearning**, **dense 2D/3D object detection**, **multi-institutional medical imaging**, and **empirical unlearning auditing (calibrated membership inference & adversarial relearning)** to establish an auditable, falsifiable literature foundation for `RQ1`–`RQ5` (`Protocol PDF p. 1`) and Manuscript `§2` (`TAB-U01`).

Per `OS §3.4`, the six candidate methodological gaps (`UGAP01`–`UGAP06`) are **falsifiable hypotheses to test—not assumed facts**. Searches and screening must actively retrieve **both supporting and contradicting** prior work—especially existing object-detection unlearning frameworks (`GS-LoRA` CVPR 2024 on COCO detection; `UOD-Bench` CVPR 2026 open-vocabulary detector unlearning), decoupled distillation methods (`DELETE` CVPR 2025), subspace/concept unlearners (`SCU` AAAI 2026), and federated medical unlearning benchmarks (`Lethe`, `arXiv:2608.01094`):

| Gap ID | Falsifiable Literature Proposition to Challenge in `STEP-U09`–`U10` | Target Adjudication Labels (`STEP-U10`) |
| :---: | :--- | :--- |
| **`UGAP01`** | Whether prior object-detection unlearning methods (`GS-LoRA`, `UOD-Bench`, regional unlearners) decouple **voting anchors (`center ∪ IoU >= 0.30`)** while preserving retained **DFL box distributions** on co-occurring objects inside the same image (`Fr`). | `supported-within-search` / `narrowed` / `refuted` |
| **`UGAP02`** | Whether prior distillation unlearners (`SCRUB`, `DELETE`) resolve **rank-based `AP` tail vanishing gradients** (`conf = 0.001`) in anchor-free dense detectors (`DP1` region-balanced weighting + `DP2` logit-space `SmoothL1`). | `supported-within-search` / `narrowed` / `refuted` |
| **`UGAP03`** | Whether any prior detector or clinical unlearning study pools heterogeneous multi-hospital cohorts under **partial-label loss masking (`_MaskedBCE`)** with unannotated-class retain distillation (`DP5`). | `supported-within-search` / `narrowed` / `refuted` |
| **`UGAP04`** | Whether prior site/client unlearning studies test zero-training **style-marginalised teachers (`H3a`)** or document that **post-unlearning BatchNorm recalibration resurrects forgotten classes (`DP4`)**. | `supported-within-search` / `narrowed` / `refuted` |
| **`UGAP05`** | How many detector/class unlearning papers rely on raw `AP_forget -> 0` without testing **superficial head suppression (`suppress`, `bias = -50`)**, output `KL_forget`, low-FPR gold-calibrated `MIA` (`TPR@1%`), and `3`-epoch relearning relative to gold (`d_relearn`). | `supported-within-search` / `narrowed` / `refuted` |
| **`UGAP06`** | Whether existing empirical benchmarks evaluate `site`, `class`, and `sample` removal jointly against **multi-seed exact retrained gold oracles** across multiple clinical cohorts, architectures (`YOLO11s` & `YOLOv8s`), and natural scenes (`PASCAL VOC`) with non-parametric `Friedman + Nemenyi` testing. | `supported-within-search` / `narrowed` / `refuted` |

---

## 2. Information Sources, Temporal Window, and Access Policy

### 2.1 Primary Databases and Snowballing Channels

| Source ID | Database / Channel | Primary Coverage Role | Temporal Window | Access & Custody Policy |
| :---: | :--- | :--- | :--- | :--- |
| `DB-01` | **Scopus** | Peer-reviewed computer vision, ML, security, and medical imaging journals & proceedings | `2019-01-01` to `2026` search cutoff | Institutional access (DIU library); log exact access date & limitations if unavailable |
| `DB-02` | **IEEE Xplore & CVF Open Access** | `CVPR`, `ICCV`, `ECCV`, `IEEE TMI`, `IEEE JBHI`, `IEEE S&P` (`GS-LoRA`, `UOD-Bench`, `DELETE`, `LiRA`, `SISA`) | `2019-01-01` to `2026` search cutoff | CVF Open Access open; IEEE Xplore index open + DIU subscription for full text |
| `DB-03` | **PubMed / MEDLINE (incl. PMC)** | Clinical radiology, dental/OPG, CT/MRI, histopathology, and federated hospital unlearning | `2019-01-01` to `2026` search cutoff | Open search + open-access PMC full texts |
| `DB-04` | **arXiv (`cs.CV`, `cs.LG`, `cs.CR`, `eess.IV`)** | Rapid `2025–2026` detector/medical unlearning preprints & accepted camera-ready papers (essential for `Lethe` `arXiv:2608.01094`, `UOD-Bench`, `SCU`) | `2019-01-01` to `2026` search cutoff | Open access; always link arXiv preprints to published proceedings/journals under one canonical `UPAPxxxx` record |
| `DB-05` | **Bidirectional Citation Snowballing** (Semantic Scholar / Google Scholar) | Backward references & forward citations seeded from `SEED-01`–`SEED-16` | Unbounded for foundational methods (`SEED-14` `2015/2018`, `SEED-16` `2006`) + `2019–2026` for unlearning | Record exact snowball seed `PaperID` in `QuerySource` (`e.g. Snowball-SEED01`) |

### 2.2 Lawful Access & Pre-2019 Anchor Rules
1. **Primary Date Window:** `2019-01-01` through the exact UTC date logged in `search_log.md` (`STEP-U08`), capturing the entire modern deep-network machine unlearning era.
2. **Pre-2019 Methodological Anchors Exception:** Foundational non-unlearning papers instantiated directly in our pipeline (`Ioffe & Szegedy 2015` BatchNorm, `Li et al. 2018` `AdaBN`, `Demšar 2006` Friedman/Nemenyi) enter via the mandatory `SEED-01`–`SEED-16` anchor list (`INC-METH`) and are flagged transparently as methodological anchors rather than post-2019 unlearning hits.
3. **Zero Paywall Bypass & Zero Unread Extraction:** Never bypass institutional paywalls or summarize full-text equations from an abstract alone. Any inaccessible paper is coded `EXC-NO-FULLTEXT` in `screening.csv` and disclosed as a coverage limitation in `search_log.md`. Full-text PDFs downloaded lawfully reside strictly in off-Git `02_Literature/unlearning_systematic_search/papers/` (`*.pdf` gitignored).

---

## 3. Exact Database-Adapted Search Queries (`Query-U1`–`Query-U4`)

Every query pairs a **machine-unlearning concept block** with a **targeted vision/medical/mechanism block** so that `SEED-01`–`SEED-05` (`GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, `Lethe`) are retrieved with high recall while excluding thousands of irrelevant LLM token-erasure or text-to-image diffusion prompt-erasure papers.

---

### 3.1 `Query-U1` — Object Detection & Dense Spatial Unlearning *(Targets `GS-LoRA` COCO Detection, `UOD-Bench`, `UGAP01`, `UGAP02`)*

**Canonical Boolean String:**
```text
("machine unlearning" OR "selective forgetting" OR "class unlearning" OR "concept erasure" OR "data removal" OR "regional unlearning" OR "object unlearning")
AND
("object detection" OR "dense prediction" OR "YOLO" OR "Faster R-CNN" OR "DETR" OR "bounding box" OR "open-vocabulary detection" OR "instance segmentation")
```

**Scopus (`TITLE-ABS-KEY`):**
```text
TITLE-ABS-KEY(("machine unlearning" OR "selective forgetting" OR "class unlearning" OR "concept erasure" OR "data removal" OR "regional unlearning" OR "object unlearning") AND ("object detection" OR "dense prediction" OR "YOLO" OR "Faster R-CNN" OR "DETR" OR "bounding box" OR "open-vocabulary detection" OR "instance segmentation")) AND PUBYEAR > 2018 AND (LIMIT-TO(LANGUAGE, "English"))
```

**IEEE Xplore (Command Search):**
```text
("All Metadata":"machine unlearning" OR "All Metadata":"selective forgetting" OR "All Metadata":"class unlearning" OR "All Metadata":"concept erasure" OR "All Metadata":"regional unlearning") AND ("All Metadata":"object detection" OR "All Metadata":"dense prediction" OR "All Metadata":"YOLO" OR "All Metadata":"Faster R-CNN" OR "All Metadata":"DETR" OR "All Metadata":"bounding box" OR "All Metadata":"open-vocabulary detection")
```
*(Filter: Year `2019–2026`, Conferences & Journals)*

**PubMed (`[Title/Abstract]`):**
```text
("machine unlearning"[Title/Abstract] OR "selective forgetting"[Title/Abstract] OR "class unlearning"[Title/Abstract] OR "data removal"[Title/Abstract]) AND ("object detection"[Title/Abstract] OR "YOLO"[Title/Abstract] OR "bounding box"[Title/Abstract] OR "instance segmentation"[Title/Abstract]) AND ("2019/01/01"[PDAT] : "2026/12/31"[PDAT])
```

**arXiv (`cs.CV`, `cs.LG`, `cs.CR`, `eess.IV`):**
```text
(cat:cs.CV OR cat:cs.LG OR cat:cs.CR OR cat:eess.IV) AND (ti:"unlearning" OR abs:"machine unlearning" OR abs:"selective forgetting" OR abs:"class unlearning" OR abs:"object unlearning") AND (ti:"detection" OR ti:"detector" OR abs:"object detection" OR abs:"YOLO" OR abs:"Faster R-CNN" OR abs:"DETR" OR abs:"bounding box" OR abs:"open-vocabulary")
```

---

### 3.2 `Query-U2` — Medical Imaging & Multi-Hospital / Federated Cohort Unlearning *(Targets `Lethe`, `SEED-15`, `UGAP03`, `UGAP04`)*

**Canonical Boolean String:**
```text
("machine unlearning" OR "federated unlearning" OR "client unlearning" OR "hospital unlearning" OR "cohort removal" OR "site unlearning")
AND
("medical imaging" OR "medical image" OR "radiograph" OR "X-ray" OR "panoramic" OR "orthopantomogram" OR "dental" OR "CT" OR "MRI" OR "histopathology" OR "pathology")
```

**Scopus (`TITLE-ABS-KEY`):**
```text
TITLE-ABS-KEY(("machine unlearning" OR "federated unlearning" OR "client unlearning" OR "hospital unlearning" OR "cohort removal" OR "site unlearning") AND ("medical imaging" OR "medical image" OR "radiograph" OR "X-ray" OR "panoramic" OR "orthopantomogram" OR "dental" OR "CT" OR "MRI" OR "histopathology" OR "pathology")) AND PUBYEAR > 2018 AND (LIMIT-TO(LANGUAGE, "English"))
```

**IEEE Xplore (Command Search):**
```text
("All Metadata":"machine unlearning" OR "All Metadata":"federated unlearning" OR "All Metadata":"client unlearning" OR "All Metadata":"cohort removal") AND ("All Metadata":"medical imaging" OR "All Metadata":"medical image" OR "All Metadata":"radiograph" OR "All Metadata":"X-ray" OR "All Metadata":"dental" OR "All Metadata":"CT" OR "All Metadata":"MRI" OR "All Metadata":"histopathology")
```
*(Filter: Year `2019–2026`)*

**PubMed (`[Title/Abstract]` / MeSH):**
```text
("machine unlearning"[Title/Abstract] OR "federated unlearning"[Title/Abstract] OR "client unlearning"[Title/Abstract] OR "selective forgetting"[Title/Abstract]) AND ("medical imaging"[Title/Abstract] OR "radiograph*"[Title/Abstract] OR "X-ray"[Title/Abstract] OR "dental"[Title/Abstract] OR "panoramic"[Title/Abstract] OR "computed tomography"[Title/Abstract] OR "MRI"[Title/Abstract] OR "histopathology"[Title/Abstract] OR "Diagnostic Imaging"[MeSH Terms]) AND ("2019/01/01"[PDAT] : "2026/12/31"[PDAT])
```

**arXiv (`cs.CV`, `cs.LG`, `cs.CR`, `eess.IV`):**
```text
(cat:cs.CV OR cat:cs.LG OR cat:cs.CR OR cat:eess.IV) AND (abs:"machine unlearning" OR abs:"federated unlearning" OR abs:"client unlearning" OR ti:"unlearning") AND (abs:"medical" OR abs:"radiograph" OR abs:"X-ray" OR abs:"dental" OR abs:"hospital" OR abs:"clinical" OR abs:"CT" OR abs:"MRI" OR abs:"histopathology")
```

---

### 3.3 `Query-U3` — Adapter (`GS-LoRA`), Decoupled Distillation (`DELETE`), Subspace (`SCU`/`GPM`), & BatchNorm Unlearning *(Targets `SEED-01`, `SEED-03`, `SEED-04`, `SEED-06`, `SEED-07`, `SEED-11`, `UGAP02`, `UGAP04`)*

**Canonical Boolean String:**
```text
("machine unlearning" OR "class unlearning" OR "concept unlearning")
AND
("LoRA" OR "low-rank adaptation" OR "group sparse" OR "decoupled distillation" OR "logit distillation" OR "gradient projection" OR "orthogonal subspace" OR "weight saliency" OR "BatchNorm" OR "batch normalization" OR "domain shift")
AND
("image" OR "vision" OR "visual" OR "detection" OR "classification" OR "convolutional" OR "CNN" OR "ViT")
```

**Scopus (`TITLE-ABS-KEY`):**
```text
TITLE-ABS-KEY(("machine unlearning" OR "class unlearning" OR "concept unlearning") AND ("LoRA" OR "low-rank adaptation" OR "group sparse" OR "decoupled distillation" OR "logit distillation" OR "gradient projection" OR "orthogonal subspace" OR "weight saliency" OR "BatchNorm" OR "batch normalization" OR "domain shift") AND ("image" OR "vision" OR "visual" OR "detection" OR "classification" OR "CNN" OR "ViT")) AND PUBYEAR > 2018 AND (LIMIT-TO(LANGUAGE, "English"))
```

**IEEE Xplore (Command Search):**
```text
("All Metadata":"machine unlearning" OR "All Metadata":"class unlearning" OR "All Metadata":"concept unlearning") AND ("All Metadata":"LoRA" OR "All Metadata":"group sparse" OR "All Metadata":"decoupled distillation" OR "All Metadata":"gradient projection" OR "All Metadata":"orthogonal subspace" OR "All Metadata":"weight saliency" OR "All Metadata":"BatchNorm") AND ("All Metadata":"image" OR "All Metadata":"vision" OR "All Metadata":"detection" OR "All Metadata":"classification")
```

**PubMed (`[Title/Abstract]`):**
```text
("machine unlearning"[Title/Abstract] OR "class unlearning"[Title/Abstract]) AND ("LoRA"[Title/Abstract] OR "distillation"[Title/Abstract] OR "gradient projection"[Title/Abstract] OR "saliency"[Title/Abstract] OR "batch normalization"[Title/Abstract] OR "domain shift"[Title/Abstract]) AND ("2019/01/01"[PDAT] : "2026/12/31"[PDAT])
```

**arXiv (`cs.CV`, `cs.LG`, `cs.CR`):**
```text
(cat:cs.CV OR cat:cs.LG OR cat:cs.CR) AND (abs:"machine unlearning" OR abs:"class unlearning" OR abs:"concept unlearning") AND (abs:"LoRA" OR abs:"group-sparse" OR abs:"group sparse" OR abs:"decoupled" OR abs:"gradient projection" OR abs:"orthogonal subspace" OR abs:"saliency" OR abs:"BatchNorm") AND (abs:"image" OR abs:"vision" OR abs:"detection" OR abs:"CIFAR" OR abs:"ImageNet" OR abs:"COCO")
```

---

### 3.4 `Query-U4` — Unlearning Auditing, Calibrated `MIA` (`LiRA`), & Adversarial Relearning Durability *(Targets `SEED-05`, `SEED-12`, `SEED-13`, `UGAP05`, `H4`)*

**Canonical Boolean String:**
```text
("machine unlearning" OR "selective forgetting")
AND
("relearning" OR "fine-tuning attack" OR "jogging" OR "LiRA" OR "likelihood ratio attack" OR "calibrated membership inference" OR "Streisand" OR "over-unlearning" OR "superficial forgetting")
```

**Scopus (`TITLE-ABS-KEY`):**
```text
TITLE-ABS-KEY(("machine unlearning" OR "selective forgetting") AND ("relearning" OR "fine-tuning attack" OR "jogging" OR "LiRA" OR "likelihood ratio attack" OR "calibrated membership inference" OR "Streisand" OR "over-unlearning" OR "superficial forgetting")) AND PUBYEAR > 2018 AND (LIMIT-TO(LANGUAGE, "English"))
```

**IEEE Xplore (Command Search):**
```text
("All Metadata":"machine unlearning" OR "All Metadata":"selective forgetting") AND ("All Metadata":"relearning" OR "All Metadata":"fine-tuning attack" OR "All Metadata":"LiRA" OR "All Metadata":"likelihood ratio attack" OR "All Metadata":"calibrated membership inference" OR "All Metadata":"Streisand")
```

**PubMed (`[Title/Abstract]`):**
```text
("machine unlearning"[Title/Abstract] OR "selective forgetting"[Title/Abstract]) AND ("relearning"[Title/Abstract] OR "membership inference"[Title/Abstract] OR "privacy audit"[Title/Abstract] OR "forgetting durability"[Title/Abstract]) AND ("2019/01/01"[PDAT] : "2026/12/31"[PDAT])
```

**arXiv (`cs.CV`, `cs.LG`, `cs.CR`):**
```text
(cat:cs.CV OR cat:cs.LG OR cat:cs.CR) AND (abs:"machine unlearning" OR abs:"selective forgetting") AND (abs:"relearning" OR abs:"fine-tuning attack" OR abs:"LiRA" OR abs:"likelihood ratio" OR abs:"calibrated membership inference" OR abs:"Streisand" OR abs:"over-unlearning")
```

---

## 4. Mandatory `16`-Paper Seed Recall Verification Checklist (`SEED-01`–`SEED-16`)

In `STEP-U08`, `papers.csv` **must** achieve `16/16` recall on this checklist. The five works explicitly named by Ms Faiza Feroz on `Protocol PDF p. 1` (`SEED-01`–`SEED-05`) are **Tier-1 Mandatory Reads** prior to locking `DEC-U09` (`STEP-U10`):

| Seed ID | Priority | Citation Anchor | Venue / Identifier | Expected Query Recall | Required Technical Extraction (`STEP-U09`–`U10`) |
| :---: | :---: | :--- | :--- | :---: | :--- |
| **`SEED-01`** | **Protocol #1** | **Zhao et al. (2024)** — *GS-LoRA: Group-Sparse LoRA for Machine Unlearning* | **CVPR 2024** | `Query-U1`, `Query-U3` | Exact group-lasso loss, rank $r$/$\alpha$, and **published COCO object-detection class-forgetting adapter placement** (`DEC-U09`, `unlearn/gslora.py`). |
| **`SEED-02`** | **Protocol #2** | ***UOD-Bench* (2026)** — *Open-Vocabulary / Object Detector Unlearning Benchmark* | **CVPR 2026** | `Query-U1` | Detector architectures, task/benchmark taxonomy, co-occurrence metrics, and whether partial-label multi-site or BN entanglement is tested. |
| **`SEED-03`** | **Protocol #3** | ***DELETE* (2025)** — *Decoupled Logit Distillation for Class Unlearning* | **CVPR 2025** | `Query-U3` | Classifier logit decoupling vs `EAU` anchor-grid voting mask (`IoU >= 0.30`), logit `SmoothL1`, and retained DFL KL (`DP1`–`DP3`). |
| **`SEED-04`** | **Protocol #4** | ***SCU* (2026)** — *Selective / Subspace Concept Unlearning* | **AAAI 2026** | `Query-U3` | Subspace/gradient surgery mechanics vs `EAU` channel-covariance `RetainProjector` (`eigh`, `energy = 0.95`). |
| **`SEED-05`** | **Protocol #5** | ***Lethe* (2026)** — *Federated Medical Unlearning Benchmark* | **`arXiv:2608.01094`** | `Query-U2`, `Query-U4` | Exact **`Lethe` regime** definition (`H1`: task metric insensitivity to site removal -> lean on MIA) and gold-model `3`-epoch class recovery (`H4`). |
| `SEED-06` | Core Baseline | **Kurmanji et al. (2023)** — *Towards Unbounded Machine Unlearning (`SCRUB`)* | NeurIPS 2023 | `Query-U3` | Alternating max-KL / min-KL teacher-student equations (`unlearn/methods.py:209-225`). |
| `SEED-07` | Core Baseline | **Fan et al. (2024)** — *SalUn: Empowering Machine Unlearning via Gradient-Based Weight Saliency* | ICLR 2024 | `Query-U3` | Top-`50%` forget-gradient saliency mask + random relabel (`unlearn/methods.py:186-201`). |
| `SEED-08` | Core Baseline | **Golatkar / Thudi / Kurmanji (`NegGrad+`)** — *Bounded Gradient Ascent + Retain Descent* | NeurIPS / ICML | `Query-U3`, `Query-U4` | Bounded ascent baseline (`ascent_cap = 5.0`, `unlearn/methods.py:164-175`) and over-forgetting collapse. |
| `SEED-09` | Method Anchor | **Bourtoule et al. (2021)** — *Machine Unlearning (`SISA`)* | IEEE S&P 2021 | Snowball / Seed | Exact unlearning baseline; explains why hospital sharding breaks rare cross-site classes (`HC05_Implant` only in `A, E`). |
| `SEED-10` | Method Anchor | **Golatkar et al. (2020)** — *Eternal Sunshine of the Spotless Net* | CVPR 2020 | Snowball / Seed | Fisher/Hessian scrubbing intractability on `33,600`-anchor detection heads vs channel-covariance projection. |
| `SEED-11` | Method Anchor | **Saha et al. (2021)** — *Gradient Projection Memory (`GPM`) for Continual Learning* | ICLR 2021 | `Query-U3` / Seed | Mathematical basis for `RetainProjector` (`unlearn/projection.py`) & channel-space covariance approximation (`Protocol pp. 5, 10`). |
| `SEED-12` | Audit Anchor | **Carlini et al. (2022)** — *Membership Inference Attacks From First Principles (`LiRA`)* | IEEE S&P 2022 | `Query-U4` | Difficulty-calibrated `loss_gold - loss_model`, mandatory `TPR@1%`/`TPR@5%` FPR reporting, and `8–16` shadow `LiRA` (`STEP-U30`). |
| `SEED-13` | Audit Anchor | **Łucki et al. / Lynch et al. (2024)** — *Adversarial Relearning & Unlearning Fragility* | ICML / NeurIPS | `Query-U4` | Mechanistic basis for rapid `1`-epoch `H4` recovery when backbone/neck features remain intact (`proj_head: false` vs `true`). |
| `SEED-14` | Method Anchor | **Li et al. (2018, `AdaBN`) & Ioffe & Szegedy (2015)** — *Domain-Specific BatchNorm Statistics* | Pattern Recognition / ICML | Seed (`INC-METH`) | Theoretical basis for pre-unlearning cumulative-average retain `bn_recalibrate` (`DP4`) and frozen `set_bn_eval`. |
| `SEED-15` | Domain Anchor | **Medical Imaging Unlearning Corpus (`2023–2026`)** | MedIA / IEEE TMI / MICCAI | `Query-U2` | Verify task/modality coverage (classification/segmentation on CXR/MRI/pathology vs multi-site 2D dental OPG detection). |
| `SEED-16` | Stats Anchor | **Demšar (2006)** — *Statistical Comparisons of Classifiers over Multiple Data Sets* | JMLR | Seed (`INC-METH`) | Exact Iman–Davenport `Friedman` $F_F$, Nemenyi `CD`, and Holm–Wilcoxon formulas (`Protocol PDF p. 7`). |

---

## 5. Deduplication & PRISMA-2020 Accounting Rules (`STEP-U08`)

1. **Exact Logging (`02_Literature/unlearning_systematic_search/search_log.md`, `TU05`):** For every `(Database, Query-Ux)` pair, log exact executed string, UTC timestamp, applied filters, raw hit count, and exported file note.
2. **Two-Pass Deterministic Deduplication:**
   - **Pass 1 (Identifier Match):** Normalize `DOI` (lowercase, trim `https://doi.org/`) and arXiv ID (strip version suffix `v1/v2`); collapse exact matches.
   - **Pass 2 (Fuzzy Title + First Author):** Lowercase, strip punctuation/LaTeX commands, and flag title similarity `>= 0.94` (`difflib.SequenceMatcher`).
   - **Preprint-to-Published Linking:** When an arXiv preprint and its peer-reviewed conference/journal paper both appear, retain **only the published peer-reviewed version** as the canonical `UPAPxxxx` record in [`papers.csv`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/papers.csv) and record the superseded preprint in `ConsensusNotes` (`DuplicateOf: UPAPxxxx`) so one study is never counted twice.
3. **Mandatory PRISMA-2020 Flow Arithmetic Invariant:**
   $$\text{Total\_Raw\_DB\_Hits} + \text{Snowball\_And\_Seed\_Additions} - \text{Duplicates\_Removed} = \text{nrow}(\texttt{papers.csv})$$
   $$\text{nrow}(\texttt{papers.csv}) - \text{Stage1\_Excluded} - \text{Stage2\_Excluded} = \text{Included\_Core\_Studies}$$
4. **Canonical `papers.csv` Schema (`11` columns, enforced by `validate_eau_repo.py`):**
   `PaperID,FirstAuthor,Year,Title,Venue,DOI_or_ArXiv,QuerySource,TaskDomain,UnlearningGranularity,ScreeningStatus,SummaryFile`

---

## 6. Two-Stage Screening Protocol & Eligibility Codes (`STEP-U09`)

### 6.1 Dual-Reviewer Workflow & Conflict Resolution
1. **Stage 1 (Title & Abstract Screening):** Reviewer 1 (**Mahajub Al Shabah**) screens all rows of `papers.csv`; Reviewer 2 (**Akhtaruzzaman Anik**) independently screens all `Query-U1` / `Query-U2` hits plus a random `25%` audit sample of `Query-U3` / `Query-U4` hits (and `100%` of uncertain records). Any record marked `MAYBE` or `INC` by either reviewer advances to Stage 2.
2. **Stage 2 (Full-Text Eligibility Screening):** Both leads evaluate full texts against the codes below and record final consensus in [`screening.csv`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/screening.csv) (`1:1` row parity with `papers.csv`). Any unresolved Stage-2 dispute is escalated to **Ms Faiza Feroz** for adjudication.
3. **Canonical `screening.csv` Schema (`7` columns, enforced by `validate_eau_repo.py`):**
   `PaperID,Reviewer1,Reviewer2,Stage1Decision,Stage2Decision,ExclusionCode,ConsensusNotes`

### 6.2 Inclusion Codes (`Stage2Decision == INC`)

| Code | Relevance Track | Inclusion Criteria | Target Role in Synthesis (`§2` / `TAB-U01`) |
| :---: | :--- | :--- | :--- |
| **`INC-DET`** | **Direct Object Detection / Dense Spatial Unlearning** | Peer-reviewed paper or traceable `2024–2026` benchmark/preprint performing bounding-box object detection, open-vocabulary detection, or dense spatial instance unlearning (`e.g. GS-LoRA COCO, UOD-Bench`). | Primary direct comparator for `UGAP01`, `UGAP02`, `UGAP05`, `UGAP06`, and `DEC-U09`. |
| **`INC-MED`** | **Medical / Multi-Hospital Imaging Unlearning** | Peer-reviewed paper or traceable benchmark (`e.g. Lethe`) performing patient, site/client, or pathology-class unlearning on clinical imaging (radiographs, dental OPG, CT, MRI, histopathology). | Primary domain comparator for `UGAP03`, `UGAP04`, `H1` (`Lethe` regime), and `§1`/`§2`. |
| **`INC-METH`** | **Core Unlearning Optimization, Subspace, Privacy, BN & Stats Anchors** | Vision unlearning optimization baselines (`SCRUB`, `SalUn`, `NegGrad+`, `DELETE`, `SCU`, `SISA`, `Eternal Sunshine`), subspace/BN mechanics (`GPM`, `AdaBN`), privacy/relearning audits (`LiRA`, Łucki et al.), or statistical methodology (`Demšar 2006`) directly instantiated or contrasted in `EAU`. | Mathematical foundation for `§3`, `§4`, `§6`, and `TAB-U01`. |

### 6.3 Exclusion Codes (Exactly One Primary Code per Excluded Record)

| Code | Definition & Boundary Rule |
| :---: | :--- |
| **`EXC-LLM`** | Autoregressive language model / LLM token, copyright, or factual-knowledge unlearning lacking transferable spatial/vision detection methodology. |
| **`EXC-DIFF`** | Text-to-image generative diffusion / GAN concept, artist-style, or NSFW prompt erasure without discriminative detection or clinical classification/localization relevance. |
| **`EXC-TASK`** | Continual learning, domain adaptation, federated learning, or standard object detection containing **zero** forgetting/unlearning objective (except pre-registered `SEED-11` `GPM`, `SEED-14` `AdaBN`, and `SEED-16` `Demšar`). |
| **`EXC-NONARCH`** | Non-archival blog posts, tutorials without empirical evaluation, retracted preprints, or unresolvable/hallucinated metadata. |
| **`EXC-NO-FULLTEXT`** | English full text legally inaccessible via DIU library or open-access repositories (`never fabricate extraction from abstract alone`). |
| **`EXC-DUP`** | Duplicate record or superseded arXiv preprint linked to an already included canonical `UPAPxxxx` publication (`record DuplicateOf in ConsensusNotes`). |
| **`EXC-NON-ENGLISH`** | Full text unavailable in English without verified technical translation. |

---

## 7. Seven-Item Methodological Quality Appraisal & Full-Text Extraction Rubric (`STEP-U09`)

Every included core study (`target >= 25` studies across `INC-DET`, `INC-MED`, and `INC-METH`) receives one structured extraction card `02_Literature/unlearning_systematic_search/summaries/UPAPxxxx_<FirstAuthor>_<Year>.md` following `Template TU06` (`OS §14.5`). Quality is appraised strictly on **methodological rigor (never citation count or venue prestige alone)** across seven objective binary/categorical dimensions:

| Item | Quality Dimension | Coding Values (Write `not reported` if omitted by primary authors) | Direct Link to `EAU` & `UGAP01`–`06` |
| :---: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Image-level classification` \| `Pixel segmentation` \| `2D/3D bounding-box detection` \| `Open-vocab detection` | Tests `UGAP01` |
| **Q2** | **Unlearning Granularity** | `Sample` \| `Class` \| `Client / Hospital Site` \| `Multi-granularity (list exact combination)` | Tests `UGAP06` |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Explicitly measured on forget images` \| `Mentioned only` \| `Not applicable (single-label)` \| `not reported` | Tests `UGAP01` & `H2` |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Partial-label mask + BN timing controlled` \| `BN only` \| `Standard complete labels` \| `not reported` | Tests `UGAP03`, `UGAP04` & `DP4`/`DP5` |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed Variance** | `Multi-seed exact gold (>=3 seeds)` \| `Single-seed gold` \| `No gold retrain (raw lower-is-better only)` | Tests `UGAP05`, `UGAP06` & `PF01` |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `Multi-shadow LiRA + TPR@low-FPR` \| `Single-ref calibrated MIA` \| `Uncalibrated AUC only` \| `None` | Tests `UGAP05` & `H1` (`Lethe`) |
| **Q7** | **Adversarial Relearning Durability Check** | `Relearning trajectory vs gold` \| `Relearning without gold baseline` \| `None` | Tests `UGAP05` & `H4` |

**Mandatory Additional Extraction for `SEED-01` (`GS-LoRA`, CVPR 2024):** Card `UPAPxxxx_Zhao_2024.md` must extract verbatim: *(i)* which convolutional/transformer modules receive LoRA adapters in the COCO object-detection experiments, *(ii)* rank $r$, scaling $\alpha$, and group-lasso weight $\beta_{\text{gs}}$, *(iii)* exact forget and retain loss formulation, and *(iv)* how merged weights are evaluated so `STEP-U10` (`STEP_U25_gslora_spec.md`) locks `DEC-U09` without straw-man approximations.

---

## 8. Synthesis, Novelty Discipline (`Rule 5`), and Amendment Policy

1. **Gap Synthesis (`STEP-U10` -> `gap_synthesis_matrix.md`):** Each of `UGAP01`–`UGAP06` receives an explicit verdict (`supported-within-search`, `narrowed`, or `refuted`) backed by `UPAPxxxx` row counts and direct citations.
2. **Forbidden Overclaims (`OS §3.5`):** Because `GS-LoRA` (CVPR 2024) and `UOD-Bench` (CVPR 2026) already address object-detection unlearning, this protocol explicitly prohibits claiming *"first object detection unlearning method."* All novelty claims after `STEP-U10` must be bounded strictly to the empirically verified intersection (`multi-site partial-label clinical detection + unified site/class/sample gold benchmark + DP1–DP5 mechanics + honest Lethe/H4 reporting`).
3. **Protocol Amendment Rule:** Any refinement to `Query-U1`–`U4` or exclusion codes discovered necessary before or during `STEP-U08` must be appended to §9 below with UTC date and justification—never silently overwritten.

---

## 9. Protocol Freeze Sign-Off & Amendment Log

### 9.1 Pre-Search Human Approval Block (`Required Before STEP-U08`)

| Role | Name | Status | Date | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Literature Lead (Reviewer 1)** | Mahajub Al Shabah (`232-15-900`) | `Pending Human Review` | — | Reviews `Query-U1`–`U4` & executes `STEP-U08`–`U10` |
| **Co-Reviewer (Reviewer 2)** | Akhtaruzzaman Anik (`232-15-252`) | `Pending Human Review` | — | Co-screens Stage 1/2 & verifies `SEED-01`–`16` recall |
| **Principal Supervisor** | Ms Faiza Feroz | `Optional pre-STEP-U08 / Mandatory at GATE0` | — | Verifies `Rule 5` & `DEC-U09` at `GATE0` (`STEP-U13`) |

### 9.2 Dated Protocol Amendment Log

| Amendment ID | Date (UTC) | Author | Section Changed | Justification |
| :---: | :---: | :--- | :--- | :--- |
| `AMEND-00` | `2026-11-27` | Team (`STEP-U07`) | Initial `v1.0.0` freeze | Baseline PRISMA-2020 protocol established prior to executing `STEP-U08` queries. |
