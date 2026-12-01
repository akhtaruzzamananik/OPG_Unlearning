# `UPAP0006` — Towards Unbounded Machine Unlearning (`SCRUB` & `NegGrad+`)

- **Citation:** Meghdad Kurmanji, Peter Triantafillou, Jamie Hayes, and Eleni Triantafillou (2023), *37th Conference on Neural Information Processing Systems (NeurIPS 2023)*, `arXiv:2302.09880` (code: `github.com/Meghdad92/SCRUB`)
- **Screening Code:** `INC-METH` (`Core Shipped Baseline Seed — SEED-06`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. 2, 5`):** Strictly **single-label 2D Image Classification** (`32×32` images, **data augmentation disabled**, `Sec. 9`, `Sec. 11.2`) framed across three application-dependent desiderata: *(1) Removing Biases (`RB`, maximize forget error)*, *(2) Resolving Confusion (`RC`, erase symmetric class `0 <-> 1` mislabeling)*, and *(3) User Privacy (`UP`, match exact `Retrain` forget error to defend `MIA`/`LiRA`)*. **Zero 2D/3D object detection, segmentation, or clinical datasets.**
- **Datasets & Architectures (`Sec. 5.1`, `Sec. 9`, `Sec. 13`):** **CIFAR-5 / CIFAR-10 / CIFAR-100** and **Lacuna-5 / Lacuna-10** (`VGG-Faces` subset resized to `32×32`) on **All-CNN** (with `BatchNorm`), **ResNet-18**, and **VGG16+BN** (`138M` parameters on CIFAR-100, `Tables 4–5`).

---

## 2. Unlearning Granularity & Experimental Protocol
- **Granularity (`Sec. 5.1`, `Sec. 13`):** **Class unlearning** (entire class `5` = `10%` of CIFAR-10/Lacuna-10; class `0` = `400` images of CIFAR-100) and **Selective (sample-subset) unlearning** (`25` samples in CIFAR-5/Lacuna-5; `100–200` samples of class `5` in CIFAR-10; `10–20` samples in CIFAR-100). **Zero hospital/site (`client`) unlearning.**
- **Multi-Seed Protocol:** `3` random seeds (`mean ± std`, `Tables 1–2, 7–28`; `10` runs in `Table 5`; `5` target seeds in `LiRA` `Fig. 4`).

---

## 3. Core Mathematical Objective (`SCRUB`, `SCRUB+R`, & `NegGrad+`)

1. **Selective Teacher-Student Contrastive KL (`Sec. 3.1`, `Eq. 3`):**
   - Initializes student $w_u \leftarrow w_o$ (frozen original teacher $w_o$) and defines softmax output divergence $d(x; w_u) = D_{\mathrm{KL}}\bigl(p(f(x; w_o)) \parallel p(f(x; w_u))\bigr)$:
     $$\min_{w_u}\; \frac{\alpha}{N_r}\sum_{x_r \in D_r} d(x_r; w_u) + \frac{\gamma}{N_r}\sum_{(x_r, y_r) \in D_r} \ell_{\mathrm{CE}}\bigl(f(x_r; w_u), y_r\bigr) - \frac{1}{N_f}\sum_{x_f \in D_f} d(x_f; w_u)$$
2. **Alternating `MAX` / `MIN` + Trailing `MIN` Schedule (`Algorithms 1–3`, `Table 3`, `Fig. 6`):**
   - Joint min-max optimization oscillates (`Sec. 3.1`, `Sec. 8`); `SCRUB` therefore interleaves **`MAX-STEPS` (`2–10` epochs) of `DO-MAX-EPOCH`** ($w_u \leftarrow w_u + \epsilon \nabla_{w_u} \frac{1}{|b|}\sum_{x_f} d(x_f; w_u)$) with **`DO-MIN-EPOCH`** updates on $D_r$, followed by **trailing retain-only `DO-MIN-EPOCH` epochs** (`STEPS > MAX-STEPS`) to repair retain utility (`7.84×` faster than `Retrain` on ResNet CIFAR-10, `Table 6`).
   - **Direct `odunlearn` Instantiation (`unlearn/methods.py:203-225`):** `m_scrub` implements this exact two-phase schedule on dense YOLO classification logits under `run_steps` (`5` forget passes): on even steps (`max_every = 2`) in the first half (`max_steps_frac = 0.5`), minimizes $-\min(\overline{\mathrm{KL}}_{\mathrm{Bern}}(\sigma(z_s(x_f)), \sigma(z_t(x_f))),\, 2.0)$, and on all remaining steps minimizes $\overline{\mathrm{KL}}_{\mathrm{Bern}}(\sigma(z_s(x_r)), \sigma(z_t(x_r))) + \gamma\,\mathcal{L}_{\text{task}}(x_r)$ (`\gamma = 1.0`).
3. **Streisand Over-Unlearning & `SCRUB+R` Rewinding (`Sec. 3.2`, `Table 2`, `Table 23`):**
   - Proves empirically that driving forget error *above* `Retrain` **destroys privacy**: on ResNet CIFAR-10 selective unlearning (`Table 23`), raw `SCRUB` overshoots forget error to **`71.67%` vs `Retrain = 29.33%`**, inflating `Basic MIA` accuracy from `65.33%` (`Original`) to **`78.00%`** (`Retrain = 54.00%`). `SCRUB+R` checkpoints every epoch and rewinds to the checkpoint matching a same-distribution validation set's final error (`58.67%` MIA).
4. **Strong `NegGrad+` Baseline (`Sec. 5.1`, `Sec. 9`, `Eq. 4`):**
   - Introduces balanced retain-descent + forget-ascent $\mathcal{L}(w) = \beta \mathcal{L}_{\mathrm{CE}}(D_r) - (1-\beta)\mathcal{L}_{\mathrm{CE}}(D_f)$ (`\beta \in [0.95, 0.9999]`), corresponding to `odunlearn`'s `m_grad_ascent` (`methods.py:164-174`).

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Spatial Co-Occurrence (`Fr`):** `Not applicable (single-label)` in `UPAP0006` (`32×32` single-object images). When applied to multi-object dense detectors (`m_scrub`), whole-image max-KL on $x_f$ pushes **all** anchors and classes away from $w_o$, directly damaging co-occurring retained objects (`Fr`, `ERR-U1`).
- **Partial Labels & Multi-Site BatchNorm:** Uses `BatchNorm` in `All-CNN`, `ResNet-18`, and `VGG16+BN`, but **never analyzes `BatchNorm` running-stat drift during alternating max/min steps** (`not reported`), nor partial-label multi-site masking.

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Image-level classification` | `32×32` CIFAR-5/10/100 & Lacuna-5/10 (`ResNet-18`, `All-CNN`, `VGG16+BN`); `0` detection tasks. |
| **Q2** | **Unlearning Granularity** | `Multi-granularity (Class + Sample)` | Evaluates both full-class and selective within-class sample removal (`Sec. 5.1`); `0` site/hospital tasks. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (single-label)` | Single-label classification only. |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Standard complete labels` (`BN: not reported`) | Complete labels; BN running-stat contamination during max-steps not controlled or reported. |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Multi-seed exact gold (>=3 seeds)` | Compares against exact `Retrain` across `3–10` seeds (`Tables 1–28`) and explicitly distinguishes `RB` (`max error`) from `UP` (`match Retrain error`). |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `Multi-shadow LiRA + TPR@low-FPR` | `Sec. 11.2` (`Fig. 4`, pp. 19–20): adapts Carlini `LiRA` with `256` shadow models × `10K` unlearned runs and evaluates log-log ROC `TPR` at `FPR ∈ [10^{-3}, 1]` (`Original AUC = 0.92` -> `SCRUB/+R = 0.72–0.74`). |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Zero post-unlearning fine-tuning recovery / relearning experiments (`H4`). |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU`
1. **Direct Theoretical Support for Gold-Relative Evaluation & Over-Unlearning (`PF01`, `PF02`, `UGAP05`):** `SCRUB`'s `UP` analysis (`Table 23`: `SCRUB` forget error `71.67%` vs `Retrain 29.33%` *worsening* MIA to `78.00%`) directly validates `EAU`'s core principle that **overshooting `gold` leaks membership via the Streisand effect**, justifying `|dF|` and `A_goldcal -> 0.50` over raw `AP_forget -> 0`.
2. **Why `SCRUB` Breaks on Dense Multi-Object Detectors (`UGAP01`, `UGAP02`, `UGAP04`):**
   - **No Spatial Anchor Decoupling (`UGAP01`, `H2`):** On an OPG containing both `HC01_Caries` (forget) and `HC02_Periapical` / `HC05_Implant` (retain), `SCRUB`'s forget step (`-KL(p_t(x_f) || p_s(x_f))`) repels predictions globally across all `33,600` anchors and all `5` classes, inducing collateral erasure on `Fr` and unbounded box drift.
   - **Anchor-Mean Probability KL Dilution (`UGAP02`, `DP1`–`DP2`):** Uniformly averaging Bernoulli KL across `>99%` background anchors dilutes foreground gradients and suffers probability-space vanishing gradients near `conf = 0.001`.
   - **Unbounded Divergence vs `StyleBank` & `DP4` (`UGAP04`):** `SCRUB+R` requires per-epoch checkpointing and a clean matched-distribution validation set to guess where to stop; `EAU` replaces unstable min-max ascent with bounded positive distillation toward a restyled teacher (`StyleBank`) plus pre-unlearning retain `BatchNorm` recalibration (`DP4`).
