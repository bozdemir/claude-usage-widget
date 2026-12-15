# Claude Usage Widget

A cross-platform desktop widget that displays your Claude Code usage limits in real time. Always-on-top OSD overlay showing session and weekly utilization — built with PySide6 (Qt), so a single `pip install` works on Linux, macOS, and Windows.

![PyPI](https://img.shields.io/pypi/v/claude-usage-widget)
![Tests](https://github.com/bozdemir/claude-usage-widget/actions/workflows/tests.yml/badge.svg)
![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20macOS%20%7C%20Windows-blue)
![Python](https://img.shields.io/badge/python-3.10+-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## Screenshots

<p align="center">
  <img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-default.png" alt="OSD overlay" width="320" /><br/>
  <em>Always-on-top OSD: session + weekly utilisation, reset timers, live token-per-minute badge, subagent counter, and a scrolling per-turn cost ticker along the bottom.</em>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/popup-default.png" alt="Detail popup with usage bars, heatmaps, cost breakdown, and the AI-generated weekly report" width="540" /><br/>
  <em>Click the OSD to open the detail popup: forecasts, 5h/7d sparklines, 90-day heatmap, 52-week GitHub-style calendar, per-model cost breakdown with Anthropic-published rates, top projects, tips, and a Claude-authored weekly summary.</em>
</p>

### OSD view modes

Two layouts, switch with right-click → OSD View ▸. Selection persists to `~/.config/claude-usage/config.json` so a restart keeps it.

<table align="center">
  <tr>
    <td align="center"><b>Bars</b> — default, includes the scrolling ticker</td>
    <td align="center"><b>Gauge</b> — circular rings, car-dashboard vibe</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-default.png" alt="bars view" width="300" /></td>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-gauge-default.png" alt="gauge view" width="300" /></td>
  </tr>
</table>

### Themes

**11 built-in palettes** — 5 classics + 6 Claude-designed skins. Right-click the OSD → Theme ▸ to switch instantly; the choice persists to `~/.config/claude-usage/config.json`.

**Classics** (dark):

<table align="center">
  <tr>
    <td align="center"><b>default</b></td>
    <td align="center"><b>catppuccin-mocha</b></td>
    <td align="center"><b>dracula</b></td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-default.png" alt="default" width="260" /></td>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-catppuccin-mocha.png" alt="catppuccin-mocha" width="260" /></td>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-dracula.png" alt="dracula" width="260" /></td>
  </tr>
  <tr>
    <td align="center"><b>nord</b></td>
    <td align="center"><b>gruvbox-dark</b></td>
    <td></td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-nord.png" alt="nord" width="260" /></td>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-gruvbox-dark.png" alt="gruvbox-dark" width="260" /></td>
    <td></td>
  </tr>
</table>

**Claude-designed skins:**

<table align="center">
  <tr>
    <td align="center"><b>terminal</b><br/><em>htop vibe, green-on-black</em></td>
    <td align="center"><b>dashboard</b><br/><em>Bloomberg-terminal cool blue</em></td>
    <td align="center"><b>hud</b><br/><em>car-dashboard amber</em></td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-terminal.png" alt="terminal" width="260" /></td>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-dashboard.png" alt="dashboard" width="260" /></td>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-hud.png" alt="hud" width="260" /></td>
  </tr>
  <tr>
    <td align="center"><b>receipt</b> <sub>(light)</sub><br/><em>thermal-paper cream + red</em></td>
    <td align="center"><b>strip</b><br/><em>cool mint on mono-gray</em></td>
    <td align="center"><b>brutalist</b> <sub>(light)</sub><br/><em>white, heavy rules, crimson</em></td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-receipt.png" alt="receipt" width="260" /></td>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-strip.png" alt="strip" width="260" /></td>
    <td><img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-brutalist.png" alt="brutalist" width="260" /></td>
  </tr>
</table>

Gauge variants for every theme are available at `screenshots/osd-gauge-<theme>.png`.

## Features

- **Single `pip install`** -- no `apt`/`brew`/system libraries required, Qt is bundled
- **Real API data** -- 5h / 7d plan utilisation read from Claude Code's `/api/oauth/usage` endpoint (the same data the Claude UI shows)
- **Model-scoped weekly bar** -- when Anthropic reports a separate weekly cap for a specific model (e.g. **Fable**), a third bar appears automatically below Session and Weekly, labelled with the model name. It auto-hides when the API stops reporting it — works in bars, gauge, all 11 themes, and the detail popup.
- **Second provider (opt-in)** -- also track your local **OpenAI Codex** usage alongside Claude's: add `"codex"` to the `providers` config and the widget shows Codex 5h/weekly rows beneath Claude's (extra bars in bars view, a 2×2 ring grid in gauge), rendered natively in **all 11 themes**. Auto-hides when the Codex CLI is missing or logged out; off by default. See [Second provider: OpenAI Codex](#second-provider-openai-codex-opt-in).
- **OSD overlay** -- transparent, frameless; left-click opens the details popup, right-click shows a context menu. Stays on top by default — toggle it off to use it as a background desktop widget.
- **Live token stream** -- `● LIVE 5.3k tok/min` badge on the OSD while a Claude Code session is actively writing, derived from the conversation JSONLs
- **Per-turn cost ticker** -- a scrolling strip at the bottom of the OSD shows the USD cost of each assistant turn as it lands (`$0.156 ← Bash · 116`), colour-coded by quartile within the visible window so the tape always stays visually varied. Toggle via right-click → "Show cost ticker" or set `"show_ticker": false` in `config.json`.
- **Live news ticker (opt-in)** -- a second scrolling strip shows the latest Anthropic/Claude headlines sourced from Hacker News (top stories with 50+ upvotes). Fetched lazily, cached locally for 1 hour. Click the strip to open the article in your browser. **Off by default** because it makes outbound calls to a 3rd-party feed; enable via right-click → "Show news ticker" or set `"show_news": true` in `config.json`.
- **Subagent badge** -- when you spawn parallel subagents via the Task tool, the `CLAUDE` title gets a `⚙ N` counter next to it showing how many are currently writing. Hidden when zero so single-session use isn't cluttered.
- **Detail popup** -- usage bars, forecast, 5h/7d sparklines, 90-day heatmap, 52-week GitHub-style calendar, per-model cost breakdown, top projects, active sessions (resizable)
- **Auto-refresh** -- every 60 seconds by default; the interval adapts automatically, backing off up to 300 s when the endpoint rate-limits and snapping back on the next clean refresh (`refresh_seconds` / `refresh_max_seconds`)
- **Positioning** -- snap the OSD to any screen corner via right-click → "OSD Position", or drag it anywhere; the spot is remembered (`osd_position`, `osd_x`/`osd_y`)
- **Resizable** -- scroll wheel on the OSD (0.6x -- 4.0x); drag the popup window edges to widen it
- **Draggable** -- left-click drag on the OSD
- **Cost estimation** -- USD equivalent per model, cache savings, pay-as-you-go comparison for flat-fee subscribers
- **Usage forecasting** -- burn-rate prediction: "At current rate: 2h 30m to limit"
- **Per-project breakdown** -- top 5 projects by token usage today
- **Prompt-cache opportunities** -- scans recent sessions for repeated prompt prefixes and suggests `cache_control` changes with a concrete $ savings estimate
- **AI-generated weekly report (opt-in)** -- Claude Haiku writes a 3-4 sentence summary of your past week of usage (cached 1h; never leaks prompt text). Off by default; enable with `"ai_report_enabled": true`
- **Anomaly detection** -- flags days whose utilisation exceeds the 7/90-day baseline
- **Cost optimisation tips** -- suggests cache-hit-rate improvements and model-mix changes
- **Real-time burn/spike alerts** -- a bright OSD badge (`▲42%` / `▲SPIKE` / `▲STORM`) plus a debounced, once-per-episode notification when your 5-hour window burns abnormally fast or a single turn / retry-loop spikes tokens. The badge renders on the 5 classic themes for now; notifications and the `burn_alert` webhook fire on all 11
- **Peak-window awareness** -- an unobtrusive popup hint during Anthropic's weekday reduced-limit window (default ~5–11 AM Pacific; fully configurable)
- **Monthly budget** -- optional spend cap: set `monthly_budget_usd` to see month-to-date + projected end-of-month spend in the popup and get a once-per-month heads-up when you're on track to exceed it
- **Themes** -- 11 in all: 5 classic palettes (default, catppuccin-mocha, dracula, nord, gruvbox-dark) plus 6 designed skins (terminal, dashboard, hud, receipt, strip, brutalist)
- **Threshold notifications** -- native desktop notifications on crossing 75% / 90%
- **Webhooks** -- optional POST to Slack / Discord / custom URLs on threshold, daily-report, anomaly, budget-projection, or burn-alert events
- **Localhost JSON API** -- optional `http://127.0.0.1:8765/usage` for tmux / polybar / waybar integrations (prompt previews redacted at the serialization boundary)
- **CLI mode** -- `--json`, `--once`, `--field`, `--export csv|json` (with `--days N`, default 30) for scripts and status bars, plus `--statusline` for Claude Code's built-in [statusLine](docs/integrations/claude-code-statusline.md)
- **Update notifications** -- a daily background check against the GitHub Releases API; when a newer version is published you get one desktop notification and a banner in the right-click menu (notified once per version, never nagging). The running build's version is also shown at the foot of the menu.
- **Single-instance guard** -- a second `claude-usage` launch (login item, script, double-click) detects the running one via a per-user lock file and exits cleanly instead of stacking a duplicate OSD; a lock left behind by a crashed instance is reclaimed automatically.

## Requirements

- Python 3.10+
- Claude Code CLI installed and authenticated (OAuth) — the widget reads the same token, checking the `CLAUDE_CODE_OAUTH_TOKEN` environment variable first, then `~/.claude/.credentials.json`, then the macOS Keychain

## Installation

### Any platform (pip — recommended)

```bash
pip install --user --upgrade claude-usage-widget
claude-usage              # launches the OSD overlay (foreground)
claude-usage --detach     # …or run it in the background and free the shell (Linux/macOS; on Windows use Start-Process or pythonw)
claude-usage --version    # 0.13.8
```

That's it — no `apt`, no `brew`, no PyGObject, no rumps. `pip` pulls in just two pure-Python wheels (PySide6-Essentials, which ships Qt, and certifi for HTTPS), so the widget is self-contained with zero system libraries.

<details>
<summary><b>Autostart on login</b> (desktop entry or systemd user service)</summary>

Add `claude-usage --detach` to your desktop environment's autostart (KDE/GNOME: *Autostart* settings — make sure the entry points at the venv/pip path that actually has the widget installed), or use a systemd user service:

```ini
# ~/.config/systemd/user/claude-usage.service
[Unit]
Description=Claude Usage Widget
After=graphical-session.target

[Service]
ExecStart=%h/.local/bin/claude-usage
Restart=on-failure

[Install]
WantedBy=graphical-session.target
```

```bash
systemctl --user enable --now claude-usage
```

The single-instance guard makes double-starts harmless — a second launch just exits.
</details>

### macOS (Homebrew — optional)

If you prefer `brew` over `pip`:

```bash
brew tap bozdemir/tap
brew install claude-usage-widget
```

### From source

```bash
git clone https://github.com/bozdemir/claude-usage-widget.git
cd claude-usage-widget
pip install -e .
python3 main.py
```

## Usage

### OSD overlay controls

| Action              | Effect |
|---------------------|--------|
| **Left-click**      | Open the details popup |
| **Left-click drag** | Move the OSD |
| **Right-click**     | Open context menu (Details, Refresh, OSD Opacity, OSD View, OSD Position, Theme, Minimize/Restore, Show cost ticker, Show news ticker, Always on top, version, Quit) |
| **Scroll up / down**| Resize (0.6x -- 4.0x) |

### Context menu (right-click OSD)

- **(usage summary)** -- a dim, non-clickable header at the top showing your live session/weekly % (with the live token-per-minute rate while a session is writing)
- **Details…** -- open the detail popup
- **Refresh** -- force an immediate data refresh
- **OSD Opacity** -- 100% / 75% / 50% / 25%
- **OSD View ▸** -- switch between **Bars** (default — progress bars + cost ticker) and **Gauge** (two circular rings); auto-persisted
- **OSD Position ▸** -- snap the overlay to **Top Left / Top Right / Bottom Left / Bottom Right**, or drag it anywhere for a remembered **Custom** position; auto-persisted
- **Theme ▸** -- pick one of the 11 themes (5 classic palettes plus 6 skins: terminal, dashboard, hud, receipt, strip, brutalist); the choice persists to `~/.config/claude-usage/config.json` so a restart keeps it
- **Minimize / Restore** -- collapse the OSD to a thin progress strip showing the session %; hover it for every row's % and reset time
- **Show cost ticker** -- toggle the scrolling per-turn cost strip on the OSD
- **Show news ticker** -- toggle the Anthropic/Claude news headline strip on the OSD
- **Always on top** -- keep the OSD pinned above other windows (default), or turn it off to let it sit as a normal background desktop widget the window manager stacks behind your focused windows; persisted
- **claude-usage v`<version>`** -- a dim, disabled line showing the running build's version; when a newer release is published an **↑ Update available: `<tag>`** banner appears at the top of the menu, under the usage summary (click to copy the `pip install --upgrade` command)
- **Updated `<time>` ago** -- a dim, non-clickable line showing how long since the last successful refresh
- **Quit** -- exit the widget

## Statusline-fed rate limits

If your Claude Code `statusLine` command dumps its rate-limit payload to a JSON file, the widget can use it as a zero-cost data source — Claude Code rewrites the statusline continuously during an active session, so the file carries the same numbers as `/api/oauth/usage` at seconds freshness and no API spend. Point `statusline_cache_path` at a file shaped like:

```json
{
  "captured_at": "2026-07-11T22:52:05+09:00",
  "rate_limits": {
    "five_hour": {"used_percentage": 54, "resets_at": 1783795800},
    "seven_day": {"used_percentage": 46, "resets_at": 1784026800}
  }
}
```

With this configured the widget uses it two ways:

- **Endpoint relief** — while the dump is younger than `2 × refresh_seconds`, the `/api/oauth/usage` call is skipped and only forced through at most once per `usage_endpoint_min_seconds`. The endpoint is a low-budget resource shared with Claude Code itself; the forced calls keep the model-scoped/overage fields fresh and pick up consumption from headless `claude -p` runs, which never render a statusline.
- **Rate-limit fallback** — when the endpoint throttles us, a dump younger than 20 minutes beats the last on-disk sample, which can lag a whole rate-limit window behind.

Producing the file is up to your statusline script (it receives the payload from Claude Code on stdin and can `tee` the relevant part out). Expired windows in a stale dump are clamped to zero, and a missing/garbled file just disables the feature for that refresh.

## Second provider: OpenAI Codex (opt-in)

Run OpenAI Codex alongside Claude Code? The widget can show its usage too, right beneath Claude's — no separate menu-bar app. Add `"codex"` to `providers` in `config.json`:

```json
{
    "providers": ["claude", "codex"]
}
```

<p align="center">
  <img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-codex.png" alt="OSD showing Codex 5h and 7d rows beneath Claude's Session, Weekly and Fable rows" width="320" />
</p>

You get two extra rows in bars view — **Codex 5h** and **Codex 7d** — or a second pair of rings (a 2×2 grid) in gauge view, styled to match whichever of the 11 themes you're on.

- **Data source** — the widget speaks JSON-RPC over stdio to your local `codex app-server` (`account/rateLimits/read`) — the same numbers `codex` reports itself. No scraping, no account data stored or logged.
- **Cheap** — the RPC is spawned at most once per `codex_poll_seconds` (default 300 s), with an on-disk cache served in between; the read is hard-bounded so a stalled `codex` can never hang a refresh.
- **Graceful** — the Codex rows auto-hide when the `codex` CLI is missing, logged out, or returns no rate-limit data. POSIX-only for now (Linux/macOS).

The default `providers` is `["claude"]`, so existing users see no change.

## Configuration

All settings are optional. Copy `config.json.example` to `config.json` and edit the values you want to change:

```bash
cp config.json.example config.json
```

```json
{
    "daily_message_limit": 200,
    "weekly_message_limit": 1000,
    "daily_token_limit": 5000000,
    "weekly_token_limit": 25000000,
    "refresh_seconds": 60,
    "refresh_max_seconds": 300,
    "osd_opacity": 0.75,
    "osd_scale": 1.0
}
```

| Setting | Default | Description |
|---------|---------|-------------|
| `refresh_seconds` | `60` | Base poll interval — how often to fetch new data from the API (seconds) |
| `refresh_max_seconds` | `300` | Max poll interval when the API rate-limits/errors; the interval backs off exponentially toward this cap and snaps back to `refresh_seconds` on the next clean refresh |
| `statusline_cache_path` | `""` | Path to a statusLine-dumped rate-limit JSON file (see [Statusline-fed rate limits](#statusline-fed-rate-limits)). Empty = disabled. |
| `usage_endpoint_min_seconds` | `300` | With `statusline_cache_path` set: while the dump is seconds-fresh, `/api/oauth/usage` is called at most once per this many seconds. |
| `osd_opacity` | `0.75` | OSD background opacity (0.15--1.0) |
| `providers` | `["claude"]` | Add `"codex"` to also poll the local OpenAI Codex CLI (`codex app-server`) and show its 5h/weekly usage beneath Claude's — an extra ring row in gauge view, two extra bars in bars view. POSIX-only. |
| `codex_poll_seconds` | `300` | How often (seconds) to spawn the codex app-server RPC; an on-disk cache is served in between. |
| `daily_message_limit` | `200` | Daily message limit for local tracking in the popup |
| `weekly_message_limit` | `1000` | Weekly message limit for local tracking in the popup |
| `daily_token_limit` | `5000000` | Daily token limit for local tracking |
| `weekly_token_limit` | `25000000` | Weekly token limit for local tracking |
| `claude_dir` | `~/.claude` | Path to the Claude Code data directory |
| `theme` | `default` | Color theme for the OSD and popup. One of `default`, `catppuccin-mocha`, `dracula`, `nord`, `gruvbox-dark`, `terminal`, `dashboard`, `hud`, `receipt`, `strip`, `brutalist` |
| `show_ticker` | `true` | Whether the scrolling per-turn cost ticker is painted at the bottom of the OSD. Toggle at runtime via right-click → "Show cost ticker". |
| `show_news` | `false` | Whether the live Anthropic/Claude news headline strip is shown on the OSD. Off by default because it makes outbound calls to a 3rd-party feed. Toggle at runtime via right-click → "Show news ticker". |
| `ai_report_enabled` | `false` | Whether the AI-generated weekly report is produced. **Off by default** because it spends your Claude subscription credentials on a Haiku call. See [AI-generated weekly report](#ai-generated-weekly-report). |
| `osd_position` | `top-right` | Where the OSD anchors: `top-left`, `top-right`, `bottom-left`, `bottom-right`, or `custom`. Set from right-click → "OSD Position", or automatically to `custom` when you drag the overlay. |
| `osd_x` / `osd_y` | `null` | Exact screen coordinates used only when `osd_position` is `custom`. Written automatically on drag. |
| `osd_scale` | `1.0` | OSD zoom level (0.6–4.0). Updated automatically when you scroll the mouse wheel over the OSD, so it reopens at the same size. |
| `osd_minimized` | `false` | Whether the OSD is in its collapsed thin-strip form. Written automatically via right-click → "Minimize / Restore". |
| `osd_visible` | `true` | Whether the OSD overlay is shown. Written on quit so the widget reopens in the same visible/hidden state. |
| `osd_always_on_top` | `true` | Keep the OSD pinned above other windows. Set to `false` (or right-click → "Always on top") to let it sit as a normal background desktop widget. |
| `osd_view_mode` | `bars` | OSD layout: `bars` (progress bars + cost ticker) or `gauge` (circular rings). |
| `notifications_enabled` | `true` | Whether desktop notifications fire when usage crosses a threshold. |
| `notify_thresholds` | `[0.75, 0.90]` | Utilisation fractions that fire a notification when first crossed. |
| `api_server_enabled` | `false` | Enable the opt-in localhost JSON API (`/usage`, `/healthz`). |
| `api_server_host` / `api_server_port` | `127.0.0.1` / `8765` | Bind address and port for the localhost API. |
| `webhooks` | `{}` | Map of event → URL (`threshold_crossed`, `daily_report`, `anomaly`, `budget_projection`, `burn_alert`). |
| `peak_awareness_enabled` | `true` | Show an unobtrusive "reduced 5h limit" hint in the popup during Anthropic's weekday peak window. Tune the window with `peak_start_hour` (`5`), `peak_end_hour` (`11`, exclusive), `peak_timezone` (`America/Los_Angeles`), `peak_weekdays` (`[0,1,2,3,4]`, Mon–Fri). |
| `monthly_budget_usd` | `0.0` | Monthly spend cap (USD). Set > 0 to show month-to-date + projected spend in the popup and a once-per-month alert when projected to exceed it. `0` disables the feature (and its extra month-wide scan). |
| `budget_notify_enabled` / `budget_notify_ratio` | `true` / `1.0` | Whether the budget projection notification fires, and at what fraction of the cap (`0.9` warns at 90%). |
| `burn_alerts_enabled` | `true` | Real-time OSD badge + debounced notification when the 5h window burns fast or a turn / retry-loop spikes tokens. Tune with `burn_warn_pct_per_min` (`2.0`), `burn_crit_pct_per_min` (`5.0`), `burn_window_seconds` (`600`), `spike_token_multiplier` (`4.0`), `spike_min_tokens` (`20000`), `spike_baseline_min_turns` (`5`), `retry_storm_turns` (`3`), `retry_storm_window_seconds` (`120`), `burn_alert_cooldown_seconds` (`900`). |

Keys omitted from `config.json` fall back to built-in defaults, so `config.json.example` is an intentionally minimal starter listing only the most commonly changed keys. Everything else in the table above — the opt-in providers (Codex), statusline/endpoint tuning, the burn / peak / budget alerts, the localhost API, webhooks, and the auto-persisted OSD state — simply uses its default until you add it.

## Themes

The widget ships with 11 built-in color themes — 5 classics plus 6 Claude-designed skins. Select one by adding `"theme": "<name>"` to your `config.json`:

```json
{
    "theme": "dracula"
}
```

Available themes (gallery above):

**Classics (dark):**
- **default** -- the original widget palette
- **catppuccin-mocha** -- soft pastel dark theme
- **dracula** -- classic purple-and-pink dark theme
- **nord** -- cool arctic blue palette
- **gruvbox-dark** -- warm retro-style dark theme

**Claude-designed skins:**
- **terminal** -- htop/btop vibe, green-on-black hacker aesthetic
- **dashboard** -- Bloomberg-terminal clean cool blue, near-zero chroma
- **hud** -- car-dashboard amber on warm black, mil-spec green live dot
- **receipt** -- cream thermal-paper + near-black ink + red accents (light)
- **strip** -- cool mint on mono-gray, ultra-compact menu-bar vibe
- **brutalist** -- white, heavy rules, one crimson accent (light)

Every theme also styles the detail popup — see [`screenshots/popup-<theme>.png`](screenshots/) for each one.

## How It Works

The widget reads your Claude Code OAuth token using the same lookup order as Claude Code itself — the `CLAUDE_CODE_OAUTH_TOKEN` environment variable, then `~/.claude/.credentials.json`, then (macOS only) the Keychain — and calls Claude Code's own `/api/oauth/usage` endpoint, the same one the Claude UI uses, to read your plan-level utilization:

```json
{
  "five_hour": { "utilization": 58, "resets_at": "2026-04-14T10:00:00+00:00" },
  "seven_day": { "utilization": 10, "resets_at": "2026-04-20T03:00:00+00:00" }
}
```

These are the same values shown on the [claude.ai usage page](https://claude.ai/settings/usage). (A tiny `/v1/messages` call that reads `anthropic-ratelimit-*` headers remains as a fallback, but only when an API key is in use — with an OAuth token, the normal case, an unreachable endpoint falls back to the last-known on-disk samples instead.) The widget also reads local data from `~/.claude/` for message counts, token usage per model, and active session tracking.

The response also carries a `limits` array with any **model-scoped weekly caps** (e.g. a separate "Fable" weekly limit). The widget surfaces the highest-utilised scoped cap as an auto-appearing third bar, labelled by the model's display name; when the API stops reporting it the bar disappears on its own.

### How the OSD works

Qt's `QWidget` with `FramelessWindowHint | Tool | WindowDoesNotAcceptFocus` plus `WA_TranslucentBackground` gives us a transparent, borderless floating window (`WindowStaysOnTopHint` and the X11 notification window type are added only while "Always on top" is enabled). All drawing goes through `QPainter` (`drawRoundedRect`, `drawText`), so there's a single code path with no platform shims. On Linux the widget defaults to `QT_QPA_PLATFORM=xcb` (X11/XWayland); under a native Wayland session dragging still works — the compositor moves the window via `startSystemMove()` — but the dropped position can't be persisted, since Wayland doesn't let a client read its own screen coordinates. Corner presets work everywhere.

**Scale and opacity** -- the overlay stores a `scale` (0.6 -- 4.0, default 1.0) and `opacity` (0.15 -- 1.0, default 0.75). Scale multiplies every pixel dimension before drawing, so the widget resizes proportionally. Opacity is the alpha channel of the background fill only; bar and text remain at full alpha so they stay legible at low opacity.

**Refresh cycle** -- a daemon thread wakes on the poll timer, performs the API call, and emits a Qt signal back to the GUI thread (`Signal(object)`). The GUI thread then updates the OSD and the popup together. The poll interval is adaptive: it runs at `refresh_seconds` (default 60) while refreshes succeed, and backs off exponentially toward `refresh_max_seconds` (default 300) whenever a poll is rate-limited or errors, snapping back to the base on the next clean refresh — Anthropic's `/api/oauth/usage` is a low-budget endpoint shared with Claude Code, so a fixed fast poll against it just prolongs throttling. User interactions (scroll, drag, right-click) update in place and request an immediate repaint.

### Live token stream

The OSD renders a `● LIVE 5.3k tok/min` badge when a Claude Code session is actively writing. The detector scans `~/.claude/projects/*/*.jsonl` for assistant turns in the last 5 minutes (filtered cheaply by file mtime), sums their `output_tokens`, and divides by the window. The "live" dot only lights up when the newest turn is under 90 seconds old; the rate keeps showing for the full 5-minute window so bursts are visible in context.

### Per-turn cost ticker

A thin scrolling strip along the bottom of the OSD shows the USD cost of each assistant turn as it lands (`$0.156 ← Bash · 116`). The same JSONL scan that powers the live-tokens badge reads `usage.{input, output, cache_read, cache_creation}_tokens` from each unique message (dedup'd by Anthropic's `message.id`) and multiplies by the Anthropic-published rates in `pricing.py`. Multi-tool turns collapse to a compact `Read+2` label. Items are colour-coded by quartile rank within the current 40-item buffer (dim → blue → amber → red), so you always see four tiers regardless of whether you're on Haiku, Sonnet, or Opus — the tape stays meaningful when every turn happens to land in a narrow dollar band. Disable with the right-click menu or `show_ticker: false` in `config.json`.

### Subagent badge

Right next to the `CLAUDE` title, a `⚙ N` badge shows how many Task-tool subagents are actively writing. Detection is a stat-only glob of `~/.claude/projects/<proj>/<uuid>/subagents/agent-*.jsonl` filtered to files whose mtime is within the last 60 s — no file contents opened, negligible cost on every refresh. The badge is hidden when the count is zero so single-session users aren't nagged by a permanent `⚙ 0`.

### Prompt-cache opportunities

Scans your recent conversation history for repeated user-prompt prefixes (≥1024 tokens, ≥3 occurrences within the last 7 days) and estimates how much you'd save by enabling Anthropic's ephemeral prompt cache on them (`cache_creation` write once + `cache_read` for the rest). The top 5 are shown in the popup with a $ figure. Prompt previews stay local -- they're redacted from `--json` and the localhost API so raw prompt text never leaves your machine via those surfaces.

### AI-generated weekly report

A 3-4 sentence natural-language summary of the past week (top projects, total volume, cost/model mix) is generated on demand by Claude Haiku 4.5 and cached at `~/.claude/widget-cache/weekly-report.json` for one hour. The generator runs on a background thread so refresh stays synchronous. If the OAuth token is missing or Anthropic is unreachable, the section simply disappears. **Off by default** -- set `"ai_report_enabled": true` in `config.json` to turn it on. A failed attempt caches nothing, so while enabled it is retried on each refresh.

### Calendar heatmap (52 weeks × 7 days)

GitHub-style yearly activity grid below the 90-day strip. Rows are weekdays (Sunday at the top), columns are ISO weeks with today anchored in the rightmost column at its real weekday. Cell alpha maps to per-day peak session utilisation.

## Troubleshooting

### OSD not visible
- Check if the process is running: `ps aux | grep claude-usage` (Linux/macOS) or the Task Manager (Windows).
- Try launching from a terminal: `claude-usage` — any startup error prints to stderr.
- If you started it with `--detach`, check the log: `tail ~/.cache/claude-usage/widget.log`.
- It may simply be off-screen — right-click the tray/any visible part → **OSD Position ▸ Top Right** to snap it back (custom drag positions are clamped to a visible screen, but a resolution change can still tuck it into a corner).
- Already running? The single-instance guard makes a second launch print `claude-usage is already running; exiting.` to stderr and quit — look for the existing OSD instead. If a hidden or stuck instance is holding the lock, clear it with `pkill -f claude-usage` and relaunch.

### Linux: `qt.qpa.plugin: Could not load the Qt platform plugin "xcb"`
Qt 6.5+ needs one tiny system library that ships separately from the wheel:
```bash
sudo apt install -y libxcb-cursor0     # Ubuntu/Debian
sudo dnf install -y xcb-util-cursor    # Fedora
sudo pacman -S xcb-util-cursor         # Arch
```

### Linux: notifications don't appear
The widget shoots notifications via `notify-send`. Install it if missing:
```bash
sudo apt install libnotify-bin    # Ubuntu/Debian
sudo dnf install libnotify        # Fedora
sudo pacman -S libnotify          # Arch
```

### API authentication fails
- Make sure the Claude Code CLI is installed and you are logged in (the `claude` command should work in a terminal).
- The OAuth token is loaded in this order: the `CLAUDE_CODE_OAUTH_TOKEN` environment variable, then `~/.claude/.credentials.json`, then (macOS only) the login Keychain.
- **Dimmed Claude rows with "token expired · run claude":** Claude Code's access token lasts a few hours and only Claude Code refreshes it, the next time it runs. Until then the widget shows the last known numbers, dimmed. Run `claude` once: the widget notices Claude Code rewriting its token and is live again within a few seconds. The widget never refreshes or writes the token itself.
- **macOS — blank session/weekly with "No credentials":** Claude Code often stores the token only in the Keychain, and a GUI launch (Finder / Homebrew / a login item) may not have access to it. Launch `claude-usage` once from a Terminal and click **Always Allow** on the Keychain prompt, or export `CLAUDE_CODE_OAUTH_TOKEN`.

### Codex rows disappeared
The opt-in Codex rows auto-hide whenever `codex app-server` returns no rate-limit data. The most common cause is an expired OpenAI token — run `codex login` and the rows come back on the next poll. They also stay hidden when the `codex` CLI isn't on `PATH`, and on Windows (the provider is POSIX-only).

### Status shows "Rate limited"
The usage figures come from Anthropic's `/api/oauth/usage` endpoint, a low-budget endpoint shared with Claude Code. Polling it too often can trip its rate limit; the widget handles this gracefully (it keeps showing your last-known numbers and backs the poll interval off automatically), so it's harmless. If you see it a lot, raise `refresh_seconds` in `config.json`.

## FAQ

**Does it need an API key?**
No. It reuses the OAuth token Claude Code already created (env var → `~/.claude/.credentials.json` → macOS Keychain). If the `claude` CLI works, the widget works; it never has credentials of its own.

**Does it cost me anything / use my token budget?**
The usage fetch hits a lightweight status endpoint, not a model. The only feature that calls a model is the opt-in AI weekly report (one short Claude Haiku call, cached for an hour) — and it silently no-ops without a token.

**Does it send my prompts or data anywhere?**
Prompts, no — raw prompt text is redacted from the CLI, `--statusline`, and the localhost API. Network-wise it talks to Anthropic (the same endpoints Claude Code uses) plus two kinds of non-Anthropic calls: a once-daily version check against the GitHub Releases API (metadata only, best-effort — this is how update notifications work) and the opt-in news ticker / webhooks (off unless you enable them).

**How is this different from the claude.ai usage page?**
Same numbers, always-on-top, no browser — plus live tokens/min, a per-turn cost ticker, forecasts, heatmaps, per-model cost breakdown, an AI weekly summary, CLI/API surfaces, and webhooks.

**How do I update?**
`pip install --user --upgrade claude-usage-widget` (or `brew upgrade claude-usage-widget`), then restart the widget. An *Update available* banner also appears in the right-click menu when a new release lands.

## Contributing

Contributions are welcome. A few guidelines:

- **Bug reports** — open an issue with your OS, Python version, and the full error output.
- **Pull requests** — keep changes focused. One fix or feature per PR. Run the widget manually before submitting.
- **Tests** — run the suite headless with `QT_QPA_PLATFORM=offscreen python -m pytest -q` (install `pytest` first) and add a test when you change behavior. See [CONTRIBUTING.md](CONTRIBUTING.md) for the full dev setup.
- **Minimal runtime dependencies** — just PySide6-Essentials (Qt) and certifi (HTTPS CA bundle). No system libraries, no PyGObject/rumps; everything else uses the Python stdlib and platform-native CLIs. PRs that add heavier deps will be asked to make them optional.
- **Code style** — follow the existing conventions. No formatter is enforced; just match the surrounding code.

## Star history

<a href="https://www.star-history.com/#bozdemir/claude-usage-widget&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=bozdemir/claude-usage-widget&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=bozdemir/claude-usage-widget&type=Date" />
    <img alt="Star history of bozdemir/claude-usage-widget" src="https://api.star-history.com/svg?repos=bozdemir/claude-usage-widget&type=Date" />
  </picture>
</a>

## License

MIT
