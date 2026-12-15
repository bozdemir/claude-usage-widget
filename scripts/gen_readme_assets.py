#!/usr/bin/env python3
"""Render the README's images from synthetic data.

Nothing here reads ``~/.claude`` or calls an API: every number, project and
cost is made up below, so the pictures never show real projects, spend, or a
transient error from the moment they were taken.

Run from the repo root:
    .venv/bin/python scripts/gen_readme_assets.py

Writes ``assets/``: ``hero.gif``, ``themes.png``, ``views.png``,
``popup.png`` and ``social-preview.png``. The GIF needs ``ffmpeg`` on PATH
(palette quantization); that and this script are dev-only, not runtime
dependencies of the widget.

The OSD is designed around JetBrains Mono and the pictures use Inter for
headings. If they aren't installed, point ``README_ASSET_FONTS`` at a folder
of their .ttf files and they are loaded for this run only.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import time

os.environ["QT_QPA_PLATFORM"] = "offscreen"

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO_ROOT)

from PySide6.QtCore import QPointF, QRectF, Qt  # noqa: E402
from PySide6.QtGui import (  # noqa: E402
    QColor, QFont, QFontDatabase, QFontMetricsF, QImage, QLinearGradient, QPainter, QPen,
    QRadialGradient,
)
from PySide6.QtWidgets import QApplication  # noqa: E402

from claude_usage import pricing  # noqa: E402
from claude_usage.collector import UsageStats  # noqa: E402
from claude_usage.live_stream import LiveActivity  # noqa: E402
from claude_usage.overlay import VIEW_MODE_BARS, VIEW_MODE_GAUGE, UsageOverlay  # noqa: E402
from claude_usage.skins import SKIN_MODULES  # noqa: E402
from claude_usage.themes import THEMES  # noqa: E402
from claude_usage.ticker import TickerItem  # noqa: E402
from claude_usage.widget import UsagePopup  # noqa: E402

OUT_DIR = os.path.join(REPO_ROOT, "assets")
NOW = time.time()
CLASSIC_THEMES = ["default", "catppuccin-mocha", "dracula", "nord", "gruvbox-dark"]
SKIN_THEMES = ["terminal", "dashboard", "hud", "receipt", "strip", "brutalist"]

# Synthetic turns for the cost ticker: (tool, cost in USD, output tokens).
DEMO_TURNS = [
    ("Read", 0.0412, 188), ("Grep", 0.0237, 96), ("Edit", 0.1318, 742),
    ("Bash", 0.0581, 214), ("Read+2", 0.2264, 1630), ("Write", 0.1875, 2210),
    ("Bash", 0.0329, 131), ("Edit", 0.0946, 508), ("TaskUpdate", 0.0173, 64),
    ("", 0.1452, 912), ("Read", 0.0368, 142), ("Edit+1", 0.2711, 1984),
]


def _project(name: str) -> str:
    """A project key as Claude Code writes it, under this user's home, so
    the popup prettifies it to ``~/<name>``."""
    return os.path.expanduser("~").replace("/", "-") + "-" + name


def _ticker_items(turns=DEMO_TURNS) -> list[TickerItem]:
    return [
        TickerItem(ts=NOW - (len(turns) - i) * 40, msg_id=f"demo_{i}", cost_usd=cost,
                   tool=tool, output_tokens=out, model="claude-opus-5-5")
        for i, (tool, cost, out) in enumerate(turns)
    ]


def _wave(n: int, base: float, amp: float, period: float, phase: float = 0.0) -> list[float]:
    import math
    return [max(0.0, min(1.0, base + amp * math.sin((i + phase) / period * 2 * math.pi)
                         + 0.06 * math.sin(i * 1.7)))
            for i in range(n)]


def demo_stats(session: float = 0.47) -> UsageStats:
    """A believable mid-afternoon on a Max plan."""
    st = UsageStats()
    st.session_utilization = session
    st.session_reset = int(NOW + 2 * 3600 + 18 * 60)
    st.weekly_utilization = 0.62
    st.weekly_reset = int(NOW + 3 * 86400 + 5 * 3600)
    st.subscription_type = "max"
    st.live_activity = LiveActivity(is_live=True, tokens_per_minute=4600.0,
                                    output_tokens_last_window=23000, last_activity_ts=NOW - 5)
    st.active_subagent_count = 2
    st.ticker_items = _ticker_items()
    st.today_messages, st.today_sessions = 146, 4
    st.week_messages, st.week_sessions = 812, 19
    st.today_tokens, st.week_tokens = 182_400, 1_046_000
    st.week_cost, st.cache_savings = 63.40, 112.70
    st.today_by_model_detailed = {
        "claude-opus-5-5": {"input": 1_240, "output": 96_800, "cache_read": 18_400_000,
                            "cache_creation": 612_000, "cache_creation_1h": 0},
        "claude-sonnet-5-5": {"input": 860, "output": 41_300, "cache_read": 5_200_000,
                              "cache_creation": 233_000, "cache_creation_1h": 0},
    }
    st.today_cost = float(pricing.calculate_stats_cost(st.today_by_model_detailed)["total"])
    st.today_by_project = {_project("api-server"): 96_100, _project("web-app"): 52_400,
                           _project("infra"): 33_900}
    st.session_history = _wave(30, 0.18, 0.12, 22)[:-8] + [0.31, 0.34, 0.37, 0.39, 0.41, 0.43, 0.45, session]
    st.weekly_history = _wave(28, 0.45, 0.14, 16)
    st.daily_heatmap = _wave(90, 0.48, 0.3, 7)
    st.yearly_heatmap = [v if i > 120 else v * 0.2 for i, v in enumerate(_wave(364, 0.46, 0.32, 7, 2))]
    st.session_forecast = {"hits_limit_in_seconds": 2 * 3600 + 40 * 60, "will_hit_before_reset": False}
    st.weekly_forecast = {}
    st.tips = [
        "Opus handles 70% of your output. Shifting light edits to Sonnet could save ~$9/week.",
        "Cache saved $112.70 this week, about 1.8x your bill. Keep prompts stable to keep it up.",
    ]
    st.weekly_report_text = (
        "A busy week across three projects, mostly on Opus 5.5 with Sonnet for quick edits. "
        "Caching carried most of the load, and the priciest turns stayed under $0.30."
    )
    st.active_sessions = [
        {"cwd": os.path.expanduser("~/api-server"), "startedAt": int((NOW - 47 * 60) * 1000)},
        {"cwd": os.path.expanduser("~/web-app"), "startedAt": int((NOW - 2 * 3600 - 14 * 60) * 1000)},
    ]
    return st


# ---------------------------------------------------------------- rendering

def render_osd(theme: str, stats: UsageStats, *, mode=VIEW_MODE_BARS, scale=2.0,
               opacity=1.0, ticker_offset=900.0, minimized=False) -> QImage:
    ov = UsageOverlay({"theme": theme, "osd_scale": scale, "osd_opacity": opacity,
                       "show_ticker": True, "show_news": False, "osd_view_mode": mode})
    ov.update_stats(stats)
    if minimized:
        ov.toggle_minimized()
    ov._ticker_offset = ticker_offset
    img = ov.grab().toImage()
    ov.deleteLater()
    return img


def wallpaper(w: int, h: int) -> QImage:
    img = QImage(w, h, QImage.Format_ARGB32_Premultiplied)
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    g = QLinearGradient(0, 0, w, h)
    g.setColorAt(0.0, QColor("#141726"))
    g.setColorAt(1.0, QColor("#0b0d16"))
    p.fillRect(0, 0, w, h, g)
    # A warm Claude-orange glow top right, a violet one bottom left.
    for cx, cy, r, rgba in ((0.85, 0.15, 0.55, (217, 119, 87, 70)),
                            (0.1, 0.95, 0.6, (107, 92, 255, 52))):
        rg = QRadialGradient(QPointF(w * cx, h * cy), max(w, h) * r)
        rg.setColorAt(0.0, QColor(*rgba))
        rg.setColorAt(1.0, QColor(0, 0, 0, 0))
        p.fillRect(0, 0, w, h, rg)
    p.end()
    return img


def _font(size_px: float, bold=False, family="Inter", mono=False) -> QFont:
    f = QFont("JetBrains Mono" if mono else family)
    f.setStyleHint(QFont.Monospace if mono else QFont.SansSerif)
    f.setPixelSize(int(size_px))
    if bold:
        f.setWeight(QFont.Bold)
    return f


def card(img: QImage, x: float, y: float, w: float, h: float, r: float = 18,
         fill="#161925", border="#2a2f45") -> None:
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    p.setPen(QPen(QColor(border), 1.5))
    p.setBrush(QColor(fill))
    p.drawRoundedRect(QRectF(x, y, w, h), r, r)
    p.end()


def label(p: QPainter, text: str, x: float, y: float, size=22, color="#c9cde0", bold=False,
          center_w: float | None = None, mono=False) -> None:
    f = _font(size, bold=bold, mono=mono)
    p.setFont(f)
    p.setPen(QColor(color))
    if center_w is not None:
        x += (center_w - QFontMetricsF(f).horizontalAdvance(text)) / 2
    p.drawText(QPointF(x, y), text)


def themes_png(path: str) -> None:
    """All 11 themes, bars view, on one card: the classics, then the skins."""
    st = demo_stats()
    shots = {t: render_osd(t, st, scale=1.5) for t in CLASSIC_THEMES + SKIN_THEMES}
    gap, pad, lab = 40, 50, 48
    rows_def = [CLASSIC_THEMES, SKIN_THEMES[:3], SKIN_THEMES[3:]]
    row_w = [sum(shots[t].width() for t in r) + gap * (len(r) - 1) for r in rows_def]
    row_h = [max(shots[t].height() for t in r) for r in rows_def]
    W = pad * 2 + max(row_w)
    H = pad * 2 + sum(row_h) + len(rows_def) * lab + (len(rows_def) - 1) * gap
    img = QImage(W, H, QImage.Format_ARGB32_Premultiplied)
    img.fill(0)
    card(img, 0, 0, W, H, r=28, fill="#10131d", border="#262b3f")
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    y = pad
    for r, rw, rh in zip(rows_def, row_w, row_h):
        x = pad + (W - 2 * pad - rw) / 2
        for t in r:
            s = shots[t]
            label(p, t, x, y + 28, size=24, color="#9aa1bd", center_w=s.width(), mono=True)
            p.drawImage(QPointF(x, y + lab), s)
            x += s.width() + gap
        y += lab + rh + gap
    p.end()
    img.save(path)


def views_png(path: str) -> None:
    """Bars, gauge and the minimized capsule with its hover tooltip."""
    st = demo_stats()
    bars = render_osd("catppuccin-mocha", st, scale=1.6)
    gauge = render_osd("catppuccin-mocha", st, mode=VIEW_MODE_GAUGE, scale=1.6)
    mini = render_osd("catppuccin-mocha", st, scale=1.6, minimized=True)
    probe = UsageOverlay({"theme": "catppuccin-mocha"})
    probe.update_stats(st)
    probe.toggle_minimized()
    tooltip_lines = probe.toolTip().splitlines()
    pad, gap, lab = 44, 56, 50
    W = pad * 2 + bars.width() + gauge.width() + mini.width() + 2 * gap
    H = pad * 2 + lab + max(bars.height(), gauge.height())
    img = QImage(W, H, QImage.Format_ARGB32_Premultiplied)
    img.fill(0)
    card(img, 0, 0, W, H, r=28, fill="#10131d", border="#262b3f")
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    x = pad
    for name, s in (("bars", bars), ("gauge", gauge), ("minimized", mini)):
        label(p, name, x, pad + 26, size=22, color="#9aa1bd", center_w=s.width(), mono=True)
        p.drawImage(QPointF(x, pad + lab), s)
        if name == "minimized":
            # The hover tooltip it shows, drawn as Qt draws it.
            tip_y = pad + lab + s.height() + 14
            f = _font(19, mono=True)
            lines = tooltip_lines
            fm = QFontMetricsF(f)
            tw = max(fm.horizontalAdvance(t) for t in lines) + 28
            th = len(lines) * fm.height() + 18
            p.setPen(QPen(QColor("#4a5072"), 1.2))
            p.setBrush(QColor("#1e2030"))
            p.drawRoundedRect(QRectF(x + 40, tip_y, tw, th), 8, 8)
            p.setFont(f)
            p.setPen(QColor("#cdd6f4"))
            for i, t in enumerate(lines):
                p.drawText(QPointF(x + 54, tip_y + 9 + fm.ascent() + i * fm.height()), t)
        x += s.width() + gap
    p.end()
    img.save(path)


def popup_png(path: str) -> None:
    app = QApplication.instance()
    app.setFont(_font(14))
    popup = UsagePopup({"theme": "default", "show_ticker": True})
    popup.resize(560, 400)
    popup.update_stats(demo_stats())
    popup.show()
    for _ in range(20):
        app.processEvents()
    content = popup._content
    content.adjustSize()
    for _ in range(10):
        app.processEvents()
    content.grab().save(path)
    popup.close()


# ------------------------------------------------------------------- hero

HERO_W, HERO_H, HERO_FPS, HERO_SECONDS = 1100, 540, 15, 10
# (seconds, terminal line, session % after it, tok/min): the agent works,
# the OSD follows.
HERO_SCRIPT = [
    (2.2, ("●", "Read", "src/api/auth.py"), 0.47, 3800.0),
    (3.0, ("●", "Grep", '"rate_limit" in src/'), 0.47, 4200.0),
    (3.8, ("●", "Edit", "src/api/auth.py  +24 -3"), 0.48, 5100.0),
    (4.9, ("●", "Bash", "pytest tests/api -q"), 0.49, 4700.0),
    (5.7, (" ", "", "42 passed in 3.1s"), 0.49, 4400.0),
    (6.6, ("●", "", "Done. /login now allows 5 attempts a minute."), 0.50, 3900.0),
]
HERO_PROMPT = "add rate limiting to the /login endpoint"
HERO_THEMES = [(0.0, "catppuccin-mocha"), (3.4, "default"), (6.8, "dracula")]


def _terminal(p: QPainter, x: float, y: float, w: float, h: float, t: float) -> None:
    """A dark terminal window running a Claude Code session, as of time t."""
    p.setPen(QPen(QColor("#2b3047"), 1.5))
    p.setBrush(QColor(12, 14, 22, 236))
    p.drawRoundedRect(QRectF(x, y, w, h), 14, 14)
    for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(c))
        p.drawEllipse(QPointF(x + 24 + i * 22, y + 22), 6.5, 6.5)
    label(p, "~/api-server", x, y + 28, size=15, color="#6c7393", center_w=w, mono=True)
    p.setPen(QPen(QColor("#22263a"), 1))
    p.drawLine(QPointF(x, y + 44), QPointF(x + w, y + 44))
    f = _font(17, mono=True)
    fm = QFontMetricsF(f)
    lh = fm.height() * 1.55
    cx, cy = x + 26, y + 44 + 34
    p.setFont(f)
    p.setPen(QColor("#7d86ad"))
    p.drawText(QPointF(cx, cy), "$ claude")
    cy += lh * 1.3
    typed = HERO_PROMPT[: max(0, int((t - 0.4) / 1.4 * len(HERO_PROMPT)))]
    p.setPen(QColor("#e6e9f5"))
    p.drawText(QPointF(cx, cy), "> " + typed + ("▌" if t < 2.1 and int(t * 3) % 2 == 0 else ""))
    cy += lh * 1.3
    for at, (bullet, tool, text), _pct, _tpm in HERO_SCRIPT:
        if t < at:
            break
        x2 = cx
        if bullet.strip():
            p.setPen(QColor("#d97757") if tool else QColor("#4ade80"))
            p.drawText(QPointF(x2, cy), bullet)
        x2 += fm.horizontalAdvance("● ")
        if tool:
            p.setFont(_font(17, bold=True, mono=True))
            p.setPen(QColor("#e6e9f5"))
            p.drawText(QPointF(x2, cy), tool)
            x2 += QFontMetricsF(_font(17, bold=True, mono=True)).horizontalAdvance(tool + " ")
            p.setFont(f)
        p.setPen(QColor("#8fd18f") if text.endswith("s") and "passed" in text
                 else QColor("#c9cde0") if not tool else QColor("#9aa1bd"))
        p.drawText(QPointF(x2, cy), text)
        cy += lh


def hero_gif(path: str) -> None:
    """The widget in the corner of a desktop while Claude Code works."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        print("     skipped: ffmpeg not found")
        return
    overlays = {}
    for _at, theme in HERO_THEMES:
        ov = UsageOverlay({"theme": theme, "osd_scale": 1.6, "osd_opacity": 0.88,
                           "show_ticker": True, "show_news": False})
        overlays[theme] = ov
    wall = wallpaper(HERO_W, HERO_H)
    n = HERO_FPS * HERO_SECONDS
    with tempfile.TemporaryDirectory() as tmp:
        state = None
        for i in range(n):
            t = i / HERO_FPS
            theme = [th for at, th in HERO_THEMES if t >= at][-1]
            done = [s for s in HERO_SCRIPT if t >= s[0]]
            pct, tpm = (done[-1][2], done[-1][3]) if done else (0.46, 2600.0)
            ov = overlays[theme]
            if state != (theme, pct, tpm):
                st = demo_stats(session=pct)
                st.live_activity = LiveActivity(is_live=True, tokens_per_minute=tpm,
                                                output_tokens_last_window=int(tpm * 5),
                                                last_activity_ts=NOW - 2)
                ov.update_stats(st)
                state = (theme, pct, tpm)
            ov._ticker_offset = 520.0 + t * 30.0
            osd = ov.grab().toImage()
            frame = QImage(wall)
            p = QPainter(frame)
            p.setRenderHint(QPainter.Antialiasing)
            p.setRenderHint(QPainter.TextAntialiasing)
            _terminal(p, 40, 64, 560, 420, t)
            p.drawImage(QPointF(HERO_W - osd.width() - 40, 64), osd)
            p.end()
            frame.save(os.path.join(tmp, f"f{i:04d}.png"))
        subprocess.run(
            [ffmpeg, "-loglevel", "error", "-y", "-framerate", str(HERO_FPS),
             "-i", os.path.join(tmp, "f%04d.png"),
             "-vf", "split[a][b];[a]palettegen=max_colors=200:stats_mode=diff[p];"
                    "[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle",
             "-loop", "0", path],
            check=True,
        )


def social_png(path: str) -> None:
    """GitHub's link-preview card: 1280x640, the title left, the OSD right."""
    W, H = 1280, 640
    img = wallpaper(W, H)
    st = demo_stats()
    osd = render_osd("catppuccin-mocha", st, scale=2.1, opacity=0.92)
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    p.setRenderHint(QPainter.TextAntialiasing)
    x = 84
    p.setFont(_font(74, bold=True, family="Inter Display"))
    p.setPen(QColor("#f2f3fa"))
    p.drawText(QPointF(x, 232), "Claude Usage")
    p.drawText(QPointF(x, 318), "Widget")
    p.setFont(_font(30, family="Inter"))
    p.setPen(QColor("#b4bad6"))
    p.drawText(QPointF(x, 388), "Your Claude Code limits,")
    p.drawText(QPointF(x, 430), "always in sight.")
    pill = "pip install claude-usage-widget"
    pf = _font(22, mono=True)
    pw = QFontMetricsF(pf).horizontalAdvance("$ " + pill) + 44
    p.setPen(QPen(QColor("#3a4060"), 1.5))
    p.setBrush(QColor(20, 23, 36, 230))
    p.drawRoundedRect(QRectF(x, 482, pw, 56), 14, 14)
    p.setFont(pf)
    p.setPen(QColor("#d97757"))
    p.drawText(QPointF(x + 22, 518), "$")
    p.setPen(QColor("#e6e9f5"))
    p.drawText(QPointF(x + 22 + QFontMetricsF(pf).horizontalAdvance("$ "), 518), pill)
    p.drawImage(QPointF(W - osd.width() - 70, (H - osd.height()) / 2), osd)
    p.end()
    img.save(path)


def _load_fonts() -> None:
    folder = os.environ.get("README_ASSET_FONTS")
    if not folder:
        return
    for name in sorted(os.listdir(folder)):
        if name.lower().endswith((".ttf", ".otf")):
            QFontDatabase.addApplicationFont(os.path.join(folder, name))


def main() -> int:
    os.makedirs(OUT_DIR, exist_ok=True)
    QApplication([])
    _load_fonts()
    steps = {
        "themes.png": themes_png,
        "views.png": views_png,
        "popup.png": popup_png,
        "social-preview.png": social_png,
        "hero.gif": hero_gif,
    }
    only = set(sys.argv[1:])
    for name, fn in steps.items():
        if only and name not in only:
            continue
        print(f"  -> assets/{name}")
        fn(os.path.join(OUT_DIR, name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
