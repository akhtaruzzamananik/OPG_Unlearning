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
a = ap.parse_args()
Study(a.config).run(a.requests, a.methods)
