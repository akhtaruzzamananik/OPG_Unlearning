# odunlearn: entanglement-aware unlearning for dense one-stage detectors

Research code for testing whether a YOLO detector trained on several hospital sites can forget a
**site**, a **class** or a **patient subset** as well as a model retrained without that data.
It builds on the six public OPG cohorts of the DIU thesis
(`akhtaruzzamananik/Thesis-for-Defense`) and needs no new annotation.

The study protocol (hypotheses, decision rules, endpoints, plan) is in the shared doc
"Research Protocol: Entanglement-Aware Unlearning for Dense Detectors". Read it before running anything.

## Install

```bash
pip install -r requirements.txt          # pins ultralytics==8.4.216
python -m pytest -q tests                # 11 unit tests (needs toy data, see below)
```

## Smoke test (CPU, about 20 minutes, synthetic data)

```bash
python scripts/make_toy_data.py --out toy_data
python scripts/run_study.py configs/smoke.yaml
python scripts/summarise.py runs/smoke/results.jsonl
```

The smoke test checks the plumbing only. Its numbers mean nothing scientifically.

## Real study

```bash
# 1. manifest from the thesis releases (one dataset.yaml per cohort; optional GroupID csv per cohort)
python scripts/make_manifest.py --out data/opg_manifest.csv \
  --site A=/data/REL0001/dataset.yaml --site B=/data/REL0002/dataset.yaml \
  --site C=/data/REL0003/dataset.yaml --site D=/data/REL0004/dataset.yaml \
  --site E=/data/REL0005/dataset.yaml --site F=/data/REL0006/dataset.yaml

# 2. VERIFY configs/harmonise_opg.yaml against 04_Annotations/classes.csv

# 3. Gate 1: H3a probe only (originals + six site golds + probe)
python scripts/run_study.py configs/study_opg.yaml \
  --requests site-A site-B site-C site-D site-E site-F --methods probe_style original
python scripts/summarise.py runs/opg_study/results.jsonl

# 4. full study (resumable; re-run the same command after any interruption)
python scripts/run_study.py configs/study_opg.yaml
```

On Kaggle, set `study.workdir` to `/kaggle/working/...` and copy `runs/` out between sessions; every
stage skips work whose outputs already exist.

## Layout

| Path | Role |
| --- | --- |
| `odunlearn/data.py` | manifest, harmonised pooled tree, request lists, class-removed gold labels, leakage guard |
| `odunlearn/masking.py` | partial-label masking (hooks the Ultralytics BCE call; works on 8.3 and 8.4) |
| `odunlearn/train.py` | original and gold training; checkpoints saved as stock `DetectionModel` |
| `odunlearn/heads.py` | version-tolerant dense head outputs, anchor region masks, DFL distillation |
| `odunlearn/style.py` | photometric restyling bank (histogram match, gamma, contrast, blur, noise) |
| `odunlearn/unlearn/methods.py` | EAU (proposed) and baselines: finetune, grad_ascent, random_relabel, salun, scrub, bn_recal, suppress |
| `odunlearn/unlearn/projection.py` | retain-subspace gradient projection |
| `odunlearn/evaluate.py` | site-aware matching, per-image records, group bootstrap, paired gap CIs, KL to gold |
| `odunlearn/mia.py` | loss-based and gold-calibrated membership attacks |
| `odunlearn/relearn.py` | relearning durability curves |
| `odunlearn/runner.py` | study orchestration, resumable |
| `odunlearn/stats.py` | endpoint tables and H1 to H5 decisions |

## Adding a method

Write `def m_name(ctx: Ctx) -> (model, info)` in `unlearn/methods.py`, register it in `METHODS`, and add it
to the `methods:` block of the config. Use `run_steps` so it gets the same step budget, BN freezing and
gradient hooks as every other method. Variants use `name@variant` keys with different options.

## Known limitations

- Ultralytics is pinned to 8.4.216. `heads.raw_outputs` also reads 8.3 head outputs, but the trainer path
  is only tested on 8.4.
- Projection is a channel-space approximation; it ignores spatial kernel correlations.
- The membership attack uses one reference model (gold). Full LiRA with shadow detectors is not implemented.
- GS-LoRA and a non-dental benchmark are planned, not implemented.
