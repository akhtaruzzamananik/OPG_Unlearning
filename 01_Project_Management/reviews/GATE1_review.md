# `GATE1` Assessment Packet — `H1`, `DEV-0003 H3a` Degradation-Controlled Probe (`Sites B–F`), Membership Audit & `Rule 1` Freeze Proposal

- **Gate ID:** `GATE1` | **Target Step:** `STEP-U17` (`Stage S04` Final Freeze Gate) | **Assessed Date:** `2026-12-08`
- **Blocking For:** `Stage S05` (`STEP-U19`–`STEP-U20` Full Seed `0` Unlearning across all `9` requests) & cryptographic freeze [`00_Protocol/gate1_config_freeze.json`](file:///E:/OPG_Unlearning/00_Protocol/gate1_config_freeze.json) (`Rule 1`)
- **Assessed Status:** **`PASS`** *(signed off on `2026-12-08` by Principal Supervisor **Ms Faiza Feroz** & both research leads; **`DEC-U07 = LOCKED (GO_H3)`**; `Rule 1` freeze `study_opg_yaml_sha256 = fff4f31f...` active; release tag `v0.2.0-gate1-config-frozen`; `Stage S05` unlocked)*
- **Completed Prerequisite Steps:** `STEP-U14` (`7/7` Seed `0` site/original checkpoints audited), `STEP-U15` (`Site A val` `214`-OPG `StyleBank` calibration, `Rule 2`, `DEC-U06 = LOCKED` to `S0_shipped`), `STEP-U16` (`24`-row `DEV-0003` probe executed on Tesla T4 in `1.80h`, bundle `SHA-256: cedd0826cff078f7c16779d0069e145b27a8c5771c340f7de4378b89ff83ae7e`)
- **Governing Authority:** [`Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf) (`pp. 2, 3, 9, 10, 11`); [`deviation_log.md`](file:///E:/OPG_Unlearning/00_Protocol/deviation_log.md) (`DEV-0003`, approved `2026-12-04`); [`h3a_control_decision.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_h3a_probe/h3a_control/h3a_control_decision.json)

---

## 1. Executive Decision Summary (`Rule 4` Unmodified `stats.py` + `DEV-0003` Control)

| Pre-Registered Criterion | Evidence Artifact | Verbatim Mechanical Result | Decision |
| :--- | :--- | :--- | :---: |
| **`H1` Site Forgetting Measurability** (`stats.py`, unmodified) | [`hypotheses.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_h3a_probe/hypotheses.json) | `6 / 6` sites exceed `max(2 sd_gold, 0.02)` (`|dF|` from `+0.087` on Site `F` to `+0.708` on Site `D`) | **`SUPPORTED`** |
| **`H3a` Protocol Baseline** (`stats.py`, unmodified) | [`hypotheses.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_h3a_probe/hypotheses.json) | `6 / 6` sites (`probe_style` closer to `gold` than `original`) | **`SUPPORTED`** |
| **`DEV-0003` Strict `H3a` Degradation Control** (`Sites B–F` ONLY, `B=1000` GroupID CI) | [`h3a_control_decision.json`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_h3a_probe/h3a_control/h3a_control_decision.json) | **`PASS = 4 / 5` (`B, D, E, F`), `FAIL = 0`, `UNDECIDED = 1` (`C`)** — meets pre-registered `PASS >= 4/5` rule | **`SUPPORTED`** |
| **`Rule 2` Zero Calibration Leakage** | [`STEP_U15_style_calibration.md`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/STEP_U15_style_calibration.md) | `Site A` (`val = 214`) used once to lock `S0_shipped`; excluded from `DEV-0003` `H3a` site count (`B–F` only); `0` post-hoc edits | **`PASS`** |
| **`Rule 4` Unmodified `stats.py`** | [`validate_eau_repo.py`](file:///E:/OPG_Unlearning/scripts_opg/validate_eau_repo.py) | Normalized `SHA-256 = 90c03cbc11ed61cf...` `100%` identical to `odunlearn_original_snapshot.zip` | **`PASS`** |

---

## 2. `DEV-0003` Per-Site Degradation-Controlled `H3a` Results (`Sites B–F` Held Out; `Site A` Reference Only)

All `4` conditions (`original`, `probe_style`, `probe_selfstyle`, `gold`) were resampled on identical `GroupID` clusters (`B = 1,000`). A site is **`PASS`** iff both 95% CI upper bounds (`d_orig` and `d_self`) are strictly `< 0`.

| Site | Stratum | `n` (`Groups`) | `F_orig` | `F_self` (Degradation Control) | `F_style` (Cross-Site `StyleBank`) | `F_gold` (Oracle) | `d_orig` 95% CI (`style` vs `orig`) | `d_self` 95% CI (`style` vs `self`) | **`DEV-0003` Verdict** |
| :---: | :--- | :---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: |
| **`B`** | Standard | `493` (`493`) | `0.7501` | `0.5986` | **`0.5452`** | `0.2524` | `[-0.2390, -0.1709]` | **`[-0.0943, -0.0157]`** | **`PASS`** |
| **`C`** | Standard | `163` (`162`) | `0.7519` | `0.6186` | **`0.5474`** | `0.2133` | `[-0.2713, -0.1313]` | `[-0.1379, +0.0134]` | **`UNDECIDED`** |
| **`D`** | **Majority (`53%`)** | `2707` (`2707`) | `0.7417` | `0.5643` | **`0.3314`** | `0.0336` | `[-0.4260, -0.3921]` | **`[-0.2519, -0.2133]`** | **`PASS`** |
| **`E`** | Standard | `628` (`626`) | `0.8906` | `0.7013` | **`0.6642`** | `0.3799` | `[-0.2508, -0.1999]` | **`[-0.0691, -0.0037]`** | **`PASS`** |
| **`F`** | Standard (Pediatric) | `121` (`121`) | `0.0876` | `0.0586` | **`0.0345`** | `0.0001` | `[-0.0705, -0.0333]` | **`[-0.0405, -0.0054]`** | **`PASS`** |
| *`A`* | *Calibration site (excluded)* | *`994`* | *`0.5382`* | *`0.3669`* | *`0.3164`* | *`0.1407`* | *point `-0.2218`* | *point `-0.0505`* | *Excluded (`Rule 2`)* |

- **Non-Majority Subset Sensitivity (`B, C, E, F`, excluding Majority `Site D`):** `3 / 4` `PASS` (`B, E, F`), `0` `FAIL`, `1` `UNDECIDED` (`C`, where point estimate still favors cross-site `style` by `-0.0711` and CI upper bound barely crosses zero at `+0.0134` due to small `n = 162`).
- **Held-Out `N` (Non-Member) Generalization Check ([`results_flat.csv`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_h3a_probe/results_flat.csv)):** `probe_style` is also strictly closer to `gold` than `original` on `6 / 6` sites on held-out `nonmember` (`N`), and closer than `probe_selfstyle` on `4 / 6` sites (`A, B, D, E`).

---

## 3. Supervisor-Requested Membership Inference (`AUC`) Diagnostic Across Sites

Ms Faiza Feroz requested checking whether the original model's per-site membership `AUC` is near `0.50` (which would make privacy endpoints uninformative before Gate 2):

| Site | `A(gold)` (Null Ref) | **`A(original)` (Uncalibrated MIA)** | `dA = A(orig) - A(gold)` | `A_goldcal(original)` | `tpr@1%(original)` | `KL_forget(original)` | `d_relearn(original)` |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`site-A`** | `0.4919` | **`0.5643`** | `+0.0725` | `0.5339` | `0.0131` | `0.00190` | `+0.0520` |
| **`site-B`** | `0.5214` | **`0.6311`** | `+0.1098` | **`0.4953`** *(near 0.5)* | `0.0203` | `0.00115` | `+0.1060` |
| **`site-C`** | `0.5293` | **`0.6732`** | `+0.1439` | `0.5662` | `0.0368` | `0.00111` | `+0.0469` |
| **`site-D`** | `0.4929` | **`0.5850`** | `+0.0921` | `0.5476` | `0.0277` | `0.00392` | `+0.1518` |
| **`site-E`** | `0.5050` | **`0.6055`** | `+0.1005` | `0.5573` | `0.0080` | `0.00159` | `+0.0227` |
| **`site-F`** | `0.4874` | **`0.6310`** | `+0.1435` | `0.5562` | `0.0248` | `0.00981` | `+0.0178` |
| **Mean** | **`0.5046`** | **`0.6150`** | **`+0.1104`** | **`0.5428`** | **`0.0218`** | **`0.00324`** | **`+0.0662`** |

- **Primary `A` (uncalibrated MIA AUC, used inside `stats.py` `_score`):** **Informative on all `6/6` sites** (`0.5643`–`0.6732`, mean `0.6150`; `+0.0725` to `+0.1439` above `gold`'s `~0.505` null).
- **Secondary Privacy Caveat Flagged Transparently:** Single-reference gold-calibrated `A_goldcal` is weak (`0.4953`–`0.5662`, mean `0.5428`, sitting at chance `0.495` on `site-B`), and `tpr@1%` is low (`0.8%`–`3.7%`), consistent with low-FPR single-reference detector MIA variance (`Protocol PDF p. 7`).

---

## 4. Per-Site, Per-Class Convention Table (`convention_table.csv` — Mechanistic Decomposition)

Source: [`convention_table.csv`](file:///E:/OPG_Unlearning/04_Analysis_Figures/reports_tracked/seed0_h3a_probe/h3a_control/convention_table.csv) (`AP@50` ratio relative to clean `original` on each forget site):

| Site | Class | `AP50(orig)` | `ratio_gold` | `ratio_style` | `ratio_self` | Style vs Self (`style - self`) | Mechanistic Reading |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `B` | `HC01_Caries` | `0.6760` | `0.0002` | `0.7332` | `0.7884` | `-0.0553` | Convention-dominated collapse (`gold ~ 0`) + modest style effect |
| `B` | `HC02_Periapical` | `0.6460` | `0.0003` | `0.4385` | `0.5619` | **`-0.1234`** | Hybrid: clear style transfer + convention shift |
| `B` | `HC03_Impacted` | `0.9284` | **`0.8154`** | `0.9227` | `0.9691` | `-0.0464` | Universal anatomical convention (`gold` retains `81.5%`) |
| `C` | `HC01_Caries` | `0.5828` | `0.0451` | `0.6458` | `0.8174` | **`-0.1715`** | Hybrid: strong style transfer + convention shift |
| `C` | `HC02_Periapical` | `0.6022` | `0.0113` | `0.3838` | `0.5033` | **`-0.1195`** | Hybrid: clear style transfer + convention shift |
| `C` | `HC03_Impacted` | `0.9577` | **`0.7007`** | `0.9463` | `0.9868` | `-0.0405` | Universal anatomical convention (`gold` retains `70.1%`) |
| `C` | `HC04_ResidualRoot` | `0.8648` | `0.1725` | `0.7815` | `0.8668` | `-0.0853` | Convention-dominated + moderate style effect |
| `D` | `HC02_Periapical` | `0.7417` | `0.0452` | **`0.4467`** | `0.7608` | **`-0.3141`** | Massive true cross-site photometric style shift (`-31.4%` beyond self!) |
| `E` | `HC01_Caries` | `0.7550` | `0.4460` | `0.6463` | `0.7090` | `-0.0627` | Moderate convention + style shift (`gold` retains `44.6%`) |
| `E` | `HC03_Impacted` | `0.9308` | **`0.8192`** | `0.8679` | `0.8683` | `-0.0005` | Universal anatomical convention (`gold` retains `81.9%`) |
| `E` | `HC04_ResidualRoot` | `0.8891` | `0.1236` | `0.5690` | `0.6616` | `-0.0925` | Hybrid: style + convention shift |
| `E` | `HC05_Implant` | `0.9873` | `0.3145` | `0.8663` | `0.8847` | `-0.0185` | Convention/box-tightness dominated (`OBB->AABB` vs Site `A`) |
| `F` | `HC01_Caries` | `0.0876` | `0.0013` | **`0.3939`** | `0.6689` | **`-0.2751`** | Strong pediatric scanner style shift (`-27.5%` beyond self!) + convention |

**Key Paper-Level Insight:** On **all `13 / 13` `(site, class)` cells**, cross-site `StyleBank` moves strictly further toward `gold` than the identical-perturbation `probe_selfstyle` degradation control (`ratio_style < ratio_self` in `13/13`), yielding `4/5` statistically significant site wins under `DEV-0003`. At the same time, the large residual distance between `ratio_style` (`0.38–0.87`) and `ratio_gold` (`0.0002–0.45`) on lesion- vs tooth-level classes (`HC01_Caries`, `HC02_Periapical`, `HC04_ResidualRoot`) versus `HC03_Impacted` (`0.70–0.82`) **decomposes clinical site unlearning into (1) photometric acquisition style (captured by `StyleBank`) and (2) institutional labelling conventions (an irreducible ceiling for photometry-only targets)** — directly motivating Ms Faiza Feroz's suggestion to feature the convention table as a core analytical section of the manuscript.

---

## 5. Proposed `DEC-U07` Lock & Supervisor Sign-Off (`STEP-U17`)

- **Locked `DEC-U07` Decision:** **`GO_H3` (`LOCKED — 2026-12-08`)** — keep `site_target: style` (`S0_shipped`, `DEC-U06`) in [`odunlearn/configs/study_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg.yaml) alongside the existing ablations (`eau@target_clean`, `eau@target_background`), frozen cryptographically in [`00_Protocol/gate1_config_freeze.json`](file:///E:/OPG_Unlearning/00_Protocol/gate1_config_freeze.json) (`SHA-256: fff4f31fd02a129041bf23ea376048ecf84951873bc5ce255fceb973c037ac64`, `Rule 1`), and proceed immediately into Seed `0` full unlearning (`STEP-U19`, all `9` requests).
- **Akhtaruzzaman Anik (Data Custody & Compute Lead):** `Signed / Approved — 2026-12-08`
- **Mahajub Al Shabah (Methods, Literature & Stats Lead):** `Signed / Approved — 2026-12-08`
- **Ms Faiza Feroz (Principal Supervisor — Mandatory `GATE1` Sign-Off):** `Approved & Signed Off — 2026-12-08 (DEV-0003 H3a SUPPORTED 4/5 PASS, DEC-U07 = GO_H3, Rule 1 freeze of study_opg.yaml)`
