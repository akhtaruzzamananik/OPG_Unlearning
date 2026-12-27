# DEV-0003 (Item 5) GroupID-Bootstrap CI & Site-D Majority-Stratified Audit (`H1` & `H3`)

- **Generated UTC:** `2026-12-27T18:44:36Z` | **Seeds:** `[0]` | **Bootstrap `B`:** `1000` | **Ours:** `eau` | **`util_tol`:** `0.03`
- **Rule 4 Compliance:** Unmodified `odunlearn/odunlearn/stats.py` untouched; this separate pre-registered auditor enforces DEV-0003 item #5 (CI excludes zero -> win; `UNDECIDED` reported, never counted as win; `Site D` reported separately as the `53%` majority-site case).

## 1. Stratified Hypothesis Summary (`A, B, C, E, F` vs `Site D` Majority vs All `6` Sites)

| Stratum | Sites | `H1` (`PASS / FAIL / UNDEC`) | `H1` Decision | `H3` (`PASS / FAIL / UNDEC`) | `H3` Decision |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Non-Majority Clinical Sites (`47%` train)** | `A,B,C,E,F` | `5 / 0 / 0` (req `4`) | **`SUPPORTED`** | `0 / 4 / 1` (req `4`) | **`NOT_SUPPORTED`** |
| **Majority-Site Stress Test (`53%` train)** | `D` | `1 / 0 / 0` (req `1`) | **`SUPPORTED`** | `0 / 1 / 0` (req `1`) | **`NOT_SUPPORTED`** |
| **All `6` Sites Combined** | `A,B,C,D,E,F` | `6 / 0 / 0` (req `4`) | **`SUPPORTED`** | `0 / 5 / 1` (req `4`) | **`NOT_SUPPORTED`** |

## 2. Per-Site `H1` & `H3` GroupID-Bootstrap 95% CIs (Site `D` Isolated Below)

| Site | Stratum | `F_orig` | `F_gold` | `A_orig` (MIA) | `H1` Margin 95% CI | `H1` Verdict | `H3` (`ours - best_base`) 95% CI | `|dR_ours|` | `H3` Verdict |
| :---: | :--- | ---: | ---: | ---: | :---: | :---: | :---: | ---: | :---: |
| `A` | Standard | `0.5382` | `0.1407` | `0.5644` | `[+0.3487, +0.4080]` | **`PASS`** | `[+0.1344, +0.1909]` | `0.0086` | **`FAIL`** |
| `B` | Standard | `0.7501` | `0.2524` | `0.6311` | `[+0.4441, +0.5106]` | **`PASS`** | `[+0.1419, +0.1923]` | `0.0135` | **`FAIL`** |
| `C` | Standard | `0.7519` | `0.2134` | `0.6732` | `[+0.4383, +0.5879]` | **`PASS`** | `[+0.2297, +0.3422]` | `0.0146` | **`FAIL`** |
| `E` | Standard | `0.8906` | `0.3799` | `0.6055` | `[+0.4580, +0.5168]` | **`PASS`** | `[+0.2666, +0.3387]` | `0.0156` | **`FAIL`** |
| `F` | Standard | `0.0876` | `0.0001` | `0.6310` | `[+0.0459, +0.0952]` | **`PASS`** | `[-0.0212, +0.0127]` | `0.0061` | **`UNDECIDED`** |
| `D` | MAJORITY (53%) | `0.7417` | `0.0336` | `0.5850` | `[+0.6756, +0.7003]` | **`PASS`** | `[+0.3344, +0.3568]` | `0.0048` | **`FAIL`** |
