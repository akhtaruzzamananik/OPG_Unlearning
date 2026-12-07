# EAU Live Execution Dashboard

**Last Updated:** `2026-12-08` (`STEP-U16` `COMPLETED — PASS`: `H1 = 6/6`, `H3a [stats.py] = 6/6`, **`DEV-0003 B–F Control = 4/5 PASS, 0 FAIL, 1 UNDECIDED -> SUPPORTED`**; `GATE1_review.md` drafted pending Supervisor sign-off)
**Active Stage:** `S04` Awaiting **`GATE1` (`STEP-U17`)** Sign-Off by **Ms Faiza Feroz** (`STEP-U18` 3 remaining Seed `0` gold trainings running in parallel)
**Reproducibility Maturity:** **`R1` Achieved** (`34/34` classes, `9/9` requests, `12/12` `pytest`, `0` forbidden Git files, `Rule 4` `stats.py` verified)

---

## Gate Status Summary (`01_Project_Management/gates.csv`)

| Gate | Stage | Target Step | Protocol PDF p. 11 Supervisory / Technical Role | Status |
| :---: | :---: | :---: | :--- | :---: |
| `GATE0` | `S03` | `STEP-U13` | **Supervisor Class-Map Sign-Off**, Weeks 1–2 Structured Literature Review (`Rule 5`) & Real-OPG T4 Smoke (`DEC-U01..03, U09`) | **`PASS` (`2026-12-03`)** |
| `GATE1` | `S04` | `STEP-U17` | **Protocol Gate 1 (`DEV-0003` `H3a` `B–F` Control)**, `Site A val` Calibration (`Rule 2`) & `study_opg.yaml` Freeze (`Rule 1`) | **`READY — PENDING SIGN-OFF`** |
| `GATE2` | `S06` | `STEP-U24` | **Protocol Gate 2 (`H1–H3: framing`)**, `3`-Seed `402`-Row `stats.py` Audit (`Rule 4`) & Q1 Venue Lock (`DEC-U10..12`) | `NOT ASSESSED` |
| `GATE3` | `S08` | `STEP-U30` | Weeks 8–9 Generality (`GS-LoRA`, `YOLOv8s`, `PASCAL VOC`, optional `1 site + 1 class` `LiRA`) | `NOT ASSESSED` |
| `GATE4` | `S10` | `STEP-U36` | **Supervisor Hypothesis-Table Pre-Writing Review (`Protocol p. 11`)**, `R4` `0`-Diff Clean-Room & `CC-BY-4.0` Audit | `NOT ASSESSED` |
| `GATE5` | `S12` | `STEP-U42` | Final Internal Review, `0`-Diff Claim Audit, Tier-3 Off-Git Vault (`Rule 3`) & Q1 Submission | `NOT ASSESSED` |

---

## Stage & Step Progress (`12` Stages, `42` Steps: `STEP-U01`–`STEP-U42`)

- **`[x]` `Stage S01` (`STEP-U01`–`STEP-U06` — Local Foundation & Custody):**
  - `[x]` `STEP-U01`: Isolated workspace init, Git guard & protocol unpack (`COMPLETED`)
  - `[x]` `STEP-U02`: Phase 1 splits (`SPLIT0001`–`0006`), `classes.csv` (`c3f91dfc...`) & license migration (`COMPLETED`)
  - `[x]` `STEP-U03`: Canonical `7,457`-OPG export & `34/34` `harmonise_audit.json` (`COMPLETED — PASS`)
  - `[x]` `STEP-U04`: `.venv` (`ultralytics==8.4.216`), `_link_file` (`DEV-0001`), `12/12` `pytest` & `9/9` request audit (`COMPLETED — PASS`)
  - `[x]` `STEP-U05`: Single `6.014 GB` Private Kaggle zip (`SHA-256: caf2f463...`) & Git custody guard (`COMPLETED — PASS`)
  - `[x]` `STEP-U06`: `v2.0.0` `14`-Chapter OS, `42`-Step Blueprint (`20` fields/step), registries, validator & GitHub remote (`COMPLETED`)
- **`[x]` `Stage S02` (`STEP-U07`–`STEP-U10` — Structured Literature Review, `Rule 5` — `COMPLETED`):**
  - `[x]` `STEP-U07`: Structured literature search protocol (`02_Literature/unlearning_systematic_search/search_protocol.md`, `Query-U1..U4`, `SEED-01..16`, `7`-item quality rubric; Google Scholar-only -> called *"structured literature review"* in manuscript per `2026-12-04` supervisor correction) (`COMPLETED`)
  - `[x]` `STEP-U08`: Deduplicated master bibliography (`papers.csv`: `43` unique PDFs, `0` duplicates, `16/16` mandatory seeds) & `search_log.md` (`COMPLETED`)
  - `[x]` `STEP-U09`: Two-stage full-text screening (`screening.csv`: `43/43` parity; `2` Stage-1 + `11` Stage-2 excluded) & `30` `TU06` extraction cards (`3` `INC-DET`, `6` `INC-MED`, `21` `INC-METH`) (`COMPLETED`)
  - `[x]` `STEP-U10`: Falsifiable `UGAP01`–`UGAP06` gap matrix (`Rule 5`) & CVPR-2024 `GS-LoRA` COCO-detection spec (`DEC-U09` `LOCKED`) (`COMPLETED`)
- **`[x]` `Stage S03` (`STEP-U11`–`STEP-U13` — Private Kaggle Setup, Real-OPG Smoke & `GATE0` — `COMPLETED`):**
  - `[x]` `STEP-U11`: Private Kaggle `opg-canonical-7457` mount, `kaggle_session_setup.sh`, `ultralytics==8.4.216`, `12/12` `pytest` & `9/9` Linux/T4 parity (`COMPLETED — PASS`)
  - `[x]` `STEP-U12`: Real-OPG T4 smoke (`1280px` FP32/AMP + `640px` AMP & `1`-ep `EAU` `PASS`, `0` OOM / `0` NaN), `DEV-0002`, & `DEC-U01`–`U03` `LOCKED` (`COMPLETED — PASS`)
  - `[x]` `STEP-U13`: **`GATE0`** Supervisor Class-Map (`34/34`), Literature (`Rule 5`) & Real-OPG Smoke Sign-Off (`COMPLETED — GATE0 PASS`, tag `v0.1.0-custody-verified`)
- **`[ ]` `Stage S04` (`STEP-U14`–`STEP-U17` — Week 3 Pilot, `Rule 2` Calibration & `GATE1` — `IN PROGRESS`):**
  - `[x]` `STEP-U14`: Seed `0` `original` + `6` site gold `YOLO11s` detectors (`640px`, `amp=true`, Dual-T4 `15.65h` wall / `29.52` GPU-h; `7/7` unique `SHA-256`, `nc=5`, `seed0_site_models_manifest.json`) (`COMPLETED — PASS`)
  - `[x]` `STEP-U15`: `Site A val` (`214` OPGs) `StyleBank` strength calibration (`Rule 2`, **`DEC-U06 = LOCKED`** to `S0_shipped`: `|gap|` `0.22807 -> 0.07075`, `0` overshoot) (`COMPLETED — PASS`)
  - `[x]` `STEP-U16`: Zero-training `6`-site `H1` + `DEV-0003` `H3a` probe (`24` flat / `18` ep rows; `H1 = 6/6`, `H3a = 6/6`, **`DEV-0003 B–F Control = 4/5 PASS [B,D,E,F], 0 FAIL, 1 UNDECIDED [C] -> SUPPORTED`**; `A_orig = 0.564–0.673`, `convention_table.csv` exported) (`COMPLETED — PASS`)
  - `[ ]` `STEP-U17`: **`GATE1`** (`DEV-0003` `H3a` sign-off & `study_opg.yaml` cryptographic freeze, `Rule 1`) (`PENDING SUPERVISOR SIGN-OFF — GATE1_review.md drafted`)
- **`[ ]` `Stage S05` (`STEP-U18`–`STEP-U20`):** Week 4 — Seed `0` class/sample golds, `134`-row unlearn/MIA/KL/relearn & conditional `H4` (`proj_head: true`) / `H5` audit (`NOT STARTED`)
- **`[ ]` `Stage S06` (`STEP-U21`–`STEP-U24`):** Weeks 5–7 — Dual-Kaggle `Seeds 1 & 2` (`30` `YOLO11s` models, `402` rows), unmodified `summarise.py` (`Rule 4`) & **`GATE2`** framing lock (`NOT STARTED`)
- **`[ ]` `Stage S07` (`STEP-U25`–`STEP-U26`):** Week 8 — `GS-LoRA` (CVPR 2024 COCO detection) YOLO adapter (`unlearn/gslora.py`, `test_gslora.py`) & `3`-seed OPG run (`27` rows) (`NOT STARTED`)
- **`[ ]` `Stage S08` (`STEP-U27`–`STEP-U30`):** Weeks 8–9 — `3`-seed `YOLOv8s` repeat, `5`-class `PASCAL VOC` subset, optional `1 site + 1 class` shadow `LiRA` & **`GATE3`** (`NOT STARTED`)
- **`[ ]` `Stage S09` (`STEP-U31`–`STEP-U34`):** Week 10 — `GroupID` `paired_gap_ci` + `N=9` `Friedman + Nemenyi`, `TAB-U01`–`U07`, `ERR-U1`–`U6` & vector `FIG-U01`–`U08.svg` (`NOT STARTED`)
- **`[ ]` `Stage S10` (`STEP-U35`–`STEP-U36`):** Week 10 — One-command `R4` `0`-diff clean-room reproduction & **`GATE4` Supervisor Hypothesis-Table Pre-Writing Sign-Off** (`NOT STARTED`)
- **`[ ]` `Stage S11` (`STEP-U37`–`STEP-U40`):** Weeks 11–12 — Q1 manuscript (`§1`–`§6` + Supplement), `0`-diff `audit_manuscript_numbers.py`, `CLAIM-2024` & Cover Letter (`NOT STARTED`)
- **`[ ]` `Stage S12` (`STEP-U41`–`STEP-U42`):** Week 12 — Tier-3 Off-Git Rebuttal Vault (`Rule 3` restore check), `CRediT` lock & **`GATE5`** Q1 submission (`NOT STARTED`)
