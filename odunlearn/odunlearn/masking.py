"""Partial-label masking for pooled multi-site detection.

Each site annotates only a subset of the shared classes. An implant on a site that never
labels implants is an unlabelled positive, not background, so the classification loss for
classes a site does not annotate is masked out on that site's images.

The hook replaces `v8DetectionLoss.bce` (called as bce(pred_scores, target_scores) with
shape (B, A, nc)) by a module that multiplies by a (B, 1, nc) mask. This works on
Ultralytics 8.3.x and 8.4.x without copying the loss implementation.
"""
from __future__ import annotations

import os

import torch
import torch.nn as nn
from ultralytics.nn.tasks import DetectionModel
from ultralytics.utils.loss import v8DetectionLoss


class _Registry:
    site_of: dict[str, str] = {}
    site_classes: dict[str, list[int]] = {}
    global_ignore: list[int] = []      # classes masked for every image (class gold, 'ignore' mode)
    nc: int = 0

    @classmethod
    def configure(cls, site_of: dict[str, str], site_classes: dict[str, list[int]], nc: int,
                  global_ignore: list[int] | None = None):
        cls.site_of = dict(site_of)
        for k in list(site_of):
            cls.site_of[os.path.realpath(k)] = site_of[k]
        cls.site_classes = {k: list(v) for k, v in site_classes.items()}
        cls.nc = nc
        cls.global_ignore = list(global_ignore or [])

    @classmethod
    def mask_for(cls, im_files: list[str], device, dtype=torch.float32) -> torch.Tensor:
        m = torch.ones(len(im_files), 1, cls.nc, device=device, dtype=dtype)
        for i, f in enumerate(im_files):
            site = cls.site_of.get(f) or cls.site_of.get(os.path.realpath(f))
            if site is not None and site in cls.site_classes:
                keep = torch.zeros(cls.nc, device=device, dtype=dtype)
                keep[cls.site_classes[site]] = 1
                m[i, 0] = keep
        if cls.global_ignore:
            m[..., cls.global_ignore] = 0
        return m


REGISTRY = _Registry


class _MaskedBCE(nn.Module):
    def __init__(self):
        super().__init__()
        self.bce = nn.BCEWithLogitsLoss(reduction="none")
        self.mask: torch.Tensor | None = None

    def forward(self, pred, target):
        loss = self.bce(pred, target)
        if self.mask is not None and self.mask.shape[0] == loss.shape[0]:
            loss = loss * self.mask.to(loss.dtype)
        return loss


class MaskedDetectionLoss(v8DetectionLoss):
    def __init__(self, model, *a, **k):
        super().__init__(model, *a, **k)
        self.bce = _MaskedBCE()

    def __call__(self, preds, batch):
        files = batch.get("im_file")
        if files is not None and REGISTRY.nc:
            self.bce.mask = REGISTRY.mask_for(list(files), self.device)
        else:
            self.bce.mask = None
        return super().__call__(preds, batch)


class MaskedDetectionModel(DetectionModel):
    def init_criterion(self):
        return MaskedDetectionLoss(self)


def to_plain(model: nn.Module) -> nn.Module:
    """Strip the masking subclass so checkpoints load in stock Ultralytics."""
    if isinstance(model, MaskedDetectionModel):
        model.__class__ = DetectionModel
    if hasattr(model, "criterion"):
        model.criterion = None
    return model
