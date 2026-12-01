# `UPAP0015` — Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift

- **Citation:** Sergey Ioffe and Christian Szegedy (2015), *Proceedings of the 32nd International Conference on Machine Learning (ICML 2015), JMLR W&CP*, vol. 37, pp. 448–456, `arXiv:1502.03167`
- **Screening Code:** `INC-METH` (`Foundational Population-Moment & BN Training/Eval Mechanics Anchor for DP4 — SEED-14b`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. 4.1–4.2`, `Figs. 1–4`):**
  1. **2D Image Classification:** **MNIST** (`28×28`, `50k` steps, `m = 60`, `Fig. 1`) and **ImageNet (`ILSVRC2012`)** (`1,000` classes, `50k` val + test server, `Figs. 2–4`).
  - **Crucial Scope Fact:** Foundational deep-learning normalization anchor (**not** an unlearning paper), with **zero 2D/3D bounding-box object detection, segmentation, or clinical medical imaging evaluations**.
- **Architectures (`Secs. 4.1–4.2`):** `3`-hidden-layer sigmoid MLP (`MNIST`) and **BN-Inception** (`13.6M` parameters, matching baseline `72.2%` top-1 in `14×` fewer steps `BN-x5`, reaching `74.8%` single-crop top-1 `BN-x30` and `4.82%` ensemble top-5 test error).

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity:** `Not Applicable (Methodological BN Mechanics Anchor)`.
- **Evaluation Protocol (`Secs. 4.1–4.2`, `Figs. 1–4`):** Tracks internal activation `{15, 50, 85}`th percentile stability (`Fig. 1b–c`), single-crop top-1 convergence speed (`Figs. 2–3`), and multi-crop / `6`-model ensemble top-1 & top-5 error on `ILSVRC2012` (`Fig. 4`).

---

## 3. Core Mathematical Formulation (`Secs. 3, 3.1–3.3`, `Algorithms 1–2`)

1. **Mini-Batch Convolutional Normalization & Scale Invariance (`Sec. 3, 3.2–3.3`, `Algorithm 1`):**
   - For convolutional feature maps of spatial size $p \times q$ over mini-batch size $m$, pools $m' = m \cdot pq$ activations per channel (`Sec. 3.2`) to compute differentiable mini-batch moments and affine outputs (`canceling pre-BN linear bias b`):
     $$\mu_{\mathcal{B}} = \frac{1}{m'}\sum_{i=1}^{m'} x_i, \qquad \sigma_{\mathcal{B}}^2 = \frac{1}{m'}\sum_{i=1}^{m'}(x_i - \mu_{\mathcal{B}})^2, \qquad y_i = \gamma\,\frac{x_i - \mu_{\mathcal{B}}}{\sqrt{\sigma_{\mathcal{B}}^2 + \epsilon}} + \beta$$
     satisfying scale invariance $\mathrm{BN}((aW)u) = \mathrm{BN}(Wu)$ and $\frac{\partial \mathrm{BN}((aW)u)}{\partial (aW)} = \frac{1}{a}\frac{\partial \mathrm{BN}(Wu)}{\partial W}$ (`Sec. 3.3`).
2. **Train-vs-Inference Population Moment Persistence (`Sec. 3.1`, `Algorithm 2`, `Sec. 5`):**
   - Because mini-batch coupling is undesirable at test time, inference freezes weights and replaces mini-batch normalization with **stored training-population expectations** (`Algorithm 2`, lines `10–11`):
     $$\mathrm{E}[x] \leftarrow \mathrm{E}_{\mathcal{B}}[\mu_{\mathcal{B}}], \qquad \mathrm{Var}[x] \leftarrow \frac{m'}{m' - 1}\,\mathrm{E}_{\mathcal{B}}[\sigma_{\mathcal{B}}^2], \qquad y = \frac{\gamma}{\sqrt{\mathrm{Var}[x] + \epsilon}}\,x + \left(\beta - \frac{\gamma\,\mathrm{E}[x]}{\sqrt{\mathrm{Var}[x] + \epsilon}}\right)$$
     explicitly noting in `Sec. 5` (`p. 8`) that adapting to shifted data distributions requires recomputing $\mathrm{E}[x]$ and $\mathrm{Var}[x]$ via `Algorithm 2`.

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Cross-Sample Mini-Batch Coupling (`Secs. 3, 4.2.1`):** Highlights that in `train` mode `BN(x_i)` is **not** a function of $x_i$ alone, but couples all examples inside mini-batch $\mathcal{B}$ (`acting as a stochastic regularizer`) and continuously writes batch statistics into running population buffers.

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Image-level classification` *(foundational BN anchor)* | `MNIST` & `ImageNet` (`ILSVRC2012`, `BN-Inception`); `0` box detection tasks. |
| **Q2** | **Unlearning Granularity** | `Not applicable (BN mechanics anchor)` | Defines `BN` forward/backward (`Alg. 1`) and population inference (`Alg. 2`). |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (single-label)` | Spatial $p\times q$ pooling per feature map (`Sec. 3.2`). |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Defines exact unbiased population BN estimation (Alg. 2)` | Formalizes $\mathrm{E}_{\mathcal{B}}[\mu_{\mathcal{B}}]$ & $\frac{m}{m-1}\mathrm{E}_{\mathcal{B}}[\sigma_{\mathcal{B}}^2]$ (`Alg. 2`). |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Not applicable (foundational optimization anchor)` | Standard `ILSVRC2012` validation/test server protocol (`Figs. 3–4`). |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `None` (`not reported`) | Pre-dates MIA literature (`2015`). |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Not an unlearning study. |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU` (`set_bn_eval` + `bn_recalibrate`)
1. **Explains Two Subtle `BatchNorm` Failure Modes in Detector Unlearning (`odunlearn/unlearn/methods.py:5-7, 44-56, 136-152`):**
   - **Contamination During `forget_loader` Forward Passes (`set_bn_eval`):** By `Algorithm 1–2`, leaving `YOLO11s` BN layers in PyTorch `train()` mode during unlearning causes every forward pass on `fb` (`forget_loader`) to overwrite `running_mean` and `running_var` with forgotten-site/class activations (`contamination`) while coupling `fb` mini-batch statistics across samples. Hence `odunlearn` enforces `set_bn_eval(s)` inside `fresh_student` (`methods.py:44-56`) and `relearn_curve` (`relearn.py:27`).
   - **Exact Unbiased Retain Population Recomputation (`DP4`, `bn_recalibrate`):** `bn_recalibrate` (`methods.py:136-152`) implements `Algorithm 2` (`lines 10–11`) verbatim on `retain_loader` by resetting running stats and setting `m.momentum = None` (exact cumulative average $\mathrm{E}_{\mathcal{B}}[\mu_{\mathcal{B}}]$ and unbiased $\frac{m'}{m'-1}\mathrm{E}_{\mathcal{B}}[\sigma_{\mathcal{B}}^2]$) so inference moments match a detector that never observed $D_f$.
