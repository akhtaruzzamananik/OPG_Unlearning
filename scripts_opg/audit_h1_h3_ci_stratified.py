"""DEV-0003 (Item 5) Pre-Registered Gate-2 Auditor: GroupID-Bootstrap CI Site Counting & Site-D Stratification.

Governing deviation (`00_Protocol/deviation_log.md`, DEV-0003 item 5 — logged & implemented BEFORE Seed 0/1
unlearning results are read; `odunlearn/odunlearn/stats.py` remains 100% untouched per Rule 4):
  1. H1 and H3 count a site as a win ONLY when its paired GroupID-bootstrap 95% CI excludes zero;
     UNDECIDED sites are reported transparently and NOT counted as wins.
  2. Site D (53.0% of training images) is reported separately as the majority-site stress-test case in every
     site-level table, and H1/H3 are additionally reported on the 5 non-majority sites (A, B, C, E, F).

Methodological alignment with unmodified `odunlearn/odunlearn/stats.py`:
  - Per site S and seed s:
      F = mAP@50 on forget-site training images (`records_forget.pkl`)
      N = mAP@50 on forget-site held-out images (`records_nonmember.pkl`)
      R = mAP@50 on retained-site test images (`records_test_retain.pkl`)
      A = uncalibrated membership AUC (`-loss`, exact Mann-Whitney U matching `mia.attack`)
      dX(m) = X(m) - X(gold)
      score(m) = mean(|dF(m)|, |dN(m)|, |dA(m)|)
  - Paired GroupID bootstrap (B = 1000, identical GroupID resamples across all methods & seeds simultaneously):
      * H1: `thr = max(2 * sd_seed(F_gold), 0.02)` (exact `stats.py:104`).
        `h1_margin = mean_seed(|F_orig - F_gold|) - thr`.
        PASS iff 95% CI lower bound of `h1_margin > 0` (and signed `F_orig - F_gold` 95% CI excludes 0);
        FAIL iff 95% CI upper bound of `h1_margin < 0`; else UNDECIDED.
      * H3: `h3_margin = mean_seed(score(ours)) - min_{b in present BASELINES} mean_seed(score(b))`
        and `util_abs = mean_seed(|dR(ours)|)`.
        PASS iff 95% CI upper bound of `h3_margin < 0` AND point `util_abs <= util_tol` (and 95% CI lower bound
        of `util_abs <= util_tol`);
        FAIL iff 95% CI lower bound of `h3_margin > 0` OR 95% CI lower bound of `util_abs > util_tol`;
        else UNDECIDED.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import pickle
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
OD_ROOT = UNLEARN_ROOT / "odunlearn"
sys.path.insert(0, str(OD_ROOT))

from odunlearn.evaluate import summarise  # noqa: E402
from odunlearn.mia import attack as mia_attack  # noqa: E402
from odunlearn.stats import BASELINES  # noqa: E402
from ultralytics.utils.metrics import compute_ap  # noqa: E402


def _load_pkl(path: Path) -> list[dict]:
    with path.open("rb") as f:
        return pickle.load(f)


def _build_map50_index(recs_ordered: list[dict]) -> dict[int, tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]]:
    """Pre-sort per-class predictions once into TP/FP buckets for exact (0.00e+00 diff) O(K) weighted mAP@50."""
    all_c = sorted({int(c) for r in recs_ordered for c in r["tcls"]})
    per_cls: dict[int, tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = {}
    for c in all_c:
        n_gt = np.array([int((r["tcls"] == c).sum()) for r in recs_ordered], dtype=np.int64)
        imgs, confs, tps = [], [], []
        for idx, r in enumerate(recs_ordered):
            mask = r["pcls"] == c
            if mask.any():
                k = int(mask.sum())
                imgs.append(np.full(k, idx, dtype=np.int32))
                confs.append(r["conf"][mask])
                tps.append(r["tp"][mask, 0].astype(np.int8))
        if not confs:
            empty = np.zeros(0, dtype=np.int32)
            per_cls[c] = (n_gt, empty, empty, empty)
            continue
        img_arr = np.concatenate(imgs)
        conf_arr = np.concatenate(confs)
        tp_arr = np.concatenate(tps)
        order = np.argsort(-conf_arr, kind="mergesort")
        img_arr = img_arr[order]
        tp_arr = tp_arr[order]
        tp_pos = np.flatnonzero(tp_arr == 1)
        if tp_pos.size == 0:
            empty = np.zeros(0, dtype=np.int32)
            per_cls[c] = (n_gt, empty, empty, empty)
            continue
        tp_img = img_arr[tp_pos]
        fp_pos = np.flatnonzero(tp_arr == 0)
        fp_pos = fp_pos[fp_pos < tp_pos[-1]]
        fp_bucket = np.searchsorted(tp_pos, fp_pos).astype(np.int32)
        fp_img = img_arr[fp_pos]
        per_cls[c] = (n_gt, tp_img, fp_img, fp_bucket)
    return per_cls


def _fast_map50(per_cls: dict[int, tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]], weights: np.ndarray) -> float:
    """Exact mAP@50 for an integer-weighted bootstrap resample (0.00e+00 diff vs odunlearn.evaluate.summarise)."""
    aps: list[float] = []
    eps = 1e-16
    for _c, (n_gt, tp_img, fp_img, fp_bucket) in per_cls.items():
        n_l = int(np.dot(weights, n_gt))
        if n_l == 0:
            continue
        K = tp_img.size
        if K == 0:
            aps.append(0.0)
            continue
        w_tp = weights[tp_img]
        nz = w_tp > 0
        if not nz.any():
            aps.append(0.0)
            continue
        tpc = np.cumsum(w_tp)
        if fp_img.size:
            fpc = np.cumsum(np.bincount(fp_bucket, weights=weights[fp_img], minlength=K))
        else:
            fpc = np.zeros(K, dtype=np.float64)
        idx_nz = np.flatnonzero(nz)
        tpc_nz = tpc[idx_nz]
        fpc_nz = fpc[idx_nz]
        prev_fpc = np.concatenate(([0.0], fpc_nz[:-1]))
        has_fp_gap = fpc_nz > prev_fpc
        rec_tp = tpc_nz / (n_l + eps)
        pre_tp = tpc_nz / (tpc_nz + fpc_nz)
        if has_fp_gap.any():
            prev_rec = np.concatenate(([0.0], rec_tp[:-1]))
            n_pt = rec_tp.size
            m_rec = np.empty(n_pt * 2, dtype=np.float64)
            m_pre = np.empty(n_pt * 2, dtype=np.float64)
            m_rec[0::2] = prev_rec
            m_pre[0::2] = np.where(has_fp_gap, 0.0, pre_tp)
            m_rec[1::2] = rec_tp
            m_pre[1::2] = pre_tp
            ap, _, _ = compute_ap(m_rec, m_pre)
        else:
            ap, _, _ = compute_ap(rec_tp, pre_tp)
        aps.append(float(ap))
    return float(np.mean(aps)) if aps else float("nan")


def _fast_auc_neg_loss(member_recs: list[dict], nonmember_recs: list[dict]) -> float:
    """Exact uncalibrated MIA AUC matching `odunlearn.mia.attack` (`score = -loss`)."""
    sm = np.array([-r["loss"] for r in member_recs if "loss" in r], dtype=np.float64)
    sn = np.array([-r["loss"] for r in nonmember_recs if "loss" in r], dtype=np.float64)
    nm, nn = len(sm), len(sn)
    if nm < 2 or nn < 2:
        return float("nan")
    s = np.concatenate([sm, sn])
    if np.allclose(s, s[0]):
        return 0.5
    ranks = rankdata(s)
    u = ranks[:nm].sum() - nm * (nm + 1) / 2.0
    return float(u / (nm * nn))


def _norm_rel_key(path_str: str) -> str:
    """Normalize absolute/cross-worker pooled image paths to stable '<site>/<split>/<file>' keys."""
    s = str(path_str).replace("\\", "/")
    marker = "pooled/images/"
    if marker in s:
        return s.split(marker, 1)[1]
    return Path(s).name


def _group_index(files: list[str], groups: dict[str, str]) -> tuple[list[str], dict[str, list[str]]]:
    by_g: dict[str, list[str]] = {}
    for f in files:
        by_g.setdefault(groups.get(f, f), []).append(f)
    return list(by_g.keys()), by_g


def _ci95(arr: list[float]) -> tuple[float, float]:
    vals = np.array([x for x in arr if np.isfinite(x)], dtype=np.float64)
    if vals.size == 0:
        return float("nan"), float("nan")
    return float(np.quantile(vals, 0.025)), float(np.quantile(vals, 0.975))


def _audit_one_site(
    site: str,
    workdir: Path,
    seeds: list[int],
    groups: dict[str, str],
    ours: str,
    baselines: list[str],
    B: int,
    util_tol: float,
    boot_seed: int,
) -> dict:
    # Discover methods present consistently across all requested seeds for this site
    candidate_methods = ["gold", "original", ours] + [b for b in baselines if b != ours]
    present_methods: list[str] = []
    loaded: dict[int, dict[str, dict[str, dict[str, dict]]]] = {s: {} for s in seeds}

    for m in candidate_methods:
        ok = True
        for s in seeds:
            mdir = workdir / f"seed{s}" / f"site-{site}" / m
            if not all((mdir / f"records_{sp}.pkl").exists() for sp in ("forget", "nonmember", "test_retain")):
                ok = False
                break
        if ok:
            present_methods.append(m)
            for s in seeds:
                mdir = workdir / f"seed{s}" / f"site-{site}" / m
                loaded[s][m] = {
                    sp: {_norm_rel_key(r["file"]): r for r in _load_pkl(mdir / f"records_{sp}.pkl")}
                    for sp in ("forget", "nonmember", "test_retain")
                }

    if "gold" not in present_methods or "original" not in present_methods:
        return {"site": site, "status": "MISSING", "present_methods": present_methods}

    present_baselines = [b for b in baselines if b in present_methods]
    has_h3 = (ours in present_methods) and (len(present_baselines) > 0)

    # Common file sets across all present methods and seeds
    files_by_split: dict[str, list[str]] = {}
    groups_by_split: dict[str, tuple[list[str], dict[str, list[int]]]] = {}
    for sp in ("forget", "nonmember", "test_retain"):
        common = set.intersection(*[set(loaded[s][m][sp]) for s in seeds for m in present_methods])
        flist = sorted(common)
        assert flist, f"Empty file intersection on site-{site} split={sp} across methods={present_methods}"
        files_by_split[sp] = flist
        f_to_idx = {f: i for i, f in enumerate(flist)}
        gkeys, byg_files = _group_index(flist, groups)
        groups_by_split[sp] = (gkeys, {g: [f_to_idx[f] for f in fs] for g, fs in byg_files.items()})

    # Pre-build exact mAP@50 indices & neg-loss arrays once per (seed, method, split)
    map_idx: dict[int, dict[str, dict[str, dict]]] = {s: {} for s in seeds}
    neg_loss: dict[int, dict[str, dict[str, np.ndarray]]] = {s: {} for s in seeds}
    for s in seeds:
        for m in present_methods:
            map_idx[s][m] = {}
            neg_loss[s][m] = {}
            for sp in ("forget", "nonmember", "test_retain"):
                recs_ord = [loaded[s][m][sp][f] for f in files_by_split[sp]]
                map_idx[s][m][sp] = _build_map50_index(recs_ord)
                if sp in ("forget", "nonmember"):
                    neg_loss[s][m][sp] = np.array(
                        [-r["loss"] if "loss" in r else float("nan") for r in recs_ord], dtype=np.float64
                    )

    # Verify exact parity (<1e-9) for BOTH fast mAP@50 and fast Mann-Whitney U AUC on point data
    ones_f = np.ones(len(files_by_split["forget"]), dtype=np.int64)
    ones_n = np.ones(len(files_by_split["nonmember"]), dtype=np.int64)
    ones_r = np.ones(len(files_by_split["test_retain"]), dtype=np.int64)
    for s in seeds:
        f_orig = [loaded[s]["original"]["forget"][f] for f in files_by_split["forget"]]
        n_orig = [loaded[s]["original"]["nonmember"][f] for f in files_by_split["nonmember"]]
        ref_auc = mia_attack(f_orig, n_orig)["auc"]
        fast_auc = _fast_auc_neg_loss(f_orig, n_orig)
        if np.isfinite(ref_auc) and np.isfinite(fast_auc):
            assert abs(ref_auc - fast_auc) < 1e-9, f"AUC parity mismatch: {ref_auc} vs {fast_auc}"
        ref_m50 = summarise(f_orig)["mAP50"]
        fast_m50 = _fast_map50(map_idx[s]["original"]["forget"], ones_f)
        if np.isfinite(ref_m50) and np.isfinite(fast_m50):
            assert abs(ref_m50 - fast_m50) < 1e-9, f"mAP50 parity mismatch: {ref_m50} vs {fast_m50}"

    def _fast_auc_weighted(sm_all: np.ndarray, wf: np.ndarray, sn_all: np.ndarray, wn: np.ndarray) -> float:
        sm = np.repeat(sm_all, wf)
        sn = np.repeat(sn_all, wn)
        sm = sm[np.isfinite(sm)]
        sn = sn[np.isfinite(sn)]
        nm, nn = sm.size, sn.size
        if nm < 2 or nn < 2:
            return float("nan")
        s_all = np.concatenate([sm, sn])
        if np.allclose(s_all, s_all[0]):
            return 0.5
        ranks = rankdata(s_all)
        u = ranks[:nm].sum() - nm * (nm + 1) / 2.0
        return float(u / (nm * nn))

    def _eval_weights(wf: np.ndarray, wn: np.ndarray, wr: np.ndarray) -> dict:
        per_seed = {}
        for s in seeds:
            sm = {}
            for m in present_methods:
                sm[m] = {
                    "F": _fast_map50(map_idx[s][m]["forget"], wf),
                    "N": _fast_map50(map_idx[s][m]["nonmember"], wn),
                    "R": _fast_map50(map_idx[s][m]["test_retain"], wr),
                    "A": _fast_auc_weighted(neg_loss[s][m]["forget"], wf, neg_loss[s][m]["nonmember"], wn),
                }
            per_seed[s] = sm
        return per_seed

    pt = _eval_weights(ones_f, ones_n, ones_r)
    gold_f_vals = [pt[s]["gold"]["F"] for s in seeds]
    gold_sd = float(np.std(gold_f_vals, ddof=1)) if len(gold_f_vals) >= 2 else 0.0
    h1_thr = max(2.0 * (gold_sd if np.isfinite(gold_sd) else 0.0), 0.02)

    def _extract_stats(eval_by_seed: dict) -> tuple[float, float, float | None, float | None, dict[str, float]]:
        orig_signed = float(np.mean([eval_by_seed[s]["original"]["F"] - eval_by_seed[s]["gold"]["F"] for s in seeds]))
        orig_abs = float(np.mean([abs(eval_by_seed[s]["original"]["F"] - eval_by_seed[s]["gold"]["F"]) for s in seeds]))
        h1_margin = orig_abs - h1_thr

        scores: dict[str, float] = {}
        if has_h3:
            for m in [ours] + present_baselines:
                s_vals = []
                for s in seeds:
                    parts = [
                        abs(eval_by_seed[s][m][k] - eval_by_seed[s]["gold"][k])
                        for k in ("F", "N", "A")
                        if np.isfinite(eval_by_seed[s][m][k]) and np.isfinite(eval_by_seed[s]["gold"][k])
                    ]
                    if parts:
                        s_vals.append(float(np.mean(parts)))
                scores[m] = float(np.mean(s_vals)) if s_vals else float("nan")
            best_base = min(scores[b] for b in present_baselines)
            h3_margin = scores[ours] - best_base
            util_abs = float(np.mean([abs(eval_by_seed[s][ours]["R"] - eval_by_seed[s]["gold"]["R"]) for s in seeds]))
            return h1_margin, orig_signed, h3_margin, util_abs, scores
        return h1_margin, orig_signed, None, None, scores

    pt_h1_margin, pt_orig_signed, pt_h3_margin, pt_util_abs, pt_scores = _extract_stats(pt)

    # Paired GroupID bootstrap (identical group resamples across every method & seed)
    rng = np.random.default_rng(boot_seed)
    h1_margins, h1_signeds, h3_margins, util_abss = [], [], [], []
    keys_f, byg_f = groups_by_split["forget"]
    keys_n, byg_n = groups_by_split["nonmember"]
    keys_r, byg_r = groups_by_split["test_retain"]

    n_f, n_n, n_r = len(files_by_split["forget"]), len(files_by_split["nonmember"]), len(files_by_split["test_retain"])
    for _ in range(B):
        pick_f = [i for idx in rng.integers(0, len(keys_f), len(keys_f)) for i in byg_f[keys_f[idx]]]
        pick_n = [i for idx in rng.integers(0, len(keys_n), len(keys_n)) for i in byg_n[keys_n[idx]]]
        pick_r = [i for idx in rng.integers(0, len(keys_r), len(keys_r)) for i in byg_r[keys_r[idx]]]
        wf = np.bincount(pick_f, minlength=n_f)
        wn = np.bincount(pick_n, minlength=n_n)
        wr = np.bincount(pick_r, minlength=n_r)
        ev = _eval_weights(wf, wn, wr)
        m1, s1, m3, u3, _ = _extract_stats(ev)
        h1_margins.append(m1)
        h1_signeds.append(s1)
        if m3 is not None and u3 is not None:
            h3_margins.append(m3)
            util_abss.append(u3)

    h1_ci = _ci95(h1_margins)
    h1_signed_ci = _ci95(h1_signeds)
    signed_excludes_zero = (h1_signed_ci[0] > 0) or (h1_signed_ci[1] < 0)
    if h1_ci[0] > 0 and signed_excludes_zero:
        h1_verdict = "PASS"
    elif h1_ci[1] < 0:
        h1_verdict = "FAIL"
    else:
        h1_verdict = "UNDECIDED"

    h3_block = None
    if has_h3:
        h3_ci = _ci95(h3_margins)
        util_ci = _ci95(util_abss)
        if h3_ci[1] < 0 and pt_util_abs <= util_tol and util_ci[0] <= util_tol:
            h3_verdict = "PASS"
        elif h3_ci[0] > 0 or util_ci[0] > util_tol:
            h3_verdict = "FAIL"
        else:
            h3_verdict = "UNDECIDED"
        best_base_name = min(present_baselines, key=lambda b: pt_scores[b])
        h3_block = {
            "verdict": h3_verdict,
            "ours": ours,
            "best_baseline": best_base_name,
            "score_ours": round(pt_scores[ours], 5),
            "score_best_baseline": round(pt_scores[best_base_name], 5),
            "h3_margin_point": round(float(pt_h3_margin), 5),
            "h3_margin_ci95": [round(h3_ci[0], 5), round(h3_ci[1], 5)],
            "util_abs_dR_point": round(float(pt_util_abs), 5),
            "util_abs_dR_ci95": [round(util_ci[0], 5), round(util_ci[1], 5)],
            "util_tol": util_tol,
            "all_method_scores": {k: round(v, 5) for k, v in sorted(pt_scores.items())},
        }

    return {
        "site": site,
        "is_majority_site_D": (site == "D"),
        "status": "OK",
        "seeds": seeds,
        "n_images": {sp: len(files_by_split[sp]) for sp in ("forget", "nonmember", "test_retain")},
        "n_groups": {sp: len(groups_by_split[sp][0]) for sp in ("forget", "nonmember", "test_retain")},
        "present_methods": present_methods,
        "F_original_mean": round(float(np.mean([pt[s]["original"]["F"] for s in seeds])), 5),
        "F_gold_mean": round(float(np.mean([pt[s]["gold"]["F"] for s in seeds])), 5),
        "A_original_mean": round(float(np.mean([pt[s]["original"]["A"] for s in seeds])), 5),
        "A_gold_mean": round(float(np.mean([pt[s]["gold"]["A"] for s in seeds])), 5),
        "H1": {
            "verdict": h1_verdict,
            "threshold": round(h1_thr, 5),
            "signed_dF_point": round(pt_orig_signed, 5),
            "signed_dF_ci95": [round(h1_signed_ci[0], 5), round(h1_signed_ci[1], 5)],
            "margin_above_thr_point": round(pt_h1_margin, 5),
            "margin_above_thr_ci95": [round(h1_ci[0], 5), round(h1_ci[1], 5)],
        },
        "H3": h3_block,
    }


def _aggregate_subset(site_results: dict[str, dict], subset: list[str], key: str) -> dict:
    verdicts = []
    for s in subset:
        r = site_results.get(s, {})
        blk = r.get(key) if r.get("status") == "OK" else None
        verdicts.append(blk["verdict"] if isinstance(blk, dict) else "MISSING")
    n_total = len(subset)
    n_pass = verdicts.count("PASS")
    n_fail = verdicts.count("FAIL")
    n_undec = verdicts.count("UNDECIDED")
    n_miss = verdicts.count("MISSING")
    req_wins = max(1, int(math.ceil(2 * n_total / 3)))
    decision = "SUPPORTED" if n_pass >= req_wins else ("NOT_ASSESSED" if n_miss == n_total else "NOT_SUPPORTED")
    return {
        "sites": subset,
        "required_wins_two_thirds": req_wins,
        "PASS": n_pass,
        "FAIL": n_fail,
        "UNDECIDED": n_undec,
        "MISSING": n_miss,
        "decision": decision,
    }


def _render_markdown(report: dict) -> str:
    lines = [
        "# DEV-0003 (Item 5) GroupID-Bootstrap CI & Site-D Majority-Stratified Audit (`H1` & `H3`)",
        "",
        f"- **Generated UTC:** `{report['generated_utc']}` | **Seeds:** `{report['seeds']}` | **Bootstrap `B`:** `{report['B']}` | **Ours:** `{report['ours']}` | **`util_tol`:** `{report['util_tol']}`",
        "- **Rule 4 Compliance:** Unmodified `odunlearn/odunlearn/stats.py` untouched; this separate pre-registered auditor enforces DEV-0003 item #5 (CI excludes zero -> win; `UNDECIDED` reported, never counted as win; `Site D` reported separately as the `53%` majority-site case).",
        "",
        "## 1. Stratified Hypothesis Summary (`A, B, C, E, F` vs `Site D` Majority vs All `6` Sites)",
        "",
        "| Stratum | Sites | `H1` (`PASS / FAIL / UNDEC`) | `H1` Decision | `H3` (`PASS / FAIL / UNDEC`) | `H3` Decision |",
        "| :--- | :--- | :---: | :---: | :---: | :---: |",
    ]
    for label, key in (
        ("Non-Majority Clinical Sites (`47%` train)", "non_majority_ABCEF"),
        ("Majority-Site Stress Test (`53%` train)", "majority_D_only"),
        ("All `6` Sites Combined", "all_sites_ABCDEF"),
    ):
        h1 = report["summary"][key]["H1"]
        h3 = report["summary"][key]["H3"]
        lines.append(
            f"| **{label}** | `{','.join(h1['sites'])}` "
            f"| `{h1['PASS']} / {h1['FAIL']} / {h1['UNDECIDED']}` (req `{h1['required_wins_two_thirds']}`) | **`{h1['decision']}`** "
            f"| `{h3['PASS']} / {h3['FAIL']} / {h3['UNDECIDED']}` (req `{h3['required_wins_two_thirds']}`) | **`{h3['decision']}`** |"
        )

    lines.extend([
        "",
        "## 2. Per-Site `H1` & `H3` GroupID-Bootstrap 95% CIs (Site `D` Isolated Below)",
        "",
        "| Site | Stratum | `F_orig` | `F_gold` | `A_orig` (MIA) | `H1` Margin 95% CI | `H1` Verdict | `H3` (`ours - best_base`) 95% CI | `|dR_ours|` | `H3` Verdict |",
        "| :---: | :--- | ---: | ---: | ---: | :---: | :---: | :---: | ---: | :---: |",
    ])
    for s in [x for x in report["sites_order"] if x != "D"] + (["D"] if "D" in report["sites_order"] else []):
        r = report["sites"][s]
        strat = "MAJORITY (53%)" if s == "D" else "Standard"
        if r.get("status") != "OK":
            lines.append(f"| `{s}` | {strat} | — | — | — | — | `MISSING` | — | — | `MISSING` |")
            continue
        h1 = r["H1"]
        h3 = r["H3"]
        h3_ci_str = f"`[{h3['h3_margin_ci95'][0]:+.4f}, {h3['h3_margin_ci95'][1]:+.4f}]`" if h3 else "—"
        dr_str = f"`{h3['util_abs_dR_point']:.4f}`" if h3 else "—"
        h3_v = f"**`{h3['verdict']}`**" if h3 else "`N/A`"
        lines.append(
            f"| `{s}` | {strat} | `{r['F_original_mean']:.4f}` | `{r['F_gold_mean']:.4f}` | `{r['A_original_mean']:.4f}` "
            f"| `[{h1['margin_above_thr_ci95'][0]:+.4f}, {h1['margin_above_thr_ci95'][1]:+.4f}]` | **`{h1['verdict']}`** "
            f"| {h3_ci_str} | {dr_str} | {h3_v} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="DEV-0003 item #5: GroupID-CI H1/H3 auditor with Site-D stratification.")
    ap.add_argument("--workdir", required=True, help="Study workdir containing pooled/pooled_manifest.csv and seed<k>/.")
    ap.add_argument("--seeds", type=int, nargs="+", default=[0], help="Seeds to aggregate (e.g. 0 or 0 1 2).")
    ap.add_argument("--sites", nargs="+", default=["A", "B", "C", "D", "E", "F"])
    ap.add_argument("--ours", default="eau")
    ap.add_argument("--B", type=int, default=1000)
    ap.add_argument("--util-tol", type=float, default=0.03)
    ap.add_argument("--boot-seed", type=int, default=0)
    ap.add_argument("--out", required=True, help="Output directory for JSON, CSV, and Markdown reports.")
    args = ap.parse_args()

    wd = Path(args.workdir).resolve()
    pm = pd.read_csv(wd / "pooled" / "pooled_manifest.csv", dtype=str).fillna("")
    groups = {_norm_rel_key(img): grp for img, grp in zip(pm["pooled_image"], pm["group"])}

    site_results: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=min(len(args.sites), 6)) as pool:
        futs = {
            s: pool.submit(
                _audit_one_site,
                site=s,
                workdir=wd,
                seeds=args.seeds,
                groups=groups,
                ours=args.ours,
                baselines=list(BASELINES),
                B=args.B,
                util_tol=args.util_tol,
                boot_seed=args.boot_seed + idx,
            )
            for idx, s in enumerate(args.sites)
        }
        for s in args.sites:
            res = futs[s].result()
            site_results[s] = res
            if res["status"] == "OK":
                h3_v = res["H3"]["verdict"] if res["H3"] else "N/A"
                print(
                    f"  site-{s} ({'MAJORITY' if s == 'D' else 'standard':8s}): "
                    f"H1={res['H1']['verdict']:9s} (margin_CI={res['H1']['margin_above_thr_ci95']}) | "
                    f"H3={h3_v:9s} | A_orig={res['A_original_mean']:.3f}",
                    flush=True,
                )
            else:
                print(f"  site-{s}: MISSING ({res['present_methods']})", flush=True)

    non_maj = [s for s in args.sites if s != "D"]
    maj = [s for s in args.sites if s == "D"]
    summary = {
        "non_majority_ABCEF": {
            "H1": _aggregate_subset(site_results, non_maj, "H1"),
            "H3": _aggregate_subset(site_results, non_maj, "H3"),
        },
        "majority_D_only": {
            "H1": _aggregate_subset(site_results, maj, "H1") if maj else {"sites": [], "required_wins_two_thirds": 0, "PASS": 0, "FAIL": 0, "UNDECIDED": 0, "MISSING": 0, "decision": "NOT_ASSESSED"},
            "H3": _aggregate_subset(site_results, maj, "H3") if maj else {"sites": [], "required_wins_two_thirds": 0, "PASS": 0, "FAIL": 0, "UNDECIDED": 0, "MISSING": 0, "decision": "NOT_ASSESSED"},
        },
        "all_sites_ABCDEF": {
            "H1": _aggregate_subset(site_results, list(args.sites), "H1"),
            "H3": _aggregate_subset(site_results, list(args.sites), "H3"),
        },
    }

    report = {
        "deviation_id": "DEV-0003-item-5",
        "generated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "seeds": args.seeds,
        "sites_order": list(args.sites),
        "ours": args.ours,
        "B": args.B,
        "util_tol": args.util_tol,
        "summary": summary,
        "sites": site_results,
    }

    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "h1_h3_ci_stratified.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (out_dir / "h1_h3_ci_stratified.md").write_text(_render_markdown(report), encoding="utf-8")

    flat_rows = []
    for s in args.sites:
        r = site_results[s]
        if r.get("status") != "OK":
            flat_rows.append({"site": s, "stratum": "majority_D" if s == "D" else "non_majority", "status": "MISSING"})
            continue
        h1, h3 = r["H1"], r["H3"]
        flat_rows.append({
            "site": s,
            "stratum": "majority_D" if s == "D" else "non_majority",
            "status": "OK",
            "F_orig": r["F_original_mean"],
            "F_gold": r["F_gold_mean"],
            "A_orig": r["A_original_mean"],
            "A_gold": r["A_gold_mean"],
            "H1_thr": h1["threshold"],
            "H1_signed_dF": h1["signed_dF_point"],
            "H1_margin_lo": h1["margin_above_thr_ci95"][0],
            "H1_margin_hi": h1["margin_above_thr_ci95"][1],
            "H1_verdict": h1["verdict"],
            "H3_best_baseline": h3["best_baseline"] if h3 else "",
            "H3_margin_point": h3["h3_margin_point"] if h3 else np.nan,
            "H3_margin_lo": h3["h3_margin_ci95"][0] if h3 else np.nan,
            "H3_margin_hi": h3["h3_margin_ci95"][1] if h3 else np.nan,
            "H3_util_abs_dR": h3["util_abs_dR_point"] if h3 else np.nan,
            "H3_verdict": h3["verdict"] if h3 else "N/A",
        })
    pd.DataFrame(flat_rows).to_csv(out_dir / "h1_h3_site_table.csv", index=False)
    print(
        f"\nDEV-0003 CI STRATIFIED AUDIT COMPLETE -> {out_dir}\n"
        f"  Non-majority (A,B,C,E,F): H1={summary['non_majority_ABCEF']['H1']['decision']} | H3={summary['non_majority_ABCEF']['H3']['decision']}\n"
        f"  All 6 sites (A..F)      : H1={summary['all_sites_ABCDEF']['H1']['decision']} | H3={summary['all_sites_ABCDEF']['H3']['decision']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
