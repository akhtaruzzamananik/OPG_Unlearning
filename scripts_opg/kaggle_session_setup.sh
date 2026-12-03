#!/usr/bin/env bash
# EAU Kaggle Linux/T4 Session Bootstrap, Symlink Bridge & STEP-U11 Parity Check (OS §13.1)
#
# Usage on Kaggle Notebook:
#   !git clone https://github.com/akhtaruzzamananik/OPG_Unlearning.git /kaggle/working/OPG_Unlearning
#   !bash /kaggle/working/OPG_Unlearning/scripts_opg/kaggle_session_setup.sh
#
# Fast training-session mode (Stages S04-S08, skips toy_data/verify_real_requests):
#   !bash /kaggle/working/OPG_Unlearning/scripts_opg/kaggle_session_setup.sh --skip-verify
#
# Optional custom dataset path override:
#   OPG_DATASET_DIR=/kaggle/input/datasets/<user>/opg-canonical-7457 bash scripts_opg/kaggle_session_setup.sh

set -euo pipefail

SKIP_VERIFY=0
DATASET_DIR="${OPG_DATASET_DIR:-}"

for arg in "$@"; do
  case "${arg}" in
    --skip-verify)
      SKIP_VERIFY=1
      ;;
    --help|-h)
      echo "Usage: bash scripts_opg/kaggle_session_setup.sh [--skip-verify] [DATASET_DIR]"
      exit 0
      ;;
    *)
      if [ -z "${DATASET_DIR}" ]; then
        DATASET_DIR="${arg}"
      else
        echo "[ERROR] Unexpected argument: ${arg}" >&2
        exit 1
      fi
      ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
OD_DIR="${REPO_ROOT}/odunlearn"

if [ "$(basename "${REPO_ROOT}")" != "OPG_Unlearning" ]; then
  echo "[ERROR] Workspace isolation violation: expected repo root 'OPG_Unlearning', got '${REPO_ROOT}'" >&2
  exit 1
fi

echo "========================================================================"
echo "EAU Kaggle Session Setup (OS §13.1 / STEP-U11)"
echo "  UTC Time  : $(date -u '+%Y-%m-%dT%H:%M:%SZ')"
echo "  Repo Root : ${REPO_ROOT}"
echo "  Git Commit: $(git -C "${REPO_ROOT}" rev-parse --short HEAD 2>/dev/null || echo 'unknown')"
echo "========================================================================"

echo "[1/5] Installing pinned dependencies (ultralytics==8.4.216)..."
pip install -q ultralytics==8.4.216 pyyaml scipy pandas scikit-learn pytest

echo "[2/5] Verifying CUDA GPU and strict ultralytics==8.4.216 version..."
python3 - <<'PY'
import platform
import sys
import torch
import ultralytics

print(f"  OS / Python : {platform.platform()} | Python {sys.version.split()[0]}")
print(f"  PyTorch     : {torch.__version__} | CUDA compiled={torch.version.cuda}")
print(f"  Ultralytics : {ultralytics.__version__}")

assert ultralytics.__version__ == "8.4.216", (
    f"FATAL: expected ultralytics==8.4.216, got {ultralytics.__version__}. Abort notebook!"
)
assert torch.cuda.is_available(), (
    "FATAL: torch.cuda.is_available() is False. Enable Kaggle Accelerator -> GPU T4!"
)

n_gpus = torch.cuda.device_count()
for idx in range(n_gpus):
    props = torch.cuda.get_device_properties(idx)
    print(f"  GPU [{idx}]     : {props.name} ({props.total_memory / (1024**3):.2f} GiB VRAM)")
PY

echo "[3/5] Locating Private Kaggle dataset 'opg-canonical-7457' and linking odunlearn/data/..."
if [ -z "${DATASET_DIR}" ]; then
  if [ -f "/kaggle/input/opg-canonical-7457/opg_manifest.csv" ]; then
    DATASET_DIR="/kaggle/input/opg-canonical-7457"
  elif [ -d "/kaggle/input" ]; then
    FOUND_MANIFEST="$(find /kaggle/input -maxdepth 5 -type f -name 'opg_manifest.csv' 2>/dev/null | head -n 1 || true)"
    if [ -n "${FOUND_MANIFEST}" ]; then
      DATASET_DIR="$(dirname "${FOUND_MANIFEST}")"
    fi
  fi
fi

if [ -z "${DATASET_DIR}" ] || [ ! -f "${DATASET_DIR}/opg_manifest.csv" ] || [ ! -d "${DATASET_DIR}/canonical_opg" ]; then
  echo "[ERROR] Could not locate 'opg_manifest.csv' and 'canonical_opg/' under /kaggle/input!" >&2
  echo "        Attach Private Dataset 'opg-canonical-7457' in Kaggle Add Data sidebar, or pass DATASET_DIR." >&2
  exit 1
fi

mkdir -p "${OD_DIR}/data"
ln -sfn "${DATASET_DIR}/opg_manifest.csv" "${OD_DIR}/data/opg_manifest.csv"
ln -sfn "${DATASET_DIR}/canonical_opg" "${OD_DIR}/data/canonical_opg"

echo "  Linked Manifest : ${OD_DIR}/data/opg_manifest.csv -> $(readlink -f "${OD_DIR}/data/opg_manifest.csv")"
echo "  Linked Images   : ${OD_DIR}/data/canonical_opg -> $(readlink -f "${OD_DIR}/data/canonical_opg")"

python3 - "${OD_DIR}" <<'PY'
import sys
from pathlib import Path
import yaml

od_dir = Path(sys.argv[1])
cfg_path = od_dir / "configs" / "study_opg.yaml"
cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
manifest_rel = cfg["study"]["manifest"]
resolved = (cfg_path.parent / manifest_rel).resolve()
assert resolved.exists(), f"study_opg.yaml manifest path does not resolve: {resolved}"
n_rows = sum(1 for _ in resolved.open("r", encoding="utf-8")) - 1
assert n_rows == 7457, f"Expected 7457 manifest rows, got {n_rows}"
print(f"  study_opg.yaml check: PASS ({manifest_rel} -> {resolved}, {n_rows} OPG rows)")
PY

if [ "${SKIP_VERIFY}" -eq 1 ]; then
  echo "[4/5] --skip-verify set; running quick pytest core check only..."
  if [ ! -f "${OD_DIR}/toy_data/manifest.csv" ]; then
    (cd "${OD_DIR}" && python3 scripts/make_toy_data.py --out toy_data)
  fi
  (cd "${OD_DIR}" && pytest -q tests)
  echo "[5/5] Fast Kaggle session setup COMPLETE."
  exit 0
fi

echo "[4/5] Running full 12/12 pytest suite (generating local synthetic toy_data if needed)..."
if [ ! -f "${OD_DIR}/toy_data/manifest.csv" ]; then
  (cd "${OD_DIR}" && python3 scripts/make_toy_data.py --out toy_data)
fi
(cd "${OD_DIR}" && pytest -v tests)

echo "[5/5] Running 9/9 real-OPG request parity verification against Windows custody audit..."
BASELINE_AUDIT_JSON="$(git -C "${REPO_ROOT}" show HEAD:03_Data_Custody/real_requests_audit.json)"
python3 "${REPO_ROOT}/scripts_opg/verify_real_requests.py"

python3 - "${REPO_ROOT}" "${BASELINE_AUDIT_JSON}" <<'PY'
import json
import sys
from pathlib import Path

repo_root = Path(sys.argv[1])
expected = json.loads(sys.argv[2])
live_path = repo_root / "03_Data_Custody" / "real_requests_audit.json"
observed = json.loads(live_path.read_text(encoding="utf-8"))

assert observed == expected, (
    f"LINUX vs WINDOWS REQUEST PARITY MISMATCH!\nExpected: {expected}\nObserved: {observed}"
)
print("  REAL REQUEST PARITY (Linux T4 vs Windows Custody): 100% EXACT MATCH (9/9 requests)")
PY

# Keep working tree clean after parity check
git -C "${REPO_ROOT}" checkout -- 03_Data_Custody/real_requests_audit.json

echo ""
echo "================ STEP-U11 KAGGLE T4 PARITY SUMMARY ================"
python3 - "${REPO_ROOT}" "${DATASET_DIR}" <<'PY'
import datetime as dt
import json
import platform
import subprocess
import sys
from pathlib import Path
import torch
import ultralytics

repo_root = Path(sys.argv[1])
dataset_dir = sys.argv[2]
props = torch.cuda.get_device_properties(0)
commit = subprocess.check_output(
    ["git", "-C", str(repo_root), "rev-parse", "--short", "HEAD"], text=True
).strip()
summary = {
    "timestamp_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "git_commit": commit,
    "platform": platform.platform(),
    "python": platform.python_version(),
    "torch": torch.__version__,
    "cuda": torch.version.cuda,
    "gpu_name": props.name,
    "gpu_vram_gib": round(props.total_memory / (1024 ** 3), 2),
    "ultralytics": ultralytics.__version__,
    "dataset_mount": dataset_dir,
    "pytest_status": "12/12 PASSED",
    "real_requests_parity": "9/9 EXACT MATCH (5106 train / 1091 val / 1082 test / 178 external)",
}
print(json.dumps(summary, indent=2))
PY
echo "==================================================================="
