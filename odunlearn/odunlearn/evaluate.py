"""Site-aware detection evaluation with per-image records (for bootstrap, MIA and paired tests).

Predictions of classes that an image's site does not annotate are dropped before matching,
so unlabelled-but-present objects are not counted as false positives.
"""
from __future__ import annotations

import os
import pickle
from pathlib import Path

import numpy as np
import torch
from ultralytics.utils.metrics import ap_per_class, box_iou
from ultralytics.utils.nms import non_max_suppression

from .heads import gt_per_image, raw_outputs
from .loaders import ensure_args, to_device
from .masking import REGISTRY, MaskedDetectionLoss

IOUV = np.linspace(0.5, 0.95, 10)


def match(pred_cls: np.ndarray, true_cls: np.ndarray, iou: np.ndarray) -> np.ndarray:
    """Greedy matching identical to Ultralytics' default (non-scipy) matcher."""
    correct = np.zeros((pred_cls.shape[0], len(IOUV)), dtype=bool)
    if true_cls.size == 0 or pred_cls.size == 0:
        return correct
    iou = iou * (true_cls[:, None] == pred_cls[None])
    matched = np.zeros((iou.shape[0], len(IOUV)), dtype=bool)
    for j in np.flatnonzero((iou >= IOUV.min()).any(0)):
        available = np.where(matched, 0, iou[:, j, None])
        k = available.argmax(0)
        correct[j] = available[k, range(len(IOUV))] >= IOUV
        matched[k, range(len(IOUV))] |= correct[j]
    return correct


def _slice_raw(raw, i):
    if isinstance(raw, dict):
        if "one2many" in raw:
            return {"one2many": _slice_raw(raw["one2many"], i), "one2one": _slice_raw(raw["one2one"], i)}
        return {"boxes": raw["boxes"][i:i + 1], "scores": raw["scores"][i:i + 1], "feats": [f[i:i + 1] for f in raw["feats"]]}
    return [f[i:i + 1] for f in raw]


def _slice_batch(b, i):
    keep = b["batch_idx"] == i
    return {"cls": b["cls"][keep], "bboxes": b["bboxes"][keep],
            "batch_idx": torch.zeros(int(keep.sum()), device=b["batch_idx"].device), "im_file": [b["im_file"][i]]}


@torch.no_grad()
def predict_records(model, loader, device="cpu", site_of: dict | None = None, site_classes: dict | None = None,
                    transform=None, conf: float = 0.001, iou: float = 0.7, with_loss: bool = True,
                    max_images: int | None = None) -> list[dict]:
    model = ensure_args(model).to(device).eval()
    crit = MaskedDetectionLoss(model) if with_loss else None
    recs, n = [], 0
    for batch in loader:
        b = to_device(batch, device)
        img = b["img"] if transform is None else transform(b["img"])
        y, raw = model(img)
        if isinstance(y, (list, tuple)):
            y = y[0]
        dets = non_max_suppression(y, conf, iou, max_det=300)
        gts = gt_per_image(b, img.shape[0], img.shape[2:], device)
        for i, (d, (tc, tb)) in enumerate(zip(dets, gts)):
            f = b["im_file"][i]
            site = (site_of or {}).get(f) or (site_of or {}).get(os.path.realpath(f))
            if site_classes and site in site_classes:
                d = d[torch.isin(d[:, 5].long(), torch.tensor(site_classes[site], device=d.device))]
            pc = d[:, 5].cpu().numpy().astype(int)
            ious = box_iou(tb, d[:, :4]).cpu().numpy() if len(tb) and len(d) else np.zeros((len(tb), len(d)))
            rec = {"file": f, "site": site, "tp": match(pc, tc.cpu().numpy(), ious), "conf": d[:, 4].cpu().numpy(),
                   "pcls": pc, "tcls": tc.cpu().numpy().astype(int)}
            if crit is not None:
                l, _ = crit(_slice_raw(raw, i), _slice_batch(b, i))
                rec["loss"] = float(l.sum())
            recs.append(rec)
            n += 1
        if max_images and n >= max_images:
            break
    return recs


def summarise(recs: list[dict], classes: list[int] | None = None) -> dict:
    """mAP@0.50, mAP@0.50:0.95 and per-class AP50 over `classes` (None = all present)."""
    if not recs:
        return {"mAP50": float("nan"), "mAP50_95": float("nan"), "n_images": 0, "n_targets": 0, "ap50": {}}
    tp = np.concatenate([r["tp"] for r in recs]) if recs else np.zeros((0, 10), bool)
    conf = np.concatenate([r["conf"] for r in recs])
    pc = np.concatenate([r["pcls"] for r in recs])
    tc = np.concatenate([r["tcls"] for r in recs])
    if classes is not None:
        keep_p, keep_t = np.isin(pc, classes), np.isin(tc, classes)
        tp, conf, pc, tc = tp[keep_p], conf[keep_p], pc[keep_p], tc[keep_t]
    if tc.size == 0:
        return {"mAP50": float("nan"), "mAP50_95": float("nan"), "n_images": len(recs), "n_targets": 0, "ap50": {},
                "n_preds_conf25": int((conf > 0.25).sum())}
    out = ap_per_class(tp, conf, pc, tc)
    ap, ucls = out[5], out[6]
    return {"mAP50": float(ap[:, 0].mean()), "mAP50_95": float(ap.mean()), "n_images": len(recs),
            "n_targets": int(tc.size), "ap50": {int(c): float(a) for c, a in zip(ucls, ap[:, 0])},
            "n_preds_conf25": int((conf > 0.25).sum())}


def bootstrap_ci(recs, groups: dict, stat_fn, B: int = 1000, seed: int = 0, alpha: float = 0.05):
    """Group-level bootstrap CI for stat_fn(records)->float."""
    rng = np.random.default_rng(seed)
    by_g = {}
    for r in recs:
        by_g.setdefault(groups.get(r["file"], r["file"]), []).append(r)
    keys = list(by_g)
    vals = []
    for _ in range(B):
        pick = rng.integers(0, len(keys), len(keys))
        vals.append(stat_fn([r for k in pick for r in by_g[keys[k]]]))
    vals = np.array([v for v in vals if np.isfinite(v)])
    if vals.size == 0:
        return float("nan"), float("nan")
    return float(np.quantile(vals, alpha / 2)), float(np.quantile(vals, 1 - alpha / 2))


def paired_gap_ci(recs_a, recs_ref, groups: dict, stat_fn, B: int = 1000, seed: int = 0, alpha: float = 0.05):
    """CI of stat(a) - stat(ref) on identical group resamples (records must cover the same images)."""
    ia = {r["file"]: r for r in recs_a}
    ir = {r["file"]: r for r in recs_ref}
    files = sorted(set(ia) & set(ir))
    by_g = {}
    for f in files:
        by_g.setdefault(groups.get(f, f), []).append(f)
    keys = list(by_g)
    rng = np.random.default_rng(seed)
    diffs = []
    for _ in range(B):
        pick = [f for k in rng.integers(0, len(keys), len(keys)) for f in by_g[keys[k]]]
        d = stat_fn([ia[f] for f in pick]) - stat_fn([ir[f] for f in pick])
        if np.isfinite(d):
            diffs.append(d)
    if not diffs:
        return float("nan"), float("nan"), float("nan")
    diffs = np.array(diffs)
    return float(diffs.mean()), float(np.quantile(diffs, alpha / 2)), float(np.quantile(diffs, 1 - alpha / 2))


@torch.no_grad()
def output_divergence(model_a, model_b, loader, device="cpu", max_batches: int = 50) -> float:
    """Mean per-anchor Bernoulli KL between class probability maps (closeness to gold)."""
    model_a, model_b = model_a.to(device).eval(), model_b.to(device).eval()
    tot, n = 0.0, 0
    for i, batch in enumerate(loader):
        if i >= max_batches:
            break
        img = to_device(batch, device)["img"]
        pa = raw_outputs(model_a, img)[0].sigmoid().clamp(1e-6, 1 - 1e-6)
        pb = raw_outputs(model_b, img)[0].sigmoid().clamp(1e-6, 1 - 1e-6)
        kl = pb * (pb.log() - pa.log()) + (1 - pb) * ((1 - pb).log() - (1 - pa).log())
        tot += float(kl.mean()) * img.shape[0]
        n += img.shape[0]
    return tot / max(n, 1)


def save_records(recs, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        pickle.dump(recs, f)


def load_records(path):
    with open(path, "rb") as f:
        return pickle.load(f)
