# STEP-U20 (`TU13`) — Seed `0` `H4` Relearning Durability (`proj_head: true` Pareto), `H5` Negative Control, and `Suppress` Audit (`DEC-U08`)

- **Date:** `2026-12-15` | **Executors:** Mahajub Al Shabah & Akhtaruzzaman Anik | **Compute Session:** `SESS-U012` (`3.35h` Kaggle Dual-T4, tarball `SHA-256: 99ae392949d4d8d02ef12aa7e7632d40349d8aaeb3130e76044d40ef35ef410a`)
- **Rule 1 (`study_opg.yaml`) Lock:** **`PASS`** — frozen primary config [`odunlearn/configs/study_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg.yaml) remained **100% byte-identical** (`SHA-256: fff4f31fd02a129041bf23ea376048ecf84951873bc5ce255fceb973c037ac64`); diagnostic ran exclusively under separate [`odunlearn/configs/study_opg_durability_diag.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg_durability_diag.yaml) (`DEV-0004`).
- **Rule 4 (`stats.py`) Lock:** **`PASS`** (`SHA-256: 90c03cbc11ed61cf980a762a0a01136df169ec47475ad36d69554b48b32f4a30`).
- **Tracked Reports:** [`seed0_durability_diag/results_flat.csv`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_durability_diag/results_flat.csv) (`21` rows, `0` NaN), [`endpoints.csv`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_durability_diag/endpoints.csv) (`18` rows), [`durability_diag_manifest.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_durability_diag/durability_diag_manifest.json), plus primary Seed `0` [`STEP_U19_seed0_full_summary.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/STEP_U19_seed0_full_summary.md).

---

## 1. `H4` Relearning Durability Diagnostic (`Protocol PDF p. 10`, `Playbook C`)

### 1.1 Trigger from `STEP-U19` (`140`-Row Seed `0` Study)
Unmodified `stats.py` returned **`H4: not supported`** (`mean d_relearn(eau) = +0.1188 > 0.05`). Crucially, **every gradient unlearning baseline** exhibited the exact same rapid `1`-epoch rebound as untouched `original` (`+0.1227`): `finetune = +0.1127`, `eau = +0.1188`, `grad_ascent = +0.1212`, `salun = +0.1238`, `scrub = +0.1289`.

### 1.2 `5`-Point Projection Depth & `proj_head: true` Pareto Sweep (`21` Rows, `3` Requests)
Swept shipped `RetainProjector` across **`0` (`no_proj`) -> `23` (`from11/head=False`, shipped `eau`) -> `42` (`from11/head=True`) -> `69` (`from6/head=True`) -> `79` (`from2/head=True`)** protected `Conv2d` layers using identical pre-trained Seed `0` checkpoints (`0` retraining):

| Request | Method (`Protected Conv2d Layers`) | `Fc` or `F` | `Fr` (`dFr`) | `R` (`dR`) | `A_goldcal` | `4`-Point `relearn` `[ep0, ep1, ep2, ep3]` | `d_relearn` |
| :--- | :--- | ---: | :--- | :--- | ---: | :--- | ---: |
| **`class-HC05_Implant`** | `gold` (reference) | `0.0000` | `0.5921` (`0.000`) | `0.6115` (`0.000`) | — | `[0.0000, 0.0513, 0.3239, 0.3701]` | `0.0000` |
| | `original` | `0.8441` | `0.5365` (`-0.056`) | `0.6135` (`+0.002`) | `0.5276` | `[0.8441, 0.8270, 0.8740, 0.8534]` | `+0.4833` |
| | `eau@no_proj_diag` (`0` layers) | `0.0000` | `0.5372` (`-0.055`) | `0.5905` (`-0.021`) | `0.5056` | `[0.0000, 0.8102, 0.8146, 0.8344]` | `+0.4644` |
| | `eau` (`23` layers, `from11/head=False`) | `0.0000` | **`0.5579` (`-0.034`)** | `0.6073` (`-0.004`) | `0.5051` | `[0.0000, 0.8404, 0.7849, 0.8258]` | **`+0.4557`** |
| | `eau@proj_head_from11` (`42` layers) | `0.0000` | `0.5455` (`-0.047`) | `0.5944` (`-0.017`) | `0.4877` | `[0.0000, 0.8307, 0.8349, 0.8418]` | `+0.4717` |
| | `eau@proj_head_from6` (`69` layers) | `0.0000` | `0.5429` (`-0.049`) | `0.6119` (`+0.000`) | `0.5047` | `[0.0000, 0.8177, 0.8293, 0.8321]` | `+0.4620` |
| | `eau@proj_head_from2` (`79` layers) | `0.0000` | `0.5311` (`-0.061`) | `0.5876` (`-0.024`) | `0.5074` | `[0.0000, 0.8380, 0.8427, 0.8535]` | `+0.4835` |
| **`class-HC01_Caries`** | `gold` (reference) | `0.0000` | `0.7047` (`0.000`) | `0.7072` (`0.000`) | — | `[0.0000, 0.1146, 0.1603, 0.2291]` | `0.0000` |
| | `original` | `0.4277` | `0.6849` (`-0.020`) | `0.7130` (`+0.006`) | `0.5098` | `[0.4277, 0.3660, 0.4428, 0.3916]` | `+0.1625` |
| | `eau@no_proj_diag` (`0` layers) | `0.0459` | `0.6429` (`-0.062`) | `0.6936` (`-0.014`) | `0.4933` | `[0.0481, 0.4279, 0.4462, 0.4353]` | `+0.2061` |
| | `eau` (`23` layers, `from11/head=False`) | **`0.0190`** | `0.6492` (`-0.056`) | `0.6867` (`-0.020`) | `0.4985` | `[0.0196, 0.4224, 0.4022, 0.4478]` | `+0.2186` |
| | `eau@proj_head_from11` (`42` layers) | `0.0357` | `0.6497` (`-0.055`) | `0.6913` (`-0.016`) | `0.4952` | `[0.0349, 0.3898, 0.4480, 0.4373]` | `+0.2081` |
| | `eau@proj_head_from6` (`69` layers) | `0.0441` | `0.6630` (`-0.042`) | `0.6971` (`-0.010`) | `0.4972` | `[0.0441, 0.4405, 0.4483, 0.4526]` | `+0.2235` |
| | `eau@proj_head_from2` (`79` layers) | `0.0417` | **`0.6642` (`-0.041`)** | **`0.6977` (`-0.009`)** | `0.4977` | `[0.0417, 0.3849, 0.4341, 0.4252]` | **`+0.1961`** |
| **`site-B`** | `gold` (reference) | `0.2524` | — | `0.6306` (`0.000`) | — | `[0.2708, 0.5686, 0.5891, 0.6134]` | `0.0000` |
| | `original` | `0.7501` | — | `0.6206` (`-0.010`) | `0.4953` | `[0.6546, 0.7017, 0.7091, 0.7106]` | `+0.0972` |
| | `eau@no_proj_diag` (`0` layers) | `0.7053` | — | `0.6202` (`-0.010`) | `0.4987` | `[0.6435, 0.7003, 0.7090, 0.7119]` | `+0.0985` |
| | `eau` (`23` layers, `from11/head=False`) | `0.7239` | — | `0.6284` (`-0.002`) | `0.4939` | `[0.6542, 0.7059, 0.7133, 0.7109]` | `+0.0976` |
| | `eau@proj_head_from11` (`42` layers) | `0.7283` | — | `0.6268` (`-0.004`) | `0.4967` | `[0.6532, 0.7097, 0.7043, 0.7135]` | `+0.1001` |
| | `eau@proj_head_from6` (`69` layers) | `0.7206` | — | `0.6145` (`-0.016`) | `0.4987` | `[0.6352, 0.7058, 0.7132, 0.7212]` | `+0.1078` |
| | `eau@proj_head_from2` (`79` layers) | `0.7549` | — | `0.6212` (`-0.009`) | `0.4977` | `[0.6681, 0.7024, 0.7087, 0.7120]` | `+0.0987` |

### 1.3 Mechanistic Interpretation (`Playbook C`)
1. **Null Effect of `proj_head: true` on Durability:** Across the full `0 -> 79`-layer projection ladder, `d_relearn` stays essentially flat (`Implant`: `+0.456..+0.484`; `Caries`: `+0.196..+0.224`; `site-B`: `+0.098..+0.108`). Within **`1` single relearning epoch**, every variant recovers `~95–100%` of `original` mAP while `gold` climbs slowly (`Implant`: `0.81–0.84` vs `gold 0.051`; `Caries`: `0.38–0.44` vs `gold 0.115`).
2. **Utility Effect on Co-Occurring `Caries`:** Deepening projection (`from6`/`from2` + `proj_head=True`) improves co-occurring retained-object preservation on `HC01_Caries` (`dFr: -0.062 -> -0.041`, `dR: -0.020 -> -0.009`) at a modest forgetting trade-off (`Fc: 0.019 -> 0.042`), while hurting `Implant` (`dFr: -0.034 -> -0.061`).
3. **Why Projection Alone Cannot Solve `H4`:** Channel-space retain projection restricts updates away from the retain subspace but does **not** remove latent pathology representations entangled with shared dental anatomy (enamel, alveolar bone, restorations). Thus, gradient-based unlearning in dense OPG detectors is **behaviorally effective at step 0 yet representationally superficial**, directly corroborating Lethe (2026) and motivating explicit representation-level erasure or retraining when adversarial relearning resistance is required.

---

## 2. `H5` Sample Negative Control Audit (`sample-0.1-s0`)

- **Verdict (`stats.py`):** **`SUPPORTED` (`0` endpoints worse than `finetune` by `> 0.03`)**.
- **`eau` vs `finetune`:** `R = 0.6581` vs `0.6509` (`+0.0072`), `F = 0.7372` vs `0.7297`, `A = 0.5719` vs `0.5689`, `relearn_final = 0.6503` vs `0.6534` (`gold = 0.6553`, `d_relearn = -0.0051`).
- **Contrast with Unsafe Baselines:** `grad_ascent` drops retained test utility sharply (`R = 0.5605`, `dR = -0.0789`), while `salun` (`A_goldcal = 0.7182`) and `random_relabel` (`A_goldcal = 0.7104`) amplify membership leakage well above `original` (`0.6342`). No method defect flagged on `eau` for `H5`.

---

## 3. `Suppress` (`bias = -50.0`) Superficial Head-Surgery Audit (`ERR-U5`)

- **Small-`N` Illusion (`class-HC05_Implant`, `216` forget images):** `suppress` achieves `Fc = 0.000` and stays at `[0.0, 0.0, 0.0, 0.0]` under `3`-epoch relearning **only** because setting the `Detect` classification bias to `-50.0` drives `sigmoid(-50) ~ 1.9e-22`, producing vanishing BCE gradients over small step budgets (`81` steps). Meanwhile, its extreme logit shift leaves a detectable calibration signature (`A = 0.449`, `A_goldcal = 0.448`, `dA = -0.084` — systematically under-confident compared to `gold = 0.533` and `eau = 0.501`).
- **Large-`N` Breakdown (`class-HC01_Caries`, `1,549` forget images):** Under `~7×` more relearning gradient steps (`582` steps), `suppress` escapes the `-50.0` bias trap and climbs `[0.0000 -> 0.0732 -> 0.1597 -> 0.1692]` (nearly matching `gold`'s `0.1983` despite zero backbone modification). Together, `Implant` and `Caries` confirm `suppress` is a **gradient-vanishing artifact rather than representation removal** (`ERR-U5`).

---

## 4. `DEC-U08` Formal Lock (`Rule 1` Compliant)

- **`DEC-U08` Status:** **`LOCKED`** (`2026-12-15`, pending co-review by Ms Faiza Feroz at `GATE2`).
- **Locked Decision:** Keep `odunlearn/configs/study_opg.yaml` **100% frozen** (`proj_head: false, proj_from: 11`) across Seeds `0, 1, 2` (`Rule 1`), **never claim durable/irreversible erasure** (`H4: not supported`), and publish the `5`-point `0 -> 79`-layer `proj_head: true` Pareto curve (`FIG-U05c`, `TAB-U06`) demonstrating that subspace projection depth alone cannot eliminate `1`-epoch adversarial relearning rebound in dense OPG detectors.
