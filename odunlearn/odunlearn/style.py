"""Photometric style marginalisation (geometry preserving).

Hypothesis under test (H3): a model's behaviour on a forgotten site, had it never seen that
site, is approximated by the original model's behaviour on that site's images after their
acquisition style has been replaced by styles drawn from the retained sites. Only photometry
changes, so box geometry and anchor correspondence are preserved exactly.
"""
from __future__ import annotations

import math
import random

import torch
import torch.nn.functional as F


def _lum(x: torch.Tensor) -> torch.Tensor:
    return x.mean(0) if x.shape[0] == 3 else x[0]


def histogram_match(img: torch.Tensor, ref: torch.Tensor) -> torch.Tensor:
    """Quantile-map the luminance of img [C,H,W] in [0,1] onto ref [C,h,w]."""
    src = _lum(img).flatten()
    r = torch.sort(_lum(ref).flatten())[0]
    order = torch.argsort(src)
    ranks = torch.empty_like(order)
    ranks[order] = torch.arange(src.numel(), device=src.device)
    q = ranks.float() / max(src.numel() - 1, 1)
    idx = (q * (r.numel() - 1)).round().long()
    mapped = r[idx].view(img.shape[1:])
    gain = mapped / _lum(img).clamp_min(1e-4)
    out = (img * gain.unsqueeze(0)).clamp(0, 1) if img.shape[0] == 3 else mapped.unsqueeze(0)
    return out


def gaussian_blur(img: torch.Tensor, sigma: float) -> torch.Tensor:
    if sigma <= 0.05:
        return img
    k = int(2 * math.ceil(3 * sigma) + 1)
    ax = torch.arange(k, device=img.device, dtype=img.dtype) - k // 2
    g = torch.exp(-(ax ** 2) / (2 * sigma ** 2))
    g = g / g.sum()
    c = img.shape[0]
    x = img.unsqueeze(0)
    x = F.conv2d(F.pad(x, (k // 2, k // 2, 0, 0), mode="reflect"), g.view(1, 1, 1, k).repeat(c, 1, 1, 1), groups=c)
    x = F.conv2d(F.pad(x, (0, 0, k // 2, k // 2), mode="reflect"), g.view(1, 1, k, 1).repeat(c, 1, 1, 1), groups=c)
    return x[0]


class StyleBank:
    """Holds downsampled reference images from the retained sites."""

    def __init__(self, refs: list[torch.Tensor], cfg: dict | None = None, seed: int = 0):
        if not refs:
            raise ValueError("StyleBank needs at least one reference image")
        self.refs = [r.float() for r in refs]
        self.cfg = {"p_hist": 1.0, "gamma": [0.75, 1.35], "blur": [0.0, 1.2], "noise": [0.0, 0.02],
                    "contrast": [0.85, 1.15], **(cfg or {})}
        self.rng = random.Random(seed)

    def __call__(self, batch01: torch.Tensor) -> torch.Tensor:
        """batch01: [B,C,H,W] float in [0,1]. Returns a restyled copy."""
        c = self.cfg
        out = []
        for img in batch01:
            x = img
            if self.rng.random() < c["p_hist"]:
                ref = self.refs[self.rng.randrange(len(self.refs))].to(img.device)
                x = histogram_match(x, ref)
            g = self.rng.uniform(*c["gamma"])
            x = x.clamp(0, 1) ** g
            ctr = self.rng.uniform(*c["contrast"])
            m = x.mean()
            x = ((x - m) * ctr + m).clamp(0, 1)
            x = gaussian_blur(x, self.rng.uniform(*c["blur"]))
            ns = self.rng.uniform(*c["noise"])
            if ns > 0:
                x = (x + torch.randn_like(x) * ns).clamp(0, 1)
            out.append(x)
        return torch.stack(out)


def build_bank_from_loader(loader, n: int = 64, size: int = 256, seed: int = 0, cfg: dict | None = None) -> StyleBank:
    refs = []
    for batch in loader:
        imgs = batch["img"].float() / 255.0
        for im in imgs:
            refs.append(F.interpolate(im.unsqueeze(0), size=(size, size), mode="area")[0])
            if len(refs) >= n:
                return StyleBank(refs, cfg, seed)
    return StyleBank(refs, cfg, seed)
