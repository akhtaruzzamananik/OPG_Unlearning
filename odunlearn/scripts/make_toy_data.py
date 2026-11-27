"""Synthetic multi-site 'panoramic-like' data for smoke-testing the pipeline (no real data needed).

Three sites differ in (i) acquisition style, (ii) local label scheme, and (iii) which shared
classes they annotate (objects of unannotated classes are still drawn, as in real cohorts).
Site B also carries a site-specific artefact (corner marker) that a detector can memorise.
"""
from __future__ import annotations

import argparse
import csv
import math
import random
from pathlib import Path

import cv2
import numpy as np

# shared object kinds drawn in every image
KINDS = ["caries", "periapical", "impacted", "root", "implant", "filling"]
SITES = {
    # local class id order per site; kinds absent here are drawn but not labelled
    "A": {"labels": ["implant", "caries", "periapical", "impacted", "root", "filling"], "style": "crisp"},
    "B": {"labels": ["impacted", "caries", "periapical"], "style": "soft"},
    "C": {"labels": ["caries", "implant", "root"], "style": "noisy"},
}


def draw_image(rng: random.Random, size: int, style: str):
    H = W = size
    img = np.full((H, W), 70, np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    img += 30 * np.exp(-(((xx - W / 2) / (W / 2.2)) ** 2 + ((yy - H * 0.55) / (H / 2.5)) ** 2))
    boxes = []
    n_teeth = 10
    for t in range(n_teeth):
        ang = math.pi * (0.15 + 0.7 * t / (n_teeth - 1))
        cx = int(W / 2 - math.cos(ang) * W * 0.38)
        cy = int(H * 0.30 + math.sin(ang) * H * 0.18)
        tw, th = int(W * 0.05), int(H * 0.16)
        cv2.rectangle(img, (cx - tw // 2, cy - th // 2), (cx + tw // 2, cy + th // 2), 165, -1)
        r = rng.random()
        if r < 0.22:      # caries: dark spot on crown
            s = max(3, tw // 3)
            x0, y0 = cx - s // 2 + rng.randint(-2, 2), cy - th // 2 + 2
            cv2.ellipse(img, (x0 + s // 2, y0 + s // 2), (s // 2 + 1, s // 2), 0, 0, 360, 85, -1)
            boxes.append(("caries", x0 - 1, y0 - 1, x0 + s + 1, y0 + s + 1))
        elif r < 0.36:    # periapical: dark round lesion under root
            rr = max(4, tw // 2 + 1)
            c = (cx, cy + th // 2 + rr)
            cv2.circle(img, c, rr, 50, -1)
            boxes.append(("periapical", c[0] - rr, c[1] - rr, c[0] + rr, c[1] + rr))
        elif r < 0.46:    # implant: very bright striped fixture replacing the tooth
            cv2.rectangle(img, (cx - tw // 2, cy - th // 2), (cx + tw // 2, cy + th // 2), 70, -1)
            iw, ih = max(3, tw // 2), int(th * 0.8)
            x0, y0 = cx - iw // 2, cy - ih // 2
            cv2.rectangle(img, (x0, y0), (x0 + iw, y0 + ih), 245, -1)
            for k in range(y0, y0 + ih, 4):
                cv2.line(img, (x0, k), (x0 + iw, k), 200, 1)
            boxes.append(("implant", x0, y0, x0 + iw, y0 + ih))
        elif r < 0.56:    # residual root: short fragment, crown missing
            cv2.rectangle(img, (cx - tw // 2, cy - th // 2), (cx + tw // 2, cy + th // 2), 70, -1)
            rw, rh = max(3, tw // 2), th // 3
            x0, y0 = cx - rw // 2, cy + th // 6
            cv2.rectangle(img, (x0, y0), (x0 + rw, y0 + rh), 180, -1)
            boxes.append(("root", x0, y0, x0 + rw, y0 + rh))
        elif r < 0.66:    # filling (only site A labels it; mapped to nothing in shared space)
            s = max(3, tw // 2)
            x0, y0 = cx - s // 2, cy - th // 2 + 3
            cv2.rectangle(img, (x0, y0), (x0 + s, y0 + s), 235, -1)
            boxes.append(("filling", x0, y0, x0 + s, y0 + s))
    for side in (0, 1):   # impacted third molars at the arch ends
        if rng.random() < 0.5:
            cx = int(W * (0.12 if side == 0 else 0.88))
            cy = int(H * 0.62)
            w, h = int(W * 0.07), int(H * 0.11)
            ang = rng.choice([-35, 35])
            rect = ((cx, cy), (w, h), ang)
            pts = cv2.boxPoints(rect).astype(np.int32)
            cv2.fillPoly(img, [pts], 175)
            x0, y0 = pts.min(0)
            x1, y1 = pts.max(0)
            boxes.append(("impacted", int(x0), int(y0), int(x1), int(y1)))
    # acquisition style
    if style == "crisp":
        img = (img - 60) * 1.25 + 60
    elif style == "soft":
        img = cv2.GaussianBlur(img, (0, 0), 1.6)
        img = 255 * (np.clip(img, 0, 255) / 255) ** 1.3 * 0.85 + 20
        cv2.rectangle(img, (4, 4), (26, 14), 250, -1)            # site-specific artefact
    elif style == "noisy":
        img = 255 * (np.clip(img, 0, 255) / 255) ** 0.75
        img += np.random.default_rng(rng.randint(0, 10**9)).normal(0, 14, img.shape)
        img *= 1 - 0.35 * (((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 2
    img = np.clip(img, 0, 255).astype(np.uint8)
    return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR), boxes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="toy_data")
    ap.add_argument("--size", type=int, default=256)
    ap.add_argument("--n", type=str, default="50,12,16", help="train,val,test per site")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    out = Path(a.out).resolve()
    ntr, nva, nte = map(int, a.n.split(","))
    rng = random.Random(a.seed)
    rows = []
    for site, spec in SITES.items():
        local = {k: i for i, k in enumerate(spec["labels"])}
        for split, n in (("train", ntr), ("val", nva), ("test", nte)):
            idir, ldir = out / site / "images" / split, out / site / "labels" / split
            idir.mkdir(parents=True, exist_ok=True)
            ldir.mkdir(parents=True, exist_ok=True)
            for k in range(n):
                img, boxes = draw_image(rng, a.size, spec["style"])
                stem = f"{site}_{split}_{k:04d}"
                cv2.imwrite(str(idir / f"{stem}.png"), img)
                lines = []
                for kind, x0, y0, x1, y1 in boxes:
                    if kind not in local:
                        continue
                    cx, cy = (x0 + x1) / 2 / a.size, (y0 + y1) / 2 / a.size
                    w, h = (x1 - x0) / a.size, (y1 - y0) / a.size
                    lines.append(f"{local[kind]} {cx:.6f} {cy:.6f} {w:.6f} {h:.6f}")
                (ldir / f"{stem}.txt").write_text("\n".join(lines) + ("\n" if lines else ""))
                rows.append({"image": str(idir / f"{stem}.png"), "label": str(ldir / f"{stem}.txt"),
                             "site": site, "group": f"{site}-{split}-{k // 1}", "split": split})
    with open(out / "manifest.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["image", "label", "site", "group", "split"])
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} images to {out}")


if __name__ == "__main__":
    main()
