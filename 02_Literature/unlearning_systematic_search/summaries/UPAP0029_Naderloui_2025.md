# `UPAP0029` — Rectifying Privacy and Efficacy Measurements in Machine Unlearning: A New Inference Attack Perspective (`RULI`)

- **Citation:** Nima Naderloui, Shenao Yan, Binghui Wang, Jie Fu, Wendy Hui Wang, Weiran Liu, and Yuan Hong (2025), *Proceedings of the 34th USENIX Security Symposium*, August 13–15, 2025, Seattle, WA, USA, `pp. 5545–5564`, ISBN `978-1-939133-52-6` (`USENIX-Sec-2025-pp5545-5564`; code: `github.com/datasec-lab/Ruli`, Zenodo `15610191`)
- **Screening Code:** `INC-METH` (`Dual-Objective KDE Per-Sample Unlearning Privacy & Efficacy Audit Anchor — Query-U4`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks & Architectures Evaluated (`Secs. 6.1, 6.5`, `App. A.1`):** Sample-level privacy and retrain-indistinguishability auditing across 2D image classification and causal text generation (**zero 2D/3D bounding-box object detection, pixel segmentation, or medical imaging**):
  1. **2D Image Classification:** **`CIFAR-10`** & **`CIFAR-100`** (`25,000` training samples, `50` epochs SGD on **`ResNet-18`**, `N = 90` shadow models), plus **`TinyImageNet`** (`2`-epoch fine-tuned **`Swin-small` ViT**, `N = 90` shadow models, `Table 5`, `Fig. 6`), auditing **`4` SOTA inexact unlearning methods**: **`l1-Sparse`** (`Jia/Liu et al.`), **`SCRUB`** (`Kurmanji et al. 2023`), **`GA+`** (`gradient ascent + retain fine-tuning`), and **`NegGrad+`**.
  2. **Causal Language Modeling:** **`WikiText-103`** (`15,000` records, `1,000` `7`-gram canary sequences, `N = 60` shadow models on **`Pythia-70m`** and **`GPT2-small`**, `Figs. 7–8`), auditing **`GA+GDR`** and **`NPO`**.

---

## 2. Unlearning Granularity & Dual-Objective Evaluation Protocol (`RULI`)
- **Granularity (`Secs. 3, 6.2`, `Footnote 2`):** **Sample & Canary-Mixed Subset** (`explicitly excludes class-wise unlearning in Footnote 2 because removing an entire class violates standard MI assumptions`; `0` hospital/site removal).
- **Three Pitfalls Identified & `RULI` Formulation (`Secs. 4.2–5.1`, `App. B`, `Eqs. 1–3`, `Alg. 1`, `Table 1`):**
  - Exposes three flaws in prior audits (`including U-LiRA, UPAP0027`): **(I)** average-case population attacks, **(II)** random forget subsets instead of memorized vulnerable samples mixed with safe samples, and **(III)** `U-LiRA`'s false assumption (`App. B`, `Fig. 9`) that an unlearned model's held-out non-member distribution $Q_h(z) = \{\mathcal{U}(\mathcal{A}(D), D_f)\}$ matches an un-unlearned retrained model $Q_R(z) = \{\mathcal{A}(D)\}$ (`Fig. 9` proves $Q_h \not\sim Q_R$ for `l1-Sparse`, `GA+`, and `NegGrad+`).
  - Uses **`3`-way batch role-sharing** (`N/3` observations per role across `N = 90` shadows — **`7.5x` cheaper than `U-LiRA`**, `36x` vs `270x` single-shadow cost, `Sec. 6.4`) and **non-parametric `KDE`** (`Alg. 1`, resolving non-Gaussian logit skewness) to separate two distinct likelihood-ratio tests evaluated at **`TPR@1% FPR`**:
    1. **Stand-Alone Privacy Leakage (`Game 2`, `Eq. 1`):** $\Lambda(z) = \frac{p(\theta_U \mid Q_u(z))}{p(\theta_U \mid Q_h(z))}$ (`z unlearned vs z held-out while D_f is still unlearned`).
    2. **Retrain-Indistinguishability Efficacy (`Game 3`, `Eqs. 2–3`):** $\Psi(z) = \frac{p(\theta_T \mid Q_u(z))}{p(\theta_T \mid Q_R(z))}$ via single-query interface $\theta_T(z)$.

---

## 3. Four Key Empirical Findings (`Secs. 6.2–6.5`, `App. B–C`, `Tables 2–5`, `Figs. 4–9`)

1. **Batch-Averaging Canary Masking (`Table 2`, `Fig. 4`, `App. C.1`):**
   - Pre-selecting highly memorized vulnerable samples (`LiRA TPR@0.01% FPR` over `256` shadows: `627` [`2.5%`] in `CIFAR-10`, `2,583` [`10.33%`] in `CIFAR-100`, `Table 10`) and mixing **`600 Vulnerable + 600 Protected`** in $D_f$ causes mini-batch gradient averaging to under-unlearn vulnerable canaries: **`TPR@1% FPR` on `CIFAR-10` jumps from `3%–7%` (`Random`/`Class`) to `22.75%` (`GA+`), `18.48%` (`NegGrad+`), and `8.53%` (`SCRUB` — `11.8%` over `10` runs in `Table 4` vs `1.13%` baseline `U-LiRA`)**, beating targeted population attacks by **`11.88x` (`CIFAR-10`) and `9.38x` (`CIFAR-100`) on `TPR@1% FPR` (`Fig. 4`)** and reaching **`54%+` `TPR@1% FPR` on `WikiText-103` `7`-grams (`Fig. 7`)**.
2. **Severe Collateral Destruction of Retained Vulnerable/Rare Samples (`Table 3`, `Sec. 6.3`):**
   - Even when aggregate `Acc(D_r)` and `Acc(D_test)` match `Retrain`, inexact methods devastate **retained vulnerable (`tail/atypical`) samples**: on `CIFAR-10`, `Retrain` retains **`96.19%`** accuracy on vulnerable retain samples, whereas **`l1-Sparse` collapses to `45.10%` (`-51.09 pp`)**, `GA+` to `62.50%`, `SCRUB` to `70.10%`, and `NegGrad+` to `80.96%` (`CIFAR-100`: `Retrain = 99.0%` vs `l1-Sparse = 50.54%`).
3. **Aggregate Accuracy Gap $\Delta\text{Acc}(D_f)$ Fails to Predict Low-FPR Leakage (`Table 2`):**
   - `GA+` and `SCRUB` exhibit virtually identical $\Delta\text{Acc}(D_f)$ (`7.75%` vs `7.5%`), yet `GA+` leaks **`22.75%` vs `8.53%` `TPR@1% FPR` (`+14.22 pp` worse)**.
4. **Universal Failure of Retrain-Indistinguishability Efficacy (`Table 4`, `Figs. 5–6, 8`):**
   - Efficacy $\Psi(z)$ separates `l1-Sparse` (`81.1%` acc, `23.3%` `TPR@1% FPR`), `SCRUB` (`67.4%` acc, `8.8%` `TPR@1% FPR` on `CIFAR-10`; `71%–77%` acc, `>=10%` `TPR@1% FPR` on `Swin-small` `TinyImageNet`), and `GA+GDR`/`NPO` (`0.94–0.96` AUC on `WikiText-103`, `Fig. 8`) from exact `Retrain`.

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Gradient Masking & Tail-Sample Collateral Damage:** Exposes **mini-batch gradient-averaging entanglement** between safe and vulnerable samples inside $D_f$ (`Sec. 6.2`) and atypical retain collateral loss (`Table 3`), but includes **`0` multi-object bounding-box scenes (`Fr`), `0` partial-label `_MaskedBCE`, `0` explicit CNN `BatchNorm` recalibration (`DP4`), and `0` weight-space relearning (`R_k`)**.

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `2D classification + causal LM (audit anchor)` | `ResNet-18` (`CIFAR-10/100`), `Swin-small` (`TinyImageNet`), `Pythia-70m`/`GPT2-small`; `0` box detection. |
| **Q2** | **Unlearning Granularity** | `Sample (Canary & Vulnerable+Protected Subsets)` | `Footnote 2` explicitly excludes class unlearning; `0` hospital/site cohort deletion. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Vulnerable retain subset accuracy (non-spatial)` | `Table 3` reveals `-15` to `-51 pp` collapse on atypical retain samples (`0` spatial `Fr` boxes). |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Standard ResNet-18 BN / Transformer LN (no DP4)` | No partial-label masking or explicit post-unlearning `BN` running-stat recalibration. |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Exact Retrain oracle across N=60-90 shadows + 10 runs` | `Table 4` reports `mean ± SD` over `10` trials (`N = 90` shadows for `KDE` likelihood estimation). |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `Gold-standard KDE per-sample TPR@1% FPR & TPR@0.01% FPR` | Separates privacy $\Lambda(z)$ (`Eq. 1`) from efficacy $\Psi(z)$ (`Eq. 3`) with `7.5x` shadow speedup over `U-LiRA`. |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Black-box query auditing only; `0` fine-tuning recovery (`R_k`) experiments. |

---

## 6. Direct Relevance to `STEP-U30` (`LiRA Audit`), `STEP-U20` (`Baselines`), and `UGAP05`
1. **Direct Calibration Anchor for `STEP-U30` (`TPR@1% FPR` & Non-Gaussian Logits):** `UPAP0029` reinforces `Carlini 2022` (`UPAP0012`) and `Hayes 2025` (`UPAP0027`) that aggregate accuracy gaps (`Table 2`) and population `AUC` mask severe per-sample leakage (`up to 11.88x`), justifying `EAU`'s `TPR@0.01` (`1% FPR`) metric in `STEP-U30`, `3`-way shadow role-sharing efficiency (`Sec. 6.4`), and checking non-Gaussian detector score skewness (`KDE` vs parametric Gaussian).
2. **Explains Baseline Collateral & Under-Unlearning Risks on Imbalanced Dental OPGs (`Tables 2–3` $\to$ `STEP-U20`):** Dental OPGs contain rare/atypical pathology instances alongside frequent common findings; `UPAP0029` (`Tables 2–3`) predicts that `SCRUB` and gradient-ascent variants will simultaneously under-erase memorized rare target boxes (`batch-averaging canary masking`) while degrading rare retained pathology classes unless updates are geometrically projected (`EAU` `DP3`) and `BN`-recalibrated (`DP4`).
