# `UPAP0027` — Inexact Unlearning Needs More Careful Evaluations to Avoid a False Sense of Privacy (`U-LiRA`)

- **Citation:** Jamie Hayes, Ilia Shumailov, Eleni Triantafillou, Amr Khalifa, and Nicolas Papernot (2025), *2025 IEEE Conference on Secure and Trustworthy Machine Learning (SaTML)*, pp. `497–519`, `DOI: 10.1109/SATML64287.2025.00034` (`Google DeepMind`)
- **Screening Code:** `INC-METH` (`Per-Example Unlearning-LiRA [U-LiRA] & Retain-Privacy Onion Audit Anchor — Query-U4`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. IV-B, V-A`, `App. D1`):** Large-scale privacy auditing of inexact unlearning on **`2D` image classification** (**`CIFAR-10`**, `50%` splits without augmentation, `256 × 40 = 10,240` unlearned models) and **generative LLM instruction tuning** (**`LIMA`** `1,000` pairs + `300` handcrafted `random`/`PII`/`poison` pairs, `2,400` unlearned models). **Zero 2D/3D bounding-box object detection, pixel segmentation, or medical imaging.**
- **Architectures & Audited Methods (`Secs. IV-A, V-A`):** **`ResNet-18`** (`CIFAR-10`, auditing `7` methods: `CF-k`, `EU-k`, `NegGrad`, `GradDesc`, `NegGrad+`, `SPARSITY` [`l1-sparse MU`], and `SCRUB`) and **`PaLM 2 S` (`Bison`)** (`auditing NegGrad and GradDesc`).

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity (`Secs. IV-B, V-B`, `App. D1`):** **Sample** (`200` random examples from `CIFAR-10` class `5` [`replicated on classes 1 & 9`]; `100`-example `random`, `PII`, or `poison` subsets on `PaLM 2`; `0` full-class or multi-hospital site removal).
- **Evaluation Protocol (`Secs. III-C, IV-C, V-C`, `Alg. 1`):** Compares strongest **population `U-MIA`** (`Kurmanji 2023` target-loss logistic regression) against **per-example `U-LiRA`** (`N = 128` `in-forget` and `N = 128` `out-of-training` shadow models per sample on `CIFAR-10`; `10` shadow / `10` target on `PaLM 2`) using balanced attack accuracy (`p_member > 1/2`), per-example $p_{\text{member}}$ empirical CDFs on **both $D_f$ (`Fig. 2`) and $D_r$ (`Fig. 3`)**, `3`-way (`forget`/`retain`/`test`) hypothesis testing (`App. D2`, `Fig. 11`), and `KDE` vs Gaussian fit checks (`Fig. 8`). **Reports `p_member > 0.5` balanced accuracy rather than `TPR@1% FPR` and omits relearning checks (`R_k`).**

---

## 3. Core Mathematical Formulation (`U-LiRA`) & Five Landmark Findings (`Secs. III–VII`)

1. **Per-Example `U-LiRA` Formulation (`Sec. III-C`, `Eqs. 1–3`, `Alg. 1`):**
   - Models the **unlearned world** $Q_1 = \{\theta \leftarrow \mathcal{U}(\mathcal{A}(D \cup \{z\}), z)\}$ against the **exact retrained world** $Q_0 = \{\theta \leftarrow \mathcal{A}(D \setminus \{z\})\}$, fitting per-example Gaussians $\mathcal{N}(\mu_1, \sigma_1^2)$ and $\mathcal{N}(\hat{\mu}_0, \hat{\sigma}_0^2)$ over logit-rescaled confidences $\phi(f(x;\theta)_y) = \log\frac{f(x;\theta)_y}{1 - f(x;\theta)_y}$:
     $$p_{\text{member}}(z) = \frac{\mathcal{N}(o;\mu_1,\sigma_1^2)}{\mathcal{N}(o;\mu_1,\sigma_1^2) + \mathcal{N}(o;\hat{\mu}_0,\hat{\sigma}_0^2)}$$
2. **Population `U-MIAs` Overestimate Privacy by `2–3×` (`Fig. 1`, `Fig. 4`):** Population `U-MIA` drops `<55%` on `SCRUB` and `SPARSITY`, falsely suggesting near-complete privacy, whereas per-example **`U-LiRA` exposes `2–3×` larger attacker advantage over chance** across all `7` vision methods (preserving relative method order, `Sec. IV-Da`) and **`>=80%` `U-LiRA` accuracy on `PaLM 2` `PII`/`poison` across all `10` epochs (`Fig. 4`, `Fig. 12`)**.
3. **Retain-Set Privacy Onion Effect (`Sec. IV-Dc`, `Fig. 3`):** Fine-tuning on $D_r$ during unlearning **increases membership leakage on `>50%` of retained samples under `SCRUB`/`SPARSITY` and nearly `70%` under `NegGrad+`**!
4. **Non-Uniform Forgetting Rates, Over-Unlearning Flip & Data-Order Variance (`Secs. VI, VII-a`, `Figs. 4c, 5–7, 13`):** Random strings overlap $Q_0$ at epoch `2` (`Fig. 13`) then **over-unlearn back to `100%` `U-LiRA` separability by epochs `3–10`**; mini-batch ordering alone induces wide per-sample $p_{\text{member}}$ variance (`Figs. 5–6`), and even per-sample `"U-LiRA-aware"` early stopping still leaks at `>75%` accuracy (`Fig. 7`).
5. **Non-Gaussian Logit Skewness Pitfall (`Sec. VII-b`, `Fig. 8`):** Unlearning can create bimodal/skewed logit tails where Gaussian `U-LiRA` underperforms (`58%` toy / `50.1%` real `CIFAR-10`) relative to non-parametric **`KDE` likelihood-ratio (`~80%` / `55.6%`)**.

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Scope:** Single-label `CIFAR-10` & prompt-response `LLM` privacy auditing; `0` spatial multi-object box co-occurrence (`Fr`), `0` partial-label masking, and `0` explicit `BatchNorm` running-stat recalibration (`DP4`).

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `2D image classification & LLM (audit anchor)` | `CIFAR-10` `ResNet-18` (`10,240` runs) & `PaLM 2` (`2,400` runs); `0` box detection. |
| **Q2** | **Unlearning Granularity** | `Sample (200-sample & 100-sample subsets)` | Evaluates subset sample forgetting (`Secs. IV-B, V-B`); `0` full-class or site deletion. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (single-label / text)` | `0` dense multi-object spatial supervision; exposes retain-set privacy damage (`Fig. 3`). |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Complete labels; no-aug SGD (BN: not reported)` | Standard `ResNet-18` training (`Sec. IV-B`); `0` `_MaskedBCE` or `DP4` `BN` analysis. |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Multi-seed exact gold (N=128 CIFAR-10, N=20 LLM)` | Constructs exact out-of-training retrained distributions $Q_0$ across hundreds of splits. |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `Per-example shadow U-LiRA (+ KDE check)` | `Alg. 1` per-example likelihood ratio on $D_f$ & $D_r$ (`balanced acc` & $p_{\text{member}}$ CDFs). |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Audits black-box `U-LiRA` distinguishability only; `0` weight-space relearning (`R_k`). |

---

## 6. Direct Relevance to `UGAP06`, `STEP-U30` (`LiRA`), and `EAU`
1. **Primary Methodological Foundation for `UGAP06` & `STEP-U30`:** Directly proves why population loss/entropy MIAs (`used across UPAP0020, UPAP0022, UPAP0023, UPAP0026`) give a `2–3×` false sense of privacy (`Fig. 1`), anchoring `EAU`'s per-example shadow-calibrated `LiRA` (`STEP-U30`, upgraded with `UPAP0012`'s `TPR@1% FPR` operating point) and complementing it with `STEP-U23`'s white-box `R_k` relearning durability check (`which UPAP0027 omits`).
2. **Explains Why `SCRUB` & `NegGrad+` Degrade Both Forget & Retain Privacy (`Figs. 3, 13` $\to$ `EAU` `DP2`+`DP3`):** Unconstrained retain fine-tuning in `NegGrad+`/`SCRUB` overfits $D_r$ (`worsening privacy on 50%–70% of retain examples`, `Fig. 3`) while unbounded ascent flips $Q_1$ past $Q_0$ (`Fig. 13`), motivating `EAU`'s bounded `DP2` anchor-teacher `SmoothL1` regularization + `DP3` orthogonal neck projection (`plus retain-MIA control monitoring in STEP-U30`).
