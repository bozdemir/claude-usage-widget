"""Header and segment text in the skins stays inside its space.

Text drawn with letter spacing was measured without it, so the brutalist
LIVE badge and the dashboard's LIVE rate ran past the panel's right edge,
and the strip skin's SESSION label ran into its percentage whenever the
reset was 100+ minutes away.

Uses Qt's offscreen platform so the tests run headless on CI.
"""
from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PySide6.QtCore import QRectF
from PySide6.QtGui import QFontMetricsF, QImage, QPainter
from PySide6.QtWidgets import QApplication

from claude_usage.skins import SKIN_MODULES, strip
from claude_usage.skins._adapter import SkinData
from claude_usage.skins._paint import mono_font, text_width

_app = QApplication.instance() or QApplication([])

MARGIN = 80


def _paint_with_margin(mod, data: SkinData, scale: float) -> tuple[QImage, int]:
    """Paint the OSD into an image wider than its panel; return it and the
    panel's right edge."""
    w = int(mod.METRICS["osd_width"] * scale)
    h = int(mod.METRICS["osd_height"] * scale)
    img = QImage(w + MARGIN, h, QImage.Format_ARGB32_Premultiplied)
    img.fill(0)
    p = QPainter(img)
    mod.paint_osd(p, QRectF(0, 0, w, h), data, scale)
    p.end()
    return img, w


def test_text_width_counts_letter_spacing():
    f = mono_font(10)
    plain = QFontMetricsF(f).horizontalAdvance("LIVE")
    assert text_width("LIVE", f) == pytest.approx(plain)
    assert text_width("LIVE", f, letter_spacing_px=2.0) == pytest.approx(plain + 4 * 2.0, abs=0.5)


@pytest.mark.parametrize("scale", [0.6, 1.0, 1.5, 2.0])
@pytest.mark.parametrize("skin", ["brutalist", "dashboard"])
def test_live_badge_stays_inside_the_panel_padding(skin, scale):
    mod = SKIN_MODULES[skin]
    base = dict(session_pct=0.4, weekly_pct=0.6, live_tok_per_min=88.8, subagent_count=0)
    live, right = _paint_with_margin(mod, SkinData(is_live=True, **base), scale)
    quiet, _ = _paint_with_margin(mod, SkinData(is_live=False, **base), scale)
    pad = int(mod.METRICS["osd_padding"] * scale)
    # Nothing past the panel's edge...
    spill = [(x, y) for x in range(right + 1, live.width()) for y in range(live.height())
             if live.pixelColor(x, y).alpha() > 0]
    assert spill == []
    # ...and the badge leaves the right padding as the panel draws it.
    intrusion = [(x, y) for x in range(right - pad + 1, right) for y in range(live.height())
                 if live.pixel(x, y) != quiet.pixel(x, y)]
    assert intrusion == []


@pytest.mark.parametrize("scale", [0.6, 0.8, 1.0, 1.5, 2.0])
@pytest.mark.parametrize("label,suffix", [("SESSION", "137m"), ("SESSION", "299m"),
                                           ("WEEKLY", "76h"), ("FABLE", "153h")])
def test_strip_label_never_runs_into_its_percentage(label, suffix, scale):
    s = scale
    label_f = mono_font(9 * s, family=strip.FONTS["family_mono"])
    body_f = mono_font(11 * s, bold=True, family=strip.FONTS["family_mono"])
    m = strip.METRICS
    seg_w = (m["osd_width"] * s - m["seg_title_w"] * s - m["seg_live_w"] * s) / 2
    layout = strip.seg_text_layout(0.0, seg_w, label, "47%", suffix, label_f, body_f, s)
    assert layout["label_right"] + 4 * s <= layout["pct_x"]
    if layout["suffix_x"] is not None:
        assert layout["suffix_x"] + text_width(suffix, label_f) <= seg_w


@pytest.mark.parametrize("scale", [0.6, 1.0, 1.5, 2.0])
def test_dashboard_title_separator_clears_the_title(scale):
    from claude_usage.skins import dashboard
    s = scale
    label_f = dashboard.ui_font(dashboard.FONTS["label_pt"] * s, family=dashboard.FONTS["family_ui"])
    title_end = text_width("CLAUDE", label_f, 2.0 * s)
    assert dashboard.title_separator_x(0.0, label_f, s) >= title_end + 4 * s
