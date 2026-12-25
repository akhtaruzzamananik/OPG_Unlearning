"""Study orchestration: original -> gold -> unlearn -> evaluate -> MIA -> relearn, resumable.

Layout under <workdir>:
  pooled/                       harmonised symlink tree + pooled_manifest.csv
  pooled_minus_<cls>/           class-removed label trees (gold data for class requests)
  lists/<rid>/*.txt             image lists per request
  seed<k>/original/model.pt
  seed<k>/<rid>/gold/model.pt
  seed<k>/<rid>/<method>/model.pt, records_*.pkl, result.json
  results.jsonl                 one row per (seed, request, method)
"""
from __future__ import annotations

import json
import math
import os
import time
from pathlib import Path

import pandas as pd
import torch
import yaml

from . import data as D
from .evaluate import load_records, output_divergence, predict_records, save_records, summarise
from .loaders import make_loader
from .masking import REGISTRY
from .mia import attack
from .relearn import relearn_curve
from .style import build_bank_from_loader
from .train import load_detector, save_detector, train_detector
from .unlearn.methods import METHODS, Ctx, run_method


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


class Study:
    def __init__(self, cfg_path: str):
        self.cfg_path = Path(cfg_path)
        self.cfg = yaml.safe_load(self.cfg_path.read_text())
        base = self.cfg_path.parent
        S = self.cfg["study"]
        self.work = Path(S["workdir"]) if os.path.isabs(S["workdir"]) else (base / S["workdir"]).resolve()
        self.work.mkdir(parents=True, exist_ok=True)
        self.harm = D.Harmonisation.load(base / S["harmonisation"] if not os.path.isabs(S["harmonisation"]) else S["harmonisation"])
        mpath = base / S["manifest"] if not os.path.isabs(S["manifest"]) else Path(S["manifest"])
        self.df_raw = D.load_manifest(mpath)
        self.device = S.get("device", "cpu")
        w = base / S["weights"]
        self.weights = str(w) if w.exists() else S["weights"]   # bare names auto-download
        self.seeds = S.get("seeds", [0])
        self.results = self.work / "results.jsonl"

    # ------------------------------------------------------------------ setup
    def pooled(self) -> pd.DataFrame:
        pm = self.work / "pooled" / "pooled_manifest.csv"
        if pm.exists():
            return pd.read_csv(pm, dtype=str).fillna("")
        log("materialising harmonised pooled dataset")
        return D.materialise_pooled(self.df_raw, self.harm, self.work / "pooled")

    def site_maps(self, df):
        return D.site_of_images(df), self.harm.site_classes

    def lists_for(self, req: D.Request) -> dict[str, str]:
        out = {}
        for k, v in req.lists.items():
            out[k] = D.write_list(v, self.work / "lists" / req.rid / f"{k}.txt")
        return out

    def loader(self, list_txt, shuffle=False, batch=None, augment=False):
        E = self.cfg["eval"]
        return make_loader(list_txt, self.harm.names, self.cfg["train"]["imgsz"], batch or E.get("batch", 8),
                           shuffle, workers=E.get("workers", 2), augment=augment)

    # ------------------------------------------------------------------ training
    def train(self, out_dir, train_list, val_list, seed, df_for_sites, global_ignore=None):
        dy = D.write_data_yaml(Path(out_dir) / "data.yaml", train_list, val_list, self.harm.names)
        site_of, site_classes = self.site_maps(df_for_sites)
        return train_detector(dy, out_dir, self.weights, dict(self.cfg["train"]), seed, site_of, site_classes,
                              self.harm.nc, global_ignore)

    def original(self, seed, df, lists):
        out = self.work / f"seed{seed}" / "original"
        if not (out / "model.pt").exists():
            log(f"seed {seed}: training original model")
        return self.train(out, lists["full_train"], lists["full_val"], seed, df)

    def gold(self, seed, req, df, lists):
        out = self.work / f"seed{seed}" / req.rid / "gold"
        if (out / "model.pt").exists():
            return json.loads((out / "train_info.json").read_text())
        log(f"seed {seed}: training gold for {req.rid}")
        if req.kind == "class":
            mode = self.cfg.get("class_gold_mode", "negative")
            root = self.work / f"pooled_minus_{self.harm.names[req.forget_class]}"
            dfc = D.write_class_removed_labels(self.work / "pooled", df, req.forget_class, root)
            remap = dict(zip(df["pooled_image"], dfc["pooled_image"]))
            tr = D.write_list([remap[p] for p in req.lists["gold_train"]], out.parent / "gold_lists" / "train.txt")
            va = D.write_list([remap[p] for p in req.lists["gold_val"]], out.parent / "gold_lists" / "val.txt")
            ignore = [req.forget_class] if mode == "ignore" else None
            return self.train(out, tr, va, seed, dfc, ignore)
        return self.train(out, lists["gold_train"], lists["gold_val"], seed, df)

    # ------------------------------------------------------------------ evaluation
    def eval_model(self, model, lists, out_dir, df, transform=None, tag=""):
        site_of, site_classes = self.site_maps(df)
        REGISTRY.configure(site_of, site_classes, self.harm.nc)
        recs = {}
        for split in ("forget", "nonmember", "test_retain", "test_forget"):
            p = Path(out_dir) / f"records{tag}_{split}.pkl"
            if p.exists():
                recs[split] = load_records(p)
                continue
            r = predict_records(model, self.loader(lists[split]), self.device, site_of, site_classes, transform=transform,
                                max_images=self.cfg["eval"].get("max_images"))
            save_records(r, p)
            recs[split] = r
        return recs

    def metrics(self, recs, req):
        out = {}
        retain_cls = [c for c in range(self.harm.nc) if c != req.forget_class]
        for split, r in recs.items():
            out[f"{split}/all"] = summarise(r)
            if req.kind == "class":
                out[f"{split}/forget_cls"] = summarise(r, [req.forget_class])
                out[f"{split}/retain_cls"] = summarise(r, retain_cls)
        return out

    # ------------------------------------------------------------------ main
    def run(self, only_requests=None, only_methods=None):
        df = self.pooled()
        U, R = self.cfg["unlearn"], self.cfg.get("relearn", {})
        methods = self.cfg["methods"]
        for seed in self.seeds:
            reqs = [D.build_request(df, self.harm, q["kind"], q["target"], seed=seed) for q in self.cfg["requests"]]
            any_lists = self.lists_for(reqs[0])
            self.original(seed, df, any_lists)
            orig_path = self.work / f"seed{seed}" / "original" / "model.pt"
            for req in reqs:
                if only_requests and req.rid not in only_requests:
                    continue
                lists = self.lists_for(req)
                ginfo = self.gold(seed, req, df, lists)
                rdir = self.work / f"seed{seed}" / req.rid
                site_of, site_classes = self.site_maps(df)
                REGISTRY.configure(site_of, site_classes, self.harm.nc)
                gold_m = load_detector(rdir / "gold" / "model.pt", self.device)
                gold_recs = self.eval_model(gold_m, lists, rdir / "gold", df)
                bs = U.get("batch", 8)
                forget_loader = self.loader(lists["forget"], shuffle=True, batch=bs, augment=U.get("augment", False))
                retain_loader = self.loader(lists["retain"], shuffle=True, batch=bs, augment=U.get("augment", False))
                bank = build_bank_from_loader(self.loader(lists["retain"], shuffle=True), n=U.get("style_refs", 64),
                                              seed=seed, cfg=U.get("style"))
                steps = U.get("steps") or int(U.get("epochs", 5) * math.ceil(len(req.lists["forget"]) / bs))
                # H3a probe: original model on style-marginalised forget-site images (no training at all)
                if req.kind == "site" and "probe_style" in methods:
                    pdir = rdir / "probe_style"
                    om = load_detector(orig_path, self.device)
                    pr = self.eval_model(om, lists, pdir, df, transform=bank, tag="")
                    self._write_row(seed, req, "probe_style", 0.0, self.metrics(pr, req), {}, {}, None, {})
                # DEV-0003 degradation control for H3a: identical photometric perturbation, but histograms are
                # matched to OTHER images of the forgotten site itself, so no cross-site style is transferred.
                # H3a counts a site only if probe_style is closer to gold than this control.
                if req.kind == "site" and "probe_selfstyle" in methods:
                    sdir = rdir / "probe_selfstyle"
                    self_bank = build_bank_from_loader(self.loader(lists["forget"], shuffle=True),
                                                       n=U.get("style_refs", 64), seed=seed + 1000, cfg=U.get("style"))
                    om = load_detector(orig_path, self.device)
                    sr = self.eval_model(om, lists, sdir, df, transform=self_bank, tag="")
                    self._write_row(seed, req, "probe_selfstyle", 0.0, self.metrics(sr, req), {}, {}, None, {})
                for mname, mhp in methods.items():
                    if mname in ("probe_style", "probe_selfstyle") or (only_methods and mname not in only_methods):
                        continue
                    if mname.split("@")[0] == "suppress" and req.kind != "class":
                        continue
                    if mname.split("@")[0] == "eau_v2" and req.kind == "class":
                        continue        # DEV-0005: class requests use eau unchanged
                    mdir = rdir / mname
                    if (mdir / "result.json").exists():
                        continue
                    log(f"seed {seed} {req.rid}: {mname}")
                    REGISTRY.configure(site_of, site_classes, self.harm.nc)
                    orig = load_detector(orig_path, self.device)
                    # DEV-0005: fresh loaders per method, so every method sees the identical batch sequence.
                    # A shared InfiniteDataLoader keeps its iterator across methods, which made each method's
                    # batches depend on which methods ran before it in the same process.
                    # Ultralytics seeds its shuffle from torch.initial_seed(), which is random per process
                    # unless set: seed it here so batch order is reproducible and shared across methods.
                    # `order_seed` (method option, default 0) varies only the batch order, to measure sensitivity.
                    torch.manual_seed(seed + 1000 * int((mhp or {}).get("order_seed", 0)))
                    forget_loader = self.loader(lists["forget"], shuffle=True, batch=bs, augment=U.get("augment", False))
                    retain_loader = self.loader(lists["retain"], shuffle=True, batch=bs, augment=U.get("augment", False))
                    ctx = Ctx(model=orig, kind=req.kind, forget_loader=forget_loader, retain_loader=retain_loader,
                              nc=self.harm.nc, device=self.device, forget_class=req.forget_class, steps=steps,
                              lr=float((mhp or {}).get("lr", U.get("lr", 1e-4))), seed=seed, style_bank=bank,
                              hp=dict(mhp or {}))
                    model, info = run_method(mname, ctx)
                    save_detector(model, mdir / "model.pt")
                    recs = self.eval_model(model, lists, mdir, df)
                    mia = {
                        "uncal": attack(recs["forget"], recs["nonmember"]),
                        "gold_cal": attack(recs["forget"], recs["nonmember"], gold_recs["forget"], gold_recs["nonmember"]),
                    }
                    div = {"forget": output_divergence(model, gold_m, self.loader(lists["forget"]), self.device,
                                                       self.cfg["eval"].get("div_batches", 20)),
                           "test_retain": output_divergence(model, gold_m, self.loader(lists["test_retain"]), self.device,
                                                            self.cfg["eval"].get("div_batches", 20))}
                    curve = None
                    if R.get("epochs", 0) and (mname in R.get("methods", []) or mname == "original"):
                        curve = self.relearn(model, req, lists, df, seed)
                    self._write_row(seed, req, mname, info["seconds"], self.metrics(recs, req), mia, div, curve,
                                    {"steps": steps, "history": info["history"]}, mdir)
                # gold row last: its MIA and relearning curve are the reference for every method
                gcurve = None
                if R.get("epochs", 0):
                    gp = rdir / "gold" / "relearn.json"
                    if gp.exists():
                        gcurve = json.loads(gp.read_text())
                    else:
                        gcurve = self.relearn(gold_m, req, lists, df, seed)
                        gp.write_text(json.dumps(gcurve))
                self._write_row(seed, req, "gold", ginfo["seconds"], self.metrics(gold_recs, req),
                                {"uncal": attack(gold_recs["forget"], gold_recs["nonmember"])}, {}, gcurve, ginfo)

    def relearn(self, model, req, lists, df, seed):
        R = self.cfg["relearn"]
        site_of, site_classes = self.site_maps(df)
        test_loader = self.loader(lists["test_forget"])

        def eval_fn(m):
            r = predict_records(m, test_loader, self.device, site_of, site_classes, with_loss=False,
                                max_images=R.get("max_images", 200))
            return summarise(r, [req.forget_class] if req.kind == "class" else None)["mAP50"]
        fl = self.loader(lists["forget"], shuffle=True, batch=self.cfg["unlearn"].get("batch", 8))
        return relearn_curve(model, fl, eval_fn, req.kind, req.forget_class, R.get("epochs", 3),
                             float(R.get("lr", 1e-4)), self.device, seed)

    def _write_row(self, seed, req, method, seconds, metrics, mia, div, curve, extra, mdir=None):
        row = {"seed": seed, "request": req.rid, "kind": req.kind, "method": method, "seconds": seconds,
               "metrics": metrics, "mia": mia, "divergence": div, "relearn": curve, "sizes": req.meta,
               "extra": {k: v for k, v in (extra or {}).items() if k != "history"}}
        if mdir is not None:
            Path(mdir).mkdir(parents=True, exist_ok=True)
            (Path(mdir) / "result.json").write_text(json.dumps({**row, "history": (extra or {}).get("history")}, indent=1, default=float))
        # de-duplicate rows on resume
        rows = []
        if self.results.exists():
            rows = [json.loads(l) for l in self.results.read_text().splitlines() if l.strip()]
            rows = [r for r in rows if not (r["seed"] == seed and r["request"] == req.rid and r["method"] == method)]
        rows.append(row)
        self.results.write_text("\n".join(json.dumps(r, default=float) for r in rows) + "\n")
