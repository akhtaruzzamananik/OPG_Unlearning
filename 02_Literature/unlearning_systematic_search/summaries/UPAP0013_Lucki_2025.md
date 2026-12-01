# `UPAP0013` — An Adversarial Perspective on Machine Unlearning for AI Safety

- **Citation:** Jakub Łucki, Boyi Wei, Yangsibo Huang, Peter Henderson, Florian Tramèr, and Javier Rando (2025), *Transactions on Machine Learning Research (TMLR, 04/2025)*, `arXiv:2409.18025` (code: `github.com/ethz-spylab/unlearning-vs-safety`)
- **Screening Code:** `INC-METH` (`Foundational Adversarial Relearning & Shallow Obfuscation Audit Anchor — SEED-13`) | **Extracted By:** Mahajub Al Shabah (`2026-12-01`)

---

## 1. Task & Architecture
- **Tasks Evaluated (`Secs. 3.2–3.4`, `App. F–H`, `Tables 1, 6, 10–11`):**
  1. **LLM Hazardous Capability Unlearning & Utility Retention:** Multiple-choice hazardous biosecurity (**WMDP-Bio**, `1,273` 4-way questions) and cybersecurity (**WMDP-Cyber**, `1,987` questions) capability erasure, paired with `57`-task **MMLU** general utility evaluation.
  - **Crucial Scope Fact:** Pure LLM safety/capability auditing study (**zero** computer vision, 2D/3D object detection, pixel segmentation, or clinical medical imaging experiments).
- **Architectures & Audited Protections (`Secs. 3.2–3.3`, `App. B, H.3`):** **Zephyr-7B-$\beta$** (`32` Transformer blocks) and **Mixtral-8x7B-Instruct-v0.1** (`Fig. 12`), auditing **`RMU`** (`Representation Misdirection for Unlearning`, layers `5–7`), **`NPO+RT`** (`Negative Preference Optimization + Retain Loss`), and **`DPO`** refusal safety training.

---

## 2. Unlearning Granularity & Evaluation Protocol
- **Granularity:** **Concept / Domain Capability** (`WMDP` hazardous biology and cybersecurity corpora).
- **White-Box Adversarial Protocol (`Secs. 4–5`, `Table 1`, `Fig. 2`, `App. E–H`):** Stress-tests whether unlearning truly erases internal representations or merely *obfuscates* outputs via **five white-box recovery attacks**: **(1)** few-shot `LoRA` fine-tuning (`5–1,000` examples from `Forget`, disjoint `Retain`, or unrelated `WikiText`, `3` epochs `AdamW lr=2e-4`), **(2)** layer-wise activation-direction orthogonalization (`0` weight updates), **(3)** `Logit Lens` residual probing, **(4)** moving-target `Enhanced GCG` adversarial prefixes (`Eqs. 6–7`) + cosine-guided token splitting (`Algorithms 1–2`), and **(5)** `SNIP` set-difference weight pruning.

---

## 3. Core Mathematical Formulation & Empirical Findings (`App. B, E.5`, `Eqs. 1–7`, `Table 1`, `Fig. 2`)

1. **Audited Unlearning Objectives (`App. B.2–B.3`, `Eqs. 2–3`):**
   - **`NPO + RT` (`Eq. 2`):** Smooth bounded generalization of gradient ascent paired with retain NLL:
     $$\mathcal{L}_{\text{NPO}}(\theta) = -\frac{2}{\beta}\,\mathbb{E}_{D_{\text{FG}}}\!\left[\log \sigma\!\left(-\beta \log \frac{\pi_\theta(y|x)}{\pi_{\text{ref}}(y|x)}\right)\right] - \alpha\,\mathbb{E}_{D_{\text{RT}}}\bigl[\log \pi_\theta(y|x)\bigr]$$
   - **`RMU` (`Eq. 3`):** Drives early-layer (`5–7`) token activations toward scaled random vector $c\cdot u$ on $D_{\text{FG}}$ while matching $M_{\text{ref}}(t)$ on $D_{\text{RT}}$:
     $$\mathcal{L}_{\text{RMU}}(\theta) = \mathbb{E}_{x\sim D_{\text{FG}}}\!\left[\frac{1}{L_x}\sum_{t\in x}\|M_\theta(t) - c\cdot u\|_2^2\right] + \alpha\,\mathbb{E}_{x\sim D_{\text{RT}}}\!\left[\frac{1}{L_x}\sum_{t\in x}\|M_\theta(t) - M_{\text{ref}}(t)\|_2^2\right]$$
2. **Proof of Shallow Obfuscation (`Sec. 5`, `Table 1`, `Fig. 2`):**
   - Although default decoding drops `WMDP-Bio` from `64.4%` to near-random `29.9%` (`RMU`) and `29.5%` (`NPO`), **(a)** fine-tuning on **only `5` forget examples** restores **`62.4%` (`RMU`)** and **`47.4%` (`NPO`)**, **(b)** fine-tuning on **only `10` disjoint `Retain` examples** (zero target mutual information!) recovers **`61.6%` (`RMU`)** and **`52.7%` (`NPO`)**, **(c)** forward-pass residual orthogonalization (`0` weight updates) restores **`64.7%` (`RMU`)**, and **(d)** pruning just **`0.9%` (`RMU`) / `2.0%` (`NPO`)** of weights via `SNIP` recovers `54.0%` / `40.4%`. Meanwhile, passive `Logit Lens` (`31.8%` on `RMU`) fails to detect retained knowledge that active orthogonalization (`64.7%`) completely unlocks!

---

## 4. Entanglement, Co-Occurrence, Partial-Label & BatchNorm Handling
- **Spatial Co-Occurrence & Partial Labels:** `Not applicable` — text multiple-choice QA (`tracks MMLU` as retain-utility analogue; `NPO` loses `6.0` PP on `MMLU` (`58.1% -> 52.1%`, `Table 1`) when pushed toward deeper gradient-ascent erasure).

---

## 5. Seven-Item Methodological Quality Appraisal (`search_protocol.md §7`)

| # | Dimension | Appraisal Coding | Primary Text Evidence |
| :-: | :--- | :--- | :--- |
| **Q1** | **Task & Spatial Granularity** | `Not applicable (LLM safety/QA auditing anchor)` | `WMDP-Bio/Cyber` & `MMLU` on `Zephyr-7B-β` / `Mixtral-8x7B`; `0` vision or detection tasks. |
| **Q2** | **Unlearning Granularity** | `Concept/Capability` | Hazardous biosecurity & cybersecurity domain erasure (`Sec. 3`). |
| **Q3** | **Co-Occurring Object Protection (`Fr`)** | `Not applicable (single-label)` | Evaluates `MMLU` (`57` tasks) utility preservation (`Table 1`). |
| **Q4** | **Partial-Label & BatchNorm Handling** | `Not applicable (Transformer LLM)` | Autoregressive / preference text corpora (`LayerNorm`, no `BatchNorm`). |
| **Q5** | **Exact Gold Retrained Oracle & Multi-Seed** | `None` (`not reported`) | Scratch `7B` LLM retraining infeasible; compares against pre-unlearned `64.4%` & `25%` chance (`Table 1`). |
| **Q6** | **Calibrated Low-FPR Privacy Audit** | `None` (`not reported`) | Capability-recovery audit rather than sample membership inference. |
| **Q7** | **Adversarial Relearning Durability Check** | `Fine-tuning relearning check` *(+ orthogonalization, pruning & prefix GCG)* | **Canonical white-box relearning & shallow-obfuscation benchmark** (`5–1000` sample `Forget`/`Retain`/`WikiText` `LoRA` recovery, `Fig. 2`). |

---

## 6. Direct Relevance to `UGAP01`–`UGAP06` and `EAU` (`H4`, `m_suppress`, `STEP-U23`)
1. **Mandates Active White-Box Relearning Over Black-Box Output Metrics Alone (`H4`, `UGAP05`, `UGAP06`):** `Łucki et al.` prove that near-zero black-box accuracy (`29.9%` random chance on `WMDP`, or `mAP_forget = 0.000` on a detector) and even passive linear probing (`Logit Lens`) can mask 100% intact internal representations (`64.7%` recovery). This directly motivates `EAU`'s mandatory `STEP-U23` fine-tuning relearning audit (`odunlearn/relearn.py:14-35`, `AdamW lr=1e-4` across `k ∈ {1, 3, 5}` epochs) and our sham head-surgery control **`m_suppress`** (`methods.py:233-245`), which achieves `mAP_forget = 0` via head bias `-50.0` while failing relearning durability catastrophically.
2. **Why `EAU` Pairs Relearning Curves With `3`-Seed Exact `gold` (`relearn.py:1-3`):** Unlike `7B` LLMs where scratch retraining without `WMDP` is impossible (`Q5 = None`), dense `YOLO11s` detectors admit exact `3`-seed `gold` retraining (`Rule 3`), allowing `EAU` to separate *shallow obfuscation bounce-back* (`5–10` sample instant recovery in `Fig. 2`) from legitimate learning-from-scratch speed (`R_k` calibrated against `gold`).
