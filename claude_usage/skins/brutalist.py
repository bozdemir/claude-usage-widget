"""Direction 6 — Brutalist Mono.

Swiss grid / newspaper. Off-white bg, pure black ink, one crimson accent.
Heavy 2px section rules, Space Mono for all text, everything ALL CAPS.

Nuances:
- Section break is a pair of horizontal lines: top at 2px black, bottom
  at 1px black, with section number + title between them.
- Section number uses the CRIMSON accent; the title is black.
- Progress bars are RECTANGULAR (no radius), with a hard 1px black
  border. Session bar fills red, weekly bar fills black. This is
  intentional asymmetry — session is the "hot" one.
- Live badge is a red rect with white text, 1px wide letters. No
  inner padding besides 4px.
"""
from __future__ import annotations

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFontMetrics, QPainter, QPen

from ._paint import (
    STALE_OPACITY, draw_text, draw_ticker_marquee, fit_expired_notice, hex_to_qcolor, mono_font,
    text_width,
)


WANTS_TICKER = True


THEME = {
    "style":          "brutalist",
    '_mono_family'    : 'Space Mono',
    '_ui_family'      : 'Space Mono',
    'paper'           : '#ffffff',
    'accent2'         : '#d81f26',
    'border'          : '#0a0a0a',
    "bg":             "#eeece7",
    "panel":          "#ffffff",
    "bar_blue":       "#d81f26",
    "bar_track":      "#1f1f1f",
    "text_primary":   "#0a0a0a",
    "text_secondary": "#575757",
    "text_dim":       "#8b8b8b",
    "text_link":      "#d81f26",
    "separator":      "#0a0a0a",
    "warn":           "#d81f26",
    "crit":           "#d81f26",
    "error":          "#d81f26",
    "live_indicator": "#d81f26",
    "ink":            "#0a0a0a",
    "accent":         "#d81f26",
    "hair":           "#d4d2cc",
    "very_dim":       "#c8c6c0",
}

METRICS = {
    "osd_width": 360, "osd_height": 224, "osd_radius": 0, "osd_padding": 12,
    "border_width": 2, "ticker_h": 22,
    # When a model-scoped weekly cap (e.g. "Fable") is present the OSD grows
    # by one extra SESSION/WEEKLY row's vertical footprint — the same gap the
    # row() helper leaves between the session and weekly rows (14pt pct number
    # + 14px bar + 9pt reset line + spacing) — so the third row drops in below
    # WEEKLY without crowding the ticker strip.
    "osd_height_scoped": 286,
    # When the optional Codex second provider is active the OSD grows by TWO
    # extra SESSION/WEEKLY-style rows (Codex 5h + Codex 7d), i.e. twice the
    # single-row footprint the scoped row already reserves (286 - 224 = 62).
    "codex_rows_height": 124,
}

FONTS = {"family_mono": "Space Mono", "body_pt": 10, "title_pt": 11}


def paint_osd(p: QPainter, rect: QRectF, data, scale: float = 1.0) -> None:
    """Brutalist OSD: white panel, heavy 2px black border, Swiss-grid rules
    between sections, crimson accent for the LIVE badge and session bar."""
    s = scale; t = THEME
    pad = METRICS["osd_padding"] * s

    # panel: white fill + heavy black 2px border
    p.setPen(Qt.NoPen); p.setBrush(hex_to_qcolor(t["panel"]))
    p.drawRect(rect)
    pen = QPen(hex_to_qcolor(t["ink"])); pen.setWidthF(METRICS["border_width"] * s)
    p.setPen(pen); p.setBrush(Qt.NoBrush)
    # Inset by half the pen width so the stroke falls entirely inside the
    # rect at any scale (Qt strokes are centred on the path).
    inset = METRICS["border_width"] / 2 * s
    p.drawRect(rect.adjusted(inset, inset, -inset, -inset))

    x = rect.x() + pad; y = rect.y() + pad
    w = rect.width() - pad * 2

    title_f = mono_font(FONTS["title_pt"] * s, bold=True, family=FONTS["family_mono"])
    body_f = mono_font(FONTS["body_pt"] * s, family=FONTS["family_mono"])
    big_f = mono_font(14 * s, bold=True, family=FONTS["family_mono"])
    small_f = mono_font(9 * s, family=FONTS["family_mono"])
    fm = QFontMetrics(title_f); fm_b = QFontMetrics(big_f); fm_s = QFontMetrics(small_f)

    # top bar
    title_w = draw_text(p, x, y + fm.ascent(),
                        "CLAUDE / USAGE",
                        hex_to_qcolor(t["ink"]), title_f, letter_spacing_px=3 * s)

    # The expired-token hint takes the LIVE badge's slot.
    if data.credentials_expired:
        notice = fit_expired_notice(fm_s, w - title_w - 12 * s)
        nw = fm_s.horizontalAdvance(notice)
        draw_text(p, rect.right() - pad - nw, y + 4 * s + fm_s.ascent(),
                  notice, hex_to_qcolor(t["warn"]), small_f)
    elif getattr(data, "is_live", False):
        # Right-aligned to the padding: both strings are measured with the
        # letter spacing they're drawn with, or they run off the panel.
        label = "LIVE"
        tm = f"{data.live_tok_per_min:.1f}K/MIN"
        lw = text_width(label, small_f, 2 * s)
        tw = text_width(tm, small_f, 1.5 * s)
        # red badge
        p.setPen(Qt.NoPen); p.setBrush(hex_to_qcolor(t["accent"]))
        badge = QRectF(rect.right() - pad - tw - 6 * s - (lw + 6 * s),
                       y + 2 * s, lw + 6 * s, fm.height() - 2 * s)
        p.drawRect(badge)
        draw_text(p, badge.x() + 4 * s, badge.y() + fm_s.ascent() + 2 * s,
                  label, QColor("#ffffff"), small_f, letter_spacing_px=2 * s)
        draw_text(p, badge.right() + 6 * s, badge.y() + fm_s.ascent() + 2 * s,
                  tm, hex_to_qcolor(t["ink"]), small_f, letter_spacing_px=1.5 * s)

    # 2px rule under header
    y_rule = y + fm.height() + 4 * s
    pen = QPen(hex_to_qcolor(t["ink"])); pen.setWidthF(2 * s)
    p.setPen(pen)
    p.drawLine(QPointF(x, y_rule), QPointF(x + w, y_rule))

    def row(yy: float, label: str, pct: float, suffix: str, fill_hex: str):
        # label left
        draw_text(p, x, yy + fm_s.ascent(),
                  label, hex_to_qcolor(t["ink"]), small_f, letter_spacing_px=2 * s)
        # % right
        pct_txt = f"{int(pct * 100)}%"
        pw = QFontMetrics(big_f).horizontalAdvance(pct_txt)
        draw_text(p, x + w - pw, yy + fm_b.ascent(),
                  pct_txt, hex_to_qcolor(t["ink"]), big_f)
        # rect bar below
        ybar = yy + fm_b.height() + 2 * s
        p.setPen(QPen(hex_to_qcolor(t["ink"]), 1 * s))
        p.setBrush(hex_to_qcolor(t["very_dim"]))
        p.drawRect(QRectF(x, ybar, w, 14 * s))
        p.setPen(Qt.NoPen); p.setBrush(hex_to_qcolor(fill_hex))
        p.drawRect(QRectF(x + 1, ybar + 1, (w - 2) * pct, 14 * s - 2))
        # reset
        draw_text(p, x, ybar + 14 * s + fm_s.ascent() + 2 * s,
                  suffix, hex_to_qcolor(t["text_secondary"]), small_f,
                  letter_spacing_px=1.5 * s)
        return ybar + 14 * s + fm_s.height() + 6 * s

    yy = y_rule + 10 * s
    # Claude rows are last-known while the token is expired; Codex is not.
    p.setOpacity(STALE_OPACITY if data.credentials_expired else 1.0)
    yy = row(yy, "SESSION", data.session_pct,
             f"RESETS {data.session_reset_min}M", t["accent"])
    yy = row(yy, "WEEKLY", data.weekly_pct,
             f"RESETS {data.weekly_reset_hrs}H {data.weekly_reset_min}M",
             t["ink"])
    # Optional model-scoped weekly cap (e.g. "Fable") — a native third row in
    # the same black-bar rhythm as WEEKLY. Present only when the API reports
    # it; guarding on scoped_pct (belt-and-suspenders with the label) keeps the
    # no-scoped panel byte-for-byte unchanged. The ticker below is anchored to
    # rect.bottom(), which the taller osd_height_scoped pushes down for us.
    if data.scoped_pct is not None and data.scoped_label:
        yy = row(yy, data.scoped_label.upper(), data.scoped_pct,
                 f"RESETS {data.scoped_reset_hrs}H {data.scoped_reset_min}M",
                 t["ink"])
    p.setOpacity(1.0)

    # Optional Codex second provider — two more rows in the same black/red
    # bar rhythm (5h session mirrors SESSION's red bar, 7d mirrors WEEKLY's
    # black bar). Guarded so the default (codex_available=False) panel is
    # byte-for-byte identical. The ticker below is anchored to rect.bottom(),
    # which the taller codex_rows_height-grown panel pushes down for us.
    if getattr(data, "codex_available", False):
        if data.codex_has_session:
            yy = row(yy, "CODEX 5H", data.codex_session_pct,
                     f"RESETS {data.codex_session_reset_min}M", t["accent"])
        if data.codex_has_weekly:
            yy = row(yy, "CODEX 7D", data.codex_weekly_pct,
                     f"RESETS {data.codex_weekly_reset_hrs}H {data.codex_weekly_reset_min}M",
                     t["ink"])

    # 2px rule above the ticker strip — matches the Swiss-grid section
    # break at the top of the panel.
    y_tick_rule = rect.bottom() - METRICS["ticker_h"] * s
    pen = QPen(hex_to_qcolor(t["ink"])); pen.setWidthF(2 * s)
    p.setPen(pen)
    p.drawLine(QPointF(x, y_tick_rule), QPointF(x + w, y_tick_rule))
    ticker_f = mono_font(9 * s, bold=True, family=FONTS["family_mono"])
    fm_tick = QFontMetrics(ticker_f)
    y_tick_base = y_tick_rule + 6 * s + fm_tick.ascent()
    # Brutalist palette — red hot, black warn, muted cool/dim.
    ticker_colors = (t["text_dim"], t["ink"], t["ink"], t["accent"])
    draw_ticker_marquee(
        p, x, y_tick_base, w,
        data.ticker_items, data.ticker_offset,
        ticker_colors, ticker_f, sep_gap_px=10 * s,
    )


# ---- POPUP ---------------------------------------------------------

def paint_popup(p, rect, data, scale: float = 1.0) -> float:
    """Brutalist popup: heavy 2px rules, § section marks, crimson accent.

    Nuance: section headers are \"§01 TITLE\" style with a 2px black top
    rule above. The generic painter's \"brutalist\" section style draws
    this correctly.
    """
    from . import _popup_generic
    return _popup_generic.paint_popup(p, rect, data, scale, THEME,
                                      section_style="brutalist",
                                      bar_style="rect_border",
                                      masthead_style="brutalist")


def measure_popup(data, scale: float = 1.0) -> int:
    from ._popup import dry_measure
    return dry_measure(paint_popup, data, scale, METRICS.get("popup_width", 540)) + int(20 * scale)


def paint_loading(p, rect, phase: float = 0.0, scale: float = 1.0) -> None:
    from ._popup import paint_loading as _pl
    _pl(p, rect, THEME, scale, style="brutalist", phase=phase)
