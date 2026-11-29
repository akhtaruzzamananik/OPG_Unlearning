"""Verify zero forbidden medical images, PDFs, archives, or checkpoints are tracked or staged in Git."""
from __future__ import annotations

import subprocess
from pathlib import Path

UNLEARN_ROOT = Path(__file__).resolve().parents[1]
assert UNLEARN_ROOT.name == "OPG_Unlearning", f"Workspace isolation violation: {UNLEARN_ROOT}"
FORBIDDEN_EXTS = {
    ".pdf", ".zip", ".tar", ".gz", ".rar", ".7z", ".dcm",
    ".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff",
    ".pt", ".pth", ".onnx", ".pkl",
}
FORBIDDEN_PREFIXES = ("data/", "runs/", "odunlearn/runs/", "odunlearn/toy_data/", "odunlearn/data/", ".venv/")


def main() -> None:
    out = subprocess.check_output(
        ["git", "-C", str(UNLEARN_ROOT), "status", "--porcelain", "-uall"],
        text=True,
    ).splitlines()
    tracked = subprocess.check_output(
        ["git", "-C", str(UNLEARN_ROOT), "ls-files"],
        text=True,
    ).splitlines()

    candidates = set(tracked)
    for ln in out:
        if len(ln) > 3:
            candidates.add(ln[3:].strip().strip('"').replace("\\", "/"))

    violations = []
    for p in sorted(candidates):
        low = p.lower()
        ext = Path(low).suffix
        if ext in FORBIDDEN_EXTS or any(low.startswith(pref) for pref in FORBIDDEN_PREFIXES):
            violations.append(p)

    print(f"Visible/Tracked Git files checked: {len(candidates)} | Forbidden violations: {len(violations)}")
    if violations:
        print("VIOLATIONS:", violations[:20])
        raise SystemExit(1)
    print("GIT CUSTODY CHECK = PASS (tracked_forbidden_count == 0)")


if __name__ == "__main__":
    main()
