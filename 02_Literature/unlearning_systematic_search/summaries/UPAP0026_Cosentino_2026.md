# `UPAP0026` — Machine Unlearning: A Perspective, Taxonomy, and Benchmark Evaluation

- **Citation:** Cristian Cosentino\*, Simone Gatto, Pietro Liò, and Fabrizio Marozzo (2026), *Future Internet* (`MDPI`), Vol. `18`, No. `3`, `174` (`pp. 1–27`), `DOI: 10.3390/fi18030174`
- **Screening Code:** `INC-METH` (`PRISMA-2020 Unlearning Taxonomy & Multi-Diagnostic Gold-Alignment Benchmark — Query-U4`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. 2.4, 3–5`):** Combines a **`PRISMA-2020` / `PRISMA-S` systematic review** (`612` identified $\to$ `472` deduplicated $\to$ `92` full-text $\to$ `36` included up to `15 Sep 2025`, `Fig. 1`, excluding continual-learning anti-forgetting via `NOT "catastrophic"` in `Table 1`) with a controlled **`4`-class NLP topic-classification benchmark** on **`AG News`** (`108,000` train pool, `12,000` val, `7,600` test). **Zero 2D/3D bounding-box object detection, pixel segmentation, or medical imaging.**
- **Architectures (`Secs. 2.3, 5.1`):** **`DistilBERT`** (`6` encoder blocks, `66M` params, `LayerNorm`, `3` epochs on `Kaggle P100 GPU`; `0` CNN `BatchNorm`).

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity (`Secs. 4.1, 5.2`):** **`4`-dimension operational taxonomy (`Fig. 2`)** spans `Instance/Subset`, `Class`, `Concept`, and `Client`; **empirical benchmark (`Sec. 5.2`)** evaluates **class-balanced `Sample/Subset` removal** (`|D_f| = 30,000 / 108,000` [`27.8%`], `7,500`/class).
- **Evaluation Protocol (`Secs. 5.3–5.4`):** Benchmarks **`SISA` (`S=8, R=3`)**, **`Ascent/Descent-to-Delete` (`D2D`, block-1 frozen)**, and **late-layer CG `Influence/Hessian`** (plus two *oracle-assisted upper bounds* — `Knowledge Distillation` and `Weight Scrubbing` $\theta \leftarrow 0.9\theta + 0.1\theta_{\text{clean}}$ that require $M_{\text{retrain}}$ itself) against **`1`-seed `Retrain-from-scratch`** (`540 s`) across `Accuracy`, `NLL`, temperature-scaled `ECE`, `JS` divergence, `Top-k` Jaccard disagreement, `[CLS]` `L2`/cosine distance, relative weight shift `RSS`, and loss-threshold `MIA` (`AUC`, `AP`, `FPR@0.90/0.95 TPR`, $\Delta\text{TPR}$). **Omits multi-seed variance, shadow-calibrated `LiRA` (`TPR@1% FPR`), and relearning durability (`R_k`).**

---

## 3. Core Taxonomy & Four Empirical Benchmark Findings (`Secs. 4–7`, `Tables 2–8`, `Figs. 2–7`)

1. **Operational `4`-Axis Taxonomy (`Sec. 4.1`, `Figs. 2–3`):** Classifies MU by **`D1` Guarantees** (`exact`, `certified`, `approximate`), **`D2` Granularity** (`instance`, `class`, `concept`, `client`), **`D3` Scale & Setting** (`convex vs deep/large`, `centralized vs federated`), and **`D4` Mode** (`design-for-unlearning` vs `post-hoc editing`).
2. **Systematic Under-Forgetting in Post-Hoc Methods (`Table 4`, `Fig. 6`):** Every post-hoc method remains over-fitted to `train_deleted` (`Influence/Hessian Acc = 0.948, NLL = 0.163`; `D2D = 0.937 / 0.189` vs `Retrain = 0.932 / 0.203`), with `Influence/Hessian`'s $\Delta\text{TPR}(\text{FPR})$ curve (`Fig. 6`, `line 935`) **tracking `Baseline` with zero measurable MIA forgetting**.
3. **`SISA` Utility Collapse & Runtime Inversion on Diffuse Batch Deletions (`Tables 4–5, 8`, `Sec. 6.2`):** On `30k` dispersed deletion, `SISA` drops test accuracy by **`-9.5 pp` (`0.836` vs `0.931` `Retrain`)**, inflates raw `NLL` (`2.61`, `ECE = 0.24`), adds `+80%` initial training time (`1,290 s` vs `710 s`) and `6.5–13 GB` (`24–48` checkpoints), and runs **slower than scratch `Retrain` (`620 s`–`980 s` vs `540 s`)**.
4. **Score-Only Loss-MIA Blindness & Upper-Layer Parameter Localization (`Tables 3, 6`, `Sec. 7`):** Global loss-MIA `AUC` sits near chance across all models (`0.512` `Baseline` vs `0.505` `Retrain`, `Table 6`), prompting `Sec. 7` (`lines 688–692, 1182–1189`) to **explicitly recommend multi-seed retrain-to-retrain variability bands and likelihood-ratio (`LiRA`) attacks**; structurally, **`56%` of `Baseline -> Retrain` weight `RSS` drift (`3.1%` total) concentrates in the classifier head and upper layers (`Table 3`)**.

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Scope:** Single-label `AG News` text sequences on `DistilBERT` (`LayerNorm`); `0` spatial multi-object co-occurrence (`Fr`), `0` partial-label masking (`_MaskedBCE`), and `0` CNN `BatchNorm` drift/recalibration (`DP4`).

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `PRISMA taxonomy + NLP sequence classification` | `AG News` (`4` classes) on `DistilBERT`; `0` vision box detection or segmentation. |
| **Q2** | **Unlearning Granularity** | `Taxonomy: Multi / Benchmark: Sample (27.8%)` | `30,000 / 108,000` class-balanced subset removal (`Sec. 5.2`); `0` empirical class/site runs. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (single-label text)` | `1` topic class per headline; `0` co-occurring spatial object supervision. |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Complete balanced labels; Transformer (0 BN)` | Balanced `AG News` + `DistilBERT` `LayerNorm`; `0` `_MaskedBCE` or `DP4` `BN` handling. |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Single-seed exact gold (0 multi-seed SDs)` | Uses `1`-seed `M_retrain`; explicitly notes multi-seed retrain-band gap in `Secs. 5.4, 7`. |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `Uncalibrated loss-threshold MIA (high-TPR FPR)` | Reports `AUC = 0.505–0.512` & `FPR@0.90/0.95 TPR` (`Table 6`); defers `LiRA` to future work (`Sec. 7`). |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Measures `[CLS]` cosine/$L_2$ and `RSS` drift (`Table 7`); `0` post-unlearning relearning check (`R_k`). |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06`, `search_protocol.md`, and `EAU`
1. **Independently Validates `EAU`'s PRISMA Exclusion Rule & Acceptance Protocol (`Secs. 3.2, 5.4, 7` $\to$ `search_protocol.md`, `UGAP05`, `UGAP06`):** `UPAP0026`'s `NOT "catastrophic"` Boolean filter (`Table 1`) mirrors `EAU`'s `EXC-TASK` anti-forgetting exclusion, and its two explicit self-identified benchmark limitations (`Sec. 7`, `lines 1176–1189`: **single-seed lack of a retrain-to-retrain variability band** and **near-chance loss-MIA blindness without `LiRA`**) are **precisely solved by `EAU`'s `3`-seed exact `gold` `Delta2` band + shadow-calibrated `LiRA TPR@1% FPR` (`STEP-U30`) + `R_k` relearning (`STEP-U23`)**!
2. **Reinforces Why `SISA` & Influence Updates Are Unsuitable for Dense Clinical Unlearning (`Tables 3–5, 8` $\to$ `EAU` Surgical Neck+Head Design):** `SISA`'s `-9.5 pp` utility loss and runtime inversion (`>1.0× Retrain` under batch deletion), `Influence/Hessian`'s under-forgetting (`Fig. 6`), and the concentration of `56%` of true `Retrain` parameter shift in upper/head layers (`Table 3`) jointly support `EAU`'s surgical neck + head updates.
