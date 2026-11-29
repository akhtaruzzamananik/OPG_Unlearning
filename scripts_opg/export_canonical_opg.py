"""Export strictly the 7,457 canonical deduplicated OPGs and labels for odunlearn (Step 3).

Reads Phase 1 raw images strictly read-only (zero modifications to e:\\Thesis Phase 1),
applies DS0003 EXIF/corner-watermark sanitization and DS0006 box-safe black-border autocrop
using verified Phase 1 TransformLedger bounds, and emits:
  - E:\\OPG_Unlearning\\data\\canonical_opg\\<Site>\\{images,labels}\\
  - E:\\OPG_Unlearning\\03_Data_Custody\\opg_manifest.csv
  - E:\\OPG_Unlearning\\odunlearn\\data\\opg_manifest.csv (out-of-the-box path for study_opg.yaml)
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import shutil
from pathlib import Path

import numpy as np
from PIL import Image

PHASE1_ROOT = Path(os.environ.get("OPG_PHASE1_ROOT", r"e:\Thesis Phase 1"))
UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"

SITE_SPEC = [
    ("A", "DS0001", "SPLIT0001", "REL0001", "ANNB0001_TrackA"),
    ("B", "DS0002", "SPLIT0002", "REL0002", "ANNB0002_TrackB"),
    ("C", "DS0003", "SPLIT0003", "REL0003", "ANNB0003_TrackC"),
    ("D", "DS0004", "SPLIT0004", "REL0004", "ANNB0004_TrackD"),
    ("E", "DS0005", "SPLIT0005", "REL0005", "ANNB0005_TrackE"),
    ("F", "DS0006", "SPLIT0006", "REL0006", "ANNB0006_TrackF"),
]

SPLIT_MAP = {"train": "train", "val": "val", "test": "test", "external_test": "external"}


def mask_corner_logo_safe(rgb: np.ndarray, boxes_xyxy: list[tuple[float, float, float, float]]) -> tuple[np.ndarray, bool]:
    h, w = rgb.shape[:2]
    mw, mh = int(round(w * 0.14)), int(round(h * 0.10))
    mx0, my0, mx1, my1 = w - mw, h - mh, w, h
    for bx0, by0, bx1, by1 in boxes_xyxy:
        if max(mx0, bx0) < min(mx1, bx1) and max(my0, by0) < min(my1, by1):
            return rgb, False
    out = rgb.copy()
    out[my0:my1, mx0:mx1] = 0
    return out, True


def parse_yolo_txt(path: Path) -> list[tuple[int, float, float, float, float]]:
    if not path.exists():
        return []
    out = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        parts = ln.strip().split()
        if len(parts) >= 5:
            out.append((int(parts[0]), float(parts[1]), float(parts[2]), float(parts[3]), float(parts[4])))
    return out


def yolo_to_xyxy(xc: float, yc: float, wn: float, hn: float, w: int, h: int) -> tuple[float, float, float, float]:
    bw, bh = wn * w, hn * h
    cx, cy = xc * w, yc * h
    return (cx - bw / 2.0, cy - bh / 2.0, cx + bw / 2.0, cy + bh / 2.0)


def xyxy_to_yolo(x0: float, y0: float, x1: float, y1: float, w: int, h: int) -> tuple[float, float, float, float]:
    x0 = max(0.0, min(float(w), x0))
    y0 = max(0.0, min(float(h), y0))
    x1 = max(0.0, min(float(w), x1))
    y1 = max(0.0, min(float(h), y1))
    bw, bh = x1 - x0, y1 - y0
    if bw <= 1e-3 or bh <= 1e-3:
        raise ValueError(f"Degenerate box after crop rescaling: {(x0, y0, x1, y1)} in {(w, h)}")
    return ((x0 + x1) / (2.0 * w), (y0 + y1) / (2.0 * h), bw / w, bh / h)


def load_csv_by_key(path: Path, key: str) -> dict[str, dict[str, str]]:
    with open(path, encoding="utf-8") as f:
        return {r[key]: r for r in csv.DictReader(f)}


def decode_raw_rgb(raw_path: Path, expected_w: int, expected_h: int) -> np.ndarray:
    with Image.open(raw_path) as im:
        arr = np.array(im)
    if arr.ndim == 2:
        rgb = np.stack([arr, arr, arr], axis=-1)
    elif arr.shape[2] == 3:
        rgb = arr.copy()
    elif arr.shape[2] == 4:
        rgb = arr[:, :, :3].copy()
    else:
        raise ValueError(f"Unsupported channels {arr.shape} in {raw_path}")
    if rgb.shape[1] != expected_w or rgb.shape[0] != expected_h:
        raise ValueError(f"Dimension mismatch on {raw_path}: got {rgb.shape[1]}x{rgb.shape[0]}, expected {expected_w}x{expected_h}")
    return rgb


def save_rgb(rgb: np.ndarray, dst_path: Path) -> None:
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    im = Image.fromarray(rgb, mode="RGB")
    if dst_path.suffix.lower() in (".jpg", ".jpeg"):
        im.save(dst_path, format="JPEG", quality=95, subsampling=0)
    else:
        im.save(dst_path, format="PNG")


def main() -> None:
    out_data_root = UNLEARN_ROOT / "data" / "canonical_opg"
    custody_manifest = UNLEARN_ROOT / "03_Data_Custody" / "opg_manifest.csv"
    odunlearn_manifest = UNLEARN_ROOT / "odunlearn" / "data" / "opg_manifest.csv"

    rows_custody: list[dict[str, str]] = []
    rows_odunlearn: list[dict[str, str]] = []
    total_boxes = 0
    rgba_converted = 0
    ds0003_masked = 0
    ds0006_cropped = 0
    reviewed_empty = 0

    for site, dsid, split_id, rel_id, annb_dir in SITE_SPEC:
        split_csv = UNLEARN_ROOT / "03_Data_Custody" / "splits" / split_id / "manifest.csv"
        img_meta = load_csv_by_key(UNLEARN_ROOT / "03_Data_Custody" / "metadata" / "manifests" / f"{dsid}_images.csv", "ImageID")
        linkage = load_csv_by_key(PHASE1_ROOT / "03_Datasets" / "manifests" / f"{dsid}_restricted_linkage.csv", "ImageID")
        ledger_map = load_csv_by_key(
            UNLEARN_ROOT / "03_Data_Custody" / "metadata" / "preprocessing_ledgers" / rel_id / "transform_ledger.csv",
            "ImageID",
        )
        ann_labels_dir = UNLEARN_ROOT / "03_Data_Custody" / "metadata" / "annotations" / "exports" / annb_dir / "labels"

        site_img_dir = out_data_root / site / "images"
        site_lab_dir = out_data_root / site / "labels"
        site_img_dir.mkdir(parents=True, exist_ok=True)
        site_lab_dir.mkdir(parents=True, exist_ok=True)

        site_count = 0
        with open(split_csv, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["MemberRole"] != "active_canonical":
                    continue
                iid = r["ImageID"]
                part = SPLIT_MAP[r["Partition"]]
                grp = r["GroupID"]
                meta = img_meta[iid]
                lk = linkage[iid]
                led = ledger_map[iid]

                raw_path = PHASE1_ROOT / "03_Datasets" / "raw" / dsid / "extracted" / lk["original_relpath"]
                if not raw_path.exists():
                    raise FileNotFoundError(f"Missing raw file for {iid}: {raw_path}")

                # Verify SHA-256 against split manifest
                raw_bytes = raw_path.read_bytes()
                if hashlib.sha256(raw_bytes).hexdigest() != r["SHA256"]:
                    raise ValueError(f"SHA-256 mismatch for {iid}")

                src_w, src_h = int(led["src_width"]), int(led["src_height"])
                cx0, cy0, cw, ch = int(led["crop_x0"]), int(led["crop_y0"]), int(led["crop_width"]), int(led["crop_height"])
                channels = int(meta["channels"])
                ext = meta["file_ext"].lower()

                src_lab_path = ann_labels_dir / f"{iid}.txt"
                boxes_yolo = parse_yolo_txt(src_lab_path)
                expected_boxes = int(r["ValidBoxCount"])
                if len(boxes_yolo) != expected_boxes:
                    raise ValueError(f"Box count mismatch for {iid}: got {len(boxes_yolo)}, expected {expected_boxes}")

                if site == "F":
                    # DS0006: deterministic box-safe black-border autocrop + exact box rescaling
                    rgb = decode_raw_rgb(raw_path, src_w, src_h)
                    cropped = rgb[cy0 : cy0 + ch, cx0 : cx0 + cw]
                    dst_img = site_img_dir / f"{iid}.png"
                    save_rgb(cropped, dst_img)
                    new_lines = []
                    for cid, xc, yc, wn, hn in boxes_yolo:
                        x0, y0, x1, y1 = yolo_to_xyxy(xc, yc, wn, hn, src_w, src_h)
                        nxc, nyc, nwn, nhn = xyxy_to_yolo(x0 - cx0, y0 - cy0, x1 - cx0, y1 - cy0, cw, ch)
                        new_lines.append(f"{cid} {nxc:.6f} {nyc:.6f} {nwn:.6f} {nhn:.6f}")
                    ds0006_cropped += 1
                elif site == "C":
                    # DS0003: strip EXIF/XMP + box-safe corner watermark mask
                    rgb = decode_raw_rgb(raw_path, src_w, src_h)
                    raw_xyxy = [yolo_to_xyxy(xc, yc, wn, hn, src_w, src_h) for _, xc, yc, wn, hn in boxes_yolo]
                    rgb_clean, masked = mask_corner_logo_safe(rgb, raw_xyxy)
                    if masked:
                        ds0003_masked += 1
                    dst_img = site_img_dir / f"{iid}.jpg"
                    save_rgb(rgb_clean, dst_img)
                    new_lines = [f"{cid} {xc:.6f} {yc:.6f} {wn:.6f} {hn:.6f}" for cid, xc, yc, wn, hn in boxes_yolo]
                elif channels == 4:
                    # Drop RGBA alpha channel cleanly
                    rgb = decode_raw_rgb(raw_path, src_w, src_h)
                    dst_img = site_img_dir / f"{iid}.png"
                    save_rgb(rgb, dst_img)
                    new_lines = [f"{cid} {xc:.6f} {yc:.6f} {wn:.6f} {hn:.6f}" for cid, xc, yc, wn, hn in boxes_yolo]
                    rgba_converted += 1
                else:
                    # Bit-identical copy of verified clean original RGB/grayscale radiograph
                    dst_img = site_img_dir / f"{iid}{ext}"
                    if not dst_img.exists():
                        shutil.copy2(raw_path, dst_img)
                    new_lines = [f"{cid} {xc:.6f} {yc:.6f} {wn:.6f} {hn:.6f}" for cid, xc, yc, wn, hn in boxes_yolo]

                dst_lab = site_lab_dir / f"{iid}.txt"
                dst_lab.write_text("\n".join(new_lines) + ("\n" if new_lines else ""), encoding="utf-8")
                if not new_lines:
                    reviewed_empty += 1

                total_boxes += len(new_lines)
                site_count += 1

                rel_from_custody_img = os.path.relpath(dst_img, custody_manifest.parent).replace("\\", "/")
                rel_from_custody_lab = os.path.relpath(dst_lab, custody_manifest.parent).replace("\\", "/") if new_lines else ""
                rows_custody.append({
                    "image": rel_from_custody_img,
                    "label": rel_from_custody_lab,
                    "site": site,
                    "group": grp,
                    "split": part,
                })

                rel_from_od_img = os.path.relpath(dst_img, odunlearn_manifest.parent).replace("\\", "/")
                rel_from_od_lab = os.path.relpath(dst_lab, odunlearn_manifest.parent).replace("\\", "/") if new_lines else ""
                rows_odunlearn.append({
                    "image": rel_from_od_img,
                    "label": rel_from_od_lab,
                    "site": site,
                    "group": grp,
                    "split": part,
                })

        print(f"Site {site} ({dsid}): exported {site_count} canonical OPGs", flush=True)

    for out_csv, rows in [(custody_manifest, rows_custody), (odunlearn_manifest, rows_odunlearn)]:
        out_csv.parent.mkdir(parents=True, exist_ok=True)
        with open(out_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["image", "label", "site", "group", "split"])
            w.writeheader()
            w.writerows(rows)

    summary = {
        "total_canonical_images": len(rows_custody),
        "total_canonical_boxes": total_boxes,
        "reviewed_empty_images": reviewed_empty,
        "rgba_to_rgb_converted": rgba_converted,
        "ds0003_corner_masked": ds0003_masked,
        "ds0006_autocropped": ds0006_cropped,
    }
    (UNLEARN_ROOT / "03_Data_Custody" / "export_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("EXPORT SUMMARY:", json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
