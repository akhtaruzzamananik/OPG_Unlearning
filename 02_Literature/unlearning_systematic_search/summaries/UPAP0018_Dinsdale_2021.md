# `UPAP0018` — Deep learning-based unlearning of dataset bias for MRI harmonisation and confound removal

- **Citation:** Nicola K. Dinsdale, Mark Jenkinson, and Ana I. L. Namburete (2021), *NeuroImage*, vol. 228, 117689, `10.1016/j.neuroimage.2020.117689` (code: `github.com/nkdinsdale/Unlearning_for_MRI_harmonisation`)
- **Screening Code:** `INC-MED` (`Multi-Site Medical Scanner-Bias Unlearning Comparator — SEED-15;Query-U2`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. 2.4–2.5, 3.1–3.2`, `Tables 1–7`):**
  1. **Multi-Scanner Brain MRI Age Regression & Confound Removal (`3D` resampled `128×128×32`):** **UK Biobank** (`5,508` train / `1,377` test, Siemens Skyra 3T), **OASIS** (`813` train / `217` test, Siemens Vision 1.5T), **Whitehall II** (`452` train / `51` test, Siemens Verio 3T), and **`16`-site ABIDE** (`27–165` scans/site across Philips, Siemens, GE, `Sec. 2.4.4`), plus sex/age deconfounding (`Secs. 2.4.5–2.4.6`).
  2. **2D Multi-Scanner Brain Tissue Segmentation (`CSF / WM / GM`):** Axial slices from **UK Biobank** (`2,095` train / `937` test) and **OASIS** (`813` train / `217` test) using `FSL FAST` labels (`Dice` loss, supervised & semi-supervised `Sec. 2.5`).
  - **Crucial Scope Facts:** **Adversarial scanner/confound invariance during training (`harmonisation`), NOT post-hoc GDPR right-to-be-forgotten patient/site data deletion** (all sites' subjects remain in training `L_p`), and **zero 2D/3D bounding-box object detection or dental panoramic radiography (`OPG`) tasks**.
- **Architectures (`Secs. 2.4, 2.5`, `Figs. 1, 5`):** 3D **VGG-16**-style regressor/classifier and 2D **U-Net** with domain discriminator heads.

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity (`Secs. 2.3–2.5`):** **Site / Scanner Confound** (`3` to `16` MRI scanners) + **Demographic Confounds** (categorical `sex` and Gaussian-binned continuous `age`). **Zero post-hoc client/class/sample erasure.**
- **Evaluation Protocol (`Secs. 3.1–3.2`, `Tables 1–7`):** `5`-fold CV (`80/20` train/val) evaluated on held-out test `MAE` (years) or `Dice`, paired with frozen-feature **scanner classification accuracy** (`96%–100%` normal training $\to$ `34%` on 3-way [`33%` chance], `6.42%` on 16-way ABIDE [`6.25%` chance], and `51%` on 2-way U-Net [`50%` chance]), leave-one-scanner-out combinations (`Table 1` rows `4–6, 12–14`), and t-SNE embeddings (`Figs. 6, 10`). **Zero patient-membership `MIA`/`LiRA` or post-deletion relearning audits.**

---

## 3. Core Mathematical Formulation (`Secs. 2.3, 2.4.5`, `Eqs. 1–6`)

1. **Three-Stage Iterative Domain-Confusion Training (`Sec. 2.3`, `Eqs. 1–4`, `~1.74×` batch time `0.88s -> 1.53s`):**
   - Alternates three sequential optimizer steps per batch (`requiring >=1 sample per scanner in every batch of 32`, `Sec. 2.4`):
     1. *Scanner-balanced primary task loss (`updates` $\Theta_{\text{repr}}, \Theta_p$):* $L_p = \sum_{n=1}^N \frac{1}{S_n}\sum_{j=1}^{S_n} L_p(y_{j,n}, \hat{y}_{j,n})$ (`Eq. 1`).
     2. *Domain probe CE (`updates` $\Theta_d$, freezes $\Theta_{\text{repr}}$):* $L_d = -\frac{1}{S_u}\sum_{s=1}^{S_u}\sum_{k=1}^N \mathbb{1}[d_s = k]\log p_{s,k}$ (`Eq. 2`).
     3. *Uniform-Softmax domain confusion (`updates` $\Theta_{\text{repr}}$, freezes $\Theta_d$, more stable than `DANN` gradient reversal which collapsed to `7.2%` local minimum, `Sec. 4`):*
        $$L_{\text{conf}}(X_u, d_u, \Theta_d; \Theta_{\text{repr}}) = -\frac{1}{S_u}\sum_{s=1}^{S_u}\sum_{k=1}^N \frac{1}{N}\log p_{s,k}$$

---

## 4. Entanglement, Skip-Connection Bypass & Task–Domain Correlation Findings
- **Skip-Connection Bypass in Dense `U-Net` (`Secs. 2.5.1, 3.2.1`, `Table 6`):** Unlearning scanner identity at the `U-Net` **bottleneck (`B`) completely fails (`100%` scanner accuracy vs `50%` chance, while dropping `Dice` from `0.910` to `0.871`)** because encoder-to-decoder skip connections transmit unharmonized scanner features directly to the output head; only attaching the discriminator at the **final convolutional layer (`A`)** succeeds (`51%` scanner accuracy, `0.910 / 0.916` Dice).
- **Catastrophic Explosion Under Task–Domain Correlation (`Sec. 3.1.4`, `Table 5`):** When the confound correlates strongly (`80%`) with the target label, full-dataset unlearning **diverges within `~5` epochs** (`scanner acc remains 100%`, `MAE` degrades `3.45 -> 5.25`), requiring manually curated balanced overlap subsets (`Table 3, 5`).

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Pixel-level segmentation` *(+ `3D MRI regression/classification`)* | `2D U-Net` `CSF/WM/GM` Dice (`Tables 6–7`) + `3D VGG-16` age `MAE` (`Tables 1–5`); `0` box detection. |
| **Q2** | **Unlearning Granularity** | `Site` *(training-time scanner/confound invariance — NOT data deletion)* | Removes `3–16` scanner signatures during joint training; **retains** all subjects' labels in $L_p$. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (3-tissue segmentation / scalar regression)` | Shows bottleneck unlearning hurts `Dice` (`0.871`) due to skip connections (`Table 6`). |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Semi-supervised unlabelled site support` *(diverges under `80%` label–site correlation)* | Evaluates unlabelled `OASIS` (`Fig. 13`), but requires balanced overlap subsets when task correlates with site (`Table 5`). |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Single-seed gold` *(leave-one-scanner-out `Normal Training` rows `4–6` in `Table 1`, `5`-fold CV)* | `Table 1` rows `4–7` quantify exact leave-one-site-out `MAE` drops (`e.g., Biobank 3.24 -> 5.71`). |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `None` (`not reported` — *audits linear/MLP scanner-domain accuracy only*) | Measures scanner/sex classifier accuracy (`Tables 1–7`), **not** patient membership inference (`LiRA`). |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Notes freeze-feature domain probe fine-tuning (`Sec. 3.1.1`), `0` weight-relearning tests. |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU`
1. **Empirical Proof of Multi-Site Scanner Shortcut Memorization (`H1`, `UGAP04`):** `Table 1` (`96%–100%` scanner linear/MLP separability and `3.24 -> 5.71` MAE jump when `Biobank` is excluded in row `6` vs row `7`) proves clinical CNNs strongly encode acquisition site features and suffer measurable performance shifts (`|F_orig - F_gold| > 0`) when a site is withheld.
2. **Architectural & Operational Contrasts Motivating `EAU` (`DP3`, `DP4`, `DP5`):**
   - **Post-Hoc Site Deletion vs Training-Time Harmonisation (`Rule 5`):** `Dinsdale et al.` require `1.74×` slower joint training across all sites simultaneously with every batch containing all `N` scanners (`impossible post-hoc once a hospital revokes data`), and **explode within `5` epochs** when pathology prevalence correlates with hospital site (`Table 5`) — the exact regime of partial-label multi-site OPGs (`where certain hospitals annotate specific pathologies`). `EAU` instead operates *post-hoc* using geometry-preserving photometric `StyleBank` marginalization (`DP5`, `odunlearn/style.py`) + `bn_recalibrate` (`DP4`).
   - **Multi-Scale Skip-Connection Lesson (`Table 6` $\to$ `YOLO11s` Neck):** Just as `U-Net` skip connections bypass bottleneck-only unlearning (`Table 6`), `YOLO11s` FPN/PAN skip pathways bypass single-layer edits, justifying `EAU`'s multi-layer neck `RetainProjector` (`from_layer = 11`) + dense anchor-level distillation across all `3` detection scales.
