"""Unlearning methods for dense one-stage detectors.

Every method receives the same `Ctx` (original model, request, loaders, budget) and returns an
unlearned model. All gradient methods share the same step budget so cost comparisons are fair.
BatchNorm running statistics are frozen during unlearning for every method (otherwise
forget-site images would be written back into BN statistics); `bn_recal` and the EAU option
re-estimate them on retain data only.
"""
from __future__ import annotations

import copy
import math
import random
import time
from dataclasses import dataclass, field

import torch
import torch.nn as nn

from ..heads import bce_soft, decode_boxes, dfl_kl, gt_per_image, raw_outputs, region_masks, voting_mask
from ..loaders import ensure_args, forever, hflip, to_device
from ..masking import REGISTRY, MaskedDetectionLoss
from ..style import StyleBank
from .projection import RetainProjector


@dataclass
class Ctx:
    model: nn.Module                 # original model (never modified)
    kind: str                        # site | class | sample
    forget_loader: object
    retain_loader: object
    nc: int
    device: str = "cpu"
    forget_class: int | None = None
    steps: int = 100
    lr: float = 1e-4
    seed: int = 0
    style_bank: StyleBank | None = None
    hp: dict = field(default_factory=dict)  # method-specific options


# ------------------------------------------------------------------------------ helpers
def set_bn_eval(model):
    for m in model.modules():
        if isinstance(m, nn.modules.batchnorm._BatchNorm):
            m.eval()


def fresh_student(ctx: Ctx):
    s = ensure_args(copy.deepcopy(ctx.model)).to(ctx.device)
    s.train()
    set_bn_eval(s)
    for p in s.parameters():
        p.requires_grad_(True)
    return s


def frozen_teacher(ctx: Ctx):
    t = copy.deepcopy(ctx.model).to(ctx.device).eval()
    for p in t.parameters():
        p.requires_grad_(False)
    return t


_CRIT = {}


def task_loss(model, batch) -> torch.Tensor:
    key = id(model)
    if key not in _CRIT:
        _CRIT[key] = MaskedDetectionLoss(ensure_args(model))
    preds = model(batch["img"])
    loss, _ = _CRIT[key](preds, batch)
    return loss.sum() / batch["img"].shape[0]


def only_classes(batch, keep_fn):
    """Return a batch whose boxes are filtered by keep_fn(cls_tensor)->bool mask."""
    b = dict(batch)
    keep = keep_fn(batch["cls"].view(-1))
    for k in ("cls", "bboxes", "batch_idx"):
        b[k] = batch[k][keep]
    return b


def relabel(batch, ctx: Ctx, rng: random.Random):
    """Random wrong class for forget-relevant boxes (class requests: only the forget class)."""
    b = dict(batch)
    cls = batch["cls"].clone().view(-1)
    for i in range(cls.numel()):
        c = int(cls[i])
        if ctx.kind == "class" and c != ctx.forget_class:
            continue
        choices = [k for k in range(ctx.nc) if k != c and (ctx.kind != "class" or k != ctx.forget_class)]
        cls[i] = rng.choice(choices)
    b["cls"] = cls.view_as(batch["cls"])
    return b


def forget_relevant(batch, ctx: Ctx):
    if ctx.kind == "class":
        return only_classes(batch, lambda c: c == ctx.forget_class)
    return batch


def run_steps(ctx: Ctx, student, step_fn, projector: RetainProjector | None = None, params=None, grad_mask=None):
    opt = torch.optim.AdamW(params if params is not None else student.parameters(), lr=ctx.lr, weight_decay=0.0)
    fit, rit = forever(ctx.forget_loader), forever(ctx.retain_loader)
    gen = torch.Generator().manual_seed(ctx.seed)
    hist = []
    for step in range(ctx.steps):
        fb = hflip(to_device(next(fit), ctx.device), gen=gen)
        rb = hflip(to_device(next(rit), ctx.device), gen=gen)
        opt.zero_grad(set_to_none=True)
        loss, logs = step_fn(student, fb, rb, step)
        if not torch.isfinite(loss):
            hist.append({"step": step, "nonfinite": True})
            continue
        loss.backward()
        if grad_mask is not None:
            for p, m in grad_mask.items():
                if p.grad is not None:
                    p.grad.mul_(m)
        if projector is not None:
            projector.project()
        torch.nn.utils.clip_grad_norm_(student.parameters(), 10.0)
        opt.step()
        if step % max(1, ctx.steps // 10) == 0:
            hist.append({"step": step, "loss": float(loss.detach()), **{k: float(v) for k, v in logs.items()}})
    student.eval()
    return student, hist


@torch.no_grad()
def bn_recalibrate(model, loader, device, max_batches: int = 200):
    """Re-estimate BN running statistics from retain data only (cumulative average)."""
    bns = [m for m in model.modules() if isinstance(m, nn.modules.batchnorm._BatchNorm)]
    saved = [m.momentum for m in bns]
    for m in bns:
        m.reset_running_stats()
        m.momentum = None
    model.train()
    for i, b in enumerate(loader):
        if i >= max_batches:
            break
        model(to_device(b, device)["img"])
    for m, mom in zip(bns, saved):
        m.momentum = mom
    model.eval()
    return model


# ------------------------------------------------------------------------------ baselines
def m_original(ctx: Ctx):
    return copy.deepcopy(ctx.model).eval(), {}


def m_finetune(ctx: Ctx):
    s = fresh_student(ctx)
    return run_steps(ctx, s, lambda st, fb, rb, k: (task_loss(st, rb), {}))


def m_grad_ascent(ctx: Ctx):
    """NegGrad+: descend on retain, ascend (bounded) on forget-relevant boxes."""
    s = fresh_student(ctx)
    alpha, cap = ctx.hp.get("alpha", 0.5), ctx.hp.get("ascent_cap", 5.0)

    def step(st, fb, rb, k):
        lr_ = task_loss(st, rb)
        lf = task_loss(st, forget_relevant(fb, ctx))
        loss = alpha * lr_ - (1 - alpha) * torch.clamp(lf, max=cap)
        return loss, {"retain": lr_.detach(), "forget": lf.detach()}
    return run_steps(ctx, s, step)


def m_random_relabel(ctx: Ctx, grad_mask=None, student=None):
    s = student or fresh_student(ctx)
    rng = random.Random(ctx.seed)

    def step(st, fb, rb, k):
        return task_loss(st, relabel(fb, ctx, rng)) + task_loss(st, rb), {}
    return run_steps(ctx, s, step, grad_mask=grad_mask)


def m_salun(ctx: Ctx):
    """SalUn: random relabel restricted to the parameters most salient for the forget loss."""
    s = fresh_student(ctx)
    frac = ctx.hp.get("saliency_frac", 0.5)
    s.zero_grad(set_to_none=True)
    for i, b in enumerate(ctx.forget_loader):
        if i >= ctx.hp.get("saliency_batches", 8):
            break
        task_loss(s, forget_relevant(to_device(b, ctx.device), ctx)).backward()
    grads = {p: p.grad.detach().abs() for p in s.parameters() if p.grad is not None}
    flat = torch.cat([g.flatten() for g in grads.values()])
    thr = torch.quantile(flat[torch.randperm(flat.numel())[:1_000_000]], 1 - frac) if flat.numel() else 0
    mask = {p: (g >= thr).float() for p, g in grads.items()}
    s.zero_grad(set_to_none=True)
    return m_random_relabel(ctx, grad_mask=mask, student=s)


def _cls_kl(st_logits, te_logits):
    ps, pt = st_logits.sigmoid().clamp(1e-6, 1 - 1e-6), te_logits.sigmoid().clamp(1e-6, 1 - 1e-6)
    kl = pt * (pt.log() - ps.log()) + (1 - pt) * ((1 - pt).log() - (1 - ps).log())
    return kl.mean()


def m_scrub(ctx: Ctx):
    """SCRUB adapted to dense heads: alternate max-KL on forget and min-KL + task on retain."""
    s, t = fresh_student(ctx), frozen_teacher(ctx)
    max_every, gamma = ctx.hp.get("max_every", 2), ctx.hp.get("gamma", 1.0)

    def step(st, fb, rb, k):
        if k % max_every == 0 and k < ctx.hp.get("max_steps_frac", 0.5) * ctx.steps:
            ss, *_ = raw_outputs(st, fb["img"])
            with torch.no_grad():
                ts, *_ = raw_outputs(t, fb["img"])
            return -torch.clamp(_cls_kl(ss, ts), max=ctx.hp.get("kl_cap", 2.0)), {}
        ss, *_ = raw_outputs(st, rb["img"])
        with torch.no_grad():
            ts, *_ = raw_outputs(t, rb["img"])
        return _cls_kl(ss, ts) + gamma * task_loss(st, rb), {}
    return run_steps(ctx, s, step)


def m_bn_recal(ctx: Ctx):
    s = copy.deepcopy(ctx.model).to(ctx.device)
    return bn_recalibrate(s, ctx.retain_loader, ctx.device), {}


@torch.no_grad()
def m_suppress(ctx: Ctx):
    """Head surgery: drive the forget-class logit to -inf. Superficial by construction."""
    if ctx.kind != "class":
        raise ValueError("suppress applies to class requests only")
    s = copy.deepcopy(ctx.model).eval()
    det = s.model[-1]
    heads = [det.cv3] + ([det.one2one_cv3] if getattr(det, "one2one_cv3", None) is not None else [])
    for head in heads:
        for branch in head:
            last = [m for m in branch.modules() if isinstance(m, nn.Conv2d)][-1]
            last.weight[ctx.forget_class].zero_()
            last.bias[ctx.forget_class].fill_(-50.0)
    return s, {}


# ------------------------------------------------------------------------------ EAU (proposed)
def eau_forget_targets(ctx: Ctx, teacher, fb):
    """Build soft targets (cls probs [B,A,nc], dist logits, weights) for a forget batch."""
    hp = ctx.hp
    if ctx.kind == "class" and hp.get("decouple", True):
        ts, td, _, anc, strd = raw_outputs(teacher, fb["img"])
        q = ts.sigmoid()
        gts = gt_per_image(fb, q.shape[0], fb["img"].shape[2:], q.device)
        Fm, Rm, Bm = region_masks(anc * strd, gts, ctx.forget_class, hp.get("overlap", "retain"))
        c = ctx.forget_class
        reg = td.shape[-1] // 4
        Vm = voting_mask(decode_boxes(td, anc, strd, reg), anc * strd, gts, c, hp.get("vote_iou", 0.3))
        Bm = Bm & ~Vm                                                        # voters are not background
        Fm = Vm                                                              # only channel c is changed there
        bg_stat = (q[..., c] * Bm).sum(1) / Bm.sum(1).clamp_min(1)          # [B]
        q = q.clone()
        q[..., c] = torch.where(Fm, bg_stat[:, None].expand_as(Fm), q[..., c])
        w = 1.0 + (hp.get("forget_weight", 4.0) - 1.0) * Fm.float()
        box_w = Rm.float()                                                   # distil boxes only on retained objects
        return q, td, w, box_w
    if ctx.kind == "class":                                                  # ablation: no spatial decoupling
        ts, td, *_ = raw_outputs(teacher, fb["img"])
        q = ts.sigmoid()
        q[..., ctx.forget_class] = q[..., ctx.forget_class].mean(1, keepdim=True).clamp(max=0.01)
        return q, td, torch.ones_like(q[..., 0]), torch.zeros_like(q[..., 0])
    # site / sample requests
    target = hp.get("site_target", "style")
    if target == "style":
        if ctx.style_bank is None:
            raise ValueError("style target needs a StyleBank")
        qs, ds = [], []
        for _ in range(hp.get("style_k", 2)):
            ts, td, *_ = raw_outputs(teacher, ctx.style_bank(fb["img"]))
            qs.append(ts.sigmoid()), ds.append(td)
        q = torch.stack(qs).mean(0)
        b, a, _ = ds[0].shape
        reg = ds[0].shape[-1] // 4
        p = torch.stack([d.view(b, a, 4, reg).softmax(-1) for d in ds]).mean(0)
        td = p.clamp_min(1e-8).log().view(b, a, -1)                          # log-probs act as logits
    elif target == "clean":                                                  # control: pure self-distillation
        ts, td, *_ = raw_outputs(teacher, fb["img"])
        q = ts.sigmoid()
    elif target == "background":                                             # control: erase everything
        ts, td, *_ = raw_outputs(teacher, fb["img"])
        q = torch.full_like(ts, 1e-3)
    else:
        raise ValueError(target)
    conf = q.max(-1).values
    return q, td, torch.ones_like(conf), (conf > hp.get("box_conf", 0.25)).float()


def m_eau(ctx: Ctx):
    """Entanglement-aware unlearning (proposed). Options in ctx.hp:
    decouple (class), site_target (style|clean|background), proj, bn_recal, lambda_f, lambda_kd, lambda_task.
    """
    hp = ctx.hp
    s, t = fresh_student(ctx), frozen_teacher(ctx)
    reg_max = s.model[-1].reg_max
    if hp.get("bn_recal", ctx.kind == "site"):
        # BEFORE training: re-estimating BN after unlearning shifts the head's inputs and undoes
        # class forgetting (smoke test: implant score at voting anchors 0.0004 -> 0.025).
        s = bn_recalibrate(s, ctx.retain_loader, ctx.device)
        s.train()
        set_bn_eval(s)
    projector = None
    if hp.get("proj", True):
        batches = []
        for i, b in enumerate(ctx.retain_loader):
            if i >= hp.get("proj_batches", 16):
                break
            batches.append(to_device(b, ctx.device))
        projector = RetainProjector(s, hp.get("proj_from", 11), hp.get("proj_energy", 0.95),
                                    include_head=hp.get("proj_head", False)).fit(
            s, batches, lambda m, b: m(b["img"]))
    lf, lkd, lt = hp.get("lambda_f", 1.0), hp.get("lambda_kd", 1.0), hp.get("lambda_task", 1.0)

    def step(st, fb, rb, k):
        with torch.no_grad():
            q, tdist, w, box_w = eau_forget_targets(ctx, t, fb)
        ss, sd, *_ = raw_outputs(st, fb["img"])
        per_pt = bce_soft(ss, q).mean(-1)                                   # [B, A]
        fmask = (w > 1).float()
        if fmask.sum() > 0:
            # region-balanced: forget points are normalised on their own, not diluted by ~all anchors
            l_forget = (per_pt * (1 - fmask)).sum() / (1 - fmask).sum().clamp_min(1) \
                + hp.get("forget_weight", 4.0) * (per_pt * fmask).sum() / fmask.sum()
        else:
            l_forget = (per_pt * w).sum() / w.sum().clamp_min(1)
        if ctx.kind == "class" and fmask.sum() > 0:
            # AP is rank-based: forget points must reach background level in LOGIT space, where BCE towards
            # a near-zero target has a vanishing gradient. Smooth-L1 on logits gives rank parity with background.
            c = ctx.forget_class
            sel = fmask.bool()
            tgt = torch.logit(q[..., c][sel].clamp(1e-6, 1 - 1e-6))
            l_forget = l_forget + hp.get("logit_weight", 1.0) * torch.nn.functional.smooth_l1_loss(ss[..., c][sel], tgt)
        if box_w.sum() > 0:
            l_forget = l_forget + (dfl_kl(sd, tdist, reg_max) * box_w).sum() / box_w.sum()
        rs, rd, *_ = raw_outputs(st, rb["img"])
        with torch.no_grad():
            trs, trd, *_ = raw_outputs(t, rb["img"])
        tq = trs.sigmoid()
        if ctx.kind == "class":
            # retain images from sites that do not annotate the forget class still contain it; gold treats
            # it as background everywhere, so the forget channel is distilled to the per-image median level
            c = ctx.forget_class
            tq = tq.clone()
            tq[..., c] = tq[..., c].median(1, keepdim=True).values.expand_as(tq[..., c])
        conf = (tq.max(-1).values > hp.get("box_conf", 0.25)).float()
        l_kd = bce_soft(rs, tq).mean() + (dfl_kl(rd, trd, reg_max) * conf).sum() / conf.sum().clamp_min(1)
        l_task = task_loss(st, rb) if lt > 0 else torch.zeros((), device=rs.device)
        return lf * l_forget + lkd * l_kd + lt * l_task, {"forget": l_forget.detach(), "kd": l_kd.detach()}

    s, hist = run_steps(ctx, s, step, projector=projector)
    if projector is not None:
        hist.append({"projector": projector.summary()})
    return s, hist


def m_eau_v2(ctx: Ctx):
    """EAU-v2 (DEV-0005, designed on seed 0 as development data; confirmed on seeds 1-2 and YOLOv8s).

    Class requests: identical to EAU (anchor-voting forget region + logit-space background target).
    Site and sample requests: the style target is replaced by KD-anchored bounded ascent:
        loss = alpha * task(retain) + lambda_kd * KD_teacher(retain) - (1 - alpha) * min(task(forget), cap)
    with the retain-subspace projection of EAU on the neck (Detect head free). Relative to
    grad_ascent (NegGrad+), the only additions are teacher distillation on retain batches and the
    projection; alpha, cap, lr and step budget are those of grad_ascent, so the comparison is clean.
    Options: alpha, ascent_cap, lambda_kd, proj, proj_from, proj_energy, proj_head, box_conf.
    """
    if ctx.kind == "class":
        return m_eau(ctx)
    hp = ctx.hp
    s, t = fresh_student(ctx), frozen_teacher(ctx)
    reg_max = s.model[-1].reg_max
    alpha, cap, lkd = hp.get("alpha", 0.5), hp.get("ascent_cap", 5.0), hp.get("lambda_kd", 1.0)
    projector = None
    if hp.get("proj", True):
        batches = []
        for i, b in enumerate(ctx.retain_loader):
            if i >= hp.get("proj_batches", 16):
                break
            batches.append(to_device(b, ctx.device))
        projector = RetainProjector(s, hp.get("proj_from", 11), hp.get("proj_energy", 0.95),
                                    include_head=hp.get("proj_head", False)).fit(
            s, batches, lambda m, b: m(b["img"]))

    def step(st, fb, rb, k):
        l_ret = task_loss(st, rb)
        l_fgt = task_loss(st, forget_relevant(fb, ctx))
        l_kd = torch.zeros((), device=l_ret.device)
        if lkd > 0:
            rs, rd, *_ = raw_outputs(st, rb["img"])
            with torch.no_grad():
                trs, trd, *_ = raw_outputs(t, rb["img"])
            tq = trs.sigmoid()
            conf = (tq.max(-1).values > hp.get("box_conf", 0.25)).float()
            l_kd = bce_soft(rs, tq).mean() + (dfl_kl(rd, trd, reg_max) * conf).sum() / conf.sum().clamp_min(1)
        loss = alpha * l_ret + lkd * l_kd - (1 - alpha) * torch.clamp(l_fgt, max=cap)
        return loss, {"retain": l_ret.detach(), "forget": l_fgt.detach(), "kd": l_kd.detach()}

    s, hist = run_steps(ctx, s, step, projector=projector)
    if projector is not None:
        hist.append({"projector": projector.summary()})
    return s, hist


METHODS = {
    "original": m_original,
    "finetune": m_finetune,
    "grad_ascent": m_grad_ascent,
    "random_relabel": m_random_relabel,
    "salun": m_salun,
    "scrub": m_scrub,
    "bn_recal": m_bn_recal,
    "suppress": m_suppress,
    "eau": m_eau,
    "eau_v2": m_eau_v2,
}


def run_method(name: str, ctx: Ctx):
    base = name.split("@")[0]
    fn = METHODS[base]
    torch.manual_seed(ctx.seed)
    random.seed(ctx.seed)
    t0 = time.time()
    model, hist = fn(ctx)
    return model, {"seconds": time.time() - t0, "history": hist}
