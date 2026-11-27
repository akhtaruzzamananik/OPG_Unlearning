"""Version-tolerant access to YOLO dense head outputs and region masks on the anchor grid."""
from __future__ import annotations

import torch
import torch.nn.functional as F
from ultralytics.utils.tal import make_anchors


def detect_module(model):
    return model.model[-1]


def raw_outputs(model, img: torch.Tensor):
    """Return (scores_logits [B,A,nc], dist_logits [B,A,4*reg_max], feats, anchors [A,2], strides [A,1]).

    Handles Ultralytics 8.4 (dict head outputs, optional one2many/one2one) and 8.3
    (list of [B, no, H, W] maps). Works in train or eval mode.
    """
    m = detect_module(model)
    out = model(img)
    if isinstance(out, tuple):  # eval mode: (decoded, raw)
        out = out[1]
    if isinstance(out, dict):
        if "one2many" in out:
            out = out["one2many"]
        boxes, scores, feats = out["boxes"], out["scores"], out["feats"]
        scores = scores.permute(0, 2, 1)
        boxes = boxes.permute(0, 2, 1)
    else:  # 8.3: list of feature maps
        feats = out
        no = m.nc + m.reg_max * 4
        cat = torch.cat([xi.view(feats[0].shape[0], no, -1) for xi in feats], 2)
        boxes, scores = cat.split((m.reg_max * 4, m.nc), 1)
        scores, boxes = scores.permute(0, 2, 1), boxes.permute(0, 2, 1)
    anchors, strides = make_anchors(feats, m.stride, 0.5)
    return scores, boxes, feats, anchors, strides


def gt_per_image(batch: dict, bsz: int, imgsz_hw: tuple[int, int], device):
    """List of (cls [n], xyxy pixels [n,4]) per image from an Ultralytics batch."""
    h, w = imgsz_hw
    scale = torch.tensor([w, h, w, h], device=device, dtype=torch.float32)
    bi = batch["batch_idx"].to(device).long()
    cls = batch["cls"].to(device).view(-1).long()
    xywh = batch["bboxes"].to(device).float() * scale
    xyxy = torch.cat([xywh[:, :2] - xywh[:, 2:] / 2, xywh[:, :2] + xywh[:, 2:] / 2], 1)
    return [(cls[bi == i], xyxy[bi == i]) for i in range(bsz)]


def points_in_boxes(points: torch.Tensor, boxes: torch.Tensor, shrink: float = 0.0) -> torch.Tensor:
    """[A] bool: anchor point (pixels) lies inside any box. `shrink` keeps only the central fraction."""
    if boxes.numel() == 0:
        return torch.zeros(points.shape[0], dtype=torch.bool, device=points.device)
    b = boxes
    if shrink > 0:
        c = (b[:, :2] + b[:, 2:]) / 2
        half = (b[:, 2:] - b[:, :2]) / 2 * (1 - shrink)
        b = torch.cat([c - half, c + half], 1)
    x, y = points[:, 0:1], points[:, 1:2]
    inside = (x >= b[:, 0]) & (x <= b[:, 2]) & (y >= b[:, 1]) & (y <= b[:, 3])
    return inside.any(1)


def region_masks(anchors_px: torch.Tensor, gts: list, forget_class: int | None, overlap: str = "retain"):
    """Per image masks over anchors: forget-object, retain-object, background. Each [B, A] bool.

    overlap: how to treat points inside both a forget and a retain box ('retain' keeps the teacher
    behaviour there, 'forget' pushes it to background, 'ignore' drops them from all losses).
    """
    F_, R_, B_ = [], [], []
    for cls, boxes in gts:
        if forget_class is None:
            f = torch.zeros(anchors_px.shape[0], dtype=torch.bool, device=anchors_px.device)
            r = points_in_boxes(anchors_px, boxes)
        else:
            f = points_in_boxes(anchors_px, boxes[cls == forget_class])
            r = points_in_boxes(anchors_px, boxes[cls != forget_class])
        both = f & r
        if overlap == "retain":
            f = f & ~both
        elif overlap == "forget":
            r = r & ~both
        else:
            f, r = f & ~both, r & ~both
        bg = ~(f | r | both) if overlap == "ignore" else ~(f | r)
        F_.append(f), R_.append(r), B_.append(bg)
    return torch.stack(F_), torch.stack(R_), torch.stack(B_)


def bce_soft(logits: torch.Tensor, target_prob: torch.Tensor) -> torch.Tensor:
    return F.binary_cross_entropy_with_logits(logits, target_prob, reduction="none")


def dfl_kl(student_dist: torch.Tensor, teacher_dist: torch.Tensor, reg_max: int, T: float = 1.0) -> torch.Tensor:
    """KL(teacher || student) over the 4 side distributions; returns [B, A]."""
    b, a, _ = student_dist.shape
    s = F.log_softmax(student_dist.view(b, a, 4, reg_max) / T, -1)
    t = F.softmax(teacher_dist.view(b, a, 4, reg_max) / T, -1)
    return (t * (torch.log(t.clamp_min(1e-8)) - s)).sum(-1).mean(-1) * T * T


def decode_boxes(dist_logits: torch.Tensor, anchors: torch.Tensor, strides: torch.Tensor, reg_max: int) -> torch.Tensor:
    """Pixel xyxy boxes [B, A, 4] from DFL logits (expectation over bins)."""
    b, a, _ = dist_logits.shape
    proj = torch.arange(reg_max, device=dist_logits.device, dtype=dist_logits.dtype)
    ltrb = dist_logits.view(b, a, 4, reg_max).softmax(-1).matmul(proj)          # grid units
    lt, rb = ltrb[..., :2], ltrb[..., 2:]
    return torch.cat([anchors - lt, anchors + rb], -1) * strides


def voting_mask(pred_boxes: torch.Tensor, anchors_px: torch.Tensor, gts: list, cls_id: int,
                iou_thr: float = 0.3) -> torch.Tensor:
    """[B, A] anchors that 'vote' for a GT object of cls_id: centre inside the box, or the
    anchor's own predicted box overlaps it at IoU >= iou_thr. In dense detectors many anchors
    outside a small box still predict it, so a purely geometric region misses them."""
    from ultralytics.utils.metrics import box_iou
    out = []
    for i, (cls, boxes) in enumerate(gts):
        fb = boxes[cls == cls_id]
        if fb.numel() == 0:
            out.append(torch.zeros(anchors_px.shape[0], dtype=torch.bool, device=anchors_px.device))
            continue
        inside = points_in_boxes(anchors_px, fb)
        iou = box_iou(pred_boxes[i], fb).max(1).values
        out.append(inside | (iou >= iou_thr))
    return torch.stack(out)
