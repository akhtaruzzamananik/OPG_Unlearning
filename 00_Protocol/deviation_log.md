# Protocol & Reference Codebase Deviation Log

**Governing Constitution:** [`EAU_RESEARCH_OPERATING_SYSTEM.md`](file:///E:/OPG_Unlearning/EAU_RESEARCH_OPERATING_SYSTEM.md) (`§1.1`, `§1.5`, `§14.4`–`14.5`, `Template TU01`)
**Frozen Baselines:**
1. [`00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf) (`2026-11-23`, `@Faiza Feroz`)
2. `00_Protocol/odunlearn_original_snapshot.zip` (untouched upstream code archive)

Every single line of code or configuration that differs from `odunlearn_original_snapshot.zip` (prior to `GATE1`) or from `00_Protocol/gate1_config_freeze.json` (after `GATE1`) **must** be logged below in chronological `DEV-XXXX` order. Silent edits are strictly prohibited.

---

### `DEV-0001` — Cross-Platform Windows Link Fallback (`_link_file`) in `odunlearn/odunlearn/data.py`

- **Date:** `2026-11-27` | **Step:** `STEP-U04` | **Author:** Akhtaruzzaman Anik (`DEC-U04`)
- **Affected File(s):** [`odunlearn/odunlearn/data.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/data.py)
- **Original Protocol / Snapshot Behavior:** `odunlearn/data.py` invoked `os.symlink(src, dst)` directly when materializing pooled dataset image views. On Windows 10/11 without Administrator / Developer Mode privileges, `os.symlink` raises `OSError: [WinError 1314] A required privilege is not held by the client`, causing `pytest` to fail on Windows workstations.
- **Deviation Applied:** Replaced bare `os.symlink(src, dst)` with helper `_link_file(src, dst)` which:
  1. Calls `os.symlink(src, dst)` first (preserving `100%` identical symlink behavior on Linux / Kaggle containers);
  2. On `OSError` (Windows `WinError 1314`), falls back to same-volume NTFS hardlink `os.link(src, dst)` (`0` extra disk bytes);
  3. On cross-volume `OSError`, falls back to `shutil.copy2(src, dst)`.
- **Scientific Impact Assessment:** **Strictly Non-Semantic (`0.0` algorithmic or numerical effect).** Image pixel bytes, `.txt` labels, in-memory `masking.REGISTRY` site-class masks, random seeds, and Linux/Kaggle execution paths are `100%` bit-identical to the original snapshot.
- **Verification Evidence:** `E:\OPG_Unlearning\.venv\Scripts\pytest.exe -v E:\OPG_Unlearning\odunlearn\tests` -> **`12 passed in 16.61s`**; [`03_Data_Custody/real_requests_audit.json`](file:///E:/OPG_Unlearning/03_Data_Custody/real_requests_audit.json) (`9/9` real requests verified).
- **Supervisor Approval:** Non-semantic OS compatibility fix documented for `GATE0` review (`DEC-U04 = LOCKED`).


---

### `DEV-0002` — Pre-Start Resolution (`imgsz: 640`) and Uniform Mixed Precision (`amp: true`) Lock in `odunlearn/configs/study_opg.yaml`

- **Date:** `2026-12-03` | **Step:** `STEP-U12` | **Author:** Akhtaruzzaman Anik (`DEC-U01`, `DEC-U02`, `Playbook D`)
- **Affected File(s):** [`odunlearn/configs/study_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg.yaml) (`odunlearn/odunlearn/train.py`, `methods.py`, and `stats.py` remain **100% untouched** because `train.py:37` already applies `overrides.update(hp)`!)
- **Original Protocol / Snapshot Behavior:** Upstream `study_opg.yaml` defaulted to `imgsz: 1280` (`# drop to 640 if GPU time is short`) and inherited `amp=False` (FP32) from `train.py:36`, while `Protocol PDF p. 9` explicitly instructed: *"Decide this before starting, not halfway."*
- **Deviation Applied:** Set `train.imgsz: 640` and `train.amp: true` uniformly across all `original` and `gold` detector trainings before Seed `0` begins (`pre-GATE0` / `pre-GATE1` freeze).
- **Empirical Evidence (`Tesla T4`, `14.56 GiB` usable VRAM — [`smoke_benchmark_summary.json`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/smoke_benchmark_summary.json)):**
  1. **`1280px, amp=False` (FP32):** Peaked at `14.29 GiB` reserved VRAM (`98%` of T4) and `1,214.69 s/epoch` -> projected `21.9–33.7 hrs/model` (`658–1,012` T4 hrs for `30` models — completely infeasible).
  2. **`1280px, amp=True` (AMP):** Training succeeded (`8.29 GiB`, `300.96 s/epoch`, `4.04×` faster, `val mAP@50 = 0.2668` vs `0.2663` FP32), yet still projected `163–251` T4 hrs for `30` `YOLO11s` models alone **and** full-batch `1280px` `m_eau` (`batch=8`) **OOM'd at `14.53 / 14.56 GiB`** on both `site-F` and `class-HC05_Implant` because `methods.py:327-357` holds `3` simultaneous FP32 autograd graphs (`fb`, `rb`, `task_loss(rb)`).
  3. **`640px, amp=True` (AMP):** Training peaked at `2.82 GiB` VRAM and `116.28 s/epoch` (`2.10–3.23 hrs/model`, `63.0–96.9` T4 hrs for `30` models — directly inside `Protocol PDF p. 9`'s `45–90` hr target!), and `1`-epoch `EAU + evaluate + MIA + KL + relearn` **PASSED with `0` OOMs and `0` NaNs** at `10.98 GiB` VRAM (`3.58 GiB` headroom) on both `site-F` (`53.0s`) and `class-HC05_Implant` (`65.6s`, `test_forget_cls_mAP50 = 0.000`, `Fr = 0.232`).
- **Scientific Impact Assessment:** Uniform across every seed, every request, every `original`/`gold` oracle, and every unlearning method (`0` unequal budget, `0` code edits to `methods.py` or `stats.py`); strictly adheres to `Protocol PDF p. 5` (`batch = 8` everywhere) and `Protocol PDF p. 9` (resolution locked before Seed `0`).
- **Verification Evidence:** [`01_Project_Management/reviews/smoke_benchmark_summary.json`](file:///E:/OPG_Unlearning/01_Project_Management/reviews/smoke_benchmark_summary.json) (`SESS-U002`, `SESS-U003`); `12/12` `pytest` + `validate_eau_repo.py = PASS`.
- **Supervisor Approval:** Scheduled for formal co-signature by **Ms Faiza Feroz** at `GATE0` (`STEP-U13`) prior to Seed `0` training (`STEP-U14`).