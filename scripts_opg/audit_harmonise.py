"""Audit harmonise_opg.yaml against frozen classes.csv and verify opg_manifest.csv integrity (Step 3)."""
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image, ImageDraw
import yaml

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"

EXPECTED_CLASS_MAP_SHA256 = "c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af"
SITE_TO_TRACK = {"A": "TrackA", "B": "TrackB", "C": "TrackC", "D": "TrackD", "E": "TrackE", "F": "TrackF"}

# Authoritative HC01-HC05 ground-truth mapping from classes.csv CLS0037-CLS0041 definitions
EXPECTED_HARMONISE = {
    ("TrackA", 0): "HC05_Implant",
    ("TrackA", 1): None,
    ("TrackA", 2): None,
    ("TrackA", 3): None,
    ("TrackA", 4): "HC01_Caries",
    ("TrackA", 5): None,
    ("TrackA", 6): "HC03_Impacted",
    ("TrackA", 7): "HC02_Periapical",
    ("TrackA", 8): "HC04_ResidualRoot",
    ("TrackA", 9): None,
    ("TrackA", 10): None,
    ("TrackA", 11): None,
    ("TrackA", 12): None,
    ("TrackB", 0): "HC03_Impacted",
    ("TrackB", 1): "HC01_Caries",
    ("TrackB", 2): "HC02_Periapical",
    ("TrackB", 3): "HC01_Caries",
    ("TrackC", 0): "HC01_Caries",
    ("TrackC", 1): "HC02_Periapical",
    ("TrackC", 2): "HC03_Impacted",
    ("TrackC", 3): None,
    ("TrackC", 4): "HC04_ResidualRoot",
    ("TrackC", 5): None,
    ("TrackD", 0): "HC02_Periapical",
    ("TrackD", 1): "HC02_Periapical",
    ("TrackD", 2): "HC02_Periapical",
    ("TrackE", 0): None,
    ("TrackE", 1): None,
    ("TrackE", 2): "HC04_ResidualRoot",
    ("TrackE", 3): "HC01_Caries",
    ("TrackE", 4): "HC05_Implant",
    ("TrackE", 5): "HC03_Impacted",
    ("TrackF", 0): "HC01_Caries",
    ("TrackF", 1): "HC01_Caries",
}


def main() -> None:
    cls_csv = UNLEARN_ROOT / "03_Data_Custody" / "metadata" / "annotations" / "classes.csv"
    harm_yaml = UNLEARN_ROOT / "odunlearn" / "configs" / "harmonise_opg.yaml"
    manifest_csv = UNLEARN_ROOT / "03_Data_Custody" / "opg_manifest.csv"

    cls_sha = hashlib.sha256(cls_csv.read_bytes()).hexdigest()
    assert cls_sha == EXPECTED_CLASS_MAP_SHA256, f"classes.csv hash mismatch: {cls_sha}"

    cls_lookup = {}
    with open(cls_csv, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            ti = r["TrainingIndex"]
            if ":" in ti and ti.startswith("Track"):
                tr, idx = ti.split(":")
                cls_lookup[(tr, int(idx))] = {"ClassID": r["ClassID"], "Name": r["Name"]}

    assert len(cls_lookup) == 34, f"Expected 34 active track classes, got {len(cls_lookup)}"

    hcfg = yaml.safe_load(harm_yaml.read_text(encoding="utf-8"))
    shared_names = list(hcfg["classes"])
    shared_idx = {n: i for i, n in enumerate(shared_names)}

    index_checks = []
    site_maps: dict[str, dict[int, int]] = {}
    for site, spec in hcfg["sites"].items():
        tr = SITE_TO_TRACK[site]
        smap = {}
        for local_id, target in spec["map"].items():
            lid = int(local_id)
            assert (tr, lid) in cls_lookup, f"Unknown ({tr}, {lid}) in harmonise_opg.yaml"
            expected_target = EXPECTED_HARMONISE[(tr, lid)]
            assert target == expected_target, f"Mismatch on ({tr}, {lid}): got {target}, expected {expected_target}"
            if target is not None:
                smap[lid] = shared_idx[target]
            index_checks.append({
                "site": site,
                "track": tr,
                "local_index": lid,
                "class_id": cls_lookup[(tr, lid)]["ClassID"],
                "class_name": cls_lookup[(tr, lid)]["Name"],
                "harmonised_target": target,
                "status": "EXACT_MATCH",
            })
        site_maps[site] = smap

    assert len(index_checks) == 34, f"Expected 34 checked indices, got {len(index_checks)}"

    # Verify manifest integrity, 0 GroupID split straddling, and shared box counts
    group_splits: dict[str, set[str]] = defaultdict(set)
    split_counts: Counter[str] = Counter()
    site_split_counts: dict[str, Counter[str]] = defaultdict(Counter)
    shared_box_counts: Counter[str] = Counter()
    total_source_boxes = 0
    missing_images = 0
    invalid_boxes = 0
    qa_samples: dict[str, tuple[Path, Path]] = {}

    base = manifest_csv.parent
    with open(manifest_csv, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for r in rows:
        img_p = (base / r["image"]).resolve()
        lab_p = (base / r["label"]).resolve() if r["label"] else None
        site = r["site"]
        grp = r["group"]
        sp = r["split"]

        if not img_p.exists():
            missing_images += 1
        group_splits[grp].add(sp)
        split_counts[sp] += 1
        site_split_counts[site][sp] += 1

        if lab_p and lab_p.exists():
            lines = [ln.strip() for ln in lab_p.read_text(encoding="utf-8").splitlines() if ln.strip()]
            total_source_boxes += len(lines)
            if site not in qa_samples and lines:
                qa_samples[site] = (img_p, lab_p)
            for ln in lines:
                parts = ln.split()
                cid = int(parts[0])
                xc, yc, wn, hn = map(float, parts[1:5])
                if not (0.0 <= xc <= 1.0 and 0.0 <= yc <= 1.0 and 0.0 < wn <= 1.0 and 0.0 < hn <= 1.0):
                    invalid_boxes += 1
                if cid in site_maps[site]:
                    sname = shared_names[site_maps[site][cid]]
                    shared_box_counts[sname] += 1

    straddling = [g for g, sps in group_splits.items() if len(sps) > 1]
    assert len(rows) == 7457, f"Expected 7457 rows, got {len(rows)}"
    assert missing_images == 0, f"Missing images: {missing_images}"
    assert invalid_boxes == 0, f"Invalid boxes: {invalid_boxes}"
    assert len(straddling) == 0, f"Straddling groups found: {straddling}"
    assert total_source_boxes == 41103, f"Expected 41103 canonical boxes, got {total_source_boxes}"

    # Render 6-site off-Git QA visual sheet (1 sample per site A-F, verifying DS0006 autocrop & DS0003 clean)
    tiles = []
    for site in sorted(qa_samples):
        img_p, lab_p = qa_samples[site]
        im = Image.open(img_p).convert("RGB")
        w, h = im.size
        dr = ImageDraw.Draw(im)
        for ln in lab_p.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            cid, xc, yc, wn, hn = map(float, ln.split()[:5])
            x0, y0 = int((xc - wn / 2) * w), int((yc - hn / 2) * h)
            x1, y1 = int((xc + wn / 2) * w), int((yc + hn / 2) * h)
            col = (0, 255, 0) if int(cid) in site_maps[site] else (160, 160, 160)
            dr.rectangle([x0, y0, x1, y1], outline=col, width=max(2, w // 400))
        tile = im.resize((640, 320), Image.Resampling.BILINEAR)
        tdr = ImageDraw.Draw(tile)
        tdr.text((12, 12), f"Site {site}: {img_p.name} ({w}x{h})", fill=(255, 255, 0))
        tiles.append(tile)
    if len(tiles) == 6:
        grid = Image.new("RGB", (640 * 3, 320 * 2))
        for idx, t in enumerate(tiles):
            grid.paste(t, ((idx % 3) * 640, (idx // 3) * 320))
        grid.save(UNLEARN_ROOT / "data" / "qa_canonical_6site_overlays.jpg", quality=92)

    report = {
        "status": "PASS",
        "classes_csv_sha256": cls_sha,
        "harmonise_yaml_sha256": hashlib.sha256(harm_yaml.read_bytes()).hexdigest(),
        "verified_class_indices": f"{len(index_checks)}/34",
        "total_canonical_images": len(rows),
        "unique_group_ids": len(group_splits),
        "cross_split_group_leaks": len(straddling),
        "missing_images": missing_images,
        "invalid_boxes": invalid_boxes,
        "total_source_track_boxes": total_source_boxes,
        "total_harmonised_hc01_hc05_boxes": sum(shared_box_counts.values()),
        "partition_counts": dict(split_counts),
        "site_partition_counts": {s: dict(c) for s, c in site_split_counts.items()},
        "harmonised_class_box_counts": dict(shared_box_counts),
        "index_audit_table": index_checks,
    }
    out_json = UNLEARN_ROOT / "03_Data_Custody" / "harmonise_audit.json"
    out_json.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "index_audit_table"}, indent=2))


if __name__ == "__main__":
    main()
