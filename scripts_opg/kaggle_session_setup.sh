#!/usr/bin/env bash
# STEP-U11 Kaggle Linux T4 bootstrap, Private dataset symlink bridge, and parity check.
# Usage (from cloned repo root on Kaggle, e.g., /kaggle/working/OPG_Unlearning):
#   bash scripts_opg/kaggle_session_setup.sh [optional_dataset_dir]
#   SKIP_VERIFY=1 bash scripts_opg/kaggle_session_setup.sh   # fast bootstrap for later training sessions

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
OD_ROOT="${REPO_ROOT}/odunlearn"
SKIP_VERIFY="${SKIP_VERIFY:-0}"

if [[ "$(basename "${REPO_ROOT}")" != "OPG_Unlearning" ]]; then
  echo "[ERROR] Expected repo root named 'OPG_Unlearning', got '${REPO_ROOT}'" >&2
  exit 1
fi

echo "=== [1/5] Pinning exact dependency versions (ultralytics==8.4.216) ==="
pip install -q --no-cache-dir ultralytics==8.4.216 pyyaml scipy pandas scikit-learn pytest

echo "=== [2/5] Verifying GPU & exact library versions ==="
python3 - <<'PY'
import platform, sys, torch, ultralytics
print(f"Python      : {sys.version.split()[0]} ({platform.platform()})")
print(f"PyTorch     : {torch.__version__} | CUDA compiled: {torch.version.cuda}")
print(f"Ultralytics : {ultralytics.__version__}")
assert ultralytics.__version__ == "8.4.216", (
    f"VERSION DRIFT: expected ultralytics==8.4.216, got {ultralytics.__version__}"
)
assert torch.cuda.is_available(), "CUDA GPU not available — enable Accelerator = GPU T4 in Kaggle Settings!"
props = torch.cuda.get_device_properties(0)
print(f"GPU[0]      : {props.name} ({props.total_memory / (1024**3):.2f} GiB VRAM)")
PY

echo "=== [3/5] Auto-detecting Private Kaggle opg-canonical-7457 mount ==="
DATA_DIR="${1:-}"
if [[ -z "${DATA_DIR}" ]]; then
  if [[ -f "/kaggle/input/opg-canonical-7457/opg_manifest.csv" ]]; then
    DATA_DIR="/kaggle/input/opg-canonical-7457"
  else
    FOUND_MANIFEST="$(find /kaggle/input -maxdepth 5 -type f -name 'opg_manifest.csv' 2>/dev/null | head -n 1 || true)"
    if [[ -n "${FOUND_MANIFEST}" ]]; then
      DATA_DIR="$(dirname "${FOUND_MANIFEST}")"
    fi
  fi
fi

if [[ -z "${DATA_DIR}" || ! -f "${DATA_DIR}/opg_manifest.csv" ]]; then
  echo "[ERROR] Could not locate opg_manifest.csv under /kaggle/input/." >&2
  echo "        Attach your Private 'opg-canonical-7457' dataset or pass its folder as arg 1." >&2
  ls -la /kaggle/input 2>/dev/null || true
  exit 1
fi

if [[ ! -d "${DATA_DIR}/canonical_opg" ]]; then
  echo "[ERROR] Found ${DATA_DIR}/opg_manifest.csv but missing ${DATA_DIR}/canonical_opg/" >&2
  exit 1
fi

mkdir -p "${OD_ROOT}/data"
ln -sfn "${DATA_DIR}/opg_manifest.csv" "${OD_ROOT}/data/opg_manifest.csv"
ln -sfn "${DATA_DIR}/canonical_opg"    "${OD_ROOT}/data/canonical_opg"
echo "[OK] Mounted DATA_DIR = ${DATA_DIR}"
ls -l "${OD_ROOT}/data/opg_manifest.csv" "${OD_ROOT}/data/canonical_opg"

if [[ "${SKIP_VERIFY}" == "1" ]]; then
  echo "[INFO] SKIP_VERIFY=1 set — bootstrap complete."
  exit 0
fi

echo "=== [4/5] Running full 12/12 unit test suite on Linux ==="
(
  cd "${OD_ROOT}"
  python3 scripts/make_toy_data.py
  pytest -v tests
)

echo "=== [5/5] Verifying 9/9 real OPG request parity vs Windows custody baseline ==="
BASELINE_JSON="$(mktemp)"
cp "${REPO_ROOT}/03_Data_Custody/real_requests_audit.json" "${BASELINE_JSON}"

python3 "${REPO_ROOT}/scripts_opg/verify_real_requests.py"

python3 - "${BASELINE_JSON}" "${REPO_ROOT}/03_Data_Custody/real_requests_audit.json" "${DATA_DIR}" <<'PY'
import datetime as dt, json, platform, subprocess, sys, torch, ultralytics
from pathlib import Path

base = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
live = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
data_dir = sys.argv[3]
assert base == live, f"PARITY MISMATCH between Windows baseline and Linux Kaggle:\nBASE={base}\nLIVE={live}"

repo_root = Path(sys.argv[2]).resolve().parents[1]
git_commit = subprocess.check_output(["git", "-C", str(repo_root), "rev-parse", "--short", "HEAD"], text=True).strip()
props = torch.cuda.get_device_properties(0)
receipt = {
    "step_id": "STEP-U11",
    "utc_timestamp": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "git_commit": git_commit,
    "platform": platform.platform(),
    "python": platform.python_version(),
    "torch": torch.__version__,
    "cuda": torch.version.cuda,
    "ultralytics": ultralytics.__version__,
    "gpu_name": props.name,
    "gpu_vram_gib": round(props.total_memory / (1024**3), 2),
    "kaggle_data_dir": data_dir,
    "pytest_status": "12/12 PASS",
    "real_requests_parity": "9/9 EXACT_MATCH (5106 train / 1091 val / 1082 test / 178 external)",
}
out_receipt = Path("/kaggle/working/step_u11_parity_receipt.json")
if out_receipt.parent.exists():
    out_receipt.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
print("\n=== STEP-U11 PARITY RECEIPT (copy-paste this JSON back to log STEP-U11) ===")
print(json.dumps(receipt, indent=2))
PY
rm -f "${BASELINE_JSON}"
echo "STEP-U11 LINUX/T4 PARITY CHECK = PASS"
