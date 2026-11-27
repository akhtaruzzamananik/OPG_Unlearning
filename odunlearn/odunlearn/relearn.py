"""Relearning durability: fine-tune on the forget data and track how fast the forgotten
behaviour returns. Always compared with the gold model under the identical protocol, because
even never-trained classes are learnt quickly (Lethe, 2026)."""
from __future__ import annotations

import copy

import torch

from .loaders import ensure_args, hflip, to_device
from .unlearn.methods import forget_relevant, set_bn_eval, task_loss


def relearn_curve(model, forget_loader, eval_fn, kind: str, forget_class, epochs: int = 3, lr: float = 1e-4,
                  device="cpu", seed: int = 0) -> list[float]:
    m = ensure_args(copy.deepcopy(model)).to(device)

    class _C:  # minimal ctx for forget_relevant
        pass
    c = _C()
    c.kind, c.forget_class = kind, forget_class
    opt = torch.optim.AdamW(m.parameters(), lr=lr, weight_decay=0.0)
    gen = torch.Generator().manual_seed(seed)
    curve = [eval_fn(m.eval())]
    for _ in range(epochs):
        m.train()
        set_bn_eval(m)
        for batch in forget_loader:
            b = forget_relevant(hflip(to_device(batch, device), gen=gen), c)
            opt.zero_grad(set_to_none=True)
            loss = task_loss(m, b)
            loss.backward()
            opt.step()
        curve.append(eval_fn(m.eval()))
    return curve
