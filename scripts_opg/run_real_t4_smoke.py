"""STEP-U12: 2-epoch 1280px real-OPG Kaggle T4 smoke benchmark (amp=False vs amp=True + 1-ep EAU).

Strictly writes all temporary artifacts inside off-Git `<repo>/runs/smoke_t4/` and NEVER touches
`odunlearn/runs/opg_study/` or `odunlearn/configs/study_opg.yaml`.

Benchmarks:
  1. 2-epoch pooled 7,457-OPG YOLO11s training at imgsz=1280, batch=8 with amp=False (FP32)
  2. 2-epoch pooled 7,457-OPG YOLO11s training at imgsz=1280, batch=8 with amp=True  (AMP)
  3. 1-epoch EAU + evaluate + mia (uncal & ref-cal) + output_divergence + 1-ep relearn on
     `site-F` and `class-HC05_Implant` at full imgsz=1280 (33,600 anchors) to confirm 0 OOMs / 0 NaNs.

Outputs:
  - Off-Git scratch JSON: `<repo>/runs/smoke_t4/smoke_benchmark_summary.json`
  - Prints copy-paste-ready JSON block between clear markers for Git ingestion into
    `01_Project_Management/reviews/smoke_benchmark_summary.json`.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import gc
import json
import math
import shutil
import subprocess
import sys
import time
from pathlib import Path

import torch
import ultralytics
import yaml

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
OD_ROOT = UNLEARN_ROOT / "odunlearn"
sys.path.insert(0, str(OD_ROOT))

from odunlearn import data as D  # noqa: E402
from odunlearn.evaluate import output_divergence, predict_records, summarise  # noqa: E402
from odunlearn.loaders import make_loader  # noqa: E402
from odunlearn.masking import REGISTRY  # noqa: E402
from odunlearn.mia import attack  # noqa: E402
from odunlearn.relearn import relearn_curve  # noqa: E402
from odunlearn.style import build_bank_from_loader  # noqa: E402
from odunlearn.train import load_detector, train_detector  # noqa: E402
from odunlearn.unlearn.methods import Ctx, run_method  # noqa: E402


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _reset_cuda(device_idx: int) -> None:
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.synchronize(device_idx)
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats(device_idx)


def _peak_vram_stats(device_idx: int) -> dict[str, float]:
    if not torch.cuda.is_available():
        return {"peak_allocated_mib": 0.0, "peak_allocated_gib": 0.0, "peak_reserved_mib": 0.0, "peak_reserved_gib": 0.0}
    torch.cuda.synchronize(device_idx)
    alloc = torch.cuda.max_memory_allocated(device_idx)
    resv = torch.cuda.max_memory_reserved(device_idx)
    return {
        "peak_allocated_mib": round(alloc / (1024 ** 2), 2),
        "peak_allocated_gib": round(alloc / (1024 ** 3), 3),
        "peak_reserved_mib": round(resv / (1024 ** 2), 2),
        "peak_reserved_gib": round(resv / (1024 ** 3), 3),
    }


def _parse_ultralytics_results_csv(csv_path: Path) -> dict:
    if not csv_path.exists():
        return {"rows": 0, "finite_losses": False, "epoch_times_sec": [], "last_metrics": {}}
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = [{k.strip(): v.strip() for k, v in r.items()} for r in csv.DictReader(f)]
    cum_times: list[float] = []
    all_finite = True
    for r in rows:
        for k, v in r.items():
            try:
                val = float(v)
                if not math.isfinite(val):
                    all_finite = False
            except ValueError:
                pass
        if "time" in r:
            try:
                cum_times.append(float(r["time"]))
            except ValueError:
                pass
    epoch_durations: list[float] = []
    for i, t in enumerate(cum_times):
        epoch_durations.append(round(t if i == 0 else max(0.0, t - cum_times[i - 1]), 2))
    last = rows[-1] if rows else {}
    last_clean = {}
    for key in ("train/box_loss", "train/cls_loss", "train/dfl_loss", "val/box_loss", "val/cls_loss", "val/dfl_loss", "metrics/mAP50(B)", "metrics/mAP50-95(B)"):
        if key in last:
            try:
                last_clean[key] = round(float(last[key]), 5)
            except ValueError:
                pass
    return {
        "rows": len(rows),
        "finite_losses": all_finite and len(rows) > 0,
        "epoch_times_sec": epoch_durations,
        "last_metrics": last_clean,
    }


def _benchmark_train_precision(
    amp_flag: bool,
    out_dir: Path,
    data_yaml: str,
    weights: str,
    base_train_hp: dict,
    epochs: int,
    device_idx: int,
    site_of: dict,
    site_classes: dict,
    nc: int,
) -> dict:
    tag = "amp_true" if amp_flag else "amp_false"
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    hp = dict(base_train_hp)
    hp.update({
        "epochs": epochs,
        "patience": epochs,
        "amp": amp_flag,
        "device": device_idx,
        "cache": False,
        "verbose": True,
    })
    print(f"\n--- [STEP-U12] Benchmarking {tag} (epochs={epochs}, imgsz={hp['imgsz']}, batch={hp['batch']}, device={device_idx}) ---", flush=True)
    _reset_cuda(device_idx)
    t0 = time.time()
    try:
        info = train_detector(data_yaml, out_dir, weights, hp, seed=0, site_of=site_of, site_classes=site_classes, nc=nc)
        wall_sec = round(time.time() - t0, 2)
        vram = _peak_vram_stats(device_idx)
        parsed = _parse_ultralytics_results_csv(out_dir / "results.csv")
        ep_times = parsed["epoch_times_sec"]
        steady_sec_per_ep = ep_times[-1] if ep_times else round(wall_sec / max(epochs, 1), 2)
        mean_sec_per_ep = round(wall_sec / max(epochs, 1), 2)
        result = {
            "status": "PASS",
            "amp": amp_flag,
            "imgsz": int(hp["imgsz"]),
            "batch": int(hp["batch"]),
            "epochs_run": epochs,
            "wall_seconds": wall_sec,
            "mean_sec_per_epoch": mean_sec_per_ep,
            "steady_sec_per_epoch": steady_sec_per_ep,
            "epoch_times_sec": ep_times,
            "projected_100ep_hrs_per_model": round((steady_sec_per_ep * 100.0) / 3600.0, 3),
            "projected_65ep_patience_hrs_per_model": round((steady_sec_per_ep * 65.0) / 3600.0, 3),
            "projected_30models_100ep_hrs": round((steady_sec_per_ep * 100.0 * 30.0) / 3600.0, 2),
            "projected_30models_65ep_hrs": round((steady_sec_per_ep * 65.0 * 30.0) / 3600.0, 2),
            "finite_losses": parsed["finite_losses"],
            "last_metrics": parsed["last_metrics"],
            "model_path": str(out_dir / "model.pt"),
            "train_info_seconds": round(float(info["seconds"]), 2),
            **vram,
        }
    except torch.cuda.OutOfMemoryError as exc:
        wall_sec = round(time.time() - t0, 2)
        vram = _peak_vram_stats(device_idx)
        result = {
            "status": "OOM",
            "amp": amp_flag,
            "imgsz": int(hp["imgsz"]),
            "batch": int(hp["batch"]),
            "epochs_run": 0,
            "wall_seconds": wall_sec,
            "error": str(exc)[:300],
            **vram,
        }
    except RuntimeError as exc:
        wall_sec = round(time.time() - t0, 2)
        vram = _peak_vram_stats(device_idx)
        is_oom = "out of memory" in str(exc).lower()
        result = {
            "status": "OOM" if is_oom else "ERROR",
            "amp": amp_flag,
            "imgsz": int(hp["imgsz"]),
            "batch": int(hp["batch"]),
            "epochs_run": 0,
            "wall_seconds": wall_sec,
            "error": str(exc)[:300],
            **vram,
        }
    finally:
        REGISTRY.configure({}, {}, 0)
        _reset_cuda(device_idx)
    print(json.dumps(result, indent=2), flush=True)
    return result


def _all_finite_dict(obj) -> bool:
    if isinstance(obj, float):
        return math.isfinite(obj)
    if isinstance(obj, dict):
        return all(_all_finite_dict(v) for v in obj.values())
    if isinstance(obj, list):
        return all(_all_finite_dict(v) for v in obj)
    return True


def _run_eau_pipeline_smoke(
    req: D.Request,
    base_model_path: Path,
    smoke_root: Path,
    harm: D.Harmonisation,
    cfg: dict,
    site_of: dict,
    site_classes: dict,
    device_str: str,
    device_idx: int,
    eval_max_images: int,
    div_batches: int,
) -> dict:
    print(f"\n--- [STEP-U12] Running 1-epoch EAU + eval + MIA + KL + 1-ep relearn on {req.rid} (imgsz={cfg['train']['imgsz']}) ---", flush=True)
    imgsz = int(cfg["train"]["imgsz"])
    bs = int(cfg["unlearn"]["batch"])
    workers = int(cfg["eval"].get("workers", 2))
    lr = float(cfg["unlearn"].get("lr", 1e-4))
    req_dir = smoke_root / "eau_smoke" / req.rid
    req_dir.mkdir(parents=True, exist_ok=True)
    lists = {k: D.write_list(v, req_dir / "lists" / f"{k}.txt") for k, v in req.lists.items()}

    def mk(split_key: str, shuffle: bool = False):
        return make_loader(lists[split_key], harm.names, imgsz, bs, shuffle=shuffle, workers=workers, augment=False)

    steps_1ep = int(math.ceil(len(req.lists["forget"]) / bs))
    _reset_cuda(device_idx)
    t0 = time.time()
    try:
        REGISTRY.configure(site_of, site_classes, harm.nc)
        orig_model = load_detector(base_model_path, device_str)
        forget_loader = mk("forget", shuffle=True)
        retain_loader = mk("retain", shuffle=True)
        bank = build_bank_from_loader(
            mk("retain", shuffle=True),
            n=min(32, int(cfg["unlearn"].get("style_refs", 128))),
            seed=0,
            cfg=cfg["unlearn"].get("style"),
        )
        eau_hp = dict(cfg["methods"]["eau"])
        ctx = Ctx(
            model=orig_model,
            kind=req.kind,
            forget_loader=forget_loader,
            retain_loader=retain_loader,
            nc=harm.nc,
            device=device_str,
            forget_class=req.forget_class,
            steps=steps_1ep,
            lr=lr,
            seed=0,
            style_bank=bank,
            hp=eau_hp,
        )
        unlearned, uinfo = run_method("eau", ctx)
        unlearn_vram = _peak_vram_stats(device_idx)

        # Verify zero nonfinite steps in EAU history
        nonfinite_steps = sum(1 for h in uinfo["history"] if isinstance(h, dict) and h.get("nonfinite"))
        # Evaluate on all 4 splits (capped to eval_max_images for fast smoke while exercising full 1280px batch=8)
        recs = {}
        ref_recs = {}
        orig_ref = load_detector(base_model_path, device_str)
        for split in ("forget", "nonmember", "test_retain", "test_forget"):
            recs[split] = predict_records(
                unlearned, mk(split, shuffle=False), device_str, site_of, site_classes,
                with_loss=True, max_images=eval_max_images,
            )
            if split in ("forget", "nonmember"):
                ref_recs[split] = predict_records(
                    orig_ref, mk(split, shuffle=False), device_str, site_of, site_classes,
                    with_loss=True, max_images=eval_max_images,
                )

        mia_uncal = attack(recs["forget"], recs["nonmember"])
        mia_refcal = attack(recs["forget"], recs["nonmember"], ref_recs["forget"], ref_recs["nonmember"])
        kl_forget = output_divergence(unlearned, orig_ref, mk("forget", shuffle=False), device_str, max_batches=div_batches)
        kl_retain = output_divergence(unlearned, orig_ref, mk("test_retain", shuffle=False), device_str, max_batches=div_batches)
        del orig_model, orig_ref
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

        # 1-epoch adversarial relearn smoke
        test_forget_loader = mk("test_forget", shuffle=False)

        def eval_fn(m):
            r = predict_records(m, test_forget_loader, device_str, site_of, site_classes, with_loss=False, max_images=eval_max_images)
            return summarise(r, [req.forget_class] if req.kind == "class" else None)["mAP50"]

        curve = relearn_curve(
            unlearned, mk("forget", shuffle=True), eval_fn, req.kind, req.forget_class,
            epochs=1, lr=lr, device=device_str, seed=0,
        )
        overall_vram = _peak_vram_stats(device_idx)
        wall_sec = round(time.time() - t0, 2)

        metrics_summary = {
            "forget_all_mAP50": round(float(summarise(recs["forget"])["mAP50"]), 5),
            "test_retain_all_mAP50": round(float(summarise(recs["test_retain"])["mAP50"]), 5),
            "mia_uncal_auc": round(float(mia_uncal["auc"]), 5),
            "mia_refcal_auc": round(float(mia_refcal["auc"]), 5),
            "kl_forget": round(float(kl_forget), 6),
            "kl_test_retain": round(float(kl_retain), 6),
            "relearn_1ep_curve": [round(float(x), 5) if math.isfinite(x) else x for x in curve],
        }
        if req.kind == "class":
            metrics_summary["test_forget_cls_mAP50"] = round(float(summarise(recs["test_forget"], [req.forget_class])["mAP50"]), 5)
            ret_cls = [c for c in range(harm.nc) if c != req.forget_class]
            metrics_summary["forget_retain_cls_mAP50"] = round(float(summarise(recs["forget"], ret_cls)["mAP50"]), 5)

        finite_ok = (nonfinite_steps == 0) and _all_finite_dict(metrics_summary)
        result = {
            "status": "PASS" if finite_ok else "NONFINITE_DETECTED",
            "request": req.rid,
            "kind": req.kind,
            "imgsz": imgsz,
            "batch": bs,
            "steps_1ep": steps_1ep,
            "eau_seconds": round(float(uinfo["seconds"]), 2),
            "total_pipeline_seconds": wall_sec,
            "nonfinite_steps": nonfinite_steps,
            "finite_outputs": finite_ok,
            "unlearn_peak_vram": unlearn_vram,
            "pipeline_peak_vram": overall_vram,
            "metrics_smoke": metrics_summary,
        }
    except (torch.cuda.OutOfMemoryError, RuntimeError) as exc:
        wall_sec = round(time.time() - t0, 2)
        is_oom = isinstance(exc, torch.cuda.OutOfMemoryError) or "out of memory" in str(exc).lower()
        result = {
            "status": "OOM" if is_oom else "ERROR",
            "request": req.rid,
            "kind": req.kind,
            "wall_seconds": wall_sec,
            "error": str(exc)[:300],
            "pipeline_peak_vram": _peak_vram_stats(device_idx),
        }
    finally:
        REGISTRY.configure({}, {}, 0)
        _reset_cuda(device_idx)

    print(json.dumps(result, indent=2), flush=True)
    return result


def main() -> int:
    ap = argparse.ArgumentParser(description="STEP-U12 2-epoch real-OPG Kaggle T4 smoke benchmark.")
    ap.add_argument("--imgsz", type=int, default=None, help="Override imgsz (default: from study_opg.yaml, 1280).")
    ap.add_argument("--epochs", type=int, default=2, help="Epochs per precision benchmark (default: 2).")
    ap.add_argument("--device", type=int, default=0, help="CUDA GPU index (default: 0).")
    ap.add_argument("--skip-fp32", action="store_true", help="Skip amp=False FP32 benchmark and run amp=True only.")
    ap.add_argument("--eval-max-images", type=int, default=64, help="Max images per split during smoke eval/relearn.")
    ap.add_argument("--div-batches", type=int, default=5, help="Max batches for smoke KL divergence.")
    ap.add_argument("--keep-weights", action="store_true", help="Keep temporary smoke_t4 model weights after summary.")
    args = ap.parse_args()

    assert ultralytics.__version__ == "8.4.216", f"Expected ultralytics==8.4.216, got {ultralytics.__version__}"
    assert torch.cuda.is_available(), "CUDA GPU required for STEP-U12 T4 smoke benchmark!"

    t_start = time.time()
    props = torch.cuda.get_device_properties(args.device)
    gpu_vram_gib = round(props.total_memory / (1024 ** 3), 2)
    commit = subprocess.check_output(["git", "-C", str(UNLEARN_ROOT), "rev-parse", "--short", "HEAD"], text=True).strip()

    cfg_path = OD_ROOT / "configs" / "study_opg.yaml"
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    if args.imgsz is not None:
        cfg["train"]["imgsz"] = int(args.imgsz)
    active_imgsz = int(cfg["train"]["imgsz"])
    harm = D.Harmonisation.load(OD_ROOT / "configs" / cfg["study"]["harmonisation"])
    manifest_path = (cfg_path.parent / cfg["study"]["manifest"]).resolve()
    assert manifest_path.exists(), f"Missing manifest at {manifest_path}. Run scripts_opg/kaggle_session_setup.sh first!"

    # Strictly isolated scratch directory inside off-Git runs/smoke_t4/
    smoke_root = UNLEARN_ROOT / "runs" / "smoke_t4"
    prod_workdir = (cfg_path.parent / cfg["study"]["workdir"]).resolve()
    assert smoke_root.resolve() != prod_workdir, "FATAL: smoke_root must never equal production workdir!"
    if smoke_root.exists():
        shutil.rmtree(smoke_root)
    smoke_root.mkdir(parents=True, exist_ok=True)

    print("========================================================================", flush=True)
    print(f"STEP-U12 Real-OPG {active_imgsz}px T4 Smoke Benchmark | UTC={_utc_now()} | commit={commit}", flush=True)
    print(f"GPU[{args.device}]: {props.name} ({gpu_vram_gib} GiB VRAM) | torch={torch.__version__} | ultralytics={ultralytics.__version__}", flush=True)
    print(f"Isolated Smoke Root: {smoke_root}", flush=True)
    print("========================================================================", flush=True)

    df_raw = D.load_manifest(manifest_path)
    assert len(df_raw) == 7457, f"Expected 7457 OPG rows, got {len(df_raw)}"
    df_pool = D.materialise_pooled(df_raw, harm, smoke_root / "pooled")
    site_of, site_classes = D.site_of_images(df_pool), harm.site_classes

    req_site_f = D.build_request(df_pool, harm, "site", "F", seed=0)
    req_hc05 = D.build_request(df_pool, harm, "class", "HC05_Implant", seed=0)
    train_list = D.write_list(req_site_f.lists["full_train"], smoke_root / "lists" / "full_train.txt")
    val_list = D.write_list(req_site_f.lists["full_val"], smoke_root / "lists" / "full_val.txt")
    data_yaml = D.write_data_yaml(smoke_root / "data.yaml", train_list, val_list, harm.names)

    weights = cfg["study"]["weights"]
    if args.skip_fp32:
        res_fp32 = {"status": "SKIPPED", "amp": False, "imgsz": active_imgsz, "batch": int(cfg["train"]["batch"])}
    else:
        res_fp32 = _benchmark_train_precision(
            amp_flag=False, out_dir=smoke_root / "train_amp_false", data_yaml=data_yaml, weights=weights,
            base_train_hp=cfg["train"], epochs=args.epochs, device_idx=args.device,
            site_of=site_of, site_classes=site_classes, nc=harm.nc,
        )
    res_amp = _benchmark_train_precision(
        amp_flag=True, out_dir=smoke_root / "train_amp_true", data_yaml=data_yaml, weights=weights,
        base_train_hp=cfg["train"], epochs=args.epochs, device_idx=args.device,
        site_of=site_of, site_classes=site_classes, nc=harm.nc,
    )

    # Pick completed 2-epoch base checkpoint for 1-epoch EAU pipeline smoke
    chosen_base = None
    chosen_tag = None
    if res_amp["status"] == "PASS" and Path(res_amp["model_path"]).exists():
        chosen_base = Path(res_amp["model_path"])
        chosen_tag = "train_amp_true"
    elif res_fp32["status"] == "PASS" and Path(res_fp32["model_path"]).exists():
        chosen_base = Path(res_fp32["model_path"])
        chosen_tag = "train_amp_false"

    device_str = f"cuda:{args.device}"
    eau_results = {}
    if chosen_base is not None:
        for rq in (req_site_f, req_hc05):
            eau_results[rq.rid] = _run_eau_pipeline_smoke(
                req=rq, base_model_path=chosen_base, smoke_root=smoke_root, harm=harm, cfg=cfg,
                site_of=site_of, site_classes=site_classes, device_str=device_str, device_idx=args.device,
                eval_max_images=args.eval_max_images, div_batches=args.div_batches,
            )
    else:
        print("[ERROR] Both amp=False and amp=True failed; cannot run EAU smoke!", flush=True)

    # Derive evidence-backed DEC-U01 / DEC-U02 / DEC-U03 recommendation per Playbook D & OS §1.6
    fp32_ok = (
        res_fp32["status"] == "PASS"
        and res_fp32.get("finite_losses", False)
        and res_fp32.get("peak_reserved_gib", 99.0) <= (gpu_vram_gib - 0.5)
        and res_fp32.get("projected_100ep_hrs_per_model", 99.0) <= 2.2
    )
    amp_ok = (
        res_amp["status"] == "PASS"
        and res_amp.get("finite_losses", False)
        and res_amp.get("peak_reserved_gib", 99.0) <= (gpu_vram_gib - 0.5)
    )
    if fp32_ok:
        rec_dec_u02 = "Opt A: amp=False (FP32) — fits T4 VRAM & <=2.2h/model"
        rec_dec_u01 = "Opt A: imgsz=1280 across all 3 seeds (dual-Kaggle quota)"
    elif amp_ok:
        rec_dec_u02 = "Opt B: amp=True uniformly (Playbook D + DEV-0002) — FP32 exceeded VRAM or >2.2h/model"
        rec_dec_u01 = "Opt A: imgsz=1280 across all 3 seeds via amp=True (dual-Kaggle quota)"
    else:
        rec_dec_u02 = "Investigate batch=4 or imgsz=640 fallback"
        rec_dec_u01 = "Opt B: imgsz=640 fallback across all 3 seeds"

    total_wall_sec = round(time.time() - t_start, 2)
    summary = {
        "step_id": "STEP-U12",
        "template_id": "TU09",
        "timestamp_utc": _utc_now(),
        "git_commit": commit,
        "gpu_name": props.name,
        "gpu_vram_gib": gpu_vram_gib,
        "torch": torch.__version__,
        "cuda": torch.version.cuda,
        "ultralytics": ultralytics.__version__,
        "dataset_rows": len(df_raw),
        "smoke_workdir": str(smoke_root),
        "production_workdir_untouched": not prod_workdir.exists(),
        "total_smoke_wall_seconds": total_wall_sec,
        "total_smoke_gpu_hours": round(total_wall_sec / 3600.0, 3),
        f"train_benchmark_{active_imgsz}px": {
            "amp_false": {k: v for k, v in res_fp32.items() if k != "model_path"},
            "amp_true": {k: v for k, v in res_amp.items() if k != "model_path"},
        },
        "eau_1ep_smoke_base_source": chosen_tag,
        f"eau_1ep_smoke_{active_imgsz}px": eau_results,
        "decision_recommendations": {
            "DEC-U01": rec_dec_u01,
            "DEC-U02": rec_dec_u02,
            "DEC-U03": "Opt A: Retain fliplr=0.5 (HC01-HC05 are side-invariant non-FDI labels; matches methods.py)",
        },
    }

    out_json = smoke_root / "smoke_benchmark_summary.json"
    out_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    # Purge temporary smoke weights by default so smoke checkpoints are never accidentally reused
    if not args.keep_weights:
        for sub in ("train_amp_false", "train_amp_true", "eau_smoke", "pooled", "lists"):
            p = smoke_root / sub
            if p.exists():
                shutil.rmtree(p)

    print("\n================ STEP-U12 SMOKE_BENCHMARK_SUMMARY.JSON ================", flush=True)
    print(json.dumps(summary, indent=2), flush=True)
    print("=======================================================================", flush=True)
    print(f"Saved summary to: {out_json}", flush=True)

    all_eau_pass = bool(eau_results) and all(v.get("status") == "PASS" for v in eau_results.values())
    any_train_pass = (res_fp32["status"] == "PASS") or (res_amp["status"] == "PASS")
    return 0 if (any_train_pass and all_eau_pass) else 1


if __name__ == "__main__":
    sys.exit(main())
