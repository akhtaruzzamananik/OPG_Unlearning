# DEV-0003 (Item 5) GroupID-Bootstrap CI & Site-D Majority-Stratified Audit (`H1` & `H3`)

- **Generated UTC:** `2026-12-14T19:39:59Z` | **Seeds:** `[0]` | **Bootstrap `B`:** `1000` | **Ours:** `eau` | **`util_tol`:** `0.03`
- **Rule 4 Compliance:** Unmodified `odunlearn/odunlearn/stats.py` untouched; this separate pre-registered auditor enforces DEV-0003 item #5 (CI excludes zero -> win; `UNDECIDED` reported, never counted as win; `Site D` reported separately as the `53%` majority-site case).

## 1. Stratified Hypothesis Summary (`A, B, C, E, F` vs `Site D` Majority vs All `6` Sites)

| Stratum | Sites | `H1` (`PASS / FAIL / UNDEC`) | `H1` Decision | `H3` (`PASS / FAIL / UNDEC`) | `H3` Decision |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Non-Majority Clinical Sites (`47%` train)** | `A,B,C,E,F` | `5 / 0 / 0` (req `4`) | **`SUPPORTED`** | `1 / 4 / 0` (req `4`) | **`NOT_SUPPORTED`** |
| **Majority-Site Stress Test (`53%` train)** | `D` | `1 / 0 / 0` (req `1`) | **`SUPPORTED`** | `0 / 1 / 0` (req `1`) | **`NOT_SUPPORTED`** |
| **All `6` Sites Combined** | `A,B,C,D,E,F` | `6 / 0 / 0` (req `4`) | **`SUPPORTED`** | `1 / 5 / 0` (req `4`) | **`NOT_SUPPORTED`** |

## 2. Per-Site `H1` & `H3` GroupID-Bootstrap 95% CIs (Site `D` Isolated Below)

| Site | Stratum | `F_orig` | `F_gold` | `A_orig` (MIA) | `H1` Margin 95% CI | `H1` Verdict | `H3` (`ours - best_base`) 95% CI | `|dR_ours|` | `H3` Verdict |
| :---: | :--- | ---: | ---: | ---: | :---: | :---: | :---: | ---: | :---: |
| `A` | Standard | `0.5382` | `0.1407` | `0.5644` | `[+0.3480, +0.4080]` | **`PASS`** | `[+0.1416, +0.1766]` | `0.0021` | **`FAIL`** |
| `B` | Standard | `0.7501` | `0.2524` | `0.6311` | `[+0.4441, +0.5106]` | **`PASS`** | `[+0.2595, +0.3129]` | `0.0037` | **`FAIL`** |
| `C` | Standard | `0.7519` | `0.2134` | `0.6732` | `[+0.4396, +0.5877]` | **`PASS`** | `[+0.1971, +0.2800]` | `0.0157` | **`FAIL`** |
| `E` | Standard | `0.8906` | `0.3799` | `0.6055` | `[+0.4599, +0.5158]` | **`PASS`** | `[+0.2880, +0.3612]` | `0.0180` | **`FAIL`** |
| `F` | Standard | `0.0876` | `0.0001` | `0.6310` | `[+0.0459, +0.0952]` | **`PASS`** | `[-0.0752, -0.0034]` | `0.0162` | **`PASS`** |
| `D` | MAJORITY (53%) | `0.7417` | `0.0336` | `0.5850` | `[+0.6751, +0.6997]` | **`PASS`** | `[+0.3619, +0.3863]` | `0.0103` | **`FAIL`** |
