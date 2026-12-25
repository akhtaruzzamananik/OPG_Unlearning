"""DEV-0005 Part 1: archive the unseeded seed-0 unlearning rows before the seeded re-run.

Moves every seed-0 method folder EXCEPT gold, probe_style and probe_selfstyle (their records do not
depend on unlearning batch order) from <workdir>/seed0/<request>/ to <archive>/seed0/<request>/, and
splits results.jsonl the same way. Original and gold checkpoints are never touched.

Dry run by default; add --apply to move. Run once, before `run_study.py configs/study_opg_dev.yaml`.
  python scripts_opg/archive_seed0_unseeded.py --workdir odunlearn/runs/opg_study \
      --archive odunlearn/runs/opg_study_seed0_unseeded [--apply]
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

KEEP = {"gold", "probe_style", "probe_selfstyle"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--archive", required=True)
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    wd, ar = Path(a.workdir), Path(a.archive)
    seed0 = wd / "seed0"
    if not (seed0 / "original" / "model.pt").exists():
        raise SystemExit(f"no seed0/original/model.pt under {wd}: wrong workdir?")
    if (ar / "results.jsonl").exists():
        raise SystemExit(f"{ar} already holds an archive: refusing to overwrite")
    moves = []
    for req in sorted(p for p in seed0.iterdir() if p.is_dir() and p.name != "original"):
        for m in sorted(p for p in req.iterdir() if p.is_dir()):
            if m.name in KEEP or m.name == "gold_lists":
                continue
            moves.append((m, ar / "seed0" / req.name / m.name))
    rows = [json.loads(l) for l in (wd / "results.jsonl").read_text().splitlines() if l.strip()]
    keep_rows = [r for r in rows if not (r["seed"] == 0 and r["method"] not in KEEP)]
    arch_rows = [r for r in rows if r["seed"] == 0 and r["method"] not in KEEP]
    print(f"{len(moves)} method folders to archive; results.jsonl: keep {len(keep_rows)}, archive {len(arch_rows)}")
    for src, dst in moves[:5]:
        print(f"  {src} -> {dst}")
    if not a.apply:
        print("dry run: nothing moved (add --apply)")
        return
    for src, dst in moves:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
    ar.mkdir(parents=True, exist_ok=True)
    (ar / "results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in arch_rows))
    shutil.copy2(wd / "results.jsonl", ar / "results_full_before_archive.jsonl")
    (wd / "results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in keep_rows))
    print("archived")


if __name__ == "__main__":
    main()
