# `STEP-U11` — Kaggle Linux/T4 Parity & Private Custody Verification Log

- **Step ID:** `STEP-U11` (`Stage S03` — Private Kaggle Dataset Mount & Linux/T4 Parity)
- **Executor / Primary Owner:** Akhtaruzzaman Anik
- **Execution Timestamp (UTC):** `2026-12-03T08:16:40Z` -> `2026-12-03T08:31:14Z` (`0.24` GPU hours; logged as `SESS-U001` in [`compute_ledger.csv`](file:///E:/OPG_Unlearning/01_Project_Management/compute_ledger.csv))
- **Git Commit Verified on Kaggle:** `2580879` (`scripts_opg/kaggle_session_setup.sh`)
- **Overall Verdict:** **`PASS — 100% LINUX/T4 PARITY WITH WINDOWS CUSTODY`**

---

## 1. Verified Kaggle T4 Runtime Environment

| Runtime Property | Observed Value on Kaggle Kernel | Required Contract (`OS §13.1`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Operating System & Kernel** | `Linux-6.18.55+-x86_64-with-glibc2.39` | Linux container | `PASS` |
| **Python Version** | `3.13.16` | Python `>= 3.10` | `PASS` |
| **PyTorch & CUDA** | `2.11.0+cu130` (`CUDA 13.0`) | CUDA-enabled PyTorch | `PASS` |
| **GPU Hardware (`Accelerator`)** | `2× NVIDIA Tesla T4` (`14.56 GiB` usable VRAM each) | `torch.cuda.is_available() == True` | `PASS` |
| **Ultralytics Version** | **`8.4.216`** (exact pin enforced) | Strict `== 8.4.216` (`Protocol p. 8`) | `PASS` |
| **Private Dataset Mount** | `/kaggle/input/datasets/akhtaruzzamananik/opg-canonical-7457` | Private `opg-canonical-7457` (`6.014 GB`, `caf2f463...`) | `PASS` |
| **`study_opg.yaml` Manifest Bridge** | `../data/opg_manifest.csv -> .../opg_manifest.csv` (`7,457` rows) | `0` edits to `study_opg.yaml` | `PASS` |
| **Core Unit Tests (`pytest -v tests`)** | **`12 passed in 3.25s`** (`0` skipped, `0` failed; `234` synthetic toy images) | `12/12` `pytest` pass | `PASS` |
| **Real `9/9` Request Parity** | **`100% EXACT MATCH`** vs [`real_requests_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/real_requests_audit.json) | Bit-identical splits (`5,106` / `1,091` / `1,082` / `178`) | `PASS` |

---

## 2. Verified `9/9` Real OPG Request Denominators (Linux T4 == Windows Custody)

| Request ID (`rid`) | `forget` | `retain` | `nonmember` | `test_retain` | `gold_train` | `gold_val` | Windows Parity |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `site-A` | `994` | `4,112` | `422` | `874` | `4,112` | `877` | `EXACT_MATCH` |
| `site-B` | `493` | `4,613` | `212` | `976` | `4,613` | `985` | `EXACT_MATCH` |
| `site-C` | `163` | `4,943` | `67` | `1,049` | `4,943` | `1,057` | `EXACT_MATCH` |
| `site-D` | `2,707` | `2,399` | `1,156` | `504` | `2,399` | `513` | `EXACT_MATCH` |
| `site-E` | `628` | `4,478` | `267` | `949` | `4,478` | `957` | `EXACT_MATCH` |
| `site-F` | `121` | `4,985` | `49` | `1,058` | `4,985` | `1,066` | `EXACT_MATCH` |
| `class-HC05_Implant` | `216` | `4,890` | `47` | `1,082` | `5,106` | `1,091` | `EXACT_MATCH` |
| `class-HC01_Caries` | `1,549` | `3,557` | `327` | `1,082` | `5,106` | `1,091` | `EXACT_MATCH` |
| `sample-0.1-s0` | `511` | `4,595` | `1,082` | `1,082` | `4,595` | `1,091` | `EXACT_MATCH` |

---

## 3. Verbatim Kaggle T4 JSON Receipt

```json
{
  "timestamp_utc": "2026-12-03T08:31:14Z",
  "git_commit": "2580879",
  "platform": "Linux-6.18.55+-x86_64-with-glibc2.39",
  "python": "3.13.16",
  "torch": "2.11.0+cu130",
  "cuda": "13.0",
  "gpu_name": "Tesla T4",
  "gpu_vram_gib": 14.56,
  "ultralytics": "8.4.216",
  "dataset_mount": "/kaggle/input/datasets/akhtaruzzamananik/opg-canonical-7457",
  "pytest_status": "12/12 PASSED",
  "real_requests_parity": "9/9 EXACT MATCH (5106 train / 1091 val / 1082 test / 178 external)"
}
```

---

## 4. Custody & Operational Notes Feeding `STEP-U12`

1. **Private Custody Compliance (`OS §11.3`, `§12.2`):** Dataset `opg-canonical-7457` is hosted strictly as a **Private** Kaggle Dataset under Akhtaruzzaman Anik's account (collaborator access restricted to Mahajub Al Shabah only), and zero Kaggle credentials (`kaggle.json`) exist anywhere in `E:\OPG_Unlearning\`.
2. **Dynamic Mount Auto-Discovery Confirmed:** Kaggle mounted the dataset under `/kaggle/input/datasets/akhtaruzzamananik/opg-canonical-7457` rather than the legacy `/kaggle/input/opg-canonical-7457` path; [`kaggle_session_setup.sh`](file:///E:/OPG_Unlearning/scripts_opg/kaggle_session_setup.sh) auto-discovered `opg_manifest.csv` cleanly without modifying [`study_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg.yaml).
3. **Usable VRAM Ceiling (`14.56 GiB`) Flagged for `STEP-U12` (`DEC-U02`):** Each `Tesla T4` exposes `14.56 GiB` usable VRAM (`15.0 GiB` physical minus driver reserve). `STEP-U12` will benchmark `2`-epoch `1280px` (`batch = 8`) training under both `amp=False` (FP32) and `amp=True` (AMP) against this exact `14.56 GiB` ceiling before locking `DEC-U01`–`DEC-U03`.
