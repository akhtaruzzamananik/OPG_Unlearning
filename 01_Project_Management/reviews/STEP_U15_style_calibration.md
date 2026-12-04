# STEP-U15 — Validation-Only StyleBank Calibration (`Rule 2`)

- **Date:** `2026-12-04` | **Author:** Mahajub Al Shabah & Akhtaruzzaman Anik (`DEC-U06`)
- **Git Commit (Script Base):** `f866184efec385ff68d949dbbae27b9a4ad4283f` | **Ultralytics:** `8.4.216` | **Device:** `cpu` (`imgsz=640`, `style_refs=128`, `seed=0`)
- **Data Split Audited:** **Strictly `Site A` (`DS0001`) `val` (`214` radiographs ONLY; `925` annotated boxes).** Zero `test` (`1,082`), zero `Site A train` (`994`), and zero `Sites B–F` evaluation images inspected (`Rule 2` mechanically asserted).
- **Retain Reference Pool for `StyleBank`:** `128` deterministic downsampled (`256x256`) references drawn strictly from `Sites B–F train` (`4112` images; identical reference set reused across all `4` scales).
- **Models Compared (`Seed 0`):** `seed0/original/model.pt` (`SHA-256: b63b0821870ad0b189373202b85e224c7f8a0f3e1d49e9df60672c9f801a4254`) vs `seed0/site-A/gold/model.pt` (`SHA-256: 340e3d35fbba173d8a058234b7d2bcefe8e54afca7155a9d3b1331d4292702b0`).
- **Baseline Gap on `Site A val`:** `F_val(orig) = 0.37689`, `F_val(gold) = 0.14882`, signed gap `F_val(orig) - F_val(gold) = +0.22807` (`|gap| = 0.22807`).

| Scale ID | `p_hist` | `gamma` | `contrast` | `blur` | `noise` | `F_val(orig)` | `F_val(gold)` | `F_val(probe)` | Signed Gap `F_val(probe) - F_val(gold)` | `|Gap|` | Overshoot `< -0.03`? |
| :--- | :---: | :---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `S0_shipped` **<-- WINNER** | `1.0` | `[0.75, 1.35]` | `[0.85, 1.15]` | `[0.0, 1.2]` | `[0.0, 0.02]` | `0.37689` | `0.14882` | `0.21957` | `+0.07075` | `0.07075` | `NO` |
| `S1_moderate` | `1.0` | `[0.85, 1.18]` | `[0.9, 1.1]` | `[0.0, 0.7]` | `[0.0, 0.012]` | `0.37689` | `0.14882` | `0.25164` | `+0.10282` | `0.10282` | `NO` |
| `S2_gentle` | `1.0` | `[0.92, 1.08]` | `[0.95, 1.05]` | `[0.0, 0.3]` | `[0.0, 0.006]` | `0.37689` | `0.14882` | `0.25556` | `+0.10674` | `0.10674` | `NO` |
| `S3_hist_only` | `1.0` | `[1.0, 1.0]` | `[1.0, 1.0]` | `[0.0, 0.0]` | `[0.0, 0.0]` | `0.37689` | `0.14882` | `0.25399` | `+0.10517` | `0.10517` | `NO` |

## Per-Class `AP@50` Diagnostic (`Site A val` ONLY — `Rule 2` Compliant)

| Evaluator | `mAP@50` | `mAP@50:95` | Per-Class `AP@50` (`Site A` annotated classes) |
| :--- | ---: | ---: | :--- |
| `original` (clean) | `0.37689` | `0.16653` | `{"HC01_Caries": 0.18212, "HC02_Periapical": 0.22822, "HC03_Impacted": 0.62218, "HC04_ResidualRoot": 0.48465, "HC05_Implant": 0.36729}` |
| `site-A/gold` (oracle) | `0.14882` | `0.06078` | `{"HC01_Caries": 5e-05, "HC02_Periapical": 0.00853, "HC03_Impacted": 0.5478, "HC04_ResidualRoot": 0.17846, "HC05_Implant": 0.00925}` |
| `probe_style` (`S0_shipped`) | `0.21957` | `0.09352` | `{"HC01_Caries": 0.05408, "HC02_Periapical": 0.12682, "HC03_Impacted": 0.5167, "HC04_ResidualRoot": 0.22243, "HC05_Implant": 0.17782}` |
| `probe_style` (`S1_moderate`) | `0.25164` | `0.10534` | `{"HC01_Caries": 0.08571, "HC02_Periapical": 0.13979, "HC03_Impacted": 0.52476, "HC04_ResidualRoot": 0.26363, "HC05_Implant": 0.24431}` |
| `probe_style` (`S2_gentle`) | `0.25556` | `0.10644` | `{"HC01_Caries": 0.10001, "HC02_Periapical": 0.13552, "HC03_Impacted": 0.50527, "HC04_ResidualRoot": 0.2656, "HC05_Implant": 0.2714}` |
| `probe_style` (`S3_hist_only`) | `0.25399` | `0.10753` | `{"HC01_Caries": 0.09934, "HC02_Periapical": 0.12778, "HC03_Impacted": 0.50352, "HC04_ResidualRoot": 0.25635, "HC05_Implant": 0.28294}` |

## Selection Rule & `DEC-U06` Lock

- **Pre-Registered Rule (`Blueprint STEP-U15`):** Minimize `|F_val(probe_style) - F_val(gold)|` subject to `F_val(probe_style) - F_val(gold) >= -0.03`.
- **Fallback Triggered (all 4 scales `< -0.03`):** `NO`.
- **Locked `DEC-U06` Winner Written to `odunlearn/configs/study_opg.yaml`:** **`S0_shipped`** -> `{"p_hist": 1.0, "gamma": [0.75, 1.35], "contrast": [0.85, 1.15], "blur": [0.0, 1.2], "noise": [0.0, 0.02]}` (frozen permanently prior to `STEP-U16` zero-training `6`-site `H3a` probe).
- **Improvement vs Clean Original on `Site A val`:** `|F_val(orig) - F_val(gold)| = 0.22807` -> `|F_val(probe[S0_shipped]) - F_val(gold)| = 0.07075` (`delta = +0.15732`).
- **Calibration Runtime:** `881.8s` (`0.245h`).
