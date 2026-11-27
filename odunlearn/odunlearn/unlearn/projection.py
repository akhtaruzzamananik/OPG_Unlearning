"""Retain-subspace gradient projection (channel-space approximation of GPM-style protection).

For each protected Conv2d, the input-channel covariance of retain activations is estimated,
its top eigenvectors (energy >= `energy`) form a basis U, and weight gradients are projected
onto the orthogonal complement along the input-channel axis: g <- g (I - U U^T).
Updates therefore leave the layer's response to retain-dominant input directions unchanged
to first order. This is an approximation (it ignores spatial kernel correlations).
"""
from __future__ import annotations

import torch
import torch.nn as nn


class RetainProjector:
    def __init__(self, model: nn.Module, from_layer: int = 11, energy: float = 0.95, max_pos: int = 4096,
                 include_head: bool = False):
        """include_head=False leaves the Detect head free: class-specific forgetting happens there,
        while projection protects the shared neck features."""
        self.modules = []
        n = len(model.model)
        for i, block in enumerate(model.model):
            if i < from_layer or (i == n - 1 and not include_head):
                continue
            for m in block.modules():
                if isinstance(m, nn.Conv2d) and m.groups == 1 and m.weight.requires_grad:
                    self.modules.append(m)
        self.energy, self.max_pos = energy, max_pos
        self.cov: dict[nn.Module, torch.Tensor] = {}
        self.basis: dict[nn.Module, torch.Tensor] = {}

    @torch.no_grad()
    def fit(self, model, batches, forward_fn):
        hooks = []

        def hook(mod, inp, _out):
            x = inp[0].detach()
            b, c, h, w = x.shape
            x = x.permute(0, 2, 3, 1).reshape(-1, c)
            if x.shape[0] > self.max_pos:
                x = x[torch.randperm(x.shape[0], device=x.device)[: self.max_pos]]
            cov = x.T @ x
            self.cov[mod] = self.cov.get(mod, 0) + cov

        for m in self.modules:
            hooks.append(m.register_forward_hook(hook))
        for b in batches:
            forward_fn(model, b)
        for h in hooks:
            h.remove()
        for m, cov in self.cov.items():
            evals, evecs = torch.linalg.eigh(cov.float())
            evals, evecs = evals.flip(0).clamp_min(0), evecs.flip(1)
            cum = torch.cumsum(evals, 0) / evals.sum().clamp_min(1e-12)
            k = int((cum < self.energy).sum().item()) + 1
            k = min(k, evecs.shape[1] - 1)           # always leave at least one free direction
            self.basis[m] = evecs[:, :k].contiguous()
        self.cov.clear()
        return self

    @torch.no_grad()
    def project(self):
        for m, U in self.basis.items():
            g = m.weight.grad
            if g is None:
                continue
            gp = g.permute(0, 2, 3, 1)               # [out, kh, kw, in]
            gp = gp - (gp @ U) @ U.T
            m.weight.grad.copy_(gp.permute(0, 3, 1, 2))

    def summary(self) -> dict:
        return {"layers": len(self.basis),
                "mean_rank_frac": float(sum(U.shape[1] / U.shape[0] for U in self.basis.values()) / max(len(self.basis), 1))}
