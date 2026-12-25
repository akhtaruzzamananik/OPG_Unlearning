"""Run (or resume) a study.  python scripts/run_study.py configs/study_opg.yaml [--requests site-B] [--methods eau]"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from odunlearn.runner import Study  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("config")
ap.add_argument("--requests", nargs="*", default=None, help="request ids, e.g. site-B class-HC05_Implant")
ap.add_argument("--methods", nargs="*", default=None)
ap.add_argument("--seeds", nargs="*", type=int, default=None, help="subset of the config's seeds, e.g. 0 or 1 2")
a = ap.parse_args()
st = Study(a.config)
if a.seeds is not None:
    bad = [x for x in a.seeds if x not in st.seeds]
    if bad:
        raise SystemExit(f"seeds {bad} not in config seeds {st.seeds}")
    st.seeds = a.seeds
st.run(a.requests, a.methods)
