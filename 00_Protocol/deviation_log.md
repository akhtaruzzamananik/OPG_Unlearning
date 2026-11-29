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
