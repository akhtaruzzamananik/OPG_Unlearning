"""Thin wrappers around Ultralytics datasets so every stage sees identical letterboxed inputs."""
from __future__ import annotations

import itertools

import torch
from ultralytics.cfg import get_cfg
from ultralytics.data import build_dataloader, build_yolo_dataset
from ultralytics.utils import DEFAULT_CFG
from ultralytics.utils import IterableSimpleNamespace


def data_dict(names: list[str]) -> dict:
    return {"names": {i: n for i, n in enumerate(names)}, "nc": len(names), "channels": 3}


def make_loader(img_list_txt: str, names: list[str], imgsz: int, batch: int, shuffle: bool,
                workers: int = 2, augment: bool = False):
    cfg = get_cfg(DEFAULT_CFG, {"imgsz": imgsz, "cache": False, "rect": False, "single_cls": False,
                                "fraction": 1.0, "mosaic": 0.0, "mixup": 0.0, "copy_paste": 0.0,
                                "hsv_h": 0.0, "hsv_s": 0.0, "hsv_v": 0.2, "degrees": 0.0, "translate": 0.05,
                                "scale": 0.1, "fliplr": 0.5, "flipud": 0.0, "erasing": 0.0, "auto_augment": None})
    ds = build_yolo_dataset(cfg, img_list_txt, batch, data_dict(names), mode="train" if augment else "val",
                            rect=False, stride=32)
    return build_dataloader(ds, batch, workers, shuffle=shuffle, rank=-1)


def forever(loader):
    while True:
        for b in loader:
            yield b


def to_device(batch: dict, device) -> dict:
    b = dict(batch)
    b["img"] = batch["img"].to(device).float() / 255.0
    for k in ("cls", "bboxes", "batch_idx"):
        b[k] = batch[k].to(device)
    return b


def hflip(batch: dict, p: float = 0.5, gen: torch.Generator | None = None) -> dict:
    """Horizontal flip applied identically to images and boxes (geometry-consistent for teacher and student)."""
    if torch.rand(1, generator=gen).item() >= p:
        return batch
    b = dict(batch)
    b["img"] = batch["img"].flip(-1)
    bb = batch["bboxes"].clone()
    bb[:, 0] = 1.0 - bb[:, 0]
    b["bboxes"] = bb
    return b


def ensure_args(model):
    """Loss classes need attribute-style hyperparameters (box, cls, dfl gains)."""
    a = getattr(model, "args", None)
    if isinstance(a, dict) or a is None:
        base = dict(vars(get_cfg(DEFAULT_CFG)))
        base.update(a or {})
        model.args = IterableSimpleNamespace(**base)
    return model
