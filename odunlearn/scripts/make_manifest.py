"""Build the study manifest from the per-cohort Ultralytics releases used in the thesis.

Example (paths are wherever the prepared releases live, e.g. a Kaggle dataset):
  python scripts/make_manifest.py --out data/opg_manifest.csv \
      --site A=/data/REL0001/dataset.yaml --site B=/data/REL0002/dataset.yaml ... \
      --groups A=/data/REL0001/groups.csv

dataset.yaml must define `path` and split keys (train/val/test, optional external_test) pointing
to image directories or .txt lists. Labels follow the images/->labels/ convention.
groups.csv (optional, per site): columns `image` (file name or stem) and `group` (the thesis
GroupID). Without it each image is its own group, which is only safe if the release is already
deduplicated (the thesis releases are: SPLIT000x enforce 0 cross-split leaks).
"""
import argparse
import csv
import os
from pathlib import Path

import yaml

IMG = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}
SPLIT_KEYS = {"train": "train", "val": "val", "test": "test", "external_test": "external", "external": "external"}


def list_images(root: Path, spec: str) -> list[Path]:
    p = (root / spec) if not os.path.isabs(spec) else Path(spec)
    if p.suffix == ".txt":
        out = []
        for line in p.read_text().splitlines():
            line = line.strip()
            if line:
                q = Path(line)
                out.append(q if q.is_absolute() else (p.parent / q).resolve())
        return out
    return sorted(x for x in p.rglob("*") if x.suffix.lower() in IMG)


def label_for(img: Path) -> Path:
    s = str(img).replace(f"{os.sep}images{os.sep}", f"{os.sep}labels{os.sep}")
    return Path(os.path.splitext(s)[0] + ".txt")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", action="append", required=True, help="SITE=/path/dataset.yaml")
    ap.add_argument("--groups", action="append", default=[], help="SITE=/path/groups.csv")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    groups = {}
    for g in a.groups:
        site, path = g.split("=", 1)
        with open(path) as f:
            groups[site] = {Path(r["image"]).stem: r["group"] for r in csv.DictReader(f)}
    rows, missing = [], 0
    for s in a.site:
        site, path = s.split("=", 1)
        y = yaml.safe_load(Path(path).read_text())
        root = Path(y.get("path", Path(path).parent))
        if not root.is_absolute():
            root = (Path(path).parent / root).resolve()
        for key, split in SPLIT_KEYS.items():
            if key not in y or y[key] is None:
                continue
            for img in list_images(root, y[key]):
                lab = label_for(img)
                missing += not lab.exists()
                rows.append({"image": str(img), "label": str(lab) if lab.exists() else "", "site": site,
                             "group": groups.get(site, {}).get(img.stem, f"{site}:{img.stem}"), "split": split})
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["image", "label", "site", "group", "split"])
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} images, {missing} without label files (treated as reviewed-empty) -> {a.out}")


if __name__ == "__main__":
    main()
