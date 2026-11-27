"""Membership inference on detectors from per-image detection loss.

Uncalibrated attack: score = -loss (members tend to have lower loss).
Gold-calibrated attack: score = loss_gold - loss_model, a single-reference analogue of
retrain-calibrated LiRA. A perfect unlearner is indistinguishable from gold, giving AUC 0.5.
A full LiRA with K shadow detectors is described in the protocol as an optional extension.
"""
from __future__ import annotations

import numpy as np
from sklearn.metrics import roc_auc_score, roc_curve


def _tpr_at(fpr, tpr, x):
    return float(np.interp(x, fpr, tpr))


def attack(member_recs, nonmember_recs, ref_member=None, ref_nonmember=None) -> dict:
    def scores(recs, ref):
        if ref is None:
            return np.array([-r["loss"] for r in recs])
        rl = {r["file"]: r["loss"] for r in ref}
        return np.array([rl[r["file"]] - r["loss"] for r in recs if r["file"] in rl])

    sm, sn = scores(member_recs, ref_member), scores(nonmember_recs, ref_nonmember)
    if len(sm) < 2 or len(sn) < 2:
        return {"auc": float("nan"), "tpr@1%": float("nan"), "tpr@5%": float("nan"), "n_m": len(sm), "n_n": len(sn)}
    y = np.r_[np.ones(len(sm)), np.zeros(len(sn))]
    s = np.r_[sm, sn]
    if np.allclose(s, s[0]):
        return {"auc": 0.5, "tpr@1%": 0.01, "tpr@5%": 0.05, "n_m": len(sm), "n_n": len(sn)}
    fpr, tpr, _ = roc_curve(y, s)
    return {"auc": float(roc_auc_score(y, s)), "tpr@1%": _tpr_at(fpr, tpr, 0.01), "tpr@5%": _tpr_at(fpr, tpr, 0.05),
            "n_m": len(sm), "n_n": len(sn)}
