# Structured Literature Review Search & Deduplication Log (`STEP-U08`)

| Field | Value |
| :--- | :--- |
| **Document** | [`02_Literature/unlearning_systematic_search/search_log.md`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/search_log.md) (`Template TU05`) |
| **Project** | Entanglement-Aware Unlearning for Dense Detectors (`EAU`) |
| **Stage / Step** | Stage `S02` · `STEP-U08` · Feeds `STEP-U09` (`screening.csv` & `summaries/`) and `Rule 5` |
| **Search Execution Date (UTC)** | `2026-11-30` (local `2026-12-01` `+06:00`) |
| **Executed By (Reviewer 1)** | **Mahajub Al Shabah** (`232-15-900`, Literature & Methods Lead) |
| **Custody & Deduplication Audit (Reviewer 2)** | **Akhtaruzzaman Anik** (`232-15-252`, Data Custody & Reproducibility Lead) |
| **Governing Protocol** | [`02_Literature/unlearning_systematic_search/search_protocol.md`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/search_protocol.md) (`v1.0.0`, `STEP-U07`) |
| **Master Bibliography** | [`02_Literature/unlearning_systematic_search/papers.csv`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/papers.csv) (`43` unique records, `UPAP0001`–`UPAP0043`) |
| **Off-Git Full-Text Archive** | `02_Literature/unlearning_systematic_search/papers/` (`43 / 43` verified `%PDF-` files, `*.pdf` gitignored per `Rule 3`) |

---

## 1. Executed Search Queries & Curation Channels

All candidate full-text PDFs were retrieved lawfully via **Google Scholar** (`Custom range: 2019–2026`, `Include patents: unchecked`; year filter removed only for pre-2019 methodological anchors `SEED-14` `2015/2016` and `SEED-16` `2006`) plus direct title/arXiv lookups for the `16` mandatory seeds (`SEED-01`–`SEED-16`).

| Channel / Query ID | Exact Executed Google Scholar Query / Lookup Strategy | Filter Window | Archived PDFs Contributed | PaperID Range / Records |
| :---: | :--- | :---: | :---: | :--- |
| **Direct Seeds (`T1`)** | Exact title lookups for `Protocol PDF p. 1` priority works (`GS-LoRA`, `UOD-Bench`, `DELETE`, `SCU`, `Lethe`) | `2024–2026` | **5** | `UPAP0001`–`UPAP0005` (`01_Protocol_Top5_Seeds/`) |
| **Direct Seeds (`T2`)** | Exact title lookups for `SEED-06`–`SEED-14b` & `SEED-16` (`SCRUB`, `SalUn`, `Unrolling SGD`, `SISA`, `Eternal Sunshine`, `GPM`, `LiRA`, `Łucki 2025`, `AdaBN`, `BatchNorm`, `Demšar 2006`) | `2006–2025` | **11** | `UPAP0006`–`UPAP0016` (`02_MustHave_Baselines_and_Anchors/`) |
| **`Query-U1`** | `(intitle:unlearning OR intitle:forgetting) ("object detection" OR "object detector" OR YOLO OR DETR OR "Faster R-CNN" OR "open-vocabulary")` | `2019–2026` *(+ `2017` snowball `UPAP0034`)* | **7** *(+ `UPAP0001`, `UPAP0002`)* | `UPAP0031`–`UPAP0037` (`06_Continual_Forgetting_and_Generative_Related/`) |
| **`Query-U2`** | `(intitle:unlearning OR intitle:forgetting) ("medical imaging" OR "medical image" OR radiograph OR "X-ray" OR dental OR MRI OR histopathology)` | `2019–2026` | **8** *(+ `UPAP0005`)* | `UPAP0017`–`UPAP0021` (`03_Query_U2_Medical_Unlearning/`) + `UPAP0038`–`UPAP0040` (`06_Continual_Forgetting_and_Generative_Related/`) |
| **`Query-U3`** | `(intitle:unlearning OR intitle:forgetting) (LoRA OR "group sparse" OR distillation OR "gradient projection" OR "weight saliency" OR BatchNorm) (CIFAR OR ImageNet OR COCO OR "object detection")` | `2019–2026` | **4** *(+ `UPAP0001/03/04/06/07/08/11`)* | `UPAP0022`–`UPAP0024` (`04_Query_U3_Vision_Unlearning_Methods/`) + `UPAP0041` (`06_Continual_Forgetting_and_Generative_Related/`) |
| **`Query-U4`** | `(intitle:unlearning OR intitle:forgetting) (relearning OR "fine-tuning attack" OR LiRA OR "likelihood ratio" OR "membership inference" OR "over-unlearning")` | `2019–2026` *(+ `2013` false-positive `UPAP0043`)* | **8** *(+ `UPAP0005/12/13`)* | `UPAP0025`–`UPAP0030` (`05_Query_U4_Audits_MIA_Relearning/`) + `UPAP0042`–`UPAP0043` (`07_Off_Topic_False_Positives/`) |

> **Transparent Coverage & Terminology Disclosure (Supervisor Correction, `2026-12-04`):** Institutional bulk `.ris`/`.bib` exports from Scopus and IEEE Xplore were not exported separately in this manual **Google Scholar-only** curation pass; exact Google Scholar top-page screening was performed manually by the research team, retaining both primary in-scope candidates (`UPAP0001`–`UPAP0030`) and representative boundary/false-positive records (`UPAP0031`–`UPAP0043`) for auditable Stage-1/Stage-2 screening in `STEP-U09`. Per Ms Faiza Feroz's `2026-12-04` review, the manuscript must describe this strictly as a **"structured literature review"** (not a `"PRISMA-2020 systematic review"`), and report the single-engine retrieval constraint transparently in Manuscript §2/§7.

---

## 2. Deterministic Deduplication & File Integrity Verification

Executed programmatically on `2026-12-01` across `02_Literature/unlearning_systematic_search/papers/`:

| Audit Check | Result | Details |
| :--- | :---: | :--- |
| **Total Archived PDFs Verified** | **`43 / 43`** | Every file begins with valid `%PDF-` magic header (`0` corrupt files). |
| **SHA-256 Exact Binary Deduplication** | **`43 / 43` unique** | `0` byte-identical duplicate PDFs removed. |
| **DOI / arXiv Identifier Deduplication** | **`0` collisions** | Verified across all `43` rows of `papers.csv`. |
| **Fuzzy Title Similarity (`>= 0.94`) Check** | **`0` duplicates** | Note: `UPAP0001` (`Zhao 2024`, CVPR 2024 `GS-LoRA`, `arXiv:2403.11530`) and `UPAP0024` (`Zhao 2026`, journal extension *"Practical Continual Forgetting for Pre-trained Vision Models"*, `arXiv:2501.09705`) are distinct publications evaluated explicitly during `STEP-U09` full-text screening. |
| **Git Custody Check (`Rule 3`)** | **`PASS`** | `0` `.pdf` files tracked in Git (`02_Literature/**/*.pdf` gitignored). |

---

## 3. Mandatory `16`-Paper Seed Recall Verification (`16 / 16 = 100%`)

| Seed ID | Protocol Priority | Assigned `PaperID` | Verified FirstAuthor & Year | Verified Venue / Identifier |
| :---: | :---: | :---: | :--- | :--- |
| **`SEED-01`** | **Protocol #1 (`GS-LoRA`)** | `UPAP0001` | Zhao (2024) | CVPR 2024 (`arXiv:2403.11530`) |
| **`SEED-02`** | **Protocol #2 (`UOD-Bench`)** | `UPAP0002` | Wu (2026) | CVPR 2026 (`CVPR-2026-pp6271-6281`) |
| **`SEED-03`** | **Protocol #3 (`DELETE`)** | `UPAP0003` | Zhou (2025) | CVPR 2025 (`arXiv:2503.23751`) |
| **`SEED-04`** | **Protocol #4 (`SCU`)** | `UPAP0004` | Du (2026) | AAAI 2026 (`10.1609/aaai.v40i25.39233`) |
| **`SEED-05`** | **Protocol #5 (`Lethe`)** | `UPAP0005` | Chen (2026) | `arXiv:2608.01094` |
| `SEED-06` | Core Baseline (`SCRUB`) | `UPAP0006` | Kurmanji (2023) | NeurIPS 2023 (`arXiv:2302.09880`) |
| `SEED-07` | Core Baseline (`SalUn`) | `UPAP0007` | Fan (2024) | ICLR 2024 (`arXiv:2310.12508`) |
| `SEED-08` | Core Baseline (`Unrolling SGD`) | `UPAP0008` | Thudi (2022) | IEEE EuroS&P 2022 (`10.1109/EUROSP53844.2022.00027`) |
| `SEED-09` | Method Anchor (`SISA`) | `UPAP0009` | Bourtoule (2021) | IEEE S&P 2021 (`arXiv:1912.03817`) |
| `SEED-10` | Method Anchor (`Eternal Sunshine`) | `UPAP0010` | Golatkar (2020) | CVPR 2020 (`arXiv:1911.04933`) |
| `SEED-11` | Method Anchor (`GPM`) | `UPAP0011` | Saha (2021) | ICLR 2021 (`arXiv:2103.09762`) |
| `SEED-12` | Audit Anchor (`LiRA`) | `UPAP0012` | Carlini (2022) | IEEE S&P 2022 (`arXiv:2112.03570`) |
| `SEED-13` | Audit Anchor (Adversarial Relearning) | `UPAP0013` | Łucki (2025) | TMLR 2025 (`arXiv:2409.18025`) |
| `SEED-14` | Method Anchor (`AdaBN` & `BatchNorm`) | `UPAP0014`, `UPAP0015` | Li (2016) & Ioffe (2015) | `arXiv:1603.04779` & ICML 2015 (`arXiv:1502.03167`) |
| `SEED-15` | Domain Anchor (Medical Unlearning) | `UPAP0017`–`UPAP0021` | Deng (2024), Dinsdale (2021), Nasirigerdeh (2024), Parvez (2026), Wu (2026) | `arXiv:2407.02356`, NeuroImage, `arXiv:2407.07539`, Digital Health, TMLR 2026 |
| `SEED-16` | Stats Anchor (`Demšar`) | `UPAP0016` | Demšar (2006) | JMLR 7 (2006) 1–30 |

---

## 4. PRISMA-2020 Flow Accounting (`STEP-U08` & `STEP-U09` Completed — `2026-12-03`)

| PRISMA Stage | Count | Arithmetic & Breakdown Verification |
| :--- | :---: | :--- |
| Curated Full-Text Records Identified (`Google Scholar` `Query-U1`–`U4` + `SEED-01`–`16`) | **43** | `16` direct seed records + `27` query-retrieved candidate/boundary records |
| Duplicates Removed (`SHA-256` / `DOI` / `arXiv` / Title `>= 0.94`) | **0** | `43 - 0 = 43` |
| **Unique Records Entering `papers.csv` & `screening.csv`** | **`43`** | `nrow(papers.csv) == nrow(screening.csv) == 43` (`UPAP0001`–`UPAP0043`) |
| Stage 1 Excluded (Title & Abstract — also verified across full PDFs) | **2** | `UPAP0042` (education policy), `UPAP0043` (organizational management) — both `EXC-TASK` |
| Records Advancing to Stage 2 Full-Text Assessment | **41** | `43 - 2 = 41` (`100%` of all `43` archived PDFs extracted & inspected in full) |
| Stage 2 Excluded (Full-Text Eligibility) | **11** | **`10` `EXC-TASK`** (`UPAP0031`–`UPAP0040`: continual/anti-forgetting) + **`1` `EXC-DIFF`** (`UPAP0041`: generative diffusion inpainting) |
| **Included Core Studies (`summaries/UPAP0001_*.md`–`UPAP0030_*.md`)** | **`30`** | `43 - 2 - 11 = 30` (`>= 25` target exceeded): **`3` `INC-DET`** (`UPAP0001, 0002, 0024`) + **`6` `INC-MED`** (`UPAP0005, 0017–0021`) + **`21` `INC-METH`** (`UPAP0003–0004, 0006–0016, 0022–0023, 0025–0030`) |
