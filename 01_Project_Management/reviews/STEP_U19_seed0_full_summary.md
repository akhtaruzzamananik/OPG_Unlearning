# STEP-U19 — Seed `0` Complete `140`-Row Unlearning, Privacy, Divergence, Relearning & `DEV-0003` Stratified CI Audit

- **Completed UTC:** `2026-12-14` (`SESS-U009` `4.87h`, `SESS-U010` `2.90h`, `SESS-U011` `7.60h` on Kaggle Dual-T4)
- **Rule 1 (`study_opg.yaml`) Lock:** `PASS` (`SHA-256: fff4f31fd02a129041bf23ea376048ecf84951873bc5ce255fceb973c037ac64`, matches [`gate1_config_freeze.json`](file:///E:/OPG_Unlearning/00_Protocol/gate1_config_freeze.json))
- **Rule 4 (`stats.py`) Lock:** `PASS` (`SHA-256: 90c03cbc11ed61cf980a762a0a01136df169ec47475ad36d69554b48b32f4a30`, 100% unmodified)
- **Tracked Reports:** [`results_flat.csv`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0/results_flat.csv) (`140` rows, `0` duplicates, `0` unexpected NaNs), [`endpoints.csv`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0/endpoints.csv) (`131` rows), [`hypotheses.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0/hypotheses.json), [`h1_h3_ci_stratified.md`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0/h1_h3_ci_stratified/h1_h3_ci_stratified.md), [`seed0_merge_manifest.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0/seed0_merge_manifest.json)

---

## 1. Pre-Registered Hypothesis Outcomes (`Seed 0`, `140/140` Rows, Unmodified `stats.py`)

| Hypothesis | Unmodified `stats.py` Evidence | `stats.py` Decision | `DEV-0003` Stratified 95% CI (`B=1000`) |
| :--- | :--- | :---: | :--- |
| **`H1`** Site forgetting measurable (`|F_orig - F_gold| > max(2 sd_gold, 0.02)`) | `6/6` sites (`|dF| = 0.088..0.708`, `A_orig = 0.564..0.673`) | **`SUPPORTED`** | Non-maj `5/5 PASS`, `Site D` `1/1 PASS`, All `6/6 PASS` (`0` UNDECIDED) |
| **`H3a`** Style-marginalised probe closer to `gold` than clean `original` | `6/6` sites | **`SUPPORTED`** | `STEP-U16` Gate 1: `4/5 PASS, 0 FAIL, 1 UNDEC -> SUPPORTED`; `STEP-U19` replication: `3/5 PASS [D,E,F], 0 FAIL, 2 UNDEC [B (-0.062,+0.001), C (-0.122,+0.018)] -> INCONCLUSIVE` ([`h3a_control_decision.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0/h3a_control/h3a_control_decision.json)) |
| **`H3b`** `eau` closest to `gold` on sites (`|dR| <= 0.03`) | `1/6` sites (`site-F` only; `grad_ascent` wins `A,B,C,D,E`) | **`NOT SUPPORTED`** | Non-maj `1/5 PASS` (`F`), `4/5 FAIL`; `Site D` `0/1 FAIL`; All `1/6 PASS` |
| **`H2`** Spatial decoupling protects co-occurring retained objects (`|dFr|` lowest, `|dFc|<=0.05`) | `1/2` class requests (`HC05_Implant` PASS; `HC01_Caries` `dFc=0.028`, `dFr=-0.060`) | **`NOT SUPPORTED`** | `eau@no_decouple` fails both classes (`Fc=0.834, 0.280`); `eau` best `A_goldcal` (`0.501, 0.495`) |
| **`H5`** Sample negative control (`eau` never worse than `finetune` by `> 0.03`) | `0` endpoint(s) worse (`R=0.658` vs `0.651`) | **`SUPPORTED`** | `grad_ascent` degrades retain utility (`dR=-0.079`); `salun`/`random_relabel` spike MIA (`A_goldcal=0.718/0.710`) |
| **`H4`** Relearning durability (`mean d_relearn(eau) <= 0.05`) | `mean d_relearn = +0.119` (`Implant +0.450`, `Caries +0.229`, `Site D +0.151`) | **`NOT SUPPORTED`** | Triggers pre-registered **`STEP-U20`** `proj_head: true` diagnostic (`Protocol PDF p. 10`) |

---

## 2. Multi-Granularity Empirical Comparison (`Seed 0`)

### 2.1 Site Unlearning (`6` Sites `A–F`, `DEV-0003` Stratified `Site D` Isolated)

| Site | Stratum | `F_orig` | `F_gold` | `eau` Score (`dF / dN / dA / dR`) | Best Baseline Score (`Method`, `dF / dN / dA / dR`) | `H3` (`eau - best`) 95% CI | `H3` Verdict |
| :---: | :--- | ---: | ---: | :--- | :--- | :---: | :---: |
| `A` | Standard | `0.5382` | `0.1407` | `0.1989` (`+0.337 / +0.200 / +0.060 / -0.002`) | `0.0415` (`grad_ascent`, `+0.061 / +0.030 / +0.033 / -0.002`) | `[+0.1416, +0.1766]` | **`FAIL`** |
| `B` | Standard | `0.7501` | `0.2524` | `0.3011` (`+0.473 / +0.329 / +0.102 / -0.004`) | `0.0149` (`grad_ascent`, `+0.020 / -0.006 / -0.018 / -0.025`) | `[+0.2595, +0.3129]` | **`FAIL`** |
| `C` | Standard | `0.7519` | `0.2134` | `0.3292` (`+0.533 / +0.267 / +0.187 / -0.016`) | `0.0934` (`grad_ascent`, `+0.220 / +0.038 / +0.022 / -0.032`) | `[+0.1971, +0.2800]` | **`FAIL`** |
| `E` | Standard | `0.8906` | `0.3799` | `0.3585` (`+0.516 / +0.452 / +0.108 / -0.018`) | `0.0250` (`grad_ascent`, `-0.027 / -0.038 / +0.010 / -0.004`) | `[+0.2880, +0.3612]` | **`FAIL`** |
| `F` | Standard | `0.0876` | `0.0001` | **`0.0249`** (`+0.023 / +0.019 / +0.033 / -0.016`) | `0.0775` (`bn_recal`, `+0.066 / +0.026 / +0.140 / -0.019`) | `[-0.0752, -0.0034]` | **`PASS`** |
| `D` | **MAJORITY (53%)** | `0.7417` | `0.0336` | `0.3840` (`+0.569 / +0.506 / +0.077 / +0.010`) | `0.0098` (`grad_ascent`, `+0.011 / +0.005 / +0.014 / +0.008`) | `[+0.3619, +0.3863]` | **`FAIL`** |

### 2.2 Class & Sample Unlearning (`HC05_Implant`, `HC01_Caries`, `sample-0.1-s0`)

| Request | `eau` | `eau@no_decouple` | `grad_ascent` | `salun` | `random_relabel` | `suppress` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`class-HC05_Implant`** | **`Fc=0.000, dFr=-0.044, A_gc=0.501` (BEST)** | `Fc=0.834` (FAIL) | `Fc=0.212` (FAIL) | `Fc=0.000, dFr=-0.090, A_gc=0.536` | `Fc=0.000, dFr=-0.066, A_gc=0.535` | `Fc=0.000, dFr=-0.056, A_gc=0.448` |
| **`class-HC01_Caries`** | `Fc=0.028, dFr=-0.060, A_gc=0.495, KL=2.10e-4` | `Fc=0.280` (FAIL) | `Fc=0.192` (FAIL) | `Fc=0.000, dFr=-0.021, A_gc=0.527, KL=3.43e-4` | `Fc=0.000, dFr=-0.023, A_gc=0.530, KL=3.59e-4` | `Fc=0.000, dFr=-0.018, A_gc=0.501` |
| **`sample-0.1-s0`** | **`R=0.658 (dR=+0.019), A_gc=0.639` (`H5` PASS)** | `R=0.649` | `R=0.561 (dR=-0.079)` (FAIL) | `R=0.614, A_gc=0.718` (MIA spike) | `R=0.623, A_gc=0.710` (MIA spike) | `N/A` |

---

## 3. Mechanistic Diagnosis & Provisional Q1 Framing (`Protocol PDF p. 11`)

1. **No Single Method Dominates Across All Three Clinical Granularities:**
   - Bounded `grad_ascent` (`NegGrad+`) dominates `5/6` **site** requests (`A–E`), but fails **class** unlearning (`Fc = 0.212 / 0.192`) and degrades **sample** utility (`dR = -0.079`).
   - `salun` and `random_relabel` erase forget classes (`Fc = 0.000`), but catastrophically **overshoot `gold`** on clinical sites (`dF = -0.10 to -0.26`) while **spiking MIA leakage** (`A = 0.61–0.71`, `A_goldcal = 0.71–0.72` on `sample` — classic Streisand effect).
   - Shipped **`eau`** wins isolated class forgetting (`HC05_Implant`), `site-F`, and passes the `sample` negative control (`H5`) with lowest `KL_forget` and near-`0.50` `A_goldcal` on classes without ever overshooting or spiking MIA, but **under-forgets `site-A..E`**.
2. **Why `eau` Under-Forgets `site-A..E` (Two Concrete Mechanisms):**
   - *Anchor-imbalance gradient dilution (`~1/8400`):* On site requests (`methods.py:296, 329`), `w = 1` everywhere so `fmask = 0` and `l_forget` averages over all `~8,400` background anchors, diluting positive-object style distillation by `>100×` against `l_task` (`~3.0`) on retain. On `Site D` (`1,692` steps), `eau@target_background` overcomes this dilution (`F = 0.049`, `h3_score = 0.0163`), whereas `eau` (`style`) remains near `0.603`.
   - *Institutional labelling convention shift beyond photometry:* As established in `STEP-U16` (`convention_table.csv`), `probe_style` closes part of the hospital gap (`H3a` supported) while institutional labelling differences leave `0.28–0.34` mAP above `gold` on `B–E`.
3. **Universal Superficial Unlearning (`H4` Relearning Rebound Across ALL Gradient Methods):**
   - Across all `9` requests, mean `d_relearn` is `+0.119` (`eau`), `+0.121` (`grad_ascent`), `+0.124` (`salun`), `+0.129` (`scrub`) — virtually identical to untouched `original` (`+0.123`)! Even when `eau` (`Implant`, `Caries`), `grad_ascent` (`Site D`), or `salun` (`Site D`) match `gold` at `ep=0`, **`1` epoch** of fine-tuning restores near-original mAP (`Implant: 0.000 -> 0.806` vs `gold 0.051`; `Site D grad_ascent: 0.050 -> 0.671` vs `gold 0.440`).
   - `suppress` (`bias = -50`) stays at `0.0` on small-`N` `Implant` (`216` images) solely via sigmoid gradient vanishing, yet breaks out to `0.169` on larger `Caries` (`1,549` images).
4. **Immediate Next Step (`STEP-U20` & Supervisor Decision):**
   - Per `Protocol PDF pp. 10–11`, `mean d_relearn = +0.119 > 0.05` triggers **`STEP-U20`** (`proj_head: true` diagnostic in a separate YAML keeping `study_opg.yaml` 100% frozen under `Rule 1`).
   - Recommend presenting this complete Seed `0` (`140`-row) evidence package to **Ms Faiza Feroz** for her provisional Q1 framing decision (strong **Path B — Empirical Benchmark + Mechanistic Failure-Mode Analysis** alongside `H1`/`H3a`/`H5` confirmation, pending 3-seed confirmation at `GATE2`).
