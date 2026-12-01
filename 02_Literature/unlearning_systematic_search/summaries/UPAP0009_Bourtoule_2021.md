# `UPAP0009` — Machine Unlearning (`SISA` Training)

- **Citation:** Lucas Bourtoule, Varun Chandrasekaran, Christopher A. Choquette-Choo, Hengrui Jia, Adelin Travers, Baiwu Zhang, David Lie, and Nicolas Papernot (2021), *42nd IEEE Symposium on Security and Privacy (S&P 2021)*, `arXiv:1912.03817` (code: `github.com/cleverhans-lab/machine-unlearning`)
- **Screening Code:** `INC-METH` (`Foundational Exact Unlearning Anchor — SEED-09`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. VI-A, VI-B`, `Tables I–II`):**
  1. **Simple Image & Tabular Classification:** **MNIST** (`28×28`, `60,000` samples, `10` classes), **Purchase** (`600`-D tabular features, `250,000` samples, `2` classes), and **SVHN** (`32×32×3`, `604,833` samples, `10` classes).
  2. **Complex Image Classification:** **CIFAR-100** (`32×32×3`, `60,000` samples, `100` classes), **Mini-ImageNet** (`224×224×3`, `128,545` samples, `100` classes), and **ImageNet** (`224×224×3`, `1,281,167` samples, `1,000` classes).
  - **Crucial Scope Fact:** **Zero 2D/3D bounding-box object detection, pixel segmentation, or clinical medical imaging tasks.**
- **Architectures (`Table II`):** `2 conv + 2 FC` (`MNIST`), `2 FC` (`Purchase`), **Wide ResNet-1-1** (`SVHN`), and **ResNet-50** (`CIFAR-100`, `Mini-ImageNet`, `ImageNet`).

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity (`Secs. III-B, V, VII, VIII`):** **Sample (Sharded Exact)** — processes sequential or batched streams of $K$ user data-point deletion requests $d_u \subset D$ under both uniform request probabilities (`Sec. VII`) and known multi-country deletion priors (`Sec. VIII`, `Algorithm 1`, `3` jurisdictions with $p_c \in \{3\times 10^{-6}, 6\times 10^{-6}, 3\times 10^{-5}\}$). **Zero class-wide unlearning** (a class spans all shards and slices) and **not post-hoc** (requires replacing initial training with isolated sharded/sliced training).
- **Evaluation Protocol (`Secs. V, VII`, `Figs. 3–8, 11–14`):** Benchmarks `SISA` (`S` shards, `R` slices) against **(i)** `Batch K` naive full retraining from scratch (`S = R = 1`) and **(ii)** `Lone-Shard` (`1/S` data fraction, `App. I`) on analytical/empirical sample retraining cost (`5` timing trials in `Fig. 3`, `5` training runs in `Fig. 5`, `100` Monte Carlo runs in `Fig. 11`) and top-1 / top-5 test accuracy.

---

## 3. Core Mathematical Formulation (`Definition III.1`, `Secs. IV–V, VIII`, `Eqs. 1–5`)

1. **Exact Distributional Unlearning (`Definition III.1`):**
   - Mechanism $\mathcal{M}$ achieves exact unlearning iff the distribution of models $\mathcal{D}_{\mathcal{M}}$ produced by training on $D' = D \cup d_u$ and unlearning $d_u$ equals $\mathcal{D}_{\text{real}}$ trained directly on $D$: $\mathcal{D}_{\mathcal{M}} = \mathcal{D}_{\text{real}}$ (explaining why $\varepsilon$-DP with $\varepsilon > 0$ is insufficient, `Sec. III-D.1`).
2. **Sharded, Isolated, Sliced, and Aggregated (`SISA`) Training (`Sec. IV`, `Eq. 1`):**
   - Partitions $D$ (`|D| = N`) into $S$ disjoint shards $\bigsqcup_{k=1}^S D_k$ trained in **complete isolation** (`zero gradient sharing`), splits each shard into $R$ incremental slices $D_{k,1}, \dots, D_{k,R}$ checkpointed before each slice addition ($\mathcal{O}(SR)$ checkpoints) with calibrated total slice epochs $e = \frac{2R}{R+1}e'$ (`Eq. 1`) matching unsliced compute $e'D$, and aggregates all $S$ constituent models at test time via **label majority vote** or **post-Softmax probability-vector averaging** (`Sec. IV-B.4`, `App. J`) at **`S×` inference compute and memory cost**.
3. **Expected Retraining Cost & Breakdown Threshold (`Sec. V`, `Eqs. 2–5`):**
   - Under uniform $K$-request batches, expected retrained samples for sharding (`Eq. 3`) and sequential slicing (`Eq. 4`) satisfy:
     $$\mathbb{E}[C_{\text{shard,batch}}] = N\!\left(1 - \left(1 - \frac{1}{S}\right)^K\right) - K, \qquad \mathbb{E}[C_{\text{slice,seq}}] = e'D\!\left(\frac{2}{3} + \frac{1}{3R}\right) \xrightarrow{R\to\infty} \frac{2}{3}e'D$$
   - Sharding yields speedups **only when $K < 3S$** (`< 0.075%` of $N$; combined sharding+slicing regime `<= 0.003%` of $N$, `Sec. VII-B`), achieving `4.63×` (`Purchase`, `8` requests) and `2.45×` (`SVHN`, `18` requests, `S=20, R=50`, `< 2` PP drop), but only `1.36×` on `ImageNet` (`39` requests) with a **`19.45` PP top-5 (`18.76` PP top-1)** accuracy collapse (`11.77` PP top-5 with Softmax averaging; reduced to `~4` PP top-1 / `< 1` PP top-5 at `S=10` only when pre-trained on public ImageNet before CIFAR-100 transfer, `Fig. 8`).

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Spatial Co-Occurrence (`Fr`):** `Not applicable (single-label)` — aggregates single-label class votes or Softmax vectors; provides no mechanism to ensemble $S$ weak dense bounding-box detectors without severe multi-box recall/precision degradation.
- **Partial Labels & Multi-Site BatchNorm:** `not reported` — sharding reduces per-class samples per constituent (`App. K`, `Fig. 15`), causing severe weak-learner degradation on complex high-dimensional vision tasks.

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Image-level classification` *(+ tabular `Purchase`)* | `MNIST`, `SVHN`, `CIFAR-100`, `Mini-ImageNet`, `ImageNet`, `Purchase` (`Table I`); `0` box detection tasks. |
| **Q2** | **Unlearning Granularity** | `Sample` *(sequential/batched $K$-point deletion + country prior `Sec. VIII`)* | Exact shard/slice checkpoint rollback on $d_u \subset D$; `0` class-wide unlearning. |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (single-label)` | Single-label ensemble voting / Softmax averaging (`Sec. IV-B.4`). |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Standard complete labels` (`BN: not reported`) | Isolated shards suffer low sample-per-class weak-learner drop (`-18.76` PP top-1 on ImageNet, `Sec. VII-A`). |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `Multi-seed exact gold (>=3 seeds)` *(`Batch K` naive full retrain `S=R=1` + `5`-run CIs)* | `SISA` is itself exact per shard (`Def. III.1`) and explicitly compared to `S=R=1` full retraining (`Figs. 3–6`). |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `None` (`not reported`) | Relies on exact per-shard retraining (`Def. III.1`); zero empirical MIA or `LiRA` audits *(later audited by Chen et al. `2021`, `UPAP0025`)*. |
| **Q7** | **Adversarial Relearning Durability Check** | `None` (`not reported`) | Exact rollback removes $d_u$ prior to retraining; zero post-unlearning relearning tests. |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU`
1. **Formalizes Exact Unlearning (`Def. III.1`) Behind `EAU`'s `3`-Seed `gold` Oracle (`Rule 3`, `UGAP06`):** `Bourtoule et al.` establish distributional indistinguishability ($\mathcal{D}_{\mathcal{M}} = \mathcal{D}_{\text{real}}$) from scratch retraining on $D \setminus D_f$ as the gold standard of unlearning and clarify why differential privacy ($\varepsilon > 0$) does not erase memorization (`Sec. III-D.1`).
2. **Why `SISA` Cannot Solve Multi-Site Dental OPG Dense Detection (`UGAP01`, `UGAP04`, `PF02`):**
   - **Weak-Learner Collapse & `S×` Deployment Cost:** Partitioning `5,193` training OPGs into $S = 10\text{–}20$ isolated shards leaves only `260–519` radiographs per detector with extreme partial-label sparsity across `34` classes (`6` sites), causing severe weak-learner mAP loss (`Sec. VII-A`, `Fig. 15`) while multiplying clinical GPU inference latency and storage by `S×` (`O(SR)` checkpoints).
   - **Complete Breakdown on Class & `5%–10%` Sample Unlearning (`K > 3S`):** Erasing a clinical class (`HC01_Caries`, `HC05_Implant`) impacts **all $S$ shards and all $R$ slices (`0×` speedup = full retraining)**, and `5%–10%` sample requests (`K ≈ 260–519 >> 3S`) saturate $1 - (1 - 1/S)^K \approx 1$ (`Eq. 3`), whereas `EAU` unlearns post-hoc on a **single pre-trained `YOLO11s` detector** across site, class, and sample requests in `6` epochs with `1×` inference cost.
