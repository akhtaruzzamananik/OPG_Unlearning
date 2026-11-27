# Research Team Division of Labor & Weekly Handoff Contract

**Project:** Entanglement-Aware Unlearning for Dense Detectors (`EAU`)
**Supervisors:** Ms Faiza Feroz (Principal Supervisor) & Israt Jahan (Co-Supervisor), Dept. of CSE, DIU

---

## Core Role Ownership

| Workstream | Primary Lead | Secondary / Reviewer | Key Deliverables |
| :--- | :--- | :--- | :--- |
| **Data Custody, Preprocessing & Bundle Engineering** | **Akhtaruzzaman Anik** (`232-15-252`) | Mahajub Al Shabah | `export_canonical_opg.py`, `harmonise_audit.json` (`34/34`), `odunlearn_opg_canonical_7457.zip` (`caf2f463...`), `prepare_voc_cooccur.py` |
| **Systematic Unlearning Literature Review (`Rule 5`)** | **Mahajub Al Shabah** (`232-15-900`) | Akhtaruzzaman Anik | `search_log.md`, `papers.csv`, `screening.csv`, `>=25` extraction cards, `gap_synthesis_matrix.md` (`TAB-U01`) |
| **Base & Gold Detector Training (`YOLO11s`, `YOLOv8s`, `VOC`)** | **Akhtaruzzaman Anik** (`Seeds 0 & 1`) | **Mahajub Al Shabah** (`Seed 2`) | `30` `YOLO11s` checkpoints + `YOLOv8s` + `VOC` base/gold models, `compute_ledger.csv` SHA-256 tracking |
| **Unlearning Execution, `GS-LoRA`, `MIA` & `Relearn` Curves** | **Mahajub Al Shabah** (`232-15-900`) | Akhtaruzzaman Anik | `calibrate_style_siteA_val.py`, `unlearn/gslora.py`, `402`-row `results.jsonl`, `STEP_U17_durability_and_h5_audit.md`, `1 site + 1 class` shadow `LiRA` |
| **Mechanical `stats.py`, `Friedman + Nemenyi` & Vector Figures** | **Mahajub Al Shabah** (`Stats/Tables`) | **Akhtaruzzaman Anik** (`Figures/Clean-Room`) | Unmodified `reports_tracked/{results_flat.csv, endpoints.csv, hypotheses.json}` (`Rule 4`), `run_friedman_nemenyi.py`, `TAB-U01`–`U07`, `FIG-U01`–`U08.svg` (`CC-BY-4.0` verified) |
| **Q1 Manuscript Drafting, `CLAIM-2024` & Reproducibility** | **Joint Co-Leads** | **Ms Faiza Feroz & Israt Jahan** | Full Q1 paper (`05_Paper_Writing/`), `DP1`–`DP5` table (`TAB-U02`), `CLAIM-2024` & Repro checklists, `GATE5` submission |

---

## 12-Week Milestone Schedule (`Msg 1` + `Msg 2` Unified Q1 Plan)

- **Weeks 1–2 (`Stages S01–S02`, `STEP-U01`–`STEP-U10`):** Workspace custody & bundle (`Steps 1–6` `DONE`); Shabah completes PRISMA search & `GS-LoRA` spec (`STEP-U07`–`U08`); Anik runs 2-epoch Kaggle T4 smoke (`STEP-U09`) -> **`GATE0` Sign-Off**.
- **Weeks 3–4 (`Stages S03–S04`, `STEP-U11`–`STEP-U17`):** Seed `0` `original` + `6` site golds (`STEP-U11`), Site-A-val-only `StyleBank` calibration (`STEP-U12`, `Rule 2`), 6-site `H3a` probe (`STEP-U13`) -> **`GATE1` `study_opg.yaml` Freeze (`Rule 1`, `STEP-U14`)** -> Full Seed `0` class/sample golds + `15`-row unlearning + `H4`/`H5` audit (`STEP-U15`–`U17`).
- **Weeks 5–7 (`Stage S05`, `STEP-U18`–`STEP-U20`):** Coordinated dual-Kaggle `Seeds 1 & 2` (`20` models, `Anik = s1`, `Shabah = s2`), full 3-seed unlearning + `MIA` + `Relearn`, unmodified `stats.py` (`Rule 4`) -> **`GATE2` Framing & Q1 Venue Lock (`STEP-U20`)**.
- **Weeks 8–9 (`Stage S06`, `STEP-U21`–`STEP-U25`):** Q1 Generality Suite — `GS-LoRA` (CVPR 2024) adapter + 3-seed OPG (`STEP-U21`–`U22`), `YOLOv8s` repeat (`STEP-U23`), `PASCAL VOC` co-occurrence benchmark (`STEP-U24`), optional `8–16` shadow `LiRA` -> **`GATE3` Sign-Off (`STEP-U25`)**.
- **Weeks 10–12 (`Stage S07`, `STEP-U26`–`STEP-U30`):** `Friedman + Nemenyi CD` + paired `GroupID` bootstrap tables (`STEP-U26`), vector `FIG-U01`–`U08` (`STEP-U27`), **`GATE4` Clean-Room Reproduction (`STEP-U28`)**, Q1 manuscript + `CLAIM-2024` (`STEP-U29`) -> **`GATE5` Supervisor Sign-Off & Submission (`STEP-U30`)**.
