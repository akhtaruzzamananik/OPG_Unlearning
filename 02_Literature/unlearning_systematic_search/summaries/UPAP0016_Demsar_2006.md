# `UPAP0016` — Statistical Comparisons of Classifiers over Multiple Data Sets

- **Citation:** Janez Demšar (2006), *Journal of Machine Learning Research (JMLR)*, vol. 7, pp. 1–30 (`JMLR-7-1-30`)
- **Screening Code:** `INC-METH` (`Foundational Non-Parametric Multi-Method Statistical Anchor for STEP-U31 & Rule 4 — SEED-16`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. 2.2, 4.1`, `Tables 1–2, 6–7`):**
  1. **Meta-Methodological Audit & Empirical Power Study:** Audits statistical practices across `174` relevant `ICML 1999–2003` papers (`Table 1`) and empirically evaluates parametric vs non-parametric tests over `1,000` subsampled `10`-dataset compendia drawn from **`40` UCI classification datasets** (`Footnote 2`) across `7` learners (`C4.5` variants, `tree`, `LOESS Naive Bayes`, `Fayyad–Irani Naive Bayes`, `kNN`).
  - **Crucial Scope Fact:** Pure statistical methodology anchor (**not** an unlearning or object-detection paper), directly governing `EAU`'s multi-request statistical inference (`STEP-U31`, `FIG-U07` Critical Difference diagram, and `odunlearn/stats.py` aggregation).

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity:** `Not Applicable (Statistical Inference Anchor across N Problem Instances × k Algorithms)`.
- **Evaluation Protocol (`Sec. 4.1.2`, `Figs. 3–7`, `Table 7`):** Compares paired $t$-tests, sign test, Wilcoxon signed-ranks, repeated-measures ANOVA (+ Tukey / Dunnett), and Friedman (+ Nemenyi / Bonferroni–Dunn / Holm / Hochberg / Hommel) on rejection power at $\alpha = 0.05$, mean $p$-value, variance-based replicability $R(p) = 1 - 2\,\mathrm{var}(p)$, and Bouckaert's decision replicability $R(e)$.

---

## 3. Core Mathematical Formulation (`Secs. 3.1.3, 3.2.2–3.2.4`, `Tables 3, 5`, `Figs. 1–2`)

1. **Inadequacy of Parametric Averages, Paired $t$-Tests & ANOVA (`Secs. 3.1.1–3.1.2, 3.2.1`):**
   - Across $N < 30$ heterogeneous tasks/requests, raw metric differences violate **commensurability**, **normality** (undetectable by low-power Kolmogorov–Smirnov at small $N$), **outlier resistance**, and ANOVA **sphericity**.
2. **Pairwise Non-Parametric Test — Wilcoxon Signed-Ranks (`Sec. 3.1.3`):**
   - Ranks unrounded $|d_i|$ across $N$ problem instances (`splitting zero ties evenly`), forming $T = \min(R^+, R^-)$ with exact critical tables for $N \le 25$ and $z = \bigl(T - \frac{1}{4}N(N+1)\bigr)/\sqrt{\frac{1}{24}N(N+1)(2N+1)}$ asymptotically (`outperforming paired t-tests in power and R(p) replicability`, `Figs. 3–4`, `Table 7`).
3. **Multi-Algorithm Omnibus & Post-Hoc Control Tests (`Sec. 3.2.2–3.2.4`, `Table 5`):**
   - Ranks $k$ algorithms per problem ($r_i^j \in [1, k]$, mean rank $R_j = \frac{1}{N}\sum_{i=1}^N r_i^j$), replacing conservative $\chi_F^2$ (`especially when N <= 10`) with **Iman–Davenport's $F_F$ statistic**:
     $$\chi_F^2 = \frac{12N}{k(k+1)}\!\left[\sum_{j=1}^k R_j^2 - \frac{k(k+1)^2}{4}\right], \qquad F_F = \frac{(N - 1)\chi_F^2}{N(k - 1) - \chi_F^2} \sim F\bigl(k - 1,\; (k - 1)(N - 1)\bigr)$$
   - **All-Pairs Nemenyi Critical Difference (`CD`) Diagram (`Secs. 3.2.2, 3.2.4`, `Figs. 1–2`):** Connects statistically indistinguishable cliques where $|R_i - R_j| < \mathrm{CD} = q_\alpha\sqrt{\frac{k(k+1)}{6N}}$.
   - **One-vs-Control Holm Step-Down (`pp. 12–13`, `Fig. 7`):** When testing a proposed method (`control R_0`) against $k - 1$ baselines, computing $z_i = (R_i - R_0)/\sqrt{\frac{k(k+1)}{6N}}$ and testing ordered $p_1 \le \dots \le p_{k-1}$ sequentially against $\alpha/(k - i)$ (**Holm 1979**) strictly controls family-wise error with substantially higher power than all-pairs Nemenyi ($k - 1$ vs $k(k-1)/2$ comparisons) and without Hochberg/Hommel's Simes assumption.

---

## 4. Handling Multi-Seed Repetitions (`Sec. 3.2.3`, `p. 15`)
- **Seed Aggregation Before Cross-Problem Ranking:** Explicitly warns (`Sec. 3.2.3`) that repeated runs/folds on the *same* dataset share overlapping training examples and violate cell-independence; therefore per-problem scores must be averaged over seeds/folds *first* to form one reliable score $c_i^j$ per problem $i \in \{1,\dots,N\}$ before applying Wilcoxon or Friedman tests.

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Not applicable (Statistical methodology anchor)` | `40` UCI tabular benchmarks + `174` ICML paper meta-audit (`Secs. 2.2, 4.1`). |
| **Q2** | **Unlearning Granularity** | `Not applicable (Statistical methodology anchor)` | Compares $k$ algorithms across $N$ datasets/requests. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable` | Agnostic to endpoint metric (`AUC`, `AP`, runtime, `p. 27`). |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Not applicable` | Non-parametric rank statistics handle incommensurate multi-domain scales (`Sec. 3.1.1`). |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Defines multi-seed cell averaging prior to rank testing (Sec. 3.2.3)` | Directly validates `3`-seed mean aggregation per request in `odunlearn/stats.py:74, 120`. |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `None` (`not reported`) | Mentions `ROC/AUC` underuse in ICML (`Table 1`). |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Statistical testing paper. |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU` (`STEP-U31`, `FIG-U07`, `Rule 4`)
1. **Validates `odunlearn/stats.py` Design (`Rule 4`, `Sec. 3.2.3`):** `odunlearn/stats.py` computes signed/absolute gaps to same-seed `gold`, averages over the `3` seeds per request first (`Sec. 3.2.3`), and evaluates across the incommensurate site/class/sample request suite without invalid cross-request parametric $t$-tests.
2. **Exact Blueprint for `STEP-U31` & `FIG-U07` (`N = 9` Real Requests, `k = 9` Methods):** Because $N = 9 \le 10$ across our `5` site + `2` class + `2` sample requests, `STEP-U31` (`supplementing frozen odunlearn/stats.py`) must report: **(i)** **Iman–Davenport $F_F$** alongside Friedman $\chi_F^2$ (`p. 11`), **(ii)** **Holm step-down adjusted $p$-values** (`EAU` as control vs `8` baselines, `pp. 12–13`) + exact paired **Wilcoxon signed-rank** tests (`N <= 25`, `p. 7`), and **(iii)** Demšar's **Nemenyi / Bonferroni–Dunn `CD` diagram (`FIG-U07`)** (`Figs. 1–2`) without claiming overlapping cliques imply population equivalence (`p. 14` warning).
