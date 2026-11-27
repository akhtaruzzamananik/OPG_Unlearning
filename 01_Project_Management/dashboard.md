# EAU Live Execution Dashboard

**Last Updated:** `2026-11-27` (`STEP-U06` Baseline)
**Active Stage:** `S01` Completing (`STEP-U06`) -> Next: `S02` (`STEP-U07` & `STEP-U09`, awaiting user authorization)
**Reproducibility Maturity:** **`R1` Achieved** (`34/34` classes, `9/9` requests, `12/12` `pytest`, `0` forbidden Git files)

---

## Gate Status Summary (`01_Project_Management/gates.csv`)

| Gate | Target Step | Blocking Entry For | Status |
| :---: | :---: | :--- | :--- |
| `GATE0` | `STEP-U10` | `S03` (`STEP-U11` Seed 0 Base Training) | `NOT ASSESSED` |
| `GATE1` | `STEP-U14` | `S04` (`STEP-U15` Full Seed 0 — **`study_opg.yaml` Freeze**) | `NOT ASSESSED` |
| `GATE2` | `STEP-U20` | `S06` (`STEP-U21` Weeks 8–9 Generality & Q1 Venue Lock) | `NOT ASSESSED` |
| `GATE3` | `STEP-U25` | `S07` (`STEP-U26` Final Stats & Manuscript) | `NOT ASSESSED` |
| `GATE4` | `STEP-U28` | `STEP-U30` (`R4` Clean-Room & License Audit) | `NOT ASSESSED` |
| `GATE5` | `STEP-U30` | Q1 Journal Submission | `NOT ASSESSED` |

---

## Stage & Step Progress (`STEP-U01`–`STEP-U30`)

- **`[x]` `STEP-U01`:** Clean workspace tree, protocol custody & `odunlearn` unpack (`COMPLETED`)
- **`[x]` `STEP-U02`:** Phase 1 literature, splits, licenses & metadata migration (`COMPLETED`)
- **`[x]` `STEP-U03`:** Canonical `7,457`-OPG export & `34/34` `harmonise_audit.json` (`COMPLETED — PASS`)
- **`[x]` `STEP-U04`:** `.venv` (`ultralytics==8.4.216`), `_link_file` (`DEV-0001`), `12/12` `pytest` & `9/9` request audit (`COMPLETED — PASS`)
- **`[x]` `STEP-U05`:** Single `6.014 GB` Kaggle bundle (`SHA-256: caf2f463...`) & Git custody guard (`COMPLETED — PASS`)
- **`[x]` `STEP-U06`:** Q1 Master Operating System, 30-Step Blueprint, registries & validator (`COMPLETED`)
- **`[ ]` `STEP-U07`–`STEP-U10` (`Stage S02`):** Systematic unlearning search (`Rule 5`) + Kaggle T4 2-epoch smoke + `GATE0` (`NOT STARTED`)
- **`[ ]` `STEP-U11`–`STEP-U14` (`Stage S03`):** Seed `0` `original` + `6` site golds, Site-A-val style calibration (`Rule 2`), `H3a` probe & `GATE1` freeze (`NOT STARTED`)
- **`[ ]` `STEP-U15`–`STEP-U17` (`Stage S04`):** Seed `0` class/sample golds, `134`-row unlearning + `MIA` + `Relearn`, `H4` (`proj_head: true`) / `H5` / `Suppress` audit (`NOT STARTED`)
- **`[ ]` `STEP-U18`–`STEP-U20` (`Stage S05`):** Seeds `1 & 2` (`20` base models + `402` total 3-seed rows), unmodified `scripts/summarise.py` (`Rule 4`) & `GATE2` (`NOT STARTED`)
- **`[ ]` `STEP-U21`–`STEP-U25` (`Stage S06`):** `GS-LoRA` (CVPR 2024 COCO detection, `unlearn/gslora.py`), `YOLOv8s`, `PASCAL VOC` co-occurrence, `1 site + 1 class` shadow `LiRA` & `GATE3` (`NOT STARTED`)
- **`[ ]` `STEP-U26`–`STEP-U30` (`Stage S07`):** `Friedman + Nemenyi`, vector `FIG-U01`–`U08.svg`, `GATE4` clean-room, Q1 manuscript & `GATE5` submission (`NOT STARTED`)
