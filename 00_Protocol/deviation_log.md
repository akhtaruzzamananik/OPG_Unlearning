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
- **Supervisor Approval:** Co-signed by **Ms Faiza Feroz** at `GATE0` (`2026-12-03`, `DEC-U04 = LOCKED`).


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
- **Supervisor Approval:** Co-signed by **Ms Faiza Feroz** at `GATE0` (`2026-12-03`, `DEC-U01`–`DEC-U02 = LOCKED` prior to Seed `0` training).

---

### `DEV-0003` — H3a Degradation Control, Calibration-Site Exclusion and CI-Based Site Counting (pre-`STEP-U16`)

- **Date:** `2026-12-04` | **Step:** `STEP-U16` (logged **before** any H3a result exists) | **Author:** Supervisor review (Ms Faiza Feroz), implemented by Mahajub Al Shabah
- **Affected File(s):** `odunlearn/odunlearn/runner.py` (new `probe_selfstyle` block, ~10 lines; no other behaviour changed), `odunlearn/configs/study_opg.yaml` (`methods.probe_selfstyle: {}`), new `scripts_opg/h3a_control_decision.py`, `scripts_opg/run_step_u16_h3a_probe.py` (row-count asserts 18/12 -> 24/18; calls the decision script). `stats.py` remains untouched (Rule 4).
- **Reason (evidence from `STEP_U15_style_calibration.json`, Site A val, seed 0):** relative to the original model, the site-A gold model keeps Impacted (AP50 ratio 0.88) and Residual root (0.37) but collapses Caries (0.0003), Periapical (0.04) and Implant (0.03). The style probe instead shrinks every class (0.30 to 0.83). Because gold mAP is below original mAP, **any** image degradation moves the original towards gold, so the protocol's H3a cannot separate cross-site style transfer from generic degradation. The class pattern also suggests that site-specific labelling conventions (e.g. lesion-level vs tooth-level caries boxes), not scanner appearance, drive much of the site gap.
- **Deviation Applied:**
  1. **Degradation control `probe_selfstyle`:** identical gamma/contrast/blur/noise and histogram matching, but histogram references are drawn from the forgotten site's own training images, so no cross-site style is transferred.
  2. **H3a counted on sites B, C, D, E, F only.** Site A was used for StyleBank calibration (Rule 2) and cannot also test the hypothesis.
  3. **CI-based per-site verdict** (GroupID bootstrap, B = 1000, identical resamples for all four conditions): with `d_orig = |F_style - F_gold| - |F_orig - F_gold|` and `d_self = |F_style - F_gold| - |F_self - F_gold|`, a site is PASS if both 95% CI upper bounds are < 0, FAIL if either lower bound is > 0, otherwise UNDECIDED.
  4. **H3a decision:** SUPPORTED if PASS >= 4 of 5; KILLED if FAIL >= 2; otherwise INCONCLUSIVE, decided and documented by the supervisors at `GATE1`.
  5. **Pre-registered for `GATE2` (implemented in a separate script before seed 1 results are read; `stats.py` untouched):** H1 and H3 count a site only when its GroupID-bootstrap CI excludes zero; UNDECIDED sites are reported, not counted as wins. Site D (53% of training images) is reported separately as the majority-site case in every site-level table, and H1/H3 are additionally reported on sites A, B, C, E, F.
  6. **Convention table:** per-site, per-class AP50 ratios (gold, style, self-style vs original) are reported as a pre-planned secondary analysis.
- **Scientific Impact Assessment:** Makes H3a stricter and falsifiable against a degradation explanation; no method, training budget or endpoint definition changes. Original and gold checkpoints from `STEP-U14` are reused unchanged.
- **Verification Evidence:** synthetic smoke (`configs/smoke.yaml`, site B): control and decision script run end to end; `12/12` `pytest` pass; `stats.py` hash unchanged.
- **Supervisor Approval:** Approved by **Ms Faiza Feroz** via email on `2026-12-04` prior to `STEP-U16` execution.

---

### `DEV-0004` — Additive `STEP-U20` `H4` Relearning Durability Diagnostic Config (`study_opg_durability_diag.yaml`)

- **Date:** `2026-12-15` | **Step:** `STEP-U20` (`DEC-U08`, `Playbook C`) | **Author:** Akhtaruzzaman Anik & Mahajub Al Shabah
- **Affected File(s):** Adds standalone [`odunlearn/configs/study_opg_durability_diag.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg_durability_diag.yaml) (`workdir: ../runs/opg_durability_diag`). Frozen [`odunlearn/configs/study_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg.yaml) (`Rule 1` `SHA-256: fff4f31f...`) and [`odunlearn/odunlearn/stats.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/stats.py) (`Rule 4` `SHA-256: 90c03cbc...`) remain **100% byte-identical**.
- **Trigger (`Protocol PDF p. 10` & `STEP-U19`):** Full Seed `0` (`140`-row) execution confirmed `Protocol PDF p. 10`'s early warning on real OPGs: `H4` is `not supported` (`mean d_relearn(eau) = +0.119 > 0.05`; `HC05_Implant = +0.450`, `HC01_Caries = +0.229`, `site-B = +0.082`, `site-D = +0.151`, with all gradient baselines rebounding identically to `original`).
- **Diagnostic Scope Applied (Strictly Additive):** Sweeps the shipped `RetainProjector` parameter `proj_head: true` (`odunlearn/unlearn/methods.py:320`) across neck/backbone depths `proj_from in {11, 6, 2}` (`42`, `69`, `79` `Conv2d` layers) alongside `no_proj` (`0` layers) and shipped `eau` (`proj_from=11, proj_head=False`, `23` layers) on `3` representative Seed `0` requests (`class-HC05_Implant`, `class-HC01_Caries`, `site-B`; `21` total rows, reusing pre-trained Seed `0` checkpoints with `0` retraining) to quantify the Retain Utility (`R`, `Fr`) vs Relearning Durability (`d_relearn`) Pareto frontier (`FIG-U05c`, `TAB-U06`).
- **Scientific Impact Assessment:** **Zero mutation of primary study configuration, code, or endpoints (`Rule 1` & `Rule 4` 100% preserved).** Results are stored strictly in a separate tracked folder (`04_Analysis_Figures/reports_tracked/seed0_durability_diag/`) and explicitly labeled as a pre-registered diagnostic secondary analysis (`Protocol PDF p. 10`).
- **Verification Evidence:** Local `YOLO11s` `RetainProjector` verification `PASS` (`0` NaN, monotonic layer counts `0/23/42/69/79`, exact `21`-row grid); `validate_eau_repo.py` (`Rule 1` & `Rule 4`) and `check_git_custody.py` `PASS`.
- **Supervisor Approval:** Pre-authorized by `Protocol PDF p. 10` (*"Early warning for H4... If it holds on real data, test `proj_head: true` or a feature-level forget term before claiming durability"*) and `OS Playbook C`; final `DEC-U08` review co-signed at `GATE2`.
