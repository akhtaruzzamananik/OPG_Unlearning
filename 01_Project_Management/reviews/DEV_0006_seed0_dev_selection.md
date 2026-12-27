# `DEV-0006` — Seed 0 Development Grid Selection (`study_opg_dev.yaml`) & Pre-Step-5 Freeze Audit

- **Date:** `2026-12-27` | **Stage:** `DEV-0005` Step 4 (strictly before any Seed `1`, Seed `2`, or `YOLOv8s` run starts)
- **Audit Author:** Mahajub Al Shabah (GPU runs executed by Akhtaruzzaman Anik across `SESS-U013`–`SESS-U015`)
- **Supervisor Review Required:** **Ms Faiza Feroz** (**STOP before Step 5 until written sign-off is received**)
- **Governing Records:** [`00_Protocol/deviation_log.md`](file:///E:/OPG_Unlearning/00_Protocol/deviation_log.md) (`DEV-0005`, `DEV-0006`), [`odunlearn/configs/study_opg_dev.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg_dev.yaml), [`04_Analysis_Figures/reports_tracked/seed0_dev/seed0_dev_merge_manifest.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_dev/seed0_dev_merge_manifest.json)
- **Frozen Invariants Verified (`Rule 1` & `Rule 4`):**
  - [`odunlearn/configs/study_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg.yaml): **100% byte-identical** (`SHA-256: fff4f31fd02a129041bf23ea376048ecf84951873bc5ce255fceb973c037ac64`, matching [`00_Protocol/gate1_config_freeze.json`](file:///E:/OPG_Unlearning/00_Protocol/gate1_config_freeze.json)).
  - [`odunlearn/odunlearn/stats.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/stats.py): **100% byte-identical** to upstream snapshot (`normalized LF SHA-256: 90c03cbc11ed61cf980a762a0a01136df169ec47475ad36d69554b48b32f4a30`).
  - All `10/10` Seed `0` `original` and `gold` `YOLO11s` checkpoints reused unchanged (`100%` `SHA-256` match against [`seed0_all_10_models_manifest.json`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/seed0_all_10_models_manifest.json)).

---

## 1. Executive Decision Summary (`DEV-0005` Fixed Selection Rule)

| Item | Result |
| :--- | :--- |
| **Unseeded Seed `0` Archive (`Step 2`)** | `119` unseeded method rows & dirs archived unchanged to off-Git `odunlearn/runs/opg_study_seed0_unseeded/` (`140`-row backup preserved; `21` order-independent rows & `10/10` checkpoints kept). |
| **Seeded Seed `0` Dev Grid (`Step 3`)** | **`225 / 225` rows complete** (`216` endpoints, `0` duplicates, `65 / 65` `relearn` curves verified) across `3` Dual-T4 shards (`SESS-U013..U015`, `22.73h` wall-clock). |
| **Seeded `grad_ascent` Benchmark (`order_seed=0`)** | `6`-site mean `H3` score = **`0.04201`** (`site mean |dR| = 0.01455`, `max = 0.03865` on `site-E`, `sample-0.1-s0 dR = -0.10886`). |
| **Best Constraint-Passing `eau_v2` Arm** | **`eau_v2@kd50_proj`**: `6`-site mean `H3` score = **`0.04812`** (`+0.00611` vs `grad_ascent`), `site mean |dR| = 0.00456` (`max = 0.01167`), `sample dR = -0.01328`. |
| **Best Unconstrained `eau_v2` Arm** | `eau_v2@kd1_noproj`: `6`-site mean `H3` score = `0.04413` (`+0.00212` vs `grad_ascent`), fails `sample |dR| <= 0.03` (`-0.06993`). |
| **Strict Pre-Registered `DEV-0005` Verdict** | **`DROP eau_v2`** (`0/7` arms beat seeded `grad_ascent`'s `0.04201` across all `6` sites -> **analysis paper only**). |
| **Confirmatory Configs Updated** | [`study_opg_confirm.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg_confirm.yaml) & [`study_opg_v8s.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg_v8s.yaml) updated to remove `eau_v2` (and clear `SET_BY_DEV0006` placeholders). |
| **Important Supervisory Caveat Flagged** | **`grad_ascent@o0` won strictly due to a lucky draw on `site-C` (`SD_dF = 0.2051 > 0.05` FLAGGED; `o0=0.0338`, `o1=0.1253`, `o2=0.1071`) while failing sample utility across all `3` orders (`dR = -0.1089..-0.0749`).** See `§5` before signing off on Step 5. |

---

## 2. `DEV-0005` Development Grid Evaluation (`eau_v2` Arms vs Seeded Baselines)

Per `DEV-0005` Part 2, the fixed selection rule evaluates all `7` `eau_v2` arms on Seed `0` (`order_seed = 0`):
- **Objective:** Minimize the `6`-site mean `H3` distance score `mean(|dF|, |dN|, |dA|)` over `site-A..F`.
- **Constraints:** `site mean |dR| <= 0.03` **and** `sample-0.1-s0 |dR| <= 0.03`.
- **Cutoff:** Must beat seeded `grad_ascent` (`0.04201`); otherwise **`eau_v2` is dropped** and Seeds `1–2` + `YOLOv8s` run without it (analysis paper only).

| Method / Arm | `6`-Site `H3` | `Δ` vs `grad_ascent` | `5`-Site `ABDEF` (`no C`) | `4`-Site `BDEF` (`no A,C`) | Site `mean\|dR\|` | Site `max\|dR\|` | `sample dR` | `H6` (`\|dF\|<=.10 & \|dR\|<=.03`) | `site \|dR\|<=.03` | `smp \|dR\|<=.03` | Beats `GA` (`<0.04201`) | Eligible |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: | :---: | :---: |
| **`grad_ascent` (`o0`, benchmark)** | **`0.04201`** | `0.00000` | `0.04366` | `0.04371` | `0.01455` | `0.03865` | `-0.10886` | `5/6` | `PASS` | `FAIL` | — | *benchmark* |
| `eau_v2@kd1_noproj` | `0.04413` | `+0.00212` | `0.04545` | `0.04310` | `0.01125` | `0.02229` | `-0.06993` | `6/6` | `PASS` | `FAIL` | `NO` | **`NO`** |
| **`eau_v2@kd50_proj`** *(best feasible)* | **`0.04812`** | `+0.00611` | **`0.03955`** | **`0.04099`** | **`0.00456`** | **`0.01167`** | **`-0.01328`** | `4/6` | **`PASS`** | **`PASS`** | **`NO`** | **`NO`** |
| `eau_v2@kd10_proj` | `0.04915` | `+0.00714` | `0.04227` | `0.04258` | `0.00356` | `0.00900` | `-0.03585` | `4/6` | `PASS` | `FAIL` | `NO` | **`NO`** |
| `eau_v2@kd50_noproj` | `0.05107` | `+0.00906` | `0.05482` | `0.05140` | `0.00901` | `0.01663` | `-0.01827` | `4/6` | `PASS` | `PASS` | `NO` | **`NO`** |
| `eau_v2@kd1_proj` | `0.05555` | `+0.01354` | `0.05137` | `0.05348` | `0.00906` | `0.01626` | `-0.06572` | `4/6` | `PASS` | `FAIL` | `NO` | **`NO`** |
| `eau_v2@kd0_proj` | `0.06819` | `+0.02618` | `0.06884` | `0.07525` | `0.00901` | `0.02507` | `-0.09785` | `4/6` | `PASS` | `FAIL` | `NO` | **`NO`** |
| `eau_v2@kd10_noproj` | `0.07155` | `+0.02954` | `0.06532` | `0.04224` | `0.00957` | `0.01424` | `-0.02011` | `4/6` | `PASS` | `PASS` | `NO` | **`NO`** |
| *Reference: `salun`* | `0.12081` | `+0.07880` | `0.12204` | `0.12181` | `0.01725` | `0.03841` | `-0.01372` | `3/6` | `PASS` | `PASS` | `NO` | *baseline* |
| *Reference: `random_relabel`* | `0.12328` | `+0.08127` | `0.12500` | `0.12518` | `0.01934` | `0.03907` | `-0.01007` | `2/6` | `PASS` | `PASS` | `NO` | *baseline* |
| *Reference: `eau@target_background`* | `0.20997` | `+0.16796` | `0.19057` | `0.18323` | `0.00972` | `0.02074` | `+0.01994` | `2/6` | `PASS` | `PASS` | `NO` | *ablation* |
| *Reference: `eau` (frozen)* | `0.25302` | `+0.21101` | `0.23606` | `0.24371` | `0.01053` | `0.01561` | `+0.02047` | `1/6` | `PASS` | `PASS` | `NO` | *frozen* |
| *Reference: `scrub`* | `0.27120` | `+0.22919` | `0.26549` | `0.27695` | `0.01545` | `0.03951` | `+0.00916` | `1/6` | `PASS` | `PASS` | `NO` | *baseline* |
| *Reference: `finetune`* | `0.28448` | `+0.24247` | `0.28009` | `0.29245` | `0.01166` | `0.02933` | `+0.01020` | `1/6` | `PASS` | `PASS` | `NO` | *baseline* |
| *Reference: `original`* | `0.30101` | `+0.25900` | `0.29686` | `0.30973` | `0.00884` | `0.01680` | `+0.01209` | `1/6` | `PASS` | `PASS` | `NO` | *reference* |

### Per-Site `H3` Score Breakdown (Sites `A–F`, Majority `Site D` Isolated)

| Method | `site-A` | `site-B` | `site-C` | `site-E` | `site-F` | `5`-Site `ABCEF` | **`site-D` (Majority 53%)** | `6`-Site Mean |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `grad_ascent` (`o0`) | `0.0434` | `0.0268` | `0.0338` | `0.0463` | `0.0880` | `0.0477` | `0.0138` | **`0.04201`** |
| `grad_ascent@o1` | `0.0567` | `0.0172` | `0.1253` | `0.0169` | `0.0888` | `0.0610` | `0.0274` | `0.05537` |
| `grad_ascent@o2` | `0.0664` | `0.0128` | `0.1071` | `0.0600` | `0.0968` | `0.0686` | `0.0315` | `0.06244` |
| `eau_v2@kd1_noproj` | `0.0548` | `0.0137` | `0.0375` | `0.0415` | `0.0927` | `0.0481` | `0.0245` | `0.04413` |
| **`eau_v2@kd50_proj`** | **`0.0338`** | **`0.0203`** | `0.0910` | **`0.0293`** | `0.1016` | `0.0552` | **`0.0127`** | `0.04812` |
| `eau` (`o0`, frozen) | `0.2055` | `0.1930` | `0.3378` | `0.3531` | **`0.0693`** | `0.2317` | `0.3595` | `0.25302` |

**Key Diagnostic:** `eau_v2@kd50_proj` beats `grad_ascent@o0` on `4 / 6` individual sites (`A`, `B`, `D`, `E`), cuts site utility drift `mean|dR|` by `3.2×` (`0.00456` vs `0.01455`), and eliminates `grad_ascent`'s severe sample utility collapse (`-0.01328` vs `-0.10886`). However, on `site-C` (`163` forget images), `eau_v2@kd50_proj` slightly overshoots gold (`F = 0.1012` vs `gold = 0.2134`, `dF = -0.1122`, `H3 = 0.0910`), while `grad_ascent@o0` landed close to gold (`F = 0.2471`, `dF = +0.0337`, `H3 = 0.0338`). That single site swings the `6`-site average by `+0.0095`, placing `eau_v2@kd50_proj` (`0.04812`) above `grad_ascent@o0` (`0.04201`).

---

## 3. Batch-Order Sensitivity Audit (`order_seed in {0, 1, 2}`, `DEV-0005` `SD > 0.05` Flag)

Per `DEV-0005` Part 2, *"Report the SD of `dF` across the three orders per site. A seed 0 win on a site whose SD exceeds `0.05` is not counted as evidence in the paper."*

| Request | `grad_ascent` `dF` (`o0, o1, o2`) | `GA SD_dF` | `GA` Flag | `GA H3` (`o0, o1, o2`) | `eau` `dF` (`o0, o1, o2`) | `EAU SD_dF` | `EAU` Flag |
| :--- | :---: | ---: | :---: | :---: | :---: | ---: | :---: |
| `site-A` | `[-0.0336, +0.0854, +0.0985]` | **`0.0728`** | **FLAG (`>0.05`)** | `[0.0434, 0.0567, 0.0664]` | `[+0.3450, +0.3246, +0.3384]` | `0.0104` | `OK` |
| `site-B` | `[-0.0178, -0.0070, +0.0126]` | `0.0154` | `OK` | `[0.0268, 0.0172, 0.0128]` | `[+0.2911, +0.4597, +0.4362]` | **`0.0913`** | **FLAG (`>0.05`)** |
| **`site-C`** | **`[+0.0337, -0.1787, +0.2314]`** | **`0.2051`** | **FLAG (`>0.05`)** | **`[0.0338, 0.1253, 0.1071]`** | `[+0.5428, +0.5208, +0.5246]` | `0.0118` | `OK` |
| `site-D` (Maj) | `[+0.0144, -0.0325, +0.0473]` | `0.0401` | `OK` | `[0.0138, 0.0274, 0.0315]` | `[+0.5351, +0.5804, +0.5726]` | `0.0242` | `OK` |
| `site-E` | `[-0.0441, -0.0032, -0.0721]` | `0.0347` | `OK` | `[0.0463, 0.0169, 0.0600]` | `[+0.5145, +0.4996, +0.5093]` | `0.0076` | `OK` |
| `site-F` | `[+0.0961, +0.0962, +0.0991]` | `0.0017` | `OK` | `[0.0880, 0.0888, 0.0968]` | `[+0.0646, +0.0685, +0.0637]` | `0.0026` | `OK` |
| `sample-0.1-s0` | `[-0.1049, -0.0591, -0.0536]` | `0.0282` | `OK` (`dR=-0.109..-0.075`) | `[0.0784, 0.0526, 0.0471]` | `[+0.0962, +0.0824, +0.0926]` | `0.0072` | `OK` |
| `class-HC01_Caries` (`dFc`) | `[+0.1729, +0.1934, +0.1804]` | `0.0104` | `OK` | — | `[+0.0475, +0.0660, +0.0513]` | `0.0098` | `OK` |
| `class-HC05_Implant` (`dFc`) | `[+0.4819, +0.1644, +0.3814]` | **`0.1623`** | **FLAG (`>0.05`)** | — | `[0.0000, 0.0000, 0.0000]` | `0.0000` | `OK` |

**Interpretation:**
1. **`grad_ascent` exhibits extreme batch-order instability on small/medium clinical sites and Implant class unlearning:** On `site-C`, `dF` swings by `41.0` mAP@50 points (`-0.1787` to `+0.2314`, `SD = 0.2051`) purely from batch shuffling! On `site-A`, `SD_dF = 0.0728`, and on `class-HC05_Implant`, `SD_dFc = 0.1623`. Across the `3` orders, `grad_ascent`'s `6`-site mean `H3` ranges from `0.04201` (`o0`) to `0.05537` (`o1`) and `0.06244` (`o2`), with a `3`-order mean of **`0.05327`**.
2. **`eau` is highly order-stable on `8/9` requests** (`SD <= 0.0242`), with only `site-B` (`SD_dF = 0.0913`) exceeding `0.05`, confirming that `eau`'s `H3` shortfall on sites `A–E` (`dF = +0.29..+0.58`) is structural (style target under-forgets), **not** an artifact of batch ordering.

---

## 4. Recomputed Seeded Seed `0` `H1`–`H5` Decisions (`140` Frozen-Config Rows — Labelled `DEVELOPMENT`)

All `140` frozen-config rows were extracted cleanly from the `225`-row seeded development run into [`frozen_140_seeded/`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_dev/frozen_140_seeded/hypotheses.json) and evaluated with unmodified `odunlearn/odunlearn/stats.py` (`Rule 4`), alongside archived unseeded [`seed0/`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0/hypotheses.json) per `DEV-0005` Part 1.

| Hypothesis | Unseeded `STEP-U19` (`140` rows) | Seeded `DEV-0005` (`140` rows, `DEV`) | Stability / Exact Reason for Any Shift |
| :---: | :--- | :--- | :--- |
| **`H1`** | `supported` (`6/6` sites) | **`supported` (`6/6` sites)** | **Identical** (`original` vs `gold` is order-independent). |
| **`H3a`** | `supported` (`6/6` `stats.py`; `DEV-0003`: `4/5` `GATE1`, `3/5` `U19`) | **`supported` (`6/6` `stats.py`)** | **Identical** (`6/6` sites satisfy `\|probe_style - gold\| < \|probe_selfstyle - gold\| < \|orig - gold\|` on fresh worker `StyleBank` draw; secondary/descriptive per `DEV-0005`). |
| **`H3`** | `not supported` (`1/6` sites: `site-F`) | **`not supported` (`1/6` sites: `site-F`)** | **Identical** (`eau` wins only `site-F` `0.0693` vs `0.0880`; loses `A–E` to `grad_ascent`). |
| **`H2`** | `not supported` (`1/2`: `Implant` PASS, `Caries` FAIL) | **`not supported` (`0/2`)** | **Same decision (`not supported`)**; on seeded `HC05_Implant`, `eau` still achieves complete forgetting (`Fc = 0.0000`, `|dFr| = 0.0284`, `dR = -0.0009`), beating all forgetting baselines (`random_relabel |dFr|=0.0683`, `salun 0.0823`, `suppress 0.0557`), but non-forgetting `scrub` (`Fc = 0.8282`!) happened to have `|dFr| = 0.0259 < 0.0284`, which `stats.py:139` includes unconditionally in `min(|dFr|)`. |
| **`H5`** | `supported` (`0` endpoints worse) | **`supported` (`0` endpoints worse)** | **Identical** (`eau` stays within `0.016` of `finetune` on all sample endpoints, whereas `grad_ascent` drops `R` by `-0.1089`). |
| **`H4`** | `not supported` (`mean d_relearn = +0.119`) | **`not supported` (`mean d_relearn = +0.123`)** | **Identical** (`+0.445` Implant, `+0.235` Caries; all gradient methods rebound to `original`). |
| **`H6` (`DEV-0005` diag.)** | `5/6` sites (`site-C` failed `dF=+0.220`) | **`5/6` sites** (`site-E` failed `dR=-0.0386`) | `o1` & `o2`: `o1` passes `5/6` (`site-C` fails `dF=-0.179`), `o2` passes `5/6` (`site-C` fails `dF=+0.231`). |

### `DEV-0003` Stratified GroupID-Bootstrap (`B = 1000`) Seeded Seed `0` CI Summary

Full report: [`h1_h3_ci_stratified.md`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_dev/h1_h3_ci_stratified/h1_h3_ci_stratified.md) ([`h1_h3_ci_stratified.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_dev/h1_h3_ci_stratified/h1_h3_ci_stratified.json)).

| Stratum | Sites | `H1` (`PASS / FAIL / UNDEC`) | `H1` Decision | `H3` (`eau` vs best baseline) | `H3` Decision |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Non-Majority Clinical Sites (`47%` train)** | `A, B, C, E, F` | `5 / 0 / 0` (req `4`) | **`SUPPORTED`** | `0 / 4 / 1` (`F` UNDECIDED `[-0.0212, +0.0127]`) | **`NOT_SUPPORTED`** |
| **Majority-Site Stress Test (`53%` train)** | `D` | `1 / 0 / 0` (req `1`) | **`SUPPORTED`** | `0 / 1 / 0` (`[+0.3344, +0.3568]`) | **`NOT_SUPPORTED`** |
| **All `6` Sites Combined** | `A, B, C, D, E, F` | `6 / 0 / 0` (req `4`) | **`SUPPORTED`** | `0 / 5 / 1` | **`NOT_SUPPORTED`** |

---

## 5. Transparent Supervisory Decision Note (Pre-Step-5 Sign-Off)

In strict compliance with `DEV-0005` and pre-registration discipline, **we have NOT bent the selection rule**:
1. Both [`odunlearn/configs/study_opg_confirm.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg_confirm.yaml) and [`odunlearn/configs/study_opg_v8s.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg_v8s.yaml) now **drop `eau_v2`** (default per `DEV-0005`: analysis paper only; `140` rows/seed for `YOLO11s` Seeds `1–2` and `YOLOv8s` Seed `0`, zero unresolved `SET_BY_DEV0006` placeholders).
2. However, because Step 5 has **not** started yet and `DEV-0005` instructs sending `DEV-0006` to **Ms Faiza Feroz** prior to Step 5, we transparently flag the two empirical facts observed in the same Seed `0` run:
   - **Fact A (Sample Utility Asymmetry):** Seeded `grad_ascent` fails the `|dR| <= 0.03` sample utility bar on all three batch orders (`dR = -0.1089, -0.0782, -0.0749`) and exceeds `|dR| > 0.03` on `site-E` (`-0.0386`), whereas `eau_v2@kd50_proj` passes every utility constraint with `3.2×` lower site `mean|dR|` (`0.00456`, `max = 0.01167`) and `8.2×` lower sample drift (`-0.01328`).
   - **Fact B (`site-C` Order-Draw Variance):** `grad_ascent@o0` beats `eau_v2@kd50_proj` on the `6`-site average (`0.04201` vs `0.04812`) solely due to `site-C` (`SD_dF = 0.2051 > 0.05` FLAGGED). On `4/6` sites (`A, B, D, E`), on the `5` sites excluding `site-C` (`0.03955` vs `0.04366`), on the `4` non-flagged sites `B, D, E, F` (`0.04099` vs `0.04371`), and against `grad_ascent`'s `3`-order `6`-site mean (`0.04812` vs `0.05327`), `eau_v2@kd50_proj` leads.

**Action Requested from Ms Faiza Feroz Before Launching Step 5:**
- **Option A (Default — Already Applied in Configs):** Confirm proceeding to Step 5 (`Seeds 1–2` + `YOLOv8s`) with **`eau_v2` dropped** per the strict literal `DEV-0005` rule (analysis paper only; saves ~`6` GPU-h and preserves zero rule-bending).
- **Option B (Supervisor Override Only):** Instruct us in writing to restore the single arm `eau_v2: {alpha: 0.5, ascent_cap: 5.0, lambda_kd: 50.0, proj: true, proj_from: 11, proj_energy: 0.95, proj_head: false}` into `study_opg_confirm.yaml` and `study_opg_v8s.yaml` via a short `DEV-0006a` supervisor amendment before Step 5 begins.
