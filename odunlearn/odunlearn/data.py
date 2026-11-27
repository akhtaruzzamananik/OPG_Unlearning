"""Data layer: manifest, harmonised multi-site pooling, and unlearning request splits.

Manifest CSV columns (one row per canonical image):
    image   absolute or manifest-relative path to the image
    label   path to the site-local YOLO txt label (may be empty for reviewed-empty images)
    site    site / cohort identifier (e.g. A, B, ... or DS0001)
    group   leakage group (patient / duplicate cluster). Falls back to the image stem.
    split   one of: train, val, test, external

Harmonisation YAML maps every site's local class ids to a shared label space and
records which shared classes each site annotates (partial-label bookkeeping).
"""
from __future__ import annotations

import json
import os
import random
import shutil
from dataclasses import dataclass, field
from pathlib import Path


def _link_file(src: Path, dst: Path) -> None:
    """Create symlink (Linux/Kaggle default), falling back to hardlink/copy on Windows WinError 1314."""
    src_abs = src.resolve()
    try:
        os.symlink(src_abs, dst)
    except OSError:
        try:
            os.link(src_abs, dst)
        except OSError:
            shutil.copy2(src_abs, dst)

import pandas as pd
import yaml

SPLITS = ("train", "val", "test", "external")


# --------------------------------------------------------------------------------------
# Harmonisation
# --------------------------------------------------------------------------------------
@dataclass
class Harmonisation:
    names: list[str]                                   # shared class names, index = shared id
    site_maps: dict[str, dict[int, int]]               # site -> {local id -> shared id}
    site_classes: dict[str, list[int]] = field(default_factory=dict)  # site -> annotated shared ids

    @classmethod
    def load(cls, path: str | Path) -> "Harmonisation":
        cfg = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
        names = list(cfg["classes"])
        idx = {n: i for i, n in enumerate(names)}
        site_maps, site_classes = {}, {}
        for site, spec in cfg["sites"].items():
            m = {}
            for local, shared in (spec.get("map") or {}).items():
                if shared is None:
                    continue
                if shared not in idx:
                    raise ValueError(f"site {site}: unknown shared class {shared!r}")
                m[int(local)] = idx[shared]
            site_maps[str(site)] = m
            site_classes[str(site)] = sorted(set(m.values()))
        return cls(names=names, site_maps=site_maps, site_classes=site_classes)

    @property
    def nc(self) -> int:
        return len(self.names)

    def class_id(self, name_or_id) -> int:
        if isinstance(name_or_id, int):
            return name_or_id
        return self.names.index(name_or_id)


# --------------------------------------------------------------------------------------
# Manifest + pooled materialisation
# --------------------------------------------------------------------------------------
def load_manifest(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    df = pd.read_csv(path, dtype=str).fillna("")
    for col in ("image", "site", "split"):
        if col not in df:
            raise ValueError(f"manifest missing column {col!r}")
    if "label" not in df:
        df["label"] = ""
    if "group" not in df:
        df["group"] = ""
    base = path.parent
    df["image"] = [str((base / p).resolve()) if not os.path.isabs(p) else p for p in df["image"]]
    df["label"] = [str((base / p).resolve()) if p and not os.path.isabs(p) else p for p in df["label"]]
    df["group"] = [g if g else f"{s}:{Path(i).stem}" for g, s, i in zip(df["group"], df["site"], df["image"])]
    bad = set(df["split"]) - set(SPLITS)
    if bad:
        raise ValueError(f"unknown split values {bad}")
    # leakage guard: a group must not straddle splits
    straddle = df.groupby("group")["split"].nunique()
    if (straddle > 1).any():
        raise ValueError(f"{int((straddle > 1).sum())} groups straddle splits, e.g. {straddle[straddle > 1].index[:3].tolist()}")
    return df


def read_yolo_labels(path: str) -> list[list[float]]:
    if not path or not os.path.exists(path):
        return []
    rows = []
    for line in Path(path).read_text().splitlines():
        parts = line.split()
        if len(parts) >= 5:
            rows.append([float(x) for x in parts[:5]])
    return rows


def materialise_pooled(df: pd.DataFrame, harm: Harmonisation, out_dir: str | Path) -> pd.DataFrame:
    """Create images/<site>/<split>/ symlinks and harmonised labels/<site>/<split>/ txts.

    Returns the manifest with an added `pooled_image` column and `classes` column
    (space separated shared class ids present in the image).
    """
    out = Path(out_dir).resolve()
    pooled, present = [], []
    for row in df.itertuples():
        if row.site not in harm.site_maps:
            raise ValueError(f"site {row.site} absent from harmonisation config")
        smap = harm.site_maps[row.site]
        img_dir = out / "images" / row.site / row.split
        lab_dir = out / "labels" / row.site / row.split
        img_dir.mkdir(parents=True, exist_ok=True)
        lab_dir.mkdir(parents=True, exist_ok=True)
        src = Path(row.image)
        # stem collisions inside a site/split are disambiguated by group hash
        dst = img_dir / src.name
        if dst.exists() or dst.is_symlink():
            if dst.is_symlink() and os.path.realpath(dst) != os.path.realpath(src):
                dst = img_dir / f"{src.stem}_{abs(hash(row.group)) % 10**8}{src.suffix}"
        if not (dst.exists() or dst.is_symlink()):
            _link_file(src, dst)
        lines, cls_here = [], set()
        for c, x, y, w, h in read_yolo_labels(row.label):
            c = int(c)
            if c in smap:
                lines.append(f"{smap[c]} {x:.6f} {y:.6f} {w:.6f} {h:.6f}")
                cls_here.add(smap[c])
        (lab_dir / (dst.stem + ".txt")).write_text("\n".join(lines) + ("\n" if lines else ""))
        pooled.append(str(dst.absolute()))
        present.append(" ".join(map(str, sorted(cls_here))))
    df = df.copy()
    df["pooled_image"] = pooled
    df["classes"] = present
    df.to_csv(out / "pooled_manifest.csv", index=False)
    (out / "harmonisation.json").write_text(json.dumps(
        {"names": harm.names, "site_classes": harm.site_classes}, indent=1))
    return df


def label_path_for(image_path: str) -> str:
    """Ultralytics convention: /images/ -> /labels/, extension -> .txt."""
    p = image_path.replace(f"{os.sep}images{os.sep}", f"{os.sep}labels{os.sep}")
    return os.path.splitext(p)[0] + ".txt"


# --------------------------------------------------------------------------------------
# Unlearning requests
# --------------------------------------------------------------------------------------
@dataclass
class Request:
    """A deletion request and every image list derived from it.

    kind: 'site' | 'class' | 'sample'
    target: site id (site), shared class name (class), or fraction as str (sample)
    """
    rid: str
    kind: str
    target: str
    lists: dict[str, list[str]] = field(default_factory=dict)
    forget_class: int | None = None
    forget_site: str | None = None
    meta: dict = field(default_factory=dict)


def _imgs(df, mask) -> list[str]:
    return sorted(df.loc[mask, "pooled_image"].tolist())


def build_request(df: pd.DataFrame, harm: Harmonisation, kind: str, target, seed: int = 0) -> Request:
    """Derive train/val/eval lists for one request.

    Lists produced (all contain pooled image paths):
      full_train / full_val         original model training data
      gold_train / gold_val         retrain-from-scratch data (forget data removed)
      forget                        training images whose influence is to be removed (members)
      retain                        training images that stay
      nonmember                     held-out images from the same distribution as `forget`
      test_retain                   held-out images used to measure utility on the retained task
    For class requests the gold data are images with the forget-class boxes relabelled away
    (see `write_class_removed_labels`), so gold_train == full_train image-wise.
    """
    tr, va, te = df.split == "train", df.split == "val", df.split == "test"
    full_train, full_val = _imgs(df, tr), _imgs(df, va)
    r = Request(rid="", kind=kind, target=str(target))
    if kind == "site":
        s = str(target)
        if s not in set(df.site):
            raise ValueError(f"unknown site {s}")
        r.forget_site = s
        r.lists = dict(
            full_train=full_train, full_val=full_val,
            gold_train=_imgs(df, tr & (df.site != s)),
            gold_val=_imgs(df, va & (df.site != s)),       # gold must not even model-select on S
            forget=_imgs(df, tr & (df.site == s)),
            retain=_imgs(df, tr & (df.site != s)),
            nonmember=_imgs(df, (va | te) & (df.site == s)),
            test_retain=_imgs(df, te & (df.site != s)),
            test_forget=_imgs(df, te & (df.site == s)),
        )
        r.rid = f"site-{s}"
    elif kind == "class":
        c = harm.class_id(target)
        r.forget_class = c
        has_c = df["classes"].str.split().apply(lambda xs: str(c) in xs)
        r.lists = dict(
            full_train=full_train, full_val=full_val,
            gold_train=full_train, gold_val=full_val,       # labels differ, see write_class_removed_labels
            forget=_imgs(df, tr & has_c),
            retain=_imgs(df, tr & ~has_c),
            nonmember=_imgs(df, te & has_c),
            test_retain=_imgs(df, te),
            test_forget=_imgs(df, te & has_c),
        )
        r.rid = f"class-{harm.names[c]}"
    elif kind == "sample":
        frac = float(target)
        rng = random.Random(seed)
        groups = df.loc[tr, ["group", "site"]].drop_duplicates()
        chosen = set()
        for _, g in groups.groupby("site"):                 # stratified by site
            gl = sorted(g.group.tolist())
            rng.shuffle(gl)
            chosen.update(gl[: max(1, round(frac * len(gl)))])
        fmask = tr & df.group.isin(chosen)
        r.lists = dict(
            full_train=full_train, full_val=full_val,
            gold_train=_imgs(df, tr & ~fmask), gold_val=full_val,
            forget=_imgs(df, fmask), retain=_imgs(df, tr & ~fmask),
            nonmember=_imgs(df, te), test_retain=_imgs(df, te), test_forget=_imgs(df, te),
        )
        r.rid = f"sample-{frac:g}-s{seed}"
    else:
        raise ValueError(kind)
    r.meta = {k: len(v) for k, v in r.lists.items()}
    if not r.lists["forget"]:
        raise ValueError(f"request {r.rid} has an empty forget set")
    return r


def write_class_removed_labels(pooled_root: str | Path, df: pd.DataFrame, forget_class: int, out_root: str | Path) -> pd.DataFrame:
    """Copy the pooled tree with forget-class boxes removed (gold data for class requests).

    Images are symlinked again so the Ultralytics images/->labels/ convention points to the
    edited labels. Returns a manifest whose pooled_image points into out_root.
    """
    pooled_root, out_root = Path(pooled_root).resolve(), Path(out_root).resolve()
    new_paths = []
    for p in df["pooled_image"]:
        rel = Path(p).resolve().relative_to(pooled_root) if not Path(p).is_symlink() else Path(p).absolute().relative_to(pooled_root)
        dst = out_root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not (dst.exists() or dst.is_symlink()):
            _link_file(Path(os.path.realpath(p)), dst)
        src_lab = Path(label_path_for(p))
        dst_lab = Path(label_path_for(str(dst)))
        dst_lab.parent.mkdir(parents=True, exist_ok=True)
        keep = [ln for ln in (src_lab.read_text().splitlines() if src_lab.exists() else [])
                if ln.strip() and int(ln.split()[0]) != forget_class]
        dst_lab.write_text("\n".join(keep) + ("\n" if keep else ""))
        new_paths.append(str(dst.absolute()))
    out = df.copy()
    out["pooled_image"] = new_paths
    return out


def write_list(paths: list[str], out: str | Path) -> str:
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(paths) + "\n")
    return str(out)


def write_data_yaml(out: str | Path, train_list: str, val_list: str, names: list[str]) -> str:
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(yaml.safe_dump({"train": str(train_list), "val": str(val_list),
                                   "names": {i: n for i, n in enumerate(names)}, "nc": len(names)},
                                  sort_keys=False))
    return str(out)


def site_of_images(df: pd.DataFrame) -> dict[str, str]:
    """Map pooled image path (and its real path) -> site, used by partial-label masking."""
    m = {}
    for p, s in zip(df["pooled_image"], df["site"]):
        m[p] = s
        m[os.path.abspath(p)] = s
    return m


def group_of_images(df: pd.DataFrame) -> dict[str, str]:
    return {p: g for p, g in zip(df["pooled_image"], df["group"])}
