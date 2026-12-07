"""STEP-U17: Cryptographic Rule 1 config freezer emitting Template TU11 (`00_Protocol/gate1_config_freeze.json`).

Locks the exact SHA-256 digests of:
  - odunlearn/configs/study_opg.yaml   (checked automatically by validate_eau_repo.py under Rule 1)
  - odunlearn/configs/harmonise_opg.yaml
  - 03_Data_Custody/classes.csv
  - odunlearn/odunlearn/stats.py       (normalized LF SHA-256 verified against odunlearn_original_snapshot.zip, Rule 4)

IMPORTANT: Do NOT write `00_Protocol/gate1_config_freeze.json` until Ms Faiza Feroz signs off Gate 1 (STEP-U17).
Use `--dry-run` or `--out scratch/test_gate1_freeze.json` for pre-Gate-1 testing.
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

import yaml

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"

EXPECTED_CLASSES_SHA256 = "c3f91dfc8a27e5a0dc4ca6324676dbcb78bb8460112e36f84032b295694640af"
EXPECTED_HARMONISE_SHA256 = "89dfe4b3f516deb67bc3fd29bdeda4f588d701b4e592320b778717b9b3abb16a"
VALID_OUTCOMES = ("GO_H3", "KILL_STYLE_BENCHMARK", "ALTERNATIVE_PROXY", "INCONCLUSIVE_SUPERVISOR_BRANCH")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_normalized_text(data: bytes) -> str:
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def verify_rule4_stats_hash(root: Path) -> str:
    snap_zip = root / "00_Protocol" / "odunlearn_original_snapshot.zip"
    live_stats = root / "odunlearn" / "odunlearn" / "stats.py"
    if not snap_zip.exists():
        raise FileNotFoundError(f"Missing original snapshot zip: {snap_zip}")
    if not live_stats.exists():
        raise FileNotFoundError(f"Missing live stats.py: {live_stats}")
    with zipfile.ZipFile(snap_zip, "r") as zf:
        cands = [n for n in zf.namelist() if n.endswith("odunlearn/stats.py")]
        if not cands:
            raise RuntimeError("Could not locate odunlearn/stats.py inside odunlearn_original_snapshot.zip")
        snap_hash = sha256_normalized_text(zf.read(cands[0]))
    live_hash = sha256_normalized_text(live_stats.read_bytes())
    if snap_hash != live_hash:
        raise RuntimeError(f"RULE 4 VIOLATION: live stats.py ({live_hash}) != snapshot ({snap_hash})!")
    return live_hash


def main() -> int:
    ap = argparse.ArgumentParser(description="Emit Template TU11 Gate-1 cryptographic config freeze JSON (Rule 1).")
    ap.add_argument("--config", default=str(UNLEARN_ROOT / "odunlearn" / "configs" / "study_opg.yaml"))
    ap.add_argument("--outcome", required=True, choices=VALID_OUTCOMES, help="Locked DEC-U07 Gate-1 outcome.")
    ap.add_argument("--style-scale", default="S0_shipped", help="Locked DEC-U06 StyleBank scale ID (default: S0_shipped).")
    ap.add_argument(
        "--signed-off-by",
        nargs="+",
        default=["Ms Faiza Feroz", "Akhtaruzzaman Anik", "Mahajub Al Shabah"],
        help="List of Gate-1 approvers.",
    )
    ap.add_argument("--h3a-summary", default="", help="Optional verbatim DEV-0003 H3a summary string.")
    ap.add_argument("--out", default=str(UNLEARN_ROOT / "00_Protocol" / "gate1_config_freeze.json"))
    ap.add_argument("--dry-run", action="store_true", help="Print TU11 JSON without writing to disk.")
    ap.add_argument("--force", action="store_true", help="Allow overwriting an existing freeze file (only via logged DEV-XXXX).")
    args = ap.parse_args()

    cfg_path = Path(args.config).resolve()
    if not cfg_path.exists():
        raise FileNotFoundError(f"Missing study config: {cfg_path}")

    classes_csv = UNLEARN_ROOT / "03_Data_Custody" / "classes.csv"
    harm_yaml = UNLEARN_ROOT / "odunlearn" / "configs" / "harmonise_opg.yaml"
    classes_sha = sha256_file(classes_csv)
    harm_sha = sha256_file(harm_yaml)
    assert classes_sha == EXPECTED_CLASSES_SHA256, f"classes.csv SHA-256 mismatch: {classes_sha}"
    assert harm_sha == EXPECTED_HARMONISE_SHA256, f"harmonise_opg.yaml SHA-256 mismatch: {harm_sha}"
    stats_sha = verify_rule4_stats_hash(UNLEARN_ROOT)

    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    study_sha = sha256_file(cfg_path)
    seeds = list(cfg.get("study", {}).get("seeds", []))
    assert seeds == [0, 1, 2], f"Expected finalized seeds [0, 1, 2] before Gate-1 freeze, got {seeds}"

    commit = subprocess.check_output(["git", "-C", str(UNLEARN_ROOT), "rev-parse", "HEAD"], text=True).strip()
    payload = {
        "freeze_id": "GATE1-CONFIG-FREEZE-001",
        "locked_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "step_id": "STEP-U17",
        "git_commit_at_freeze": commit,
        "config_path": cfg_path.relative_to(UNLEARN_ROOT).as_posix(),
        "study_opg_yaml_sha256": study_sha,
        "harmonise_opg_yaml_sha256": harm_sha,
        "classes_csv_sha256": classes_sha,
        "stats_py_normalized_sha256": stats_sha,
        "seeds": seeds,
        "dec_u01_imgsz": int(cfg["train"]["imgsz"]),
        "dec_u02_amp": bool(cfg["train"].get("amp", False)),
        "dec_u06_style_scale": args.style_scale,
        "dec_u06_style_cfg": cfg["unlearn"].get("style", {}),
        "dec_u07_h3a_gate1_outcome": args.outcome,
        "dev0003_probe_selfstyle_enabled": "probe_selfstyle" in (cfg.get("methods") or {}),
        "h3a_summary": args.h3a_summary,
        "signed_off_by": args.signed_off_by,
    }

    text = json.dumps(payload, indent=2) + "\n"
    if args.dry_run:
        print(text)
        print("[DRY-RUN] Verified Rule 1/4 hashes; no file written.")
        return 0

    out_path = Path(args.out).resolve()
    if out_path.exists() and not args.force:
        raise FileExistsError(
            f"Freeze file already exists ({out_path}). Per Rule 1, log a DEV-XXXX deviation first and pass --force."
        )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    print(f"GATE1 CONFIG FREEZE = WRITTEN ({out_path})")
    print(f"  study_opg_yaml_sha256     : {study_sha}")
    print(f"  stats_py_normalized_sha256: {stats_sha}")
    print(f"  dec_u07_h3a_gate1_outcome : {args.outcome}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
