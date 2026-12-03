# `STEP-U25` Mathematical & Architectural Specification — `GS-LoRA` Adapter for One-Stage Dense `YOLO` Detectors (`DEC-U09`)

- **Document ID:** `TU08` (`STEP-U10` Deliverable — Locking **`DEC-U09`** Prior to `GATE0` and Governing `STEP-U25`–`STEP-U26`)
- **Governing Authority:** [`Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf`](file:///E:/OPG_Unlearning/00_Protocol/Research_Protocol_Entanglement_Aware_Unlearning_for_Dense_Detectors.pdf) (`pp. 1, 6, 10–11`); [`EAU_RESEARCH_OPERATING_SYSTEM.md`](file:///E:/OPG_Unlearning/EAU_RESEARCH_OPERATING_SYSTEM.md) (`§1.6 DEC-U09`, `§6.4`, `§6.6`); [`EAU_PROJECT_EXECUTION_BLUEPRINT.md`](file:///E:/OPG_Unlearning/EAU_PROJECT_EXECUTION_BLUEPRINT.md) (`STEP-U10`, `STEP-U25`, `STEP-U26`)
- **Primary Literature Sources:**
  1. **Zhao et al. (CVPR 2024)** — *Continual Forgetting for Pre-trained Vision Models* (`GS-LoRA`, [`UPAP0001`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/summaries/UPAP0001_Zhao_2024.md), `Sec. 4.2–4.3`, `Eqs. 4–12`, `Sec. 6.1`, `Supp. Sec. B.2`, `Table S3`)
  2. **Zhao et al. (2026)** — *Practical Continual Forgetting for Pre-trained Vision Models* (`GS-LoRA++`, [`UPAP0024`](file:///E:/OPG_Unlearning/02_Literature/unlearning_systematic_search/summaries/UPAP0024_Zhao_2026.md), `Fig. 7`, `Tables 8, 12, 14`)
- **Author & Implementation Owner:** Mahajub Al Shabah (`STEP-U10` Specification & `STEP-U25`–`U26` Implementation)
- **Code-Review Partner:** Akhtaruzzaman Anik (`Fairness & Merge Verification`)
- **Locked Date:** `2026-12-03` (`DEC-U09 = LOCKED`)

---

## 1. Purpose, Provenance, and Design Rationale

`Protocol PDF p. 6` notes: *"GS-LoRA is not implemented yet. Adding it as a YOLO adapter baseline is a good task for one student (`Protocol PDF pp. 1, 11`)."* In `UPAP0001` (`CVPR 2024`), Zhao et al. introduced **Group-Sparse Low-Rank Adaptation (`GS-LoRA`)** for vision unlearning, evaluating 2D object-detection class forgetting on `MS COCO 2017` using query-based **`Deformable DETR`** (`ResNet-50` backbone + `6` encoder + `6` decoder Transformer blocks).

Translating `GS-LoRA` faithfully onto closed-set, one-stage anchor-free CNN detectors (**`YOLO11s`** and **`YOLOv8s`** in `ultralytics==8.4.216`) across all three `EAU` unlearning granularities (`site`, `class`, `sample`) requires locking four exact architectural bridges before writing a single line of code:
1. **Why core `GS-LoRA` (`UPAP0001 Eqs. 5–12`) rather than `GS-LoRA++` logit prototypes (`UPAP0024 Eqs. 13–17`):** In `UPAP0024`, class-average logit prototypes $P_c \in \mathbb{R}^K$ are defined exclusively for single-label classification / few-shot face recognition (`UPAP0024 Sec. 4.3`), whereas on 2D object detection (`COCO`, `UPAP0001 Table 2` & `UPAP0024 Figs. 5–6, Table 8`) both papers use the exact structural `GS-LoRA` objective (`retain task loss + bounded ReLU forget ascent + group-sparse block Lasso with warmup`). Crucially, pairing `GS-LoRA`'s `ReLU(BND - L_forget)` with [`odunlearn/odunlearn/unlearn/methods.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/unlearn/methods.py)'s `forget_relevant(fb, ctx)` and `MaskedDetectionLoss` (`_MaskedBCE`) natively supports **`site` (`6`), `class` (`2`), and `sample` (`1`)** requests without modification.
2. **Convolutional Low-Rank Parameterization (`ConvLoRALayer`):** Because `YOLO11s` and `YOLOv8s` build their PAN-FPN neck and `Detect` stems out of `nn.Conv2d` projections rather than Transformer `FFN` `nn.Linear` layers, each adapted standard convolution (`groups == 1`) flattens its spatial-input axis $(C_{\text{in}} k_h k_w)$ into low-rank factors $A_l \in \mathbb{R}^{r \times (C_{\text{in}} k_h k_w)}$ and $B_l \in \mathbb{R}^{C_{\text{out}} \times r}$ (`r = 8`, `alpha = 16.0`), folding losslessly back into $W_{0,l} \in \mathbb{R}^{C_{\text{out}} \times C_{\text{in}} \times k_h \times k_w}$ after unlearning.
3. **Honouring `UPAP0001`'s Frozen Output-Head Rule & `DFL` Integrity:** `UPAP0001` (`Sec. 4.2`, `Sec. 6.1`, `Fig. 6`) explicitly freezes final classification/regression output projections so forgetting occurs inside internal feature blocks rather than trivial output-layer *"head forgetting"*, and `UPAP0024` (`Fig. 7`) shows group sparsity concentrates updates in upper feature-decoding blocks (`neck` + `head stems`). In Ultralytics `Detect`, this also prevents wrapping `cv3.*.2` (`out_channels = nc = 5 < r = 8`) and strictly protects the non-trainable analytical expectation layer `Detect.dfl.conv` (`in=16, out=1, req_grad=False`).
4. **Stepwise Sparsity Warmup (`UPAP0001 Eq. 9`, `Table 4`):** `UPAP0001` proves empirically that applying group Lasso at `step = 0` when $B_l$ is zero-initialized traps adapters at zero (`Zero Group Ratio = 1.00`). Activating $\beta_{\text{gs}}$ after a `20%` (`1`-epoch out of `5`) warmup window resolves zero-trapping while inducing clean block-level sparsity over the remaining `80%` (`4` epochs) of the equal step budget.

---

## 2. Exact `ConvLoRALayer` Parameterization

Target module path (`STEP-U25`): `odunlearn/odunlearn/unlearn/gslora.py`.

Given a target `base_conv: nn.Conv2d` satisfying `base_conv.groups == 1`:
- **Base Parameters (Frozen):**
  $$W_{0,l} \in \mathbb{R}^{C_{\text{out}} \times C_{\text{in}} \times k_h \times k_w}, \quad b_{0,l} \in \mathbb{R}^{C_{\text{out}}} \text{ (or } \texttt{None}\text{)}, \qquad W_{0,l}.\texttt{requires\_grad} = \texttt{False},\; b_{0,l}.\texttt{requires\_grad} = \texttt{False}$$
- **Effective Rank & Scaling:**
  $$d_{\text{in}, l} = C_{\text{in}} \cdot k_h \cdot k_w, \qquad r_{\text{eff}, l} = \min(r,\; C_{\text{out}},\; d_{\text{in}, l}), \qquad s_l = \frac{\alpha_{\text{lora}}}{r_{\text{eff}, l}}$$
  with locked defaults **`r = 8`** (`UPAP0001 Table 5` / `UPAP0024 Table 8` optimal detection rank) and **`lora_alpha = 16.0`** ($s_l = 2.0$ whenever $r_{\text{eff}, l} = 8$; `r_eff` clamping guarantees safe execution even on tiny synthetic unit-test models).
- **Trainable Low-Rank Matrices (`nn.Parameter`, `requires_grad = True`, on `base_conv.weight.device` & `dtype`):**
  $$A_l \in \mathbb{R}^{r_{\text{eff}, l} \times d_{\text{in}, l}}, \qquad B_l \in \mathbb{R}^{C_{\text{out}} \times r_{\text{eff}, l}}$$
  - **Initialization (`seeded via ctx.seed` prior to injection):**
    - `nn.init.kaiming_uniform_(A_l, a=math.sqrt(5))`
    - `nn.init.zeros_(B_l)` — guarantees **exact functional identity at `step = 0`**: $\Delta W_l^{(0)} = s_l \operatorname{reshape}(B_l^{(0)} A_l^{(0)}) \equiv \mathbf{0}$.
- **Forward Computation (`ConvLoRALayer.forward(x)`):**
  $$\Delta W_l = s_l \cdot (B_l @ A_l).\operatorname{view}(C_{\text{out}}, C_{\text{in}}, k_h, k_w), \qquad y_l = F.\operatorname{conv2d}\!\bigl(x,\; W_{0,l} + \Delta W_l,\; b_{0,l},\; \text{stride},\; \text{padding},\; \text{dilation},\; \text{groups}=1\bigr)$$
  *(Optional LoRA input dropout is fixed to `dropout = 0.0` during the short `5`-epoch unlearning budget to match deterministic `OS §6.4` stream parity across all methods.)*

---

## 3. Verified `YOLO11s` & `YOLOv8s` Block Mapping and Exclusion Rules (`ultralytics==8.4.216`)

### 3.1 Global Freeze & Layer Selection Contract (`inject_gslora`)
1. Deep-copy `ctx.model` via `ensure_args(copy.deepcopy(ctx.model)).to(ctx.device)`, set `.train()`, call `set_bn_eval(student)` (`methods.py:44-47`), and **freeze every parameter in the network first**:
   ```python
   for p in student.parameters():
       p.requires_grad_(False)
   ```
2. Iterate over `student.model` blocks `idx, block in enumerate(student.model)` for **`idx >= from_layer`** (default **`from_layer = 11`**, matching `RetainProjector` in [`odunlearn/odunlearn/unlearn/projection.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/unlearn/projection.py#L16-L27) and `OS §6.6`).
3. Apply **three mandatory safety exclusions**:
   - **Rule E1 — Depthwise/Grouped Convolutions Excluded:** Skip any `nn.Conv2d` with `conv.groups != 1` (e.g., the `6` depthwise `3×3` convs in `YOLO11s` `Detect.cv3` where `groups in {128, 256, 512}`).
   - **Rule E2 — Analytical `DFL` Bin-Expectation Layer Excluded:** Inside `Detect` (`idx == len(student.model) - 1`), **never** wrap `det.dfl` (`dfl.conv`: `in=16, out=1, k=(1,1), bias=False, req_grad=False`), which computes fixed bin expectation $\sum_{k=0}^{15} k p_k$.
   - **Rule E3 — Final Output Projection Convolutions Excluded by Default (`freeze_final_proj = True`):** Inside `Detect`, for every head list present among `(det.cv2, det.cv3, getattr(det, "one2one_cv2", None), getattr(det, "one2one_cv3", None))`, identify the final output `nn.Conv2d` in each stride branch (`[m for m in branch.modules() if isinstance(m, nn.Conv2d)][-1]`, matching `m_suppress` in `methods.py:242`, i.e., `cv2.{0,1,2}.2` and `cv3.{0,1,2}.2`) and leave it **frozen without LoRA** when `freeze_final_proj = True` (`UPAP0001 Sec. 4.2 & Sec. 6.1`).

### 3.2 Exact Structural Group Partition $\mathcal{G}$ (`Verified Programmatically on nc = 5`)

Grouping adapters by structural block (`UPAP0001 Eq. 7–8`, `Table S6` `"Block"` strategy) yields **`G = 8` non-empty groups** on both `YOLO11s` and `YOLOv8s`:

| Group ID ($g \in \mathcal{G}$) | `YOLO11s` (`24` blocks, `9.43M` params) | `YOLO11s` Adapted `Conv2d`s | `YOLOv8s` (`23` blocks, `11.14M` params) | `YOLOv8s` Adapted `Conv2d`s | Architectural Role |
| :--- | :--- | :---: | :--- | :---: | :--- |
| *(Frozen)* | `model.0`–`model.10` (`Conv`, `C3k2`, `SPPF`, `C2PSA`) | `0` (`frozen`) | `model.0`–`model.10` (`Conv`, `C2f`, `SPPF`, `Upsample`) | `0` (`frozen`) | Shared multi-scale visual backbone (`0` drift) |
| **`G1`** | `model.13` (`C3k2`) | `4` | `model.12` (`C2f`) | `4` | Top-down `P4` FPN fusion block |
| **`G2`** | `model.16` (`C3k2`) | `4` | `model.15` (`C2f`) | `4` | Top-down `P3` (`stride 8`) FPN block |
| **`G3`** | `model.17` (`Conv` `3×3`, `s=2`) | `1` | `model.16` (`Conv` `3×3`, `s=2`) | `1` | Bottom-up `P3 -> P4` downsample conv |
| **`G4`** | `model.19` (`C3k2`) | `4` | `model.18` (`C2f`) | `4` | Bottom-up `P4` (`stride 16`) PAN block |
| **`G5`** | `model.20` (`Conv` `3×3`, `s=2`) | `1` | `model.19` (`Conv` `3×3`, `s=2`) | `1` | Bottom-up `P4 -> P5` downsample conv |
| **`G6`** | `model.22` (`C3k2`) | `9` | `model.21` (`C2f`) | `4` | Bottom-up `P5` (`stride 32`) PAN block |
| **`G7`** | `model.23.cv2` stems (`cv2.{0,1,2}.{0,1}.conv`) | `6` | `model.22.cv2` stems (`cv2.{0,1,2}.{0,1}.conv`) | `6` | Box-regression (`DFL`) intermediate stems (`cv2.*.2` frozen) |
| **`G8`** | `model.23.cv3` stems (`cv3.{0,1,2}.{0,1}.1.conv`) | `6` | `model.22.cv3` stems (`cv3.{0,1,2}.{0,1}.conv`) | `6` | Classification intermediate stems (`cv3.*.2` & `dw` frozen) |
| **TOTAL** | **`8` Structural Groups (`G1`–`G8`)** | **`35` `ConvLoRALayer`s** | **`8` Structural Groups (`G1`–`G8`)** | **`30` `ConvLoRALayer`s** |*(If `one2one_cv2/cv3` exist on a head, stems form `G9`–`G10` automatically; empty blocks `Upsample`/`Concat` are skipped)* |

---

## 4. Exact Group-Sparse Unlearning Objective & `OS §6.4` Equal-Budget Alignment

### 4.1 Per-Step Loss Equations (`step_fn(st, fb, rb, step)`)

At optimization step $\text{step} \in \{0, 1, \dots, \text{ctx.steps} - 1\}$:

1. **Masked Retain Task Loss ($\mathcal{L}_{\text{retain}}$, `UPAP0001 Eq. 11` + `masking.py`):**
   $$\mathcal{L}_{\text{retain}}(rb) = \operatorname{task\_loss}(st,\; rb)$$
   Uses `MaskedDetectionLoss` (`_MaskedBCE` multiplying per-anchor classification BCE by site capability mask $m(s_i) \in \{0,1\}^{nc}$ so unannotated shared classes on partial-label OPG sites never induce false-negative penalties).

2. **Bounded ReLU Selective Forgetting Loss ($\mathcal{L}_{\text{forget}}$, `UPAP0001 Eq. 10`):**
   Let $fb_{\text{rel}} = \operatorname{forget\_relevant}(fb, \text{ctx})$ (`methods.py:101-104`, keeping only `cls == forget_class` boxes on `class` requests and all annotated boxes on `site`/`sample` requests).
   $$\mathcal{L}_{\text{forget}}(fb) = \begin{cases} \operatorname{ReLU}\!\Bigl(\text{bnd} - \operatorname{task\_loss}(st,\; fb_{\text{rel}})\Bigr), & \text{if } fb_{\text{rel}}[\texttt{"cls"}].\operatorname{numel}() > 0 \\[4pt] 0.0, & \text{otherwise} \end{cases}$$
   When $\operatorname{task\_loss}(st, fb_{\text{rel}}) < \text{bnd}$, gradients ascend the forget task loss up to ceiling $\text{bnd}$, preventing unbounded ascent explosion.

3. **Block-Level Group-Lasso Structural Sparsity with Stepwise Warmup (`OS §6.6` + `UPAP0001 Eqs. 7–9, Table 4`):**
   Define warmup threshold $K_{\text{warm}} = \lfloor \text{warmup\_frac} \cdot \text{ctx.steps} \rfloor$:
   $$\beta_{\text{gs}}(\text{step}) = \begin{cases} 0.0, & \text{step} < K_{\text{warm}} \\[4pt] \beta_{\text{gs}}, & \text{step} \ge K_{\text{warm}} \end{cases}$$
   $$\mathcal{L}_{\text{gs}}(A, B) = \sum_{g \in \mathcal{G}} \sqrt{\sum_{l \in g} \Bigl(\|B_l\|_F^2 + \gamma_A \|A_l\|_F^2\Bigr) + \varepsilon_{\text{gs}}}, \qquad \varepsilon_{\text{gs}} = 10^{-8}$$
   - Locked default **`gamma_A = 0.0`** (`penalize_a: false`) matches `OS §6.6` (`line 753`: $\sum_{g \in \mathcal{G}} \sqrt{\sum_{l \in g} \|B_l\|_F^2 + 10^{-8}}$) directly; because $\Delta W_l = \frac{\alpha}{r} B_l A_l$, driving block norm $\sqrt{\sum_{l \in g} \|B_l\|_F^2} \to 0$ drives $\Delta W_l \to 0$ for every convolution in block $g$, while $+ 10^{-8}$ ensures smooth, finite gradients everywhere including $B_l = \mathbf{0}$. (Setting `penalize_a: true` sets $\gamma_A = 1.0$, matching `UPAP0001 Eq. 8`, supported via `ctx.hp`.)

4. **Combined Step Objective (`UPAP0001 Eq. 12`):**
   $$\mathcal{L}_{\text{GS-LoRA}}(\text{step}) = \mathcal{L}_{\text{retain}}(rb) + \beta_{\text{forget}}\,\mathcal{L}_{\text{forget}}(fb) + \beta_{\text{gs}}(\text{step})\,\mathcal{L}_{\text{gs}}(A, B)$$

### 4.2 Locked Default Hyperparameters (`ctx.hp` Contract)

| Parameter Key in `ctx.hp` | Locked Default | Provenance & Justification |
| :--- | :---: | :--- |
| `from_layer` | `11` | Matches `EAU` `RetainProjector` (`projection.py:16`) and `OS §6.6` (`neck + Detect stems`). |
| `r` | `8` | Exact `UPAP0001` (`Table 2`, `Table 5`, `Table S3`) & `UPAP0024` (`Table 8`) COCO detection rank. |
| `lora_alpha` | `16.0` | Exact `OS §6.6` scaling ($\alpha / r = 2.0$). |
| `freeze_final_proj` | `True` | Exact `UPAP0001 Sec. 4.2 & Sec. 6.1` frozen output-projection rule (`cv2.*.2` & `cv3.*.2` frozen). |
| `beta_forget` | `0.2` | Exact `UPAP0001 Supp. Table S3` COCO detection forget loss weight ($\beta = 0.2$). |
| `bnd` | `15.0` | Exact `UPAP0001 Supp. Table S3` COCO detection `ReLU` upper bound ($\text{BND} = 15$). |
| `beta_gs` | `1.0e-3` | Exact `OS §6.6` group-lasso coefficient ($\beta_{\text{gs}} = 10^{-3}$). |
| `warmup_frac` | `0.2` | `UPAP0001 Eq. 9 & Table 4` stepwise warmup (`1` epoch of `5`-epoch budget prevents zero-trapping). |
| `penalize_a` | `False` | Matches `OS §6.6` Eq. (`line 753`); `True` option available for `UPAP0001 Eq. 8` ablation. |
| `bn_recal` | `False` | Vanilla `GS-LoRA` does not perform `DP4` pre-unlearning BN recalibration (preserves clean baseline isolation while enforcing `set_bn_eval`). |
| `zero_group_tol` | `1.0e-3` | Diagnostic threshold on $\sqrt{\sum_{l \in g} \|B_l\|_F^2}$ logged in `hist[-1]["gslora_summary"]` (`Zero Group Ratio`, `UPAP0001 Table 4`). |

### 4.3 Compliance with All Six `OS §6.4` Fairness Invariants

1. **Identical Step Budget:** Executes inside `run_steps(ctx, student, step_fn, params=lora_params)` (`methods.py:107-133`) for exact `ctx.steps = 5 * ceil(|D_f| / 8)` updates.
2. **Identical Batch Streams & Augmentation:** Consumes paired `(fb, rb)` batches (`BS = 8`) with deterministic `hflip(..., gen=torch.Generator().manual_seed(ctx.seed))`.
3. **Identical Optimizer:** `torch.optim.AdamW(lora_params, lr=ctx.lr, weight_decay=0.0)` (`lr = 1e-4`), updating **only** the `2 * N_adapted` LoRA tensors `{A_l, B_l}` (`70` tensors on `YOLO11s`, `60` on `YOLOv8s`).
4. **Identical Non-Finite Guard & Gradient Clipping:** `if not torch.isfinite(loss): continue` + `torch.nn.utils.clip_grad_norm_(student.parameters(), 10.0)` inside `run_steps`.
5. **Identical Frozen `BatchNorm` Running Stats:** `set_bn_eval(student)` keeps every `_BatchNorm` buffer (`running_mean`, `running_var`, `num_batches_tracked`) byte-identical to `ctx.model` throughout unlearning.
6. **Complete Wall-Clock Accounting & Cache Hygiene:** Adapter injection (`inject_gslora`), all `ctx.steps` iterations (`run_steps`), `_CRIT.pop(id(student), None)` loss-cache cleanup, group-norm summary logging, and lossless weight folding (`merge_and_strip_gslora`) all execute inside `m_gslora(ctx)` **within** `run_method`'s `time.time() - t0` timer (`methods.py:384-386`).

---

## 5. Lossless Weight Folding (`merge_and_strip_gslora`) & Serialization Contract

Leaving custom `ConvLoRALayer` subclasses inside `student` would break stock Ultralytics `DetectionModel` checkpoint pickling (`save_detector` / `load_detector`) and distort `3`-epoch full-model adversarial relearning (`relearn.py`). Therefore, at the end of `m_gslora(ctx)`:

1. **Exact In-Place Weight Folding (`@torch.no_grad()`):** For every `ConvLoRALayer` at `(parent_module, child_attr_name)`:
   $$W_{0,l}.\operatorname{add\_}\!\Bigl(s_l \cdot (B_l.\operatorname{float}() @ A_l.\operatorname{float}()).\operatorname{to}(W_{0,l}.\text{dtype}).\operatorname{view\_as}(W_{0,l})\Bigr)$$
2. **Module Restoration:** Replace `getattr(parent_module, child_attr_name)` with the underlying plain `nn.Conv2d` (`base_conv`).
3. **Post-Unlearning Gradient State Parity:** Restore standard `requires_grad_(True)` on trainable `DetectionModel` parameters **except** `Detect.dfl.conv` (`det.dfl.conv.weight.requires_grad_(False)`), then call `student.eval()`, so downstream `relearn_curve` (`relearn.py:14-35`, which deep-copies `model` and runs `AdamW(m.parameters(), lr=1e-4)` for `3` epochs) evaluates full-network relearning durability identically across `eau`, `salun`, `scrub`, `finetune`, `grad_ascent`, and `gslora`!
4. **Numerical Tolerance Contract:** In `eval()` mode on identical inputs $x$, raw head outputs `(scores, dists)` before vs after `merge_and_strip_gslora` must satisfy:
   $$\max \bigl|z_{\text{merged}}(x) - z_{\text{lora}}(x)\bigr| < 10^{-5}$$
   and `any(isinstance(m, ConvLoRALayer) for m in student.modules()) == False`.

---

## 6. Registration, Additive Config (`Rule 1`), and Immutability Guarantees (`Rule 4`)

1. **Minimal Registration in [`odunlearn/odunlearn/unlearn/methods.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/unlearn/methods.py) (`STEP-U25`):**
   - Import `m_gslora` from `.gslora` and add a single dictionary entry `"gslora": m_gslora` to `METHODS` (`methods.py:366-376`). **Zero lines of `m_eau`, `eau_forget_targets`, `run_steps`, or any existing baseline are altered.**
2. **Zero Touch to Frozen Files (`Rule 1` & `Rule 4`):**
   - [`odunlearn/odunlearn/stats.py`](file:///E:/OPG_Unlearning/odunlearn/odunlearn/stats.py): **`100%` UNTOUCHED (`Rule 4`)**. Note that in `stats.py:hypotheses`, `BASELINES = ("finetune", "grad_ascent", "random_relabel", "salun", "scrub", "bn_recal")`; `STEP-U26` keeps `04_Analysis_Figures/reports_tracked/opg_yolo11s/` byte-unchanged and writes the `429`-row (`402 + 27` `gslora`) merged report into the additive directory `04_Analysis_Figures/reports_tracked/opg_with_gslora/`, while `scripts_opg/run_friedman_nemenyi.py` (`STEP-U31`, `TU14`) includes `gslora` among all `k = 8` compared methods across `N = 9` requests!
   - [`odunlearn/configs/study_opg.yaml`](file:///E:/OPG_Unlearning/odunlearn/configs/study_opg.yaml): **`100%` UNTOUCHED (`Rule 1` post-`GATE1` cryptographic hash lock)**.
3. **Additive Config File `odunlearn/configs/study_opg_gslora.yaml` (`Created at STEP-U25`):**
   Mirrors the Gate-1 locked `train`, `requests`, `unlearn`, `eval`, and `relearn` parameters of `study_opg.yaml`, setting:
   ```yaml
   methods:
     gslora: {from_layer: 11, r: 8, lora_alpha: 16.0, freeze_final_proj: true,
              beta_forget: 0.2, bnd: 15.0, beta_gs: 1.0e-3, warmup_frac: 0.2}
   relearn:
     epochs: 3
     lr: 1.0e-4
     max_images: 400
     methods: [gslora]
   ```

---

## 7. Mandatory `18`-Test Deterministic CPU Suite (`odunlearn/tests/test_gslora.py`, `STEP-U25`)

`STEP-U25` requires `>= 16` fast CPU unit tests (`< 15s` total runtime, `0` dependency on the `6 GB` real OPG zip). The following `18` tests are locked:

| Test ID | Test Function Name | Exact Assertion Verified |
| :---: | :--- | :--- |
| `T01` | `test_conv_lora_shapes_and_rank_clamp` | Verifies $A_l \in \mathbb{R}^{r_{\text{eff}} \times C_{\text{in}} k_h k_w}$, $B_l \in \mathbb{R}^{C_{\text{out}} \times r_{\text{eff}}}$, and safe clamping when $C_{\text{out}} < r$. |
| `T02` | `test_zero_init_exact_step0_identity` | Asserts $B_l = \mathbf{0}$ at init and `torch.equal(y_lora, y_orig)` (`max diff == 0.0`) before step `1`. |
| `T03` | `test_base_weights_and_bn_frozen_after_injection` | Asserts every non-LoRA parameter (`backbone`, `W_0`, `b_0`, `BN`, `dfl.conv`, `cv2.*.2`, `cv3.*.2`) has `requires_grad == False`. |
| `T04` | `test_yolo11s_exact_group_and_adapter_counts` | Instantiates `DetectionModel("yolo11s.yaml", nc=5)` and asserts `8` groups, `35` `ConvLoRALayer`s, `0` depthwise/`dfl`/final-proj wrappers. |
| `T05` | `test_yolov8s_exact_group_and_adapter_counts` | Instantiates `DetectionModel("yolov8s.yaml", nc=5)` and asserts `8` groups, `30` `ConvLoRALayer`s, `0` `dfl`/final-proj wrappers. |
| `T06` | `test_dfl_conv_never_wrapped_even_if_unfrozen` | Explicitly tests `freeze_final_proj=False` and verifies `det.dfl.conv` is still never wrapped and remains `requires_grad == False`. |
| `T07` | `test_group_lasso_finite_at_zero_b_and_nonzero_grad` | Verifies $\mathcal{L}_{\text{gs}}$ produces finite scalar & `0` `NaN` gradients at $B_l = \mathbf{0}$ (`+1e-8` guard) and nonzero gradients when $B_l \neq \mathbf{0}$. |
| `T08` | `test_warmup_schedule_suppresses_early_group_lasso` | Verifies $\beta_{\text{gs}}(\text{step}) = 0.0$ for `step < int(0.2 * steps)` and equals `beta_gs` for `step >= int(0.2 * steps)`. |
| `T09` | `test_bounded_relu_forget_loss_clips_above_bnd` | Verifies $\operatorname{ReLU}(\text{bnd} - \mathcal{L}_{\text{task}}) == 0.0$ with zero forget gradient whenever $\mathcal{L}_{\text{task}} \ge \text{bnd}$. |
| `T10` | `test_empty_forget_relevant_batch_safe_zero` | Verifies `class` request batch with `0` instances of `forget_class` returns finite `0.0` forget loss without crashing. |
| `T11` | `test_merge_and_strip_lossless_equivalence` | Randomizes non-zero $A_l, B_l$, calls `merge_and_strip_gslora`, asserts `0` `ConvLoRALayer`s remain and `max |z_merged - z_lora| < 1e-5`. |
| `T12` | `test_merged_checkpoint_save_and_load_roundtrip` | Saves merged `DetectionModel` via `save_detector` and reloads via `load_detector`, verifying `< 1e-6` output parity and `0` custom pickle refs. |
| `T13` | `test_post_merge_grad_flags_ready_for_relearn` | Verifies merged model restores `requires_grad == True` on standard conv/head weights while keeping `det.dfl.conv.weight.requires_grad == False`. |
| `T14` | `test_bn_running_stats_unchanged_after_m_gslora` | Runs `m_gslora` for `6` CPU steps and asserts every `BatchNorm2d` `running_mean` & `running_var` matches `ctx.model` bitwise (`set_bn_eval`). |
| `T15` | `test_backbone_weights_unchanged_bit_for_bit` | Runs `m_gslora` (`from_layer=11`) and asserts all `model.0..10` parameters match `ctx.model` bitwise (`max diff == 0.0`). |
| `T16` | `test_partial_label_masked_bce_respected_in_gslora` | Configures `masking.REGISTRY` for partial-label site `B` (`[0, 1, 2]`) and verifies unannotated classes `3, 4` receive zero retain BCE gradient. |
| `T17` | `test_end_to_end_site_class_sample_dispatch` | Runs `run_method("gslora", ctx)` across `kind in ("site", "class", "sample")` (`steps = 5`), checking `seconds > 0` and `gslora_summary` history keys. |
| `T18` | `test_deterministic_seed_reproducibility` | Runs `run_method("gslora", ctx)` twice from identical `ctx.seed = 42` and verifies identical merged weights (`max diff == 0.0`). |
