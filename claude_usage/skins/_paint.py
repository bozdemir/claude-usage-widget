"""Shared painting helpers used by all 6 directions.

Every helper assumes the QPainter has already been set up with antialias:
    p.setRenderHint(QPainter.Antialiasing, True)
    p.setRenderHint(QPainter.TextAntialiasing, True)
"""
from __future__ import annotations

from contextlib import contextmanager
from typing import Callable, Iterator

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import (
    QColor, QFont, QFontMetrics, QFontMetricsF, QPainter, QPen, QStaticText, QTransform,
)

# A marquee's moving part: ``draw(painter, scroll_offset)``, its text, widths
# and colours measured once. The overlay paints the static scene into a cached
# image and replays these each animation frame; see :func:`defer_marquees`.
MarqueeDraw = Callable[[QPainter, float], None]

_deferred_marquees: list[tuple[str, MarqueeDraw]] | None = None


@contextmanager
def defer_marquees() -> Iterator[list[tuple[str, MarqueeDraw]]]:
    """Collect marquee drawings instead of painting them.

    Inside the block :func:`emit_marquee` (and so :func:`draw_ticker_marquee`)
    paints nothing and appends ``(kind, draw)`` to the yielded list, where
    *kind* says which scroll offset drives it: ``"ticker"`` or ``"news"``.
    Painting happens on the GUI thread only, so a module-level list is safe.
    """
    global _deferred_marquees
    saved = _deferred_marquees
    _deferred_marquees = []
    try:
        yield _deferred_marquees
    finally:
        _deferred_marquees = saved


def emit_marquee(p: QPainter, kind: str, draw: MarqueeDraw, offset: float) -> None:
    """Paint a marquee at *offset*, or record it while deferring."""
    if _deferred_marquees is not None:
        _deferred_marquees.append((kind, draw))
    else:
        draw(p, offset)

# Expired-token state, shared by the overlay and every skin: Claude rows are
# painted at STALE_OPACITY (last-known numbers) next to this hint.
EXPIRED_NOTICE = "token expired · run claude"
STALE_OPACITY = 0.4


def fit_expired_notice(fm: QFontMetrics, max_width: float, upper: bool = True) -> str:
    """EXPIRED_NOTICE (upper-cased unless ``upper=False``), cut to its
    headline when the full hint doesn't fit beside the title row's left side."""
    notice = EXPIRED_NOTICE.upper() if upper else EXPIRED_NOTICE
    if fm.horizontalAdvance(notice) <= max_width:
        return notice
    return notice.partition(" · ")[0]


def hex_to_qcolor(hex_str: str, alpha: float = 1.0) -> QColor:
    """'#rrggbb' or '#rgb' -> QColor with alpha in [0, 1]."""
    c = QColor(hex_str)
    c.setAlphaF(max(0.0, min(1.0, alpha)))
    return c


def mono_font(size_pt: float, bold: bool = False, family: str = "JetBrains Mono") -> QFont:
    """Build a monospace QFont, falling back to the platform default if the
    requested family isn't installed."""
    f = QFont(family)
    # Fall back to platform mono if family missing.
    f.setStyleHint(QFont.Monospace)
    f.setPointSizeF(size_pt)
    if bold:
        f.setWeight(QFont.Bold)
    return f


def ui_font(size_pt: float, weight: int = QFont.Normal, family: str = "Inter") -> QFont:
    """Build a sans-serif UI QFont with a sensible system fallback."""
    f = QFont(family)
    f.setStyleHint(QFont.SansSerif)
    f.setPointSizeF(size_pt)
    f.setWeight(weight)
    return f


def text_width(text: str, font: QFont, letter_spacing_px: float = 0.0) -> float:
    """Width *text* takes when drawn by :func:`draw_text` with the same
    ``letter_spacing_px``: the spacing is part of it, so text laid out from
    a plain measurement runs past its slot."""
    if letter_spacing_px:
        font = QFont(font)
        font.setLetterSpacing(QFont.AbsoluteSpacing, letter_spacing_px)
    return QFontMetricsF(font).horizontalAdvance(text)


def draw_text(
    p: QPainter,
    x: float,
    y: float,
    text: str,
    color: QColor,
    font: QFont,
    letter_spacing_px: float = 0.0,
) -> float:
    """Draw text at (x, y baseline). Returns advance width so callers can
    chain text runs. ``letter_spacing_px`` is applied via QFont.AbsoluteSpacing."""
    if letter_spacing_px:
        font = QFont(font)  # copy; don't mutate caller's font
        font.setLetterSpacing(QFont.AbsoluteSpacing, letter_spacing_px)
    p.setFont(font)
    p.setPen(color)
    p.drawText(QPointF(x, y), text)
    return QFontMetrics(font).horizontalAdvance(text)


def draw_block_bar(
    p: QPainter,
    x: float,
    y: float,
    w: float,
    h: float,
    pct: float,  # 0..1
    track: QColor,
    fill: QColor,
    radius: float = 0.0,
) -> None:
    """Solid-fill horizontal progress bar. Pass ``radius=0`` for a hard
    rectangle (brutalist/receipt) or ``h/2`` for a fully rounded capsule."""
    p.setPen(Qt.NoPen)
    p.setBrush(track)
    if radius:
        p.drawRoundedRect(QRectF(x, y, w, h), radius, radius)
    else:
        p.drawRect(QRectF(x, y, w, h))
    if pct > 0:
        fw = max(h if radius else 1.0, w * min(1.0, max(0.0, pct)))
        p.setBrush(fill)
        if radius:
            p.drawRoundedRect(QRectF(x, y, fw, h), radius, radius)
        else:
            p.drawRect(QRectF(x, y, fw, h))


def draw_ascii_bar(
    p: QPainter,
    x: float,
    y_baseline: float,
    pct: float,
    cols: int,
    fill_color: QColor,
    track_color: QColor,
    font: QFont,
) -> float:
    """Draws cols characters of █/░ at the given baseline. Returns advance.
    Each cell is measured via QFontMetrics so the bar visually aligns with
    other monospace text in the same row."""
    p.setFont(font)
    fm = QFontMetrics(font)
    cell_w = fm.horizontalAdvance("█")
    filled = int(round(cols * min(1.0, max(0.0, pct))))
    for i in range(cols):
        ch = "█" if i < filled else "░"
        p.setPen(fill_color if i < filled else track_color)
        p.drawText(QPointF(x + i * cell_w, y_baseline), ch)
    return cell_w * cols


def draw_ring(
    p: QPainter,
    cx: float,
    cy: float,
    radius: float,
    stroke: float,
    pct: float,
    track: QColor,
    fill: QColor,
    start_deg: float = -225.0,
    span_deg: float = 270.0,
) -> None:
    """270° gauge arc. Qt angles are 1/16 degree; passed raw here and
    scaled internally. pct is 0..1."""
    rect = QRectF(cx - radius, cy - radius, radius * 2, radius * 2)

    pen_track = QPen(track)
    pen_track.setWidthF(stroke)
    pen_track.setCapStyle(Qt.RoundCap)
    p.setPen(pen_track)
    p.setBrush(Qt.NoBrush)
    # Qt drawArc: startAngle and spanAngle in 1/16 deg; positive = CCW.
    p.drawArc(rect, int(start_deg * 16), int(span_deg * 16))

    if pct > 0:
        pen_fill = QPen(fill)
        pen_fill.setWidthF(stroke)
        pen_fill.setCapStyle(Qt.RoundCap)
        p.setPen(pen_fill)
        p.drawArc(rect, int(start_deg * 16), int(span_deg * pct * 16))


def draw_heatmap_52w(
    p: QPainter,
    x: float,
    y: float,
    values: list[float],      # length 52*7, each 0..1
    cell: float,
    gap: float,
    track: QColor,
    fill_hex: str,
) -> None:
    """GitHub-style 52×7 grid. Rows = weekdays, cols = weeks."""
    p.setPen(Qt.NoPen)
    for i, v in enumerate(values):
        wi, di = divmod(i, 7)
        cx = x + wi * (cell + gap)
        cy = y + di * (cell + gap)
        if v < 0.05:
            p.setBrush(track)
        else:
            a = 0.2 + 0.8 * v
            c = QColor(fill_hex)
            c.setAlphaF(a)
            p.setBrush(c)
        p.drawRect(QRectF(cx, cy, cell, cell))


def draw_ticker_marquee(
    p: QPainter,
    x: float,
    y_baseline: float,
    clip_w: float,
    items: list,
    offset: float,
    color_hex_by_tier: tuple[str, str, str, str],
    font: QFont,
    sep_gap_px: float = 10.0,
    format_fn=lambda it: f"${it.cost_usd:.3f} {it.tool_label}",
) -> float:
    """Scrolling ticker tape — two end-to-end copies wrapped by ``offset``.

    ``offset`` is pixels scrolled so far (modulo is taken internally), so
    callers can feed a monotonically-increasing value from a QTimer and
    get seamless wrap without ever resetting.

    Returns the total strip width so callers can reason about cadence.
    """
    ordered = list(reversed(items or []))
    if not ordered:
        return 0.0
    fm = QFontMetrics(font)
    strings = [format_fn(it) for it in ordered]
    widths = [fm.horizontalAdvance(s) + sep_gap_px for s in strings]
    colors = [hex_to_qcolor(color_hex_by_tier[it.tier]) for it in ordered]
    strip_w = sum(widths) or 1
    clip = QRectF(x, y_baseline - fm.ascent(), clip_w, fm.height() + 2)
    copies = max(2, int(clip_w // max(strip_w, 1)) + 2)
    # Laid out once: the same strings are drawn every animation frame.
    statics = []
    for s in strings:
        static = QStaticText(s)
        static.setTextFormat(Qt.PlainText)
        static.prepare(QTransform(), font)
        statics.append(static)
    top = y_baseline - QFontMetricsF(font, p.device()).ascent()

    def draw(painter: QPainter, scroll: float) -> None:
        painter.save()
        painter.setClipRect(clip)
        cur_off = float(scroll) % strip_w
        # Anchor copy 0 at the left edge so the strip is always covered. As
        # `cur_off` grows, the strip slides leftward; copy 1 (positioned at
        # x_start + strip_w) seamlessly takes over once copy 0 has wrapped.
        x_start = x - cur_off
        painter.setFont(font)
        for repeat in range(copies):
            gx = x_start + repeat * strip_w
            for static, width, color in zip(statics, widths, colors):
                if gx + width < x:
                    gx += width
                    continue
                if gx > x + clip_w:
                    break
                painter.setPen(color)
                painter.drawStaticText(QPointF(gx, top), static)
                gx += width
        painter.restore()

    emit_marquee(p, "ticker", draw, offset)
    return strip_w


def draw_sparkline_bars(
    p: QPainter,
    x: float,
    y: float,
    w: float,
    h: float,
    values: list[float],
    color_hex: str,
    gap: float = 1.0,
    min_bar_h: float = 1.0,
) -> None:
    """Vertical bar sparkline. Each bar's alpha scales with its value."""
    if not values:
        return
    p.setPen(Qt.NoPen)
    mx = max(values) or 1.0
    bw = (w - gap * (len(values) - 1)) / len(values)
    for i, v in enumerate(values):
        bh = max(min_bar_h, (v / mx) * h)
        c = QColor(color_hex)
        c.setAlphaF(0.45 + 0.55 * (v / mx))
        p.setBrush(c)
        p.drawRect(QRectF(x + i * (bw + gap), y + h - bh, bw, bh))
