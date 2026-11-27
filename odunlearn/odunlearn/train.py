"""Original-model and gold (retrain-from-scratch) training with partial-label masking."""
from __future__ import annotations

import json
import time
from pathlib import Path

import torch
from ultralytics.models.yolo.detect import DetectionTrainer
from ultralytics.nn.tasks import DetectionModel, load_checkpoint
from ultralytics.utils import RANK

from .masking import REGISTRY, MaskedDetectionModel, to_plain


class MaskedTrainer(DetectionTrainer):
    def get_model(self, cfg=None, weights=None, verbose=True):
        model = MaskedDetectionModel(cfg, nc=self.data["nc"], ch=self.data["channels"], verbose=verbose and RANK == -1)
        if weights:
            model.load(weights)
        return model


def train_detector(data_yaml: str, out_dir: str | Path, weights: str, hp: dict, seed: int,
                   site_of: dict, site_classes: dict, nc: int, global_ignore: list[int] | None = None) -> dict:
    """Train a detector and write `<out_dir>/model.pt` (stock DetectionModel checkpoint).

    hp keys follow Ultralytics names (epochs, imgsz, batch, patience, lr0, workers, device, ...).
    """
    out_dir = Path(out_dir)
    final = out_dir / "model.pt"
    if final.exists():
        return json.loads((out_dir / "train_info.json").read_text())
    REGISTRY.configure(site_of, site_classes, nc, global_ignore)
    overrides = dict(model=weights, data=data_yaml, project=str(out_dir.parent), name=out_dir.name,
                     exist_ok=True, seed=seed, deterministic=True, plots=False, verbose=False, amp=False)
    overrides.update(hp)
    t0 = time.time()
    trainer = MaskedTrainer(overrides=overrides)
    trainer.train()
    secs = time.time() - t0
    best = Path(trainer.best if Path(trainer.best).exists() else trainer.last)
    ckpt = torch.load(best, map_location="cpu", weights_only=False)
    ckpt["ema"] = to_plain(ckpt["ema"])
    torch.save(ckpt, final)
    info = {"weights": str(final), "seconds": secs, "best_epoch": int(ckpt.get("epoch", -1)),
            "seed": seed, "data": data_yaml}
    (out_dir / "train_info.json").write_text(json.dumps(info, indent=1))
    REGISTRY.configure({}, {}, 0)
    return info


def load_detector(path: str | Path, device="cpu") -> DetectionModel:
    model, _ = load_checkpoint(str(path), device=device, fuse=False)
    model = to_plain(model).float().to(device)
    for p in model.parameters():
        p.requires_grad_(True)
    return model


def save_detector(model: DetectionModel, path: str | Path, extra: dict | None = None) -> None:
    from copy import deepcopy
    m = to_plain(deepcopy(model)).half()
    if hasattr(m, "criterion"):
        m.criterion = None
    ckpt = {"epoch": -1, "best_fitness": None, "model": None, "ema": m, "updates": 0,
            "train_args": dict(vars(m.args)) if hasattr(m, "args") and not isinstance(m.args, dict) else getattr(m, "args", {})}
    if extra:
        ckpt.update(extra)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    torch.save(ckpt, path)
