# `UPAP0020` — EffiAuL: Influence-Guided Approximate Unlearning for Privacy-Preserving Medical Image Analysis

- **Citation:** Mohammad Zavid Parvez, Rafiqul Islam, Lihong Zheng, and Md Zahidul Islam (2026), *Digital Health*, Vol. `12`, pp. `1–29`, `DOI: 10.1177/20552076261497023` (code: `github.com/zavidparvez/EffiAuL.git`)
- **Screening Code:** `INC-MED` (`Medical Image Classification Sample-Unlearning Framework — SEED-15;Query-U2`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. 2.2–2.3, 3.1, 3.10`, `Tables 1, 5`):** `224×224` 2D Chest X-Ray (`CXR`) whole-image classification on consolidated public subsets of `CoroDet` (`fixed 70/15/15` stratified split):
  1. **Dataset-1 (Primary Binary Benchmark):** `2,330` CXRs (`1,193` Normal, `1,137` COVID-19; `1,631` train / `349` val / `350` test, `BCE` + $L_2$, `Eqs. 39, 41–42`).
  2. **Dataset-2 (Four-Class Validation):** `4,852` CXRs (`1,248` Normal, `1,200` COVID-19, `1,263` Pneumonia Bacteria, `1,141` Pneumonia Viral; `3,396` train / `728` val / `728` test, `CCE` + $L_2$, `Eq. 40`).
  - **Crucial Scope Fact:** Centralized single-label `2D` classification only (**zero 2D/3D bounding-box object detection, pixel segmentation, multi-hospital site removal, or dental panoramic radiography [`OPG`]**; `Sec. 4.7` explicitly defers multi-institutional, class-conditional, and larger deletions to future work).
- **Architectures (`Secs. 2.4–2.5`, `Table 2`):** ImageNet-pretrained **DenseNet-121** as the principal architecture (freezing early backbone layers, fine-tuning the final `30` layers in baseline training with `Adam lr=1e-4`, `batch size=32`, max `20` epochs, patience `5`; `Sec. 2.4` also lists `VGG16`, `Xception`, and `InceptionV3` conceptually, while `Sec. 4.7` confirms all controlled baseline comparisons use `DenseNet-121`).

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity (`Secs. 2.3, 3.1, 4.7`):** **Sample ONLY** (`N_F = 20` influence-selected training samples out of `1,631` [`~1.23%`] on Dataset-1; `0` class-level or hospital/site-level unlearning).
- **Evaluation Protocol (`Secs. 2.7–2.10`):** Evaluates `5` optimization seeds (`S = {11, 22, 33, 44, 55}`) on a **single fixed data split** (`Sec. 2.3`) against ImageNet-reinitialized **`Full Retraining`** (`Eq. 22`), a matched **`no-deletion FineTune-Control`** (`Eq. 24`), **`SCRUB`** (`Eq. 25`), **`SISA`** (`Eqs. 26–28`), and diagonal empirical-Fisher **`IF-Diag`** (`Eqs. 29–33`). Reports weighted `F1` (`two-sided paired t-test`, `Cohen's d_z`, `Eqs. 53–54`), `AUC`, forget loss $L_F$, prediction MAE to retrain $D_F^R$ (`Eq. 45`), `JSD` (`Eq. 46`), uncalibrated loss-threshold membership rate `MR_F` (`Eqs. 48–49`), and wall-clock deletion runtime (`Eq. 50`). **Performs zero shadow-calibrated `LiRA` (`TPR@1% FPR`) and zero post-unlearning adversarial relearning checks.**

---

## 3. Core Mathematical Formulation & Empirical Findings (`Secs. 2.6, 3.2–3.10`, `Tables 3–5`, `Figs. 2–4`)

1. **Per-Sample Gradient-Norm Proxy & Adaptive Strategy Selector (`Eqs. 10–13`, `Table 3`):**
   - Computes per-sample gradient norm $I(z_i) = \|\nabla_\theta \mathcal{L}(f_\theta(x_i), y_i)\|_2$ across all $N$ training samples ($\mathcal{O}(N P_t)$ overhead, `Eq. 55`), min-max normalizes $\tilde{I}_i \in [0,1]$, and maps $\bar{I}_F = \frac{1}{|D_F|}\sum_{z_i\in D_F}\tilde{I}_i$ to `Light` (`<0.33`: final `10` layers, `lr=1e-5`, `3` epochs), `Moderate` (`[0.33, 0.67)`: final `20` layers, `lr=5e-6`, `5` epochs), or `Strong` (`>=0.67`: final `30` layers, `lr=1e-6`, `5` epochs). In practice, **all `5` Dataset-1 runs selected `Light`** (`Sec. 3.8`).
2. **Selective Divergence-Controlled Objective & Fallback Gate (`Eqs. 15–20`):**
   $$\mathcal{L}_{\text{EffiAuL}} = \alpha \mathcal{L}_R + \beta D_{\text{KL}}\bigl(p_{\text{base}}(x_R)\,\|\,p_{\text{AuL}}(x_R)\bigr) - \gamma(\bar{I}_F)\mathcal{L}_F$$
   accepted only if validation $F1_{\text{AuL,val}} \ge \tau = F1_{\text{baseline,val}} - 0.02$ (`falling back to scratch Full Retraining otherwise`).
3. **Three Critical Empirical Findings (`Secs. 3.3–3.10`, `Tables 4–5`, `Figs. 2, 4`):**
   - **End-to-End Runtime Is *Slower* Than Full Retraining (`Secs. 3.7, 3.10`, `Fig. 4`):** Due to $\mathcal{O}(N P_t)$ per-sample gradient-norm estimation, `EffiAuL` takes **`5,403.10 s` vs `3,710.36 s` for `Full Retraining` (`+45.6%` slower!)** on Dataset-1 (`SCRUB = 3,278.35 s`, `SISA = 1,443.57 s`, `IF-Diag = 324.11 s`), and **`10,194 s` vs `3,395 s` (`3.0×` slower than `Full Retraining`!)** on `4`-class Dataset-2 (`Sec. 3.10`).
   - **Negligible Privacy Erasure & Multi-Class Leakage Regression (`Secs. 3.3, 3.10`, `Fig. 2`):** On Dataset-1, forget loss barely changes (`0.6153` vs `0.6168` `Baseline`; `Full Retraining = 0.6788`), `MR_F` moves from **`0.42` (`Baseline`) to `0.41` (`EffiAuL`) vs `0.36` (`Full Retraining`)**, and on `4`-class Dataset-2 **`MR_F` worsens to `0.80` vs `0.75` for both `Baseline` and `Full Retraining`** (`p. 23`, `line 953`).
   - **Benign `FineTune-Control` Mimics Prediction Proximity (`Secs. 3.4–3.5`, `Table 4`):** Without deleting any samples, `FineTune-Control` achieves `F1 = 0.9971` and closer prediction MAE to `Full Retraining` (`0.0016` vs `EffiAuL = 0.0023`), while `SISA` (`0.9466 ± 0.0154` / `0.7986`) and `IF-Diag` (`0.9041 ± 0.2080` / `0.7519`) suffer severe utility/stability collapse.

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Spatial Co-Occurrence (`Fr`):** `Not applicable` (`1` whole-image label per `CXR`, zero multi-object localization).
- **Partial Labels & BatchNorm:** Fully labeled consolidated single-pool subsets (`0` partial/missing labels, `0` hospital site metadata); freezes early `DenseNet-121` blocks and updates final `10` layers without `set_bn_eval` or retain-only `BatchNorm` running-moment recalibration (`DP4`).

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Image-level classification` | `224×224` binary (`N=2,330`) & `4`-class (`N=4,852`) `CXR` on `DenseNet-121`; `0` box detection or segmentation. |
| **Q2** | **Unlearning Granularity** | `Sample` *(`N_F = 20 / 1,631`, `~1.23%`)* | Centralized tiny sample deletion only; `Sec. 4.7` defers class & multi-site deletion to future work. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (whole-image label)` | Mutually exclusive whole-image `BCE`/`CCE` (`Eqs. 39–40`); `0` co-occurring object annotations. |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Fully labeled single-pool` (`BN: not reported`) | Complete labels; selective `10`-layer `DenseNet-121` tuning (`Table 3`) with no `BN` moment handling (`DP4`). |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Multi-seed exact gold (>=3 seeds)` *(`5` optimization seeds on `1` fixed split, Dataset-1)* | Compares vs ImageNet-reinitialized `Full Retraining` (`Eq. 22`) + `FineTune-Control`, `SCRUB`, `SISA`, `IF-Diag`. |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `Uncalibrated loss-threshold member rate` | Single threshold $\tau_{\text{MIA}}$ (`Eqs. 48–49`); `MR_F = 0.41` vs `0.42` base (`Dataset-1`) and worsens to `0.80` vs `0.75` (`Dataset-2`). |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Runs no-deletion `FineTune-Control` on $M_{\text{base}}$, **not** post-unlearning forget-set relearning recovery $R_k$. |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU`
1. **Proves Per-Sample Gradient Scanning Is Computationally Infeasible at Scale (`Secs. 3.7, 3.10` $\to$ `EAU` Design Efficiency):** `EffiAuL`'s `+45.6%` to `+200%` (`3.0×`) slowdown vs scratch retraining demonstrates why `EAU` avoids $\mathcal{O}(N P_t)$ per-sample gradient loops, instead computing batched `128`-batch `C_in` neck activation SVD (`DP3`) + `10`-epoch surgical head/neck updates (`target <= 15%` of scratch retraining time).
2. **Validates Why Prediction Proximity Alone Is Insufficient & Why Non-Parametric Stats Are Mandatory (`Secs. 2.10, 3.5, 3.10` $\to$ `UGAP06`, `STEP-U31`):** `FineTune-Control` (`D_F^R = 0.0016` with `0` deletion) and `Dataset-2`'s `MR_F` regression (`0.75 -> 0.80`) empirically justify `EAU`'s multi-axis evaluation (`3`-seed gold `Delta2`, shadow-calibrated `LiRA TPR@1% FPR`, `R_k` relearning) and exact Wilcoxon / Friedman–Iman–Davenport tests (`UPAP0016`) over `UPAP0020`'s parametric paired `t`-test on `K=5` fixed-split runs (`ceiling AUC = 1.0000`).
