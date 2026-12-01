# `UPAP0010` — Eternal Sunshine of the Spotless Net: Selective Forgetting in Deep Networks

- **Citation:** Aditya Golatkar, Alessandro Achille, and Stefano Soatto (2020), *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR 2020)*, pp. 9304–9312, `arXiv:1911.04933`
- **Screening Code:** `INC-METH` (`Foundational Approximate Unlearning, Streisand Effect & Relearning Anchor — SEED-10`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Sec. 5`, `App. A, B, B.2`, `Tables 1–2`):**
  1. **2D Image Classification:** **MNIST** (`Fig. 3` filter analysis), **CIFAR-10** (`32×32`, pre-trained `30` epochs on `CIFAR-100`, fine-tuned `50` epochs on `CIFAR-10` with **no data augmentation**), and **Lacuna-10** (`32×32` celebrity face recognition from VGGFace2, `10` identities, pre-trained on disjoint `Lacuna-100`), plus toy 2D logistic regression (`Sec. 5.1`, `Fig. 1`).
  - **Crucial Scope Fact:** **Zero 2D/3D bounding-box object detection, pixel segmentation, or clinical medical imaging tasks.**
- **Architectures (`Sec. 5`, `App. B`):** Reduced **All-CNN** (`Table 1`) and narrowed **ResNet-18** (`50%` channels per layer, final residual block removed, `Table 2`).

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity (`Secs. 5, 5.4`, `Figs. 6–7`):** **Class** (forgetting entire class `'5'`) and **Sample / Cohort** (scrubbing `100` images from class `'5'`, plus cohort scaling from `1` to `404` samples). **Zero hospital/site unlearning.**
- **Evaluation Protocol (`Secs. 5.2–5.4`, `App. B`, `Tables 1–2`, `Figs. 4–5, 9–10`):** Benchmarks `Fisher` and `Variational` scrubbing against **`3`-seed exact `Retrain (target)`** (`mean ± std`) and establishes four canonical baselines (`Finetune`, `Negative Gradient` clamped at chance loss, `Random Labels`, and `Hiding` head row removal) across six readouts: $D_{\text{test}}$, $D_f$, and $D_r$ errors, **`Re-learn time (in epochs)`** (`50`-epoch recovery on $D$ until loss threshold, `Figs. 5, 10`), output prediction **entropy histograms (`Streisand Effect`, `Figs. 4, 9`)**, and `1`-seed Gaussian weight-KL `Info-bound` (`kNATs`).

---

## 3. Core Mathematical Formulation (`Secs. 2–4`, `Eqs. 1–8`, `Propositions 1–4`, `App. B`)

1. **Readout-Invariant Selective Forgetting & Forgetting Lagrangian (`Def. 1`, `Prop. 1`, `Lemma 1`, `Eq. 4`):**
   - Upper-bounds the mutual information any white-box readout $f(w)$ can extract about $D_f$ via $I(Y; f(S(w))) \le \mathbb{E}_{D_f}\bigl[\mathrm{KL}(P(S(w)|D)\,\|\,P(S_0(w)|D_r))\bigr]$, leading to the **Forgetting Lagrangian**:
     $$\mathcal{L} = \mathbb{E}_{S(w)}\bigl[L_{D_r}(w)\bigr] + \lambda\,\mathrm{KL}\bigl(P(S(w)|D)\,\|\,P(S_0(w)|D_r)\bigr)$$
2. **Quadratic Noisy Newton Step vs Practical DNN Weight-Noise Scrubbing (`Props. 3–4`, `Sec. 4`, `Eqs. 6–8`):**
   - Under continuous gradient flow and locally quadratic $L_{D_r}$ with Hessian $B = \nabla^2 L_{D_r}(w)$, asymptotic optimal scrubbing is $S_\infty(w) = w - B^{-1}\nabla L_{D_r}(w) + (\lambda\sigma_h^2)^{1/4}B^{-1/4}\epsilon$ (`Eq. 7`).
   - Because diagonal Levenberg–Marquardt Fisher Information $F \simeq \mathbb{E}[\nabla_w \log p_w(y|x)\nabla_w \log p_w(y|x)^\top]$ (`Eq. 8`) is too inaccurate for the deterministic Newton step $w - B^{-1}\nabla L_{D_r}(w)$ (`Sec. 4`), the authors set $h(w) = w$ and inject pure zero-mean anisotropic weight noise:
     - **Fisher Forgetting:** $S(w) = w + (\lambda\sigma_h^2)^{1/4} F^{-1/4}\epsilon$ *(implemented with $F^{-1/2}$ trace scaling and $\lambda = 5\times 10^{-7}$ in `App. B`)*.
     - **Variational Forgetting:** Minimizes $\mathcal{L}(\Sigma) = \mathbb{E}_{n\sim\mathcal{N}(0,\Sigma)}[L_{D_r}(w+n)] - \lambda \log|\Sigma|$ via local reparameterization.

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Spatial Co-Occurrence (`Fr`):** `Not applicable (single-label)` — even on `32×32` classification without co-occurring boxes, setting $h(w) = w$ and adding Fisher/Variational weight noise degrades retain error $D_r$ from `0.0%` (`Retrain`) to `4.8%–11.7%` and raises $D_{\text{test}}$ error by `+3.4%` to `+10.0%` (`Tables 1–2`), while leaving `2.6–458.1 kNATs` of vacuous residual bound.
- **BatchNorm Workaround (`Sec. 5`):** Explicitly **freezes BatchNorm running mean and variance to disjoint `CIFAR-100`/`Lacuna-100` pre-training** during fine-tuning and unlearning (`p. 6`), confirming that standard mutable BN running statistics break selective forgetting (`DP4`) — a luxury unavailable when no disjoint pre-training cohort exists (`Sec. 6`, `App. B.1`).

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Image-level classification` | `MNIST`, `CIFAR-10`, `Lacuna-10` (`32×32`, `All-CNN` & `0.5× ResNet-18`); `0` box detection tasks. |
| **Q2** | **Unlearning Granularity** | `Multi-granularity (Sample + Class)` | `100`-sample cohort scrubbing + full class `'5'` forgetting (`Tables 1–2`); `0` hospital/site tasks. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (single-label)` | Single-label `32×32` images; pure weight noise still degrades $D_r$ up to `11.7%` (`Table 2`). |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Standard complete labels` (`BN frozen to disjoint pre-train`) | Freezes BN running moments to disjoint `CIFAR-100`/`Lacuna-100` (`Sec. 5`); disables data augmentation (`App. B`). |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Multi-seed exact gold (>=3 seeds)` | Reports `mean ± std` over `3` random seeds against exact `Retrain (target)` (`Tables 1–2`). |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `Uncalibrated AUC only` *(entropy histograms + `1`-seed `kNAT` weight bound)* | Visualizes output entropy (`Streisand Effect`, `Figs. 4, 9`); **no** calibrated shadow `LiRA` or `TPR@1% FPR`. |
| **Q7** | **Adversarial Relearning Durability Check** | `Fine-tuning relearning check` | **Introduces `Re-learn time (in epochs)`** (`50` epochs on $D$, `Figs. 5, 10`), exposing superficial head/gradient baselines. |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU`
1. **Establishes the `Streisand Effect` (`PF01`, `UGAP02`, `UGAP06`):** `Sec. 5.4` and `Figs. 4, 9` prove two foundational facts central to `EAU`: **(a)** on sample/cohort removal (`Scrub 100`), `Retrain` has `15.3%–29.0%` error on $D_f$ rather than `100%` (forcing `mAP_forget -> 0` on sample/site unlearning *over-unlearns* relative to `gold`), and **(b)** `Random Labels` / `Hiding` push forgotten predictions to unnatural degenerate entropies that *increase* membership distinguishability (`Streisand Effect`) — directly motivating `EAU`'s gold-matched `SmoothL1` logit suppression (`DP2`) and `KL_forget`.
2. **Originates Adversarial Relearning Durability (`H4`, `R_k`, `UGAP05`):** `Figs. 5, 10` demonstrate that `Finetune`, `Negative Gradient`, `Random Labels`, and `Hiding` merely mask surface activations and relearn $D_f$ within `1–5` epochs, directly motivating `EAU`'s `k ∈ {1, 3, 5}` fine-tuning recovery metric $R_k$ (`STEP-U23`).
3. **Why Fisher/Variational Weight Noise Fails Dense Detectors (`UGAP01`, `DP3`, `DP4`):** Injecting isotropic/diagonal-FIM weight noise without moving weights (`h(w) = w`) already costs up to `+10%` test error on `32×32` classifiers (`Table 2`) and destroys multi-scale `DFL` box regression heads on `1280px` `YOLO11s`, whereas `EAU` performs deterministic retain-orthogonal gradient updates (`DP3`) plus post-unlearning `recalibrate_bn` (`DP4`) without requiring disjoint pre-training.
