"""Build single portable Kaggle dataset bundle (odunlearn_opg_canonical_7457.zip) with SHA-256 receipt (Step 5).

Layout inside zip:
  opg_manifest.csv          # relative paths: canonical_opg/<Site>/images/... (works at any /kaggle/input/<slug>/ mount!)
  harmonise_opg.yaml
  canonical_opg/<Site>/images/<ImageID>.{jpg,png}
  canonical_opg/<Site>/labels/<ImageID>.txt
"""
from __future__ import annotations

import csv
import hashlib
import json
import zipfile
from pathlib import Path

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(8 * 1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    custody_csv = UNLEARN_ROOT / "03_Data_Custody" / "opg_manifest.csv"
    harm_yaml = UNLEARN_ROOT / "odunlearn" / "configs" / "harmonise_opg.yaml"
    out_zip = UNLEARN_ROOT / "data" / "odunlearn_opg_canonical_7457.zip"
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    if out_zip.exists():
        out_zip.unlink()

    with open(custody_csv, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 7457, f"Expected 7457 rows, got {len(rows)}"

    kaggle_rows = []
    img_written = 0
    lab_written = 0

    with zipfile.ZipFile(out_zip, "w", allowZip64=True) as zf:
        zf.write(harm_yaml, arcname="harmonise_opg.yaml", compress_type=zipfile.ZIP_DEFLATED)

        for r in rows:
            src_img = (custody_csv.parent / r["image"]).resolve()
            site = r["site"]
            arc_img = f"canonical_opg/{site}/images/{src_img.name}"
            # Images are already JPEG/PNG compressed -> ZIP_STORED avoids recompression overhead
            zf.write(src_img, arcname=arc_img, compress_type=zipfile.ZIP_STORED)
            img_written += 1

            arc_lab_manifest = ""
            arc_lab_file = f"canonical_opg/{site}/labels/{src_img.stem}.txt"
            src_lab = UNLEARN_ROOT / "data" / arc_lab_file
            zf.write(src_lab, arcname=arc_lab_file, compress_type=zipfile.ZIP_DEFLATED)
            lab_written += 1
            if r["label"]:
                arc_lab_manifest = arc_lab_file

            kaggle_rows.append({
                "image": arc_img,
                "label": arc_lab_manifest,
                "site": site,
                "group": r["group"],
                "split": r["split"],
            })

        # Write portable opg_manifest.csv at zip root
        buf_lines = ["image,label,site,group,split"]
        for kr in kaggle_rows:
            buf_lines.append(f"{kr['image']},{kr['label']},{kr['site']},{kr['group']},{kr['split']}")
        zf.writestr("opg_manifest.csv", "\n".join(buf_lines) + "\n", compress_type=zipfile.ZIP_DEFLATED)

    digest = sha256_file(out_zip)
    size_bytes = out_zip.stat().st_size
    receipt = {
        "bundle_filename": out_zip.name,
        "sha256": digest,
        "size_bytes": size_bytes,
        "size_gb": round(size_bytes / (1024 ** 3), 3),
        "canonical_images": img_written,
        "label_files": lab_written,
        "kaggle_manifest_entry": "opg_manifest.csv",
        "kaggle_usage_note": "Set study.manifest to /kaggle/input/<dataset-slug>/opg_manifest.csv",
    }
    receipt_path = UNLEARN_ROOT / "03_Data_Custody" / "kaggle_bundle_manifest.json"
    receipt_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
