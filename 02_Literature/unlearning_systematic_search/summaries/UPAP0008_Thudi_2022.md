# `UPAP0008` — Unrolling SGD: Understanding Factors Influencing Machine Unlearning

- **Citation:** Anvith Thudi, Gabriel Deza, Varun Chandrasekaran, and Nicolas Papernot (2022), *2022 IEEE 7th European Symposium on Security and Privacy (EuroS&P)*, pp. 303–319, `10.1109/EUROSP53844.2022.00027` (code: `github.com/cleverhans-lab/unrolling-sgd`)
- **Screening Code:** `INC-METH` (`Core Shipped Baseline & Theory Seed — SEED-08`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. 6.1, 7, 8`, `Tables 1–4`):**
  1. **2D Image Classification:** Single-batch / single-datapoint removal on **CIFAR-10** and **CIFAR-100** (`60,000` `32×32×3` images, `10` and `100` classes).
  2. **NLP Binary Sentiment Classification:** **IMDb** movie reviews (`25,000` train / `25,000` test truncated to `512` tokens).
  - **Crucial Scope Fact & Training Restrictions (`Sec. 9`):** **Zero 2D/3D object detection, pixel segmentation, or medical imaging tasks.** Furthermore, vision experiments explicitly disable **(i)** learning-rate schedulers (constant $\eta$), **(ii)** all data augmentation, and **(iii)** momentum / Adam optimizers (`plain SGD only`, reducing ResNet-18 CIFAR-10 accuracy from `93%` to `76.89%–77.11%`, `Tables 1, 4`).
- **Architectures (`Secs. 6.1, 7`):** **ResNet-18**, **VGG-19**, and pre-trained **DistilBERT** (`T4 16 GB` GPUs, PyTorch `1.8.1`).

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity (`Secs. 3.1, 4.1, 8.3`):** **Sample** — theoretical derivations analyze removing a single datapoint $x^* \in D$ with batch size $b = 1$ (`Sec. 4.1`), while empirical verification (`Sec. 8.3`) unlearns a single mini-batch $\hat{x}_1$ (`b \in \{32, 64, 128\}`) after $N \in \{0, 10, \dots, 80\}$ pre-training epochs plus $t$ steps (`1` or `5` epochs). **Zero class-level or hospital/site-level unlearning.**
- **Evaluation Protocol (`Secs. 4.3, 8.1–8.4`, `Figs. 2, 9–15`):** Measures weight-space **verification error** $v = \|w'' - w'\|_2$ against naive retraining $M'$ (trained from $M_N$ on $\hat{x}_2, \dots, \hat{x}_t$ omitting $\hat{x}_1$) across `160` vision setups (`Fig. 12`) and `104` Amnesiac setups (`Fig. 14`), Pearson correlation with retrain-free **unlearning error** $e$, test accuracy (`Tables 1–4`), and Song & Mittal (`2021`) **Privacy Risk Score (`PRS`)** (`Figs. 2, 13`).

---

## 3. Core Mathematical Formulation (`Secs. 4–6`, `Eqs. 2–12`)

1. **Verification Error Bounds & Output/Privacy Disconnect (`Sec. 4.1–4.3`, `Lemma 1`, `Corollary 1`):**
   - Under additive step-count-dependent Gaussian noise $g$ and an unlearning update $u_I$ depending *only* on $(w_0, I)$, the average weight-space $\ell_2$ verification error $v = \frac{1}{(n!)^m}\sum_I \|d_I + u_I\|_2$ bounds weight-density discrepancy:
     $$\|P''(w) - P'(w)\|_2 \le L \cdot v$$
   - **Critical Counterexamples (`Secs. 4.2–4.3`):** Weight permutation symmetry preserves identical network outputs (`d_out = 0`) while yielding large $v > 0$ (`Sec. 4.2`), and empirical `PRS` membership inference correlates poorly/non-monotonically with $v$ (`r = -0.29` on CIFAR-10 and `r = -0.02` on CIFAR-100 across `27` Amnesiac triplets, `Fig. 2`).
2. **Taylor Unrolling of SGD & Single-Gradient Ascent Unlearning (`Sec. 5.1`, `Eqs. 4–5`, `Sec. 8.3`):**
   - Expanding $t$ SGD updates around $w_0$ separates order-independent first-order gradients from recursive Hessian-vector products $f(i)$:
     $$w_t \approx w_0 - \eta \sum_{i=0}^{t-1} \left.\frac{\partial L}{\partial w}\right|_{w_0, \hat{x}_i} + \sum_{i=1}^{t-1} f(i), \qquad f(i) = -\eta \left.\frac{\partial^2 L}{\partial w^2}\right|_{w_0, \hat{x}_i}\!\left(-\eta\sum_{j=0}^{i-1}\left.\frac{\partial L}{\partial w}\right|_{w_0, \hat{x}_j} + \sum_{j=0}^{i-1} f(j)\right)$$
   - Reversing the first-order sum yields **single-gradient ascent unlearning**: $w'' = w_t + \frac{\eta m}{b}\left.\frac{\partial L}{\partial w}\right|_{w_0, x^*}$ (instantiated in `Sec. 8.3` for 1-batch removal at $w_{N+t}$ as $w'' = w_{N+t} + \frac{\eta}{b}\left.\frac{\partial L}{\partial w}\right|_{w_{N+t}, \hat{x}_1}$), whereas removing the $t - 1$ Hessian-vector terms containing $x^*$ costs $\sim \frac{1}{b}\times$ full training (`Sec. 5.2`).
3. **Retrain-Free Unlearning Error Proxy & `SD` Loss (`Secs. 5.3, 6.2`, `Eqs. 8–10`):**
   - Approximates the unremoved $\mathcal{O}(\eta^2)$ Hessian series via mean largest Hessian singular value $\sigma_{\text{avg}} = \frac{1}{t}\sum_{i=1}^t \sigma_{1,i}$:
     $$e = \frac{\eta^2 \|w_t - w_0\|_2}{t}\,\sigma_{\text{avg}}\,\frac{t^2 - t}{2}$$
     which correlates strongly with true $v$ (`Pearson r = 0.81–0.998`, `Figs. 9–12`). Because standard $\ell_2$ weight decay fails to shrink $\|w_t - w_0\|_2$ (`Fig. 4`, `Table 3`), the authors penalize logit standard deviation during training:
     $$L_{\text{SD}}(M(x), y) = L_{\text{CE}}(M(x), y) + \gamma \sqrt{\frac{1}{c}\sum_{i=1}^c \bigl(M(x)_i - \mu\bigr)^2}$$

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Spatial Co-Occurrence (`Fr`):** `Not applicable (single-label)` — whole-image/text classification only.
- **Partial Labels & Multi-Site BatchNorm:** `not reported` — requires disabling data augmentation, momentum/Adam, and LR schedules (`Sec. 9`); BatchNorm running-statistic drift during unlearning is never analyzed (`DP4`).

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Image-level classification` *(+ IMDb text classification)* | CIFAR-10/100 (`ResNet-18`, `VGG-19`) & IMDb (`DistilBERT`); `0` box detection or segmentation tasks. |
| **Q2** | **Unlearning Granularity** | `Sample` *(single datapoint $x^*$ / single mini-batch $\hat{x}_1$)* | Unrolls single-point (`Sec. 4.1`) or 1-batch (`Sec. 8.3`) SGD updates; `0` class or hospital/site removal. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (single-label)` | Single-label inputs; no multi-object spatial entanglement. |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Standard complete labels` (`BN: not reported`) | Disables augmentation, LR decay, and Adam/momentum (`Sec. 9`); no partial-label or BN drift handling. |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Single-seed gold` *(per-setup naive retrain $M'$ from $M_N$)* | Computes $v = \|w'' - w'\|_2$ across `160` `(N, t, b, \gamma)` setups (`Fig. 12`), without multi-seed CI bars on test accuracy (`Tables 1–4`). |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `Uncalibrated AUC only` *(single-shadow binned Song & Mittal `2021` `PRS`)* | Uses `1` half-split shadow model (`Sec. 4.3`, `Figs. 2, 13`); **not** calibrated multi-shadow `LiRA` or `TPR@1% FPR`. |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Zero post-unlearning fine-tuning / relearning recovery audits (`H4`). |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU`
1. **Theoretical Anchor for Gradient Ascent Instability (`SEED-08`, `m_grad_ascent` in `odunlearn/unlearn/methods.py:164-174`):** `Eqs. 4–9` prove that first-order gradient ascent leaves behind $\mathcal{O}\bigl(\eta^2 t \sigma_{\text{avg}}\|w_t - w_0\|_2\bigr)$ coupled Hessian-vector interactions that grow with training horizon $t$ and curvature $\sigma_{\text{avg}}$. On pre-trained `AdamW`-optimized `YOLO11s` (`50` epochs with mosaic/augmentations), naive multi-step ascent explodes along high-curvature shared neck/head directions unless bounded by `ascent_cap = 5.0` and retain regularization (`m_grad_ascent`) — and even then lacks orthogonal subspace protection (`DP3`), causing severe `Fr` collateral damage (`UGAP01`).
2. **Why Training-Time `SD` Regularization Cannot Solve Detector Unlearning (`UGAP02`, `DP2`):** Modifying pre-training with $L_{\text{SD}}$ (`Eq. 10`) violates strictly post-hoc deployment on pre-trained detectors, requires plain constant-LR SGD without augmentation (`Sec. 9`), and shrinks logit variance globally across all classes (degrading accuracy up to `40+` points at high $\gamma$, `Tables 1, 4`), whereas `EAU` operates *post-hoc* on standard `AdamW`-trained `YOLO11s` via targeted `SmoothL1` logit suppression (`DP2`) solely on voting forget anchors (`DP1`).
3. **Justifies Output-Space Gold Divergence (`KL_forget`) + Calibrated `LiRA` over Weight-Space $\ell_2$ (`UGAP06`):** `Secs. 4.2–4.3` (`Fig. 2`) prove that weight-space $\ell_2$ distance (`v`) breaks under permutation symmetry and fails to track output-space privacy (`r = -0.29 / -0.02`), directly motivating `EAU`'s function-space `KL_forget` against `3`-seed exact `gold` paired with per-instance `LiRA` (`TPR@1% FPR`) and relearning recovery `R_k`.
