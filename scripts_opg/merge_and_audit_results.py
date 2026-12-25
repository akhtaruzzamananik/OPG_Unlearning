"""Universal JSONL shard merger, integrity auditor, and unmodified summarise.py driver (STEP-U19 & STEP-U23).

Merges one or more per-GPU / per-seed `results*.jsonl` shards into a canonical deduplicated off-Git
`results.jsonl`, enforces:
  1. Zero duplicate `(seed, request, method)` keys (optional `--allow-identical-dups` deduplicates identical rows
     while still failing on any conflicting duplicate).
  2. Exact expected row count dynamically derived from `study_opg.yaml` (accounting for `probe_style`,
     `probe_selfstyle` [DEV-0003], `suppress` class-only skipping, and always-emitted `gold`).
  3. Cross-seed symmetry across all requested `--seeds`.
  4. Zero unexpected NaNs on primary endpoints (`F, N, R, dF, dN, dR` on site/sample; `Fc, Fr, R, dFc, dFr, dR` on class).
  5. Complete 4-point relearn curves `[ep0, ep1, ep2, ep3]` for every method in `relearn.methods` + `original` + `gold`.
  6. Cryptographic `Rule 4` verification that `odunlearn/odunlearn/stats.py` matches `odunlearn_original_snapshot.zip`
     100% before invoking unmodified `odunlearn/scripts/summarise.py`.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

import pandas as pd
import yaml

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
OD_ROOT = UNLEARN_ROOT / "odunlearn"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_normalized_text(data: bytes) -> str:
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def verify_rule4_stats_intact(root: Path) -> str:
    snap_zip = root / "00_Protocol" / "odunlearn_original_snapshot.zip"
    live_stats = root / "odunlearn" / "odunlearn" / "stats.py"
    with zipfile.ZipFile(snap_zip, "r") as zf:
        cands = [n for n in zf.namelist() if n.endswith("odunlearn/stats.py")]
        assert cands, "odunlearn/stats.py missing in odunlearn_original_snapshot.zip"
        snap_hash = sha256_normalized_text(zf.read(cands[0]))
    live_hash = sha256_normalized_text(live_stats.read_bytes())
    assert snap_hash == live_hash, f"RULE 4 VIOLATION: stats.py hash {live_hash} != snapshot {snap_hash}"
    return live_hash


def expected_keys_from_config(
    cfg: dict,
    seeds: list[int],
    only_requests: list[str] | None = None,
    only_methods: list[str] | None = None,
) -> set[tuple[int, str, str]]:
    """Compute the exact set of `(seed, rid, method)` rows emitted by unmodified `Study.run()`."""
    methods = list((cfg.get("methods") or {}).keys())
    has_probe_style = "probe_style" in methods
    has_probe_selfstyle = "probe_selfstyle" in methods
    req_filter = set(only_requests) if only_requests else None
    meth_filter = set(only_methods) if only_methods else None

    expected: set[tuple[int, str, str]] = set()
    for seed in seeds:
        for q in cfg["requests"]:
            kind, target = q["kind"], q["target"]
            if kind == "site":
                rid = f"site-{target}"
            elif kind == "class":
                rid = f"class-{target}"
            elif kind == "sample":
                rid = f"sample-{float(target):g}-s{seed}"
            else:
                raise ValueError(f"Unknown request kind: {kind}")
            if req_filter is not None and rid not in req_filter:
                continue
            # runner.py always emits gold + probe_style/probe_selfstyle (when present in config methods) for site requests
            expected.add((seed, rid, "gold"))
            if kind == "site" and has_probe_style:
                expected.add((seed, rid, "probe_style"))
            if kind == "site" and has_probe_selfstyle:
                expected.add((seed, rid, "probe_selfstyle"))
            for m in methods:
                if m in ("probe_style", "probe_selfstyle"):
                    continue
                if meth_filter is not None and m not in meth_filter:
                    continue
                if m.split("@")[0] == "suppress" and kind != "class":
                    continue
                if m.split("@")[0] == "eau_v2" and kind == "class":
                    continue
                expected.add((seed, rid, m))
    return expected


def load_and_merge_shards(
    input_paths: list[Path],
    allow_identical_dups: bool = False,
) -> tuple[list[dict], int]:
    merged: dict[tuple[int, str, str], dict] = {}
    dup_count = 0
    for path in input_paths:
        if not path.exists():
            raise FileNotFoundError(f"Missing input shard: {path}")
        for ln_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if not line.strip():
                continue
            row = json.loads(line)
            key = (int(row["seed"]), str(row["request"]), str(row["method"]))
            if key in merged:
                dup_count += 1
                if not allow_identical_dups:
                    raise ValueError(f"Duplicate key {key} detected at {path}:{ln_no} (RISK-U08)!")
                prev_metrics = json.dumps(merged[key].get("metrics"), sort_keys=True)
                curr_metrics = json.dumps(row.get("metrics"), sort_keys=True)
                if prev_metrics != curr_metrics:
                    raise ValueError(f"CONFLICTING duplicate metrics for key {key} at {path}:{ln_no}!")
                continue
            merged[key] = row
    ordered = [merged[k] for k in sorted(merged)]
    return ordered, dup_count


def main() -> int:
    ap = argparse.ArgumentParser(description="Merge and audit EAU JSONL result shards and invoke unmodified summarise.py.")
    ap.add_argument("--inputs", nargs="+", required=True, help="One or more input results*.jsonl shards.")
    ap.add_argument("--config", default=str(OD_ROOT / "configs" / "study_opg.yaml"), help="Study YAML path.")
    ap.add_argument("--seeds", type=int, nargs="+", default=[0], help="Expected seed indices (e.g. 0 or 0 1 2).")
    ap.add_argument("--only-requests", nargs="*", default=None, help="Optional request filter for partial checks.")
    ap.add_argument("--only-methods", nargs="*", default=None, help="Optional method filter for partial checks.")
    ap.add_argument("--allow-identical-dups", action="store_true", help="Deduplicate identical rows across overlapping shards.")
    ap.add_argument("--skip-expected-check", action="store_true", help="Skip strict complete-grid row count check.")
    ap.add_argument("--out-jsonl", required=True, help="Merged off-Git JSONL output path.")
    ap.add_argument("--report-dir", required=True, help="Output directory for unmodified scripts/summarise.py.")
    ap.add_argument("--manifest-out", default=None, help="Optional Git-tracked manifest JSON path.")
    ap.add_argument("--provenance-out", default=None, help="Optional off-Git run_provenance.json path (Rule 3).")
    args = ap.parse_args()

    stats_sha = verify_rule4_stats_intact(UNLEARN_ROOT)
    cfg_path = Path(args.config).resolve()
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    input_paths = [Path(p).resolve() for p in args.inputs]

    rows, dup_count = load_and_merge_shards(input_paths, allow_identical_dups=args.allow_identical_dups)
    actual_keys = {(int(r["seed"]), str(r["request"]), str(r["method"])) for r in rows}

    if not args.skip_expected_check:
        expected_keys = expected_keys_from_config(cfg, args.seeds, args.only_requests, args.only_methods)
        missing = sorted(expected_keys - actual_keys)
        extra = sorted(actual_keys - expected_keys)
        if missing or extra:
            raise AssertionError(
                f"Grid completeness mismatch: expected {len(expected_keys)} rows, got {len(actual_keys)}. "
                f"Missing ({len(missing)}): {missing[:8]} | Extra ({len(extra)}): {extra[:8]}"
            )

    # Check relearn curve length for every expected relearn method
    relearn_cfg = cfg.get("relearn") or {}
    relearn_epochs = int(relearn_cfg.get("epochs", 0))
    relearn_methods = set(relearn_cfg.get("methods") or []) | {"original", "gold"}
    relearn_checked = 0
    if relearn_epochs > 0:
        for r in rows:
            if r["method"] in relearn_methods:
                cur = r.get("relearn")
                assert isinstance(cur, list) and len(cur) == relearn_epochs + 1, (
                    f"Invalid relearn curve for {(r['seed'], r['request'], r['method'])}: {cur}"
                )
                relearn_checked += 1

    # Write merged canonical JSONL
    out_jsonl = Path(args.out_jsonl).resolve()
    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    out_jsonl.write_text("\n".join(json.dumps(r, default=float) for r in rows) + "\n", encoding="utf-8")

    # Invoke unmodified odunlearn/scripts/summarise.py (Rule 4)
    report_dir = Path(args.report_dir).resolve()
    report_dir.mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, str(OD_ROOT / "scripts" / "summarise.py"), str(out_jsonl), "--out", str(report_dir)]
    print(f"[MERGE-AUDIT] Running unmodified summarise.py: {' '.join(cmd)}", flush=True)
    subprocess.run(cmd, cwd=str(OD_ROOT), check=True)

    # Audit generated CSV/JSON outputs
    flat = pd.read_csv(report_dir / "results_flat.csv")
    ep = pd.read_csv(report_dir / "endpoints.csv")
    hyp = json.loads((report_dir / "hypotheses.json").read_text(encoding="utf-8"))
    assert len(flat) == len(rows), f"results_flat.csv rows ({len(flat)}) != merged JSONL ({len(rows)})"

    non_class = flat[flat["kind"] != "class"]
    for col in ("F", "N", "R", "dF", "dN", "dR"):
        if col in non_class.columns and len(non_class):
            n_nan = int(non_class[col].isna().sum())
            assert n_nan == 0, f"Unexpected NaN on site/sample column {col}: {n_nan}"

    cls_df = flat[flat["kind"] == "class"]
    for col in ("Fc", "Fr", "R", "dFc", "dFr", "dR"):
        if col in cls_df.columns and len(cls_df):
            n_nan = int(cls_df[col].isna().sum())
            assert n_nan == 0, f"Unexpected NaN on class column {col}: {n_nan}"

    commit = subprocess.check_output(["git", "-C", str(UNLEARN_ROOT), "rev-parse", "HEAD"], text=True).strip()
    meta = {
        "generated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "git_commit": commit,
        "config_path": cfg_path.relative_to(UNLEARN_ROOT).as_posix() if cfg_path.is_relative_to(UNLEARN_ROOT) else str(cfg_path),
        "config_sha256": sha256_file(cfg_path),
        "stats_py_normalized_sha256": stats_sha,
        "seeds": args.seeds,
        "input_shards": [{"name": p.name, "sha256": sha256_file(p)} for p in input_paths],
        "merged_jsonl_sha256": sha256_file(out_jsonl),
        "total_rows": len(rows),
        "endpoints_rows": len(ep),
        "duplicate_rows_collapsed": dup_count,
        "relearn_curves_verified": relearn_checked,
        "hypotheses": hyp,
    }

    if args.manifest_out:
        mp = Path(args.manifest_out).resolve()
        mp.parent.mkdir(parents=True, exist_ok=True)
        mp.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    if args.provenance_out:
        pp = Path(args.provenance_out).resolve()
        pp.parent.mkdir(parents=True, exist_ok=True)
        pp.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

    print(
        f"\nMERGE & AUDIT = PASS | rows={len(rows)} | endpoints={len(ep)} | "
        f"relearn_verified={relearn_checked} | rule4_stats_sha={stats_sha[:16]}..."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
