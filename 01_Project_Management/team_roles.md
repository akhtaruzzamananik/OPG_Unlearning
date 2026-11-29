# Research Team Division of Labor & 12-Week Protocol Contract

**Project:** Entanglement-Aware Unlearning for Dense Detectors (`EAU`)
**Supervisors:** Ms Faiza Feroz (Principal Supervisor & Protocol Author) & Israt Jahan (Co-Supervisor), Dept. of CSE, DIU
**Governing Authority:** `00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf` (`p. 11`) & `EAU_RESEARCH_OPERATING_SYSTEM.md` (`§12`)

---

## Core Role Ownership (`Protocol PDF p. 11`)

| Workstream | Primary Lead | Secondary / Co-Reviewer | Key Deliverables (`STEP-U01`–`STEP-U42`) |
| :--- | :--- | :--- | :--- |
| **Data Custody, Manifest, Harmonisation & Bundles** | **Akhtaruzzaman Anik** (`232-15-252`) | Mahajub Al Shabah | `export_canonical_opg.py`, `harmonise_audit.json` (`34/34`), `odunlearn_opg_canonical_7457.zip` (`caf2f463...`), `prepare_voc_cooccur.py` (`STEP-U01`–`U05`, `U29`) |
| **Systematic Unlearning Literature Review (`Rule 5`)** | **Mahajub Al Shabah** (`232-15-900`) | Akhtaruzzaman Anik (Reviewer 2) | `search_protocol.md`, `search_log.md`, `papers.csv`, `screening.csv`, `>=25` cards (`GS-LoRA, UOD-Bench, DELETE, SCU, Lethe`), `gap_synthesis_matrix.md` (`STEP-U07`–`U10`) |
| **Original & Gold Detector Training & Compute Registry** | **Akhtaruzzaman Anik** (`Seeds 0, 1`, `v8s`, `VOC`) | **Mahajub Al Shabah** (`Seed 2` Kaggle) | `30` `YOLO11s` + `YOLOv8s` + `VOC` checkpoints (`model.pt` + `train_info.json`), `compute_ledger.csv`, `*_models_manifest.json` (`STEP-U11`–`U12`, `U14`, `U18`, `U21`–`U22`, `U27`, `U29`) |
| **Methods, `GS-LoRA`, Ablations, `MIA` & `Relearn`** | **Mahajub Al Shabah** (`232-15-900`) | Akhtaruzzaman Anik | `calibrate_style_siteA_val.py` (`Rule 2`), `H3a` probe, `402`-row `results.jsonl`, `proj_head: true` Pareto (`U20`), `unlearn/gslora.py` (`U25`–`U26`), optional `1 site + 1 class` `LiRA` (`U30`) |
| **Statistics (`stats.py`, `Friedman/Nemenyi`) & Figures** | **Mahajub Al Shabah** (Stats & `TAB-U01`–`07`) | **Akhtaruzzaman Anik** (`FIG-U01`–`08` & `R4`) | Unmodified `summarise.py` reports (`Rule 4`), `run_friedman_nemenyi.py` (`N=9`), `TAB-U01`–`U07`, `FIG-U01`–`U08.svg` (`CC-BY-4.0`), `reproduce_tables_and_figures` (`STEP-U31`–`U35`) |
| **Supervisor Sign-Offs & Pre-Writing Table Review** | **Ms Faiza Feroz & Israt Jahan** | Both Leads | Sign off: *(1)* `34/34` class map (`GATE0`), *(2)* `Gate 1` (`H3a`, `STEP-U17`), *(3)* `Gate 2` (`H1`–`H3` framing, `STEP-U24`), *(4)* **Hypothesis table before writing (`GATE4`, `STEP-U36`)**, *(5)* `GATE5` (`STEP-U42`) |
| **Q1 Manuscript Drafting & Internal Review** | **Mahajub Al Shabah** (`§3` Methods, `§5` Results first draft) & **Akhtaruzzaman Anik** (`§4` Setup, Repro) | **Ms Faiza Feroz & Israt Jahan** | `05_Paper_Writing/` (`main.tex`, Supplement, `claim_traceability.csv` `0`-diff audit, `CLAIM-2024`), Tier-3 Rebuttal Vault (`Rule 3`) & portal submission (`STEP-U37`–`U42`) |

---

## 12-Week, 5-Phase Milestone Schedule (`Protocol PDF p. 11` Exact Mapping)

- **Weeks 1–2 (`Set-up` — `Stages S01–S03`, `STEP-U01`–`STEP-U13`):** Local custody, `34/34` class check, `6.014 GB` zip & PRISMA search protocol (`STEP-U01`–`U07` `DONE`); Shabah executes `STEP-U08`–`U10` (`Rule 5`); Anik uploads Private Kaggle dataset & runs `2`-epoch `1280px` real-OPG smoke (`STEP-U11`–`U12`) -> **`GATE0` Supervisor Class-Map & Smoke Sign-Off (`STEP-U13`)**.
- **Week 3 (`Pilot` — `Stage S04`, `STEP-U14`–`STEP-U17`):** Seed `0` `original` + `6` site golds (`STEP-U14`), `Site A val`-only `StyleBank` calibration (`STEP-U15`, `Rule 2`), `6`-site zero-training `H3a` probe (`STEP-U16`) -> **`GATE1` (`H3a: 4/6 sites` Go/Kill/Reframe + `study_opg.yaml` Freeze `Rule 1`, `STEP-U17`)**.
- **Weeks 4–7 (`Main study` — `Stages S05–S06`, `STEP-U18`–`STEP-U24`):** Seed `0` class/sample golds + `134`-row unlearn/MIA/relearn + conditional `proj_head: true` `H4` check (`STEP-U18`–`U20`); dual-Kaggle `Seed 1` (Anik) & `Seed 2` (Shabah) + `402`-row unmodified `summarise.py` (`Rule 4`, `STEP-U21`–`U23`) -> **`GATE2` (`H1–H3: framing` & Venue Lock, `STEP-U24`)**.
- **Weeks 8–9 (`Generality` — `Stages S07–S08`, `STEP-U25`–`STEP-U30`):** `GS-LoRA` YOLO adapter & `3`-seed OPG (`STEP-U25`–`U26`), `YOLOv8s` `3`-seed repeat (`STEP-U27`–`U28`), `5`-class `PASCAL VOC` subset (`STEP-U29`), optional `1 site + 1 class` shadow `LiRA` & **`GATE3` (`STEP-U30`)**.
- **Weeks 10–12 (`Write-up` — `Stages S09–S12`, `STEP-U31`–`STEP-U42`):** `GroupID` `paired_gap_ci` + `N=9` `Friedman + Nemenyi`, `TAB-U01`–`U07`, `FIG-U01`–`U08.svg`, `R4` clean-room (`STEP-U31`–`U35`) -> **`GATE4` Supervisor Hypothesis-Table Pre-Writing Sign-Off (`STEP-U36`)** -> Manuscript `§1`–`§6` + `0`-diff claim audit + `CLAIM-2024` (`STEP-U37`–`U40`) -> Tier-3 Off-Git Vault (`Rule 3`) & **`GATE5` Submit (`STEP-U41`–`U42`)**.
