# `UPAP0012` — Membership Inference Attacks From First Principles (`LiRA`)

- **Citation:** Nicholas Carlini, Steve Chien, Milad Nasr, Shuang Song, Andreas Terzis, and Florian Tramèr (2022), *2022 IEEE Symposium on Security and Privacy (SP)*, `arXiv:2112.03570` (code: `github.com/tensorflow/privacy/tree/master/research/mi_lira_2021`)
- **Screening Code:** `INC-METH` (`Foundational Low-FPR Privacy Auditing Anchor for STEP-U30 — SEED-12`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. III-B, V, VI-D, VII-A`, `App. B.C–D`, `Tables I–VIII`):**
  1. **2D Image Classification:** **CIFAR-10** (`50k`), **CIFAR-100** (`50k`), **CINIC-10** (`270k` CIFAR+ImageNet split for disjoint/domain-shifted shadow tests `Sec. VI-D`), and **ImageNet** (`~1.28M`, `50%` train split).
  2. **Language Modeling & Tabular Benchmarks:** **WikiText-103** (`1M` sentences) + **Purchase** and **Texas** (`Tables VII–VIII`).
  - **Crucial Scope Fact:** Pure membership-inference auditing work (**not** an unlearning algorithm), with **zero 2D/3D bounding-box object detection, pixel segmentation, or clinical medical imaging benchmarks**.
- **Architectures (`Secs. V, VI-E, VII-A`):** `CNN-16/32/64`, `Wide ResNet` (`WRN28-1/2/10`), `VGG16`, `ResNet-18/34/50`, `DenseNet-121`, `Inception-v3`, `MobileNet-v2`, and `GPT-2` small.

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity:** **Sample Membership Auditing** — tests whether an individual example $(x, y)$ belonged to $D_{\text{train}}$ (`Qin`) vs $D \setminus \{(x,y)\}$ (`Qout`).
- **Low-FPR Evaluation Mandate (`Sec. III-B`, `Figs. 1–2`, `Table I`):** Proves balanced accuracy and `ROC-AUC` are flawed average-case metrics: Yeom et al.'s raw `LOSS` attack (`-ℓ(f(x), y) > τ`) achieves `59.4%–60%` balanced accuracy on CIFAR-10 yet **`0.0%` `TPR` at `0.1%` and `0.001%` `FPR`** (`48%` precision on the `1%` lowest-loss points, acting only as a *non-membership* detector). Mandates **log-log ROC curves** and **`TPR` at strict low `FPR` (`0.1%`, `0.001%`, `1%`)** across `10` independent target runs (`N = 256` shadows; `64` on ImageNet).

---

## 3. Core Mathematical Formulation (`Sec. IV`, `Eqs. 2–4`, `Algorithm 1`, `Secs. VI-A–C`)

1. **Logit-Scaled Gaussian Normality (`Sec. IV-C`, `Sec. VI-A`, `Figs. 4, 8`):**
   - Raw probabilities $f(x)_y \in [0,1]$ and cross-entropy $-\log f(x)_y$ are heavily skewed, whereas numerically stable **logit scaling** (or pre-Softmax hinge margin $z(x)_y - \max_{y'\neq y} z(x)_{y'}$) is well modeled by per-example Gaussians:
     $$\phi\bigl(f(x)_y\bigr) = \log f(x)_y - \log \sum_{y'\neq y} f(x)_{y'} = z(x)_y - \mathrm{LogSumExp}_{y'\neq y}\, z(x)_{y'}$$
2. **Online & Offline Neyman–Pearson Likelihood Ratio Tests (`Algorithm 1`, `Eqs. 2–4`):**
   - **Online `LiRA`:** Fits $\mathcal{N}(\mu_{\text{in}}, \sigma_{\text{in}}^2)$ and $\mathcal{N}(\mu_{\text{out}}, \sigma_{\text{out}}^2)$ per example $(x,y)$ across $N/2$ `IN` and $N/2$ `OUT` shadow models (queried over $m \in \{2, 18\}$ mirror/shift augmentations, `Table III`):
     $$\Lambda_{\text{on}}(f; x, y) = \frac{p\bigl(\phi(f(x)_y)\,\big|\,\mathcal{N}(\mu_{\text{in}}, \sigma_{\text{in}}^2)\bigr)}{p\bigl(\phi(f(x)_y)\,\big|\,\mathcal{N}(\mu_{\text{out}}, \sigma_{\text{out}}^2)\bigr)}$$
     reaching **`8.4%` (`CIFAR-10`) and `27.6%` (`CIFAR-100`) `TPR @ 0.1% FPR`** (`10×+` above Shokri `0.3%`, Song & Mittal `0.1%`, Yeom `0.0%`, `Table I`).
   - **Offline `LiRA` (`Eq. 4`):** Uses *only* `OUT` shadow models via one-sided test $\Lambda_{\text{off}} = 1 - \Pr\bigl[Z > \phi(f(x)_y)\bigr]$ with $Z \sim \mathcal{N}(\mu_{\text{out}}, \sigma_{\text{out}}^2)$ (`7.1%` CIFAR-10 and `22.3%` CIFAR-100 `TPR @ 0.1% FPR`, `Tables II, V`).
3. **Global Variance Pooling for Few Shadow Models (`Sec. VI-B`, `Fig. 9`, `App. B.B`, `Fig. 17`):**
   - When $N < 64$ shadow models are affordable, keeping per-example $\mu(x,y)$ while pooling $\sigma^2$ **globally across examples** prevents small-sample variance collapse and matches `256`-shadow `TPR @ 0.1% FPR` with as few as **`16` shadow models**.

---

## 4. Entanglement, Co-Occurrence, Partial-Label & Domain-Shift Findings
- **Spatial Co-Occurrence (`Fr`):** `Not applicable (single-label)` — requires adapting the scalar statistic $\phi(f(x)_y)$ to multi-anchor per-image detection loss (`odunlearn/mia.py`).
- **Domain-Shift & Outlier Vulnerability (`Secs. VI-D, VII-B`, `Figs. 10, 13`):** Demonstrates that domain-shifted (`CINIC-10`) and noisy/rare-label examples suffer markedly larger IN–OUT separation $d = |\mu_{\text{in}} - \mu_{\text{out}}| / (\sigma_{\text{in}} + \sigma_{\text{out}})$, explaining why hospital-specific OPG radiographs and rare dental findings are disproportionately exposed at low FPR.

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Image-level classification` *(+ `GPT-2` LM & tabular)* | `CIFAR-10/100`, `CINIC-10`, `ImageNet` (`Sec. V`); `0` object detection or segmentation tasks. |
| **Q2** | **Unlearning Granularity** | `Not applicable (Sample-membership auditing anchor)` | Audits training-set membership `(x, y) ∈ D_train`; `0` unlearning update algorithms. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (single-label)` | Single-label logit confidence $\phi(f(x)_y)$ (`Sec. VI-A`). |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Standard complete labels` *(analyzes OOD/label noise in `Sec. VII-B`)* | Uses full SOTA augmentations, weight decay, and BN (`Secs. II-A, VI-E`); `Fig. 13` shows OOD vulnerability. |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Multi-seed exact gold (>=3 seeds)` *(`N = 64–256` exact `OUT` models × `10` target seeds)* | Directly estimates exact leave-out distribution $Q_{\text{out}}(x,y)$ across `10` target runs (`Sec. V`). |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `Calibrated shadow/gold LiRA with TPR at low FPR` | **Originates `LiRA`** (`TPR @ 0.1%` & `0.001% FPR`, log-ROC, per-example calibration, `Table I`). |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Black-box/white-box (`App. A.B`) membership audit only; `0` fine-tuning relearning tests. |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU` (`STEP-U30`)
1. **Mandates Calibrated `TPR@1% FPR` Over Raw Loss `AUC` (`UGAP06`, `odunlearn/mia.py:1-34`):** Directly explains why uncalibrated `score = -loss` (`mia.py:21`) is inadequate and why `EAU` pairs gold-calibrated single-reference scoring (`loss_gold - loss_model`, `Watson et al. 2021` analogue in `mia.py:23`) with `TPR@1%` and `TPR@5% FPR` alongside `AUC -> 0.50`.
2. **Blueprint for `STEP-U30` Shadow-Detector `LiRA` (`K >= 8` Shadows + Global Variance + Mirror Queries):** `Sec. VI-B` (`Figs. 9, 17`) and `Sec. VI-C` (`Table III`) provide three exact design rules for `STEP-U30` on T4 GPUs: **(i)** use **offline / gold-`OUT` calibration** (`Eq. 4`) with per-OPG mean $\mu_{\text{out}}(x)$ across $K \ge 8$ shadow `YOLO11s` detectors, **(ii)** **pool variance $\sigma_{\text{out}}^2$ globally** across radiographs because $K < 64$, and **(iii)** query original + horizontal-flip (`2` queries, matching `hflip` in `loaders.py`) to maximize low-FPR audit power.
