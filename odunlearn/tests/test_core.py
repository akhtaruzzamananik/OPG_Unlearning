import os
import sys
from pathlib import Path

import numpy as np
import pytest
import torch
import torch.nn as nn

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from odunlearn import data as D  # noqa: E402
from odunlearn.evaluate import match, summarise  # noqa: E402
from odunlearn.heads import points_in_boxes, region_masks  # noqa: E402
from odunlearn.masking import REGISTRY  # noqa: E402
from odunlearn.style import StyleBank, histogram_match  # noqa: E402
from odunlearn.unlearn.projection import RetainProjector  # noqa: E402

TOY = ROOT / "toy_data" / "manifest.csv"


@pytest.fixture(scope="module")
def pooled(tmp_path_factory):
    if not TOY.exists():
        pytest.skip("run scripts/make_toy_data.py first")
    harm = D.Harmonisation.load(ROOT / "configs" / "harmonise_toy.yaml")
    df = D.load_manifest(TOY)
    return harm, D.materialise_pooled(df, harm, tmp_path_factory.mktemp("pooled"))


def test_harmonisation_drops_unmapped_and_records_site_classes(pooled):
    harm, df = pooled
    assert harm.site_classes["B"] == [0, 1, 2]
    assert harm.site_classes["C"] == [0, 3, 4]
    # site A local class 5 (filling) must not survive harmonisation
    for p in df[df.site == "A"].pooled_image[:20]:
        for line in Path(D.label_path_for(p)).read_text().splitlines():
            assert int(line.split()[0]) in range(5)


def test_site_request_has_no_forget_site_in_gold_data(pooled):
    harm, df = pooled
    r = D.build_request(df, harm, "site", "B")
    b = set(df[df.site == "B"].pooled_image)
    assert not (set(r.lists["gold_train"]) | set(r.lists["gold_val"])) & b
    assert set(r.lists["forget"]) <= b and set(r.lists["nonmember"]) <= b
    assert not set(r.lists["forget"]) & set(r.lists["nonmember"])


def test_class_request_and_removed_labels(pooled, tmp_path):
    harm, df = pooled
    r = D.build_request(df, harm, "class", "HC05_Implant")
    assert r.forget_class == 4 and r.lists["forget"]
    dfc = D.write_class_removed_labels(Path(df.pooled_image.iloc[0]).parents[3], df, 4, tmp_path / "minus")
    for p in dfc.pooled_image:
        for line in Path(D.label_path_for(p)).read_text().splitlines():
            assert int(line.split()[0]) != 4


def test_sample_request_respects_groups(pooled):
    harm, df = pooled
    r = D.build_request(df, harm, "sample", 0.2, seed=3)
    f = set(r.lists["forget"])
    g = df.set_index("pooled_image").group
    fg = {g[p] for p in f}
    assert all(g[p] not in fg for p in r.lists["retain"])


def test_partial_label_mask():
    REGISTRY.configure({"/x/a.png": "A", "/x/b.png": "B"}, {"A": [0, 1, 2, 3, 4], "B": [0, 2]}, 5, global_ignore=[3])
    m = REGISTRY.mask_for(["/x/a.png", "/x/b.png", "/x/unknown.png"], "cpu")
    assert m.shape == (3, 1, 5)
    assert m[0, 0].tolist() == [1, 1, 1, 0, 1]
    assert m[1, 0].tolist() == [1, 0, 1, 0, 0]
    assert m[2, 0].tolist() == [1, 1, 1, 0, 1]
    REGISTRY.configure({}, {}, 0)


def test_region_masks_partition():
    pts = torch.tensor([[5., 5.], [15., 15.], [50., 50.], [12., 12.]])
    cls = torch.tensor([4, 0])
    boxes = torch.tensor([[0., 0., 10., 10.], [10., 10., 20., 20.]])
    F_, R_, B_ = region_masks(pts, [(cls, boxes)], forget_class=4)
    assert F_[0].tolist() == [True, False, False, False]
    assert R_[0].tolist() == [False, True, False, True]
    assert B_[0].tolist() == [False, False, True, False]
    assert not (F_ & R_).any() and ((F_ | R_ | B_).all())


def test_points_in_boxes_empty():
    assert not points_in_boxes(torch.rand(4, 2), torch.zeros(0, 4)).any()


def test_histogram_match_preserves_rank_order():
    img = torch.rand(3, 32, 32)
    img = img.mean(0, keepdim=True).repeat(3, 1, 1)
    ref = torch.rand(3, 16, 16) ** 3
    out = histogram_match(img, ref)
    a, b = img[0].flatten(), out[0].flatten()
    from scipy.stats import spearmanr
    assert spearmanr(a.numpy(), b.numpy()).correlation > 0.99   # monotone: geometry untouched
    assert out.shape == img.shape


def test_style_bank_shapes():
    bank = StyleBank([torch.rand(3, 16, 16)], seed=1)
    x = torch.rand(2, 3, 32, 32)
    y = bank(x)
    assert y.shape == x.shape and y.min() >= 0 and y.max() <= 1


def test_projection_removes_retain_directions():
    class M(nn.Module):
        def __init__(self):
            super().__init__()
            self.model = nn.ModuleList([nn.Conv2d(4, 3, 1)])
    m = M()
    U = torch.linalg.qr(torch.randn(4, 2))[0]
    proj = RetainProjector(m, from_layer=0, energy=0.99)
    proj.basis = {m.model[0]: U}
    m.model[0].weight.grad = torch.randn_like(m.model[0].weight)
    proj.project()
    g = m.model[0].weight.grad[:, :, 0, 0]          # [out, in]
    assert torch.allclose(g @ U, torch.zeros(3, 2), atol=1e-5)


def test_matcher_and_summary():
    tc = np.array([0, 1])
    pc = np.array([0, 1, 1])
    iou = np.array([[0.9, 0.0, 0.0], [0.0, 0.6, 0.55]])
    tp = match(pc, tc, iou)
    assert tp[0, 0] and tp[1, 0] and not tp[2, 0]      # second class-1 pred is a duplicate
    rec = [{"file": "a", "tp": tp, "conf": np.array([.9, .8, .7]), "pcls": pc, "tcls": tc}]
    s = summarise(rec)
    assert s["mAP50"] > 0.99
    assert np.isnan(summarise(rec, [3])["mAP50"])


def test_voting_mask_catches_neighbouring_anchors():
    from odunlearn.heads import voting_mask
    anchors = torch.tensor([[10., 10.], [30., 10.], [90., 90.]])
    gt = [(torch.tensor([4]), torch.tensor([[0., 0., 20., 20.]]))]
    # anchor 1 lies outside the box but predicts it; anchor 2 predicts something else
    pred = torch.tensor([[[0., 0., 20., 20.], [1., 1., 21., 19.], [80., 80., 100., 100.]]])
    v = voting_mask(pred, anchors, gt, cls_id=4, iou_thr=0.3)
    assert v[0].tolist() == [True, True, False]


def test_eau_v2_registered_and_skipped_for_class():
    from odunlearn.unlearn.methods import METHODS
    assert "eau_v2" in METHODS
    src = (ROOT / "odunlearn" / "runner.py").read_text()
    assert 'mname.split("@")[0] == "eau_v2" and req.kind == "class"' in src
