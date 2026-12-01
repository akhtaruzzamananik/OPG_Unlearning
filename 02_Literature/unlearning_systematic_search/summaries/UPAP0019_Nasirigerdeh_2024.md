# `UPAP0019` — Machine Unlearning for Medical Imaging

- **Citation:** Reza Nasirigerdeh, Nader Razmi, Julia A. Schnabel, Daniel Rueckert, and Georgios Kaissis (2024), *arXiv preprint*, `arXiv:2407.07539`
- **Screening Code:** `INC-MED` (`Medical Image Classification Sample-Unlearning & Subgroup Benchmark — SEED-15;Query-U2`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. 2, 3.2–3.3`, `Tables 1–5`):**
  1. **Multi-Class Histopathology Classification:** **TissueMNIST** (`50,000` sampled train / `23,640` val / `47,280` test `128×128` images across `8` classes, `CrossEntropyLoss`).
  2. **Multi-Label Chest Radiograph Classification:** **CheXpert** (`223,414` patient-split train / `5,285` val / `5,025` test `224×224` X-rays across `5` binary labels: `Atelectasis`, `Cardiomegaly`, `Consolidation`, `Edema`, `Pleural Effusion`, `BCEWithLogitsLoss` with uncertain labels mapped to `1` via `U-Ones`).
  - **Crucial Scope Fact:** Empirical classification proof-of-concept (**proposes zero new unlearning method**), with **zero 2D/3D bounding-box object detection, pixel segmentation, multi-hospital site removal, or dental panoramic radiography (`OPG`)**.
- **Architectures (`Sec. 3.3`):** Torchvision **ResNet-18** (`TissueMNIST`) and **ResNet-50** (`CheXpert`) with standard `BatchNorm` (`6` scratch training epochs, `Adam lr=0.001`, cosine annealing).

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity (`Secs. 2, 3.3`):** **Sample (`5%, 15%, 30%` random training subsets)**, disaggregated post-hoc by class difficulty (`Easy`, `Intermediate`, `Hard` in `Tables 3–4`) and patient sex (`Male` vs `Female` fairness in `Table 5`). **Zero class-wide or hospital/site-level unlearning.**
- **Evaluation Protocol (`Secs. 2, 3.1, 3.3`):** Benchmarks **`Random Relabeling`** and **`Saliency Unlearning (`SalUn`)`** (`2` unlearning epochs, tuning `lr` and gradient threshold directly against exact-retrain forget `AUROC`) against **`Exact Unlearning`** (`mean ± std` `AUROC` on `Retain`, `Forget`, and `Test` sets). **Explicitly omits all `MIA` privacy attacks** (`Sec. 4` p. 7–8 defers `Hayes et al. 2024` MIA to future work) and **performs zero relearning durability checks**.

---

## 3. Core Mathematical / Algorithmic Scope & Empirical Findings (`Secs. 2–4`, `Tables 1–5`)

1. **Evaluated Update Rules (`Sec. 3.1`):**
   - Evaluates standard wrong-label fine-tuning on $D_r \cup \tilde{D}_f$ (`Random Relabeling`) and hard forget-gradient magnitude masking $m_S = \mathbf{1}(|\nabla_\theta \mathcal{L}_{D_f}| > \gamma)$ paired with random relabeling (`SalUn`).
2. **Test Generalization Drop & Class-Difficulty Disparity (`Secs. 2, 4`, `Tables 1–4`):**
   - Although `Forget` `AUROC` closely matches `Exact Unlearning` (`e.g., 91.50 / 91.62` vs `91.80 / 91.87` on `TissueMNIST`), **Test `AUROC` degrades systematically** as $|D_f|$ grows to `30%` (`91.50 -> 89.44` `Random Relabeling`, `89.78` `SalUn` on `TissueMNIST`; `77.10 -> 76.19 / 76.12` on `CheXpert`, `Tables 1–2`).
   - Crucially (`Table 3`, `15%` forget on `TissueMNIST`), **`SalUn` severely degrades the Hard class on `Test` (`83.90 ± 0.28 -> 79.44 ± 2.87`, `-4.46` AUROC)** while **`Random Relabeling` degrades the Easy class (`96.23 ± 0.09 -> 92.50 ± 1.27`, `-3.73` AUROC)**; sex subgroup differences on `CheXpert` are negligible (`< 0.1` AUROC on `Test`, `Table 5`).

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Spatial Co-Occurrence (`Fr`):** `Not applicable` (`CheXpert` is image-level `5`-tag binary classification with zero spatial box localization; `Sec. 4` notes random relabeling behaves asymmetrically between `BCEWithLogitsLoss` and `8`-way `CrossEntropy`).
- **Uncertain/Partial Labels & BatchNorm:** Converts uncertain `CheXpert` findings heuristically via **`U-Ones`** (`treating unknown as positive`, `Sec. 3.2`) rather than principled missing-label loss masking (`_MaskedBCE`), and uses default `PyTorch` `BatchNorm` (`Sec. 3.3`) without freezing or recalibrating running moments (`DP4`).

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Image-level classification` | `TissueMNIST` (`128×128`) & `CheXpert` (`224×224`) on `ResNet-18/50`; `0` box detection or segmentation. |
| **Q2** | **Unlearning Granularity** | `Sample` *(`5%, 15%, 30%` random forget sets)* | Evaluates sample-level deletion only (`Tables 1–5`); `0` class or hospital/site removal. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (image-level tags)` | Image-level `AUROC` only; exposes `-4.46` hard-class drop under `SalUn` (`Table 3`). |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Heuristic U-Ones label imputation` (`BN: not reported`) | Maps unknown `CheXpert` labels to `1` (`Sec. 3.2`); no `_MaskedBCE` or `BN` recalibration. |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Multi-seed exact gold (>=3 seeds)` *(reports `mean ± std` vs `Exact Unlearning`, seed count unspecified)* | Benchmarks `Retain`, `Forget`, `Test` `AUROC` (`± std`) against scratch `Exact Unlearning` (`Tables 1–5`). |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `None` (`not reported`) | Explicitly leaves `MIA` (`citing Hayes et al. 2024`) to future work (`Sec. 4`, pp. 7–8). |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Zero post-unlearning fine-tuning recovery checks (`H4`). |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU`
1. **Independent Medical Evidence That `Random Relabeling` & `SalUn` Harm Hard/Minority Classes and Test Generalization (`Table 3` $\to$ `UGAP01`, `H5`):** Directly corroborates why `EAU` avoids random wrong-class injection (`which damages hard/rare classes by -4.46 AUROC even on 2D classification`) and tests sample-level non-inferiority (`5%` and `10%` sample requests, `Hypothesis H5`) without hyperparameter tuning on oracle `gold` forget scores (`avoiding UPAP0019 Sec. 3.3's oracle-tuned threshold circularity`).
2. **Highlights Four Medical Gaps Closed by `EAU` (`UGAP03`–`UGAP06`):** **(i)** `2D` dense multi-object box detection vs whole-image `AUROC`, **(ii)** principled partial-label `_MaskedBCE` (`DP` infrastructure) vs `CheXpert` `U-Ones` positive imputation, **(iii)** real `6`-hospital site + class + sample granularities (preserving `GroupID` patient-level splits as in `CheXpert`), and **(iv)** calibrated `LiRA` (`TPR@1%`) + `R_k` relearning audits (`left as future work in UPAP0019 Sec. 4`).
