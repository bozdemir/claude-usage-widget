<div align="center">

# Claude Usage Widget

### Your Claude Code limits, always in sight.

An always-on-top desktop widget for your Claude Code session and weekly limits, live cost and burn rate,<br/>
so a limit never cuts you off mid-task. Linux, macOS and Windows. One `pip install`, no API key.

[![PyPI](https://img.shields.io/pypi/v/claude-usage-widget?color=d97757&label=PyPI)](https://pypi.org/project/claude-usage-widget/)
[![Downloads](https://static.pepy.tech/badge/claude-usage-widget)](https://pepy.tech/project/claude-usage-widget)
[![Tests](https://github.com/bozdemir/claude-usage-widget/actions/workflows/tests.yml/badge.svg)](https://github.com/bozdemir/claude-usage-widget/actions/workflows/tests.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776ab)](https://pypi.org/project/claude-usage-widget/)
[![Platforms](https://img.shields.io/badge/platform-Linux%20%7C%20macOS%20%7C%20Windows-5b6ee1)](#installation)
[![License: MIT](https://img.shields.io/badge/license-MIT-6c7393)](https://github.com/bozdemir/claude-usage-widget/blob/main/LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/bozdemir/claude-usage-widget?color=e3b341)](https://github.com/bozdemir/claude-usage-widget/stargazers)

<img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/assets/hero.gif" alt="The widget in the corner of a desktop: while Claude Code works in a terminal, the session bar climbs, the cost ticker scrolls and the theme changes" width="880" />

</div>

## Quick start

```bash
pip install claude-usage-widget
claude-usage --detach
```

That's it. If Claude Code works on your machine, so does the widget: it uses the login Claude Code already has, so there's no API key or account to set up. Prefer `pipx` or Homebrew? See [Installation](#installation).

## Why you'll like it

- **No more surprise limits.** Your 5-hour session and weekly limits with reset countdowns, read from the same endpoint as the claude.ai usage page.
- **See what every turn costs.** A live ticker of per-turn cost, tokens per minute while Claude is writing, and today's spend per model at Anthropic's published rates.
- **A warning before the wall.** A burn-rate forecast ("2h 40m to limit"), fast-burn and token-spike alerts, and desktop notifications at 75% and 90%.
- **Out of your way.** A translucent overlay you can drag anywhere, shrink to a thin strip that shows every number on hover, or let sit behind your windows.
- **11 themes.** Five classic palettes and six designed skins, from a green-on-black terminal to a thermal receipt.
- **Private by design.** No API key, no account, no telemetry. It reads Claude Code's own token and never sends your prompts anywhere.

## Themes

Right-click the widget and pick **Theme** to switch instantly. Your choice is remembered.

<p align="center">
  <img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/assets/themes.png" alt="All 11 themes: default, catppuccin-mocha, dracula, nord and gruvbox-dark, then the terminal, dashboard, hud, receipt, strip and brutalist skins" width="880" />
</p>

## Bars, gauge or a thin strip

<p align="center">
  <img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/assets/views.png" alt="The same numbers as bars, as two gauge rings, and as a thin minimized strip with its hover tooltip" width="880" />
</p>

Right-click and pick **OSD View** for bars or gauges. **Minimize** shrinks it to a 6-pixel strip that still shows your session level at a glance; hover it for every number.

## Everything else is one click away

<table>
  <tr>
    <td width="46%" valign="top">
      <img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/assets/popup.png" alt="The detail popup: limits with sparklines, a 90-day and a 52-week heatmap, today's cost per model, top projects, tips and a weekly summary" width="100%" />
    </td>
    <td valign="top">

Click the widget for the detail popup:

- **Limits over time**: 5-hour and 7-day sparklines and a burn-rate forecast.
- **History**: a 90-day strip and a 52-week, GitHub-style calendar.
- **Cost**: today's spend per model, token by token, at Anthropic's published rates, plus what prompt caching saved you.
- **Where it went**: your top projects today and the sessions running right now.
- **Tips**: concrete suggestions, like moving light edits to a cheaper model, with a dollar figure.
- **Your week with Claude** (opt-in): a short summary written by Claude Haiku.

    </td>
  </tr>
</table>

<details>
<summary><b>All features</b></summary>

**Live usage**

- 5-hour session and weekly utilization from Claude Code's `/api/oauth/usage` endpoint, the data the claude.ai usage page shows.
- A third bar appears on its own when Anthropic reports a model-scoped weekly cap (Fable, for example), and disappears when it stops.
- `● LIVE 4.6k tok/min` while a Claude Code session is writing, and a `⚙ N` counter for Task subagents at work.
- Optional second provider: your local **OpenAI Codex** limits beneath Claude's (see [Codex](#openai-codex-as-a-second-provider)).
- Adaptive refresh: every 60 seconds, backing off up to 5 minutes while the endpoint is rate-limited.
- When Claude Code's token expires, the last known numbers stay up, dimmed, and the widget goes live again within seconds of you running `claude`.

**Cost and tokens**

- A scrolling per-turn cost ticker (`$0.156 ← Bash · 116`), colour-coded so the priciest turns stand out.
- Today's and this week's cost per model, cache savings, and the pay-as-you-go equivalent for subscribers.
- An optional monthly budget with a month-to-date total and an end-of-month projection.
- Prompt-cache opportunities: repeated prompt prefixes worth a `cache_control` breakpoint, with the savings in dollars.

**Alerts**

- Burn-rate forecast: "At current rate: 2h 40m to limit".
- Real-time fast-burn, token-spike and retry-storm badges (`▲42%`, `▲SPIKE`, `▲STORM`) with a once-per-episode notification.
- Desktop notifications when you cross 75% and 90%.
- Anomaly detection against your own 7 and 90-day baseline, and a hint during Anthropic's weekday reduced-limit window.

**Integrations**

- Webhooks to Slack, Discord or any URL on thresholds, daily reports, anomalies, budget projections and burn alerts.
- An opt-in localhost JSON API (`http://127.0.0.1:8765/usage`) for tmux, polybar or waybar.
- A CLI: `--json`, `--once`, `--field`, `--export csv|json` and `--statusline` for Claude Code's own [status line](docs/integrations/claude-code-statusline.md).

**The widget**

- A transparent, frameless overlay: drag it anywhere or snap it to a corner, and it reopens where you left it.
- Scroll to resize from 0.6x to 4x. Opacity, view, theme and position are all remembered.
- Always on top by default, or a normal desktop widget behind your windows.
- Update notifications when a new release is out, and a single-instance guard so a second launch never stacks a duplicate.
- Light on your machine: each refresh reads only what Claude Code appended since the last one, and the scrolling strips redraw just the text that moves.

</details>

## Installation

You need **Python 3.10+** and a logged-in **Claude Code** (if `claude` works in your terminal, you're set).

**pip**, on any platform:

```bash
pip install --user --upgrade claude-usage-widget
claude-usage              # run in the foreground
claude-usage --detach     # or in the background (Linux and macOS)
claude-usage --version    # 0.13.9
```

The widget ships its own Qt through two pure-Python wheels (PySide6-Essentials and certifi), so there's nothing else to install: no `apt`, no system libraries. On Windows, run it in the background with `pythonw` or `Start-Process`.

**pipx**, to keep it in its own environment:

```bash
pipx install claude-usage-widget
```

**Homebrew** on macOS:

```bash
brew install bozdemir/tap/claude-usage-widget
```

**From source:**

```bash
git clone https://github.com/bozdemir/claude-usage-widget.git
cd claude-usage-widget
pip install -e .
claude-usage
```

<details>
<summary><b>Start it on login</b></summary>

Add `claude-usage --detach` to your desktop's autostart (KDE and GNOME both have an *Autostart* setting; point it at the `claude-usage` that has the widget installed), or use a systemd user service:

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

Starting it twice is harmless: a second launch notices the first and exits.

</details>

## Usage

| Action | Effect |
|---|---|
| **Left-click** | Open the detail popup |
| **Drag** | Move the widget (the spot is remembered) |
| **Right-click** | Open the menu |
| **Scroll** | Resize, from 0.6x to 4x |

<details>
<summary><b>The right-click menu</b></summary>

- **Usage summary**: a dim header with your live session and weekly %, and the token rate while a session is writing.
- **Details…**: open the detail popup.
- **Refresh**: fetch new numbers now.
- **OSD Opacity**: 100%, 75%, 50% or 25%.
- **OSD View**: **Bars** (with the cost ticker) or **Gauge** (two rings).
- **OSD Position**: snap to any corner, or drag for a remembered custom spot.
- **Theme**: any of the 11 themes.
- **Minimize / Restore**: collapse to a thin strip with a hover tooltip.
- **Show cost ticker** and **Show news ticker**: toggle the scrolling strips.
- **Always on top**: pin it above other windows (default), or let it sit behind them.
- **Version and "Updated … ago"**: the running version, with an **Update available** banner at the top when a new release is out.
- **Quit**.

Every choice is saved to `~/.config/claude-usage/config.json`.

</details>

## Advanced

<details>
<summary><b>OpenAI Codex as a second provider</b></summary>

Use OpenAI Codex too? Add it to `providers` in `config.json` and its limits appear right under Claude's, in every theme:

```json
{
    "providers": ["claude", "codex"]
}
```

<p align="center">
  <img src="https://raw.githubusercontent.com/bozdemir/claude-usage-widget/main/screenshots/osd-codex.png" alt="The widget with Codex 5h and 7d rows beneath Claude's Session, Weekly and Fable rows" width="320" />
</p>

- **Data source**: JSON-RPC over stdio to your local `codex app-server` (`account/rateLimits/read`), the same numbers `codex` reports itself.
- **Cheap**: the RPC runs at most once per `codex_poll_seconds` (default 300), with an on-disk cache in between, and a stalled `codex` can never hang a refresh.
- **Graceful**: the rows hide themselves when `codex` is missing or logged out, and a plan without a 5-hour limit gets just its weekly row. Linux and macOS only for now.

</details>

<details>
<summary><b>Rate limits from Claude Code's status line</b></summary>

If your Claude Code `statusLine` command saves its rate-limit payload to a JSON file, point `statusline_cache_path` at it and the widget uses it as a free, seconds-fresh data source:

```json
{
  "captured_at": "2026-07-11T22:52:05+09:00",
  "rate_limits": {
    "five_hour": {"used_percentage": 54, "resets_at": 1783795800},
    "seven_day": {"used_percentage": 46, "resets_at": 1784026800}
  }
}
```

- **Endpoint relief**: while the file is younger than `2 × refresh_seconds`, the `/api/oauth/usage` call is skipped except once per `usage_endpoint_min_seconds`, which keeps the model-scoped fields fresh and catches headless `claude -p` runs.
- **Rate-limit fallback**: when the endpoint throttles, a file younger than 20 minutes beats the last stored sample.

Writing the file is up to your status line script: it gets the payload from Claude Code on stdin and can `tee` the relevant part out. Expired windows are clamped to zero, and a missing or garbled file is ignored.

</details>

<details>
<summary><b>Configuration</b></summary>

Everything is optional and saved for you from the menu, but you can edit `~/.config/claude-usage/config.json` directly. `config.json.example` lists the most common keys; anything you leave out uses its default.

| Setting | Default | What it does |
|---|---|---|
| `refresh_seconds` | `60` | How often to fetch new numbers. |
| `refresh_max_seconds` | `300` | The longest wait between fetches while the endpoint is rate-limited or erroring. |
| `theme` | `default` | `default`, `catppuccin-mocha`, `dracula`, `nord`, `gruvbox-dark`, `terminal`, `dashboard`, `hud`, `receipt`, `strip` or `brutalist`. |
| `osd_view_mode` | `bars` | `bars` (with the cost ticker) or `gauge`. |
| `osd_opacity` | `0.75` | Background opacity, 0.15 to 1.0. Text and bars stay fully opaque. |
| `osd_scale` | `1.0` | Size, 0.6 to 4.0. Saved when you scroll over the widget. |
| `osd_position` | `top-right` | `top-left`, `top-right`, `bottom-left`, `bottom-right` or `custom` (set when you drag it). |
| `osd_x` / `osd_y` | `null` | The custom position, saved when you drag it. |
| `osd_minimized` | `false` | Whether it's collapsed to the thin strip. |
| `osd_visible` | `true` | Whether it was showing when you quit. |
| `osd_always_on_top` | `true` | Pinned above other windows, or a normal background widget. |
| `show_ticker` | `true` | The scrolling per-turn cost ticker. |
| `show_news` | `false` | A strip of Anthropic and Claude headlines from Hacker News, with r/ClaudeAI as a fallback. Off by default because it calls third-party feeds. |
| `providers` | `["claude"]` | Add `"codex"` to show OpenAI Codex limits too (Linux and macOS). |
| `codex_poll_seconds` | `300` | How often to ask `codex app-server`; a cache is used in between. |
| `statusline_cache_path` | `""` | A status-line rate-limit file to read (see above). Empty turns it off. |
| `usage_endpoint_min_seconds` | `300` | With `statusline_cache_path` set and fresh, the most often the endpoint is still called. |
| `notifications_enabled` | `true` | Desktop notifications. |
| `notify_thresholds` | `[0.75, 0.90]` | The utilization levels that notify you when crossed. |
| `burn_alerts_enabled` | `true` | Fast-burn, spike and retry-storm alerts. Tune with `burn_warn_pct_per_min` (`2.0`), `burn_crit_pct_per_min` (`5.0`), `burn_window_seconds` (`600`), `spike_token_multiplier` (`4.0`), `spike_min_tokens` (`20000`), `spike_baseline_min_turns` (`5`), `retry_storm_turns` (`3`), `retry_storm_window_seconds` (`120`) and `burn_alert_cooldown_seconds` (`900`). |
| `peak_awareness_enabled` | `true` | A popup hint during Anthropic's weekday reduced-limit window. Tune with `peak_start_hour` (`5`), `peak_end_hour` (`11`), `peak_timezone` (`America/Los_Angeles`) and `peak_weekdays` (`[0,1,2,3,4]`). |
| `monthly_budget_usd` | `0.0` | A monthly spend cap. Above 0 it shows month-to-date and projected spend, and warns once a month if you're on track to go over. |
| `budget_notify_enabled` / `budget_notify_ratio` | `true` / `1.0` | Whether that warning fires, and at what share of the cap (`0.9` warns at 90%). |
| `ai_report_enabled` | `false` | The weekly summary in the popup. Off by default because it spends a short Claude Haiku call. |
| `api_server_enabled` | `false` | The localhost JSON API (`/usage`, `/healthz`). |
| `api_server_host` / `api_server_port` | `127.0.0.1` / `8765` | Where the API listens. |
| `webhooks` | `{}` | Event to URL: `threshold_crossed`, `daily_report`, `anomaly`, `budget_projection`, `burn_alert`. |
| `daily_message_limit` / `weekly_message_limit` | `200` / `1000` | Local message limits for the popup. |
| `daily_token_limit` / `weekly_token_limit` | `5000000` / `25000000` | Local token limits for the popup. |
| `claude_dir` | `~/.claude` | Where Claude Code keeps its data. |

</details>

<details>
<summary><b>How it works</b></summary>

**Your limits.** The widget finds Claude Code's OAuth token the way Claude Code does (the `CLAUDE_CODE_OAUTH_TOKEN` variable, then `~/.claude/.credentials.json`, then the macOS Keychain) and calls `/api/oauth/usage`, the endpoint behind the claude.ai usage page:

```json
{
  "five_hour": { "utilization": 58, "resets_at": "2026-04-14T10:00:00+00:00" },
  "seven_day": { "utilization": 10, "resets_at": "2026-04-20T03:00:00+00:00" }
}
```

Its `limits` array also carries model-scoped weekly caps, shown as the optional third bar. The widget only ever reads the token: it never refreshes or writes it.

**Tokens and cost.** Claude Code writes every conversation to `~/.claude/projects/` as JSONL. The widget reads each response once (deduplicated by message id, subagent transcripts included) and prices it at Anthropic's published rates, prompt-length tiers and cache writes included. Each refresh only reads what was appended since the last one.

**The overlay.** A frameless, translucent Qt window drawn entirely with `QPainter`, one code path on every platform. On Linux it runs through X11 or XWayland so it can place itself; under native Wayland, dragging still works but the position can't be remembered, because Wayland doesn't tell a window where it is.

**Refreshing.** A background thread fetches every `refresh_seconds` and hands the result to the GUI thread. The interval doubles while the endpoint is rate-limited (it's a small budget shared with Claude Code itself) and snaps back on the next good fetch. Prompt text never leaves your machine: it's redacted from the CLI, the status line and the localhost API.

</details>

## Troubleshooting

<details>
<summary><b>The widget isn't visible</b></summary>

- Is it running? `ps aux | grep claude-usage` on Linux or macOS, Task Manager on Windows.
- Run `claude-usage` in a terminal to see any startup error. With `--detach`, check `~/.cache/claude-usage/widget.log`.
- It may be off-screen after a resolution change: right-click any visible part and pick **OSD Position › Top Right**.
- `claude-usage is already running; exiting.` means another one is up. If it's stuck, `pkill -f claude-usage` and start it again.

</details>

<details>
<summary><b>Linux: <code>Could not load the Qt platform plugin "xcb"</code></b></summary>

Qt needs one small system library that the wheel can't ship:

```bash
sudo apt install -y libxcb-cursor0     # Ubuntu, Debian
sudo dnf install -y xcb-util-cursor    # Fedora
sudo pacman -S xcb-util-cursor         # Arch
```

</details>

<details>
<summary><b>Linux: no notifications</b></summary>

Notifications go through `notify-send`:

```bash
sudo apt install libnotify-bin    # Ubuntu, Debian
sudo dnf install libnotify        # Fedora
sudo pacman -S libnotify          # Arch
```

</details>

<details>
<summary><b>"token expired · run claude", or no numbers at all</b></summary>

- Make sure Claude Code is installed and logged in: `claude` should work in a terminal.
- **Dimmed rows with "token expired · run claude"**: Claude Code's access token lasts a few hours, and only Claude Code renews it, the next time it runs. Until then you see the last known numbers, dimmed. Run `claude` once and the widget is live again within a few seconds.
- **macOS, blank bars with "No credentials"**: Claude Code may keep the token only in the Keychain, which an app started from Finder or at login can't always read. Start `claude-usage` once from Terminal and click **Always Allow**, or export `CLAUDE_CODE_OAUTH_TOKEN`.

</details>

<details>
<summary><b>"Rate limited"</b></summary>

The usage endpoint has a small budget, shared with Claude Code. When it's used up, the widget keeps showing your last known numbers and waits longer between fetches, so it's harmless. If you see it often, raise `refresh_seconds`.

</details>

<details>
<summary><b>The Codex rows disappeared</b></summary>

They hide whenever `codex app-server` returns no rate-limit data. Usually the OpenAI login has expired: run `codex login` and they come back on the next poll. They also hide when `codex` isn't on your `PATH`, and on Windows.

</details>

## FAQ

**Does it need an API key?**
No. It reuses the login Claude Code already has. If `claude` works, the widget works, and it never holds credentials of its own.

**Does it cost anything or use my limits?**
Checking your usage calls a lightweight status endpoint, not a model. The only feature that calls a model is the opt-in weekly summary: one short Claude Haiku call, cached for an hour.

**Does it send my data anywhere?**
Your prompts never leave your machine. It talks to Anthropic (the same endpoints Claude Code uses), checks GitHub Releases once a day for updates, and calls the news feed and your webhooks only if you turn them on.

**How is it different from the claude.ai usage page?**
Same numbers, always in view and without a browser, plus tokens per minute, per-turn cost, forecasts, alerts, history, a CLI and an API.

**How do I update?**
`pip install --user --upgrade claude-usage-widget` (or `brew upgrade claude-usage-widget`) and restart it. The menu shows an **Update available** banner when a new release is out.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the dev setup.

- **Bugs**: open an issue with your OS, Python version and the full error output.
- **Pull requests**: one fix or feature each, with a test for the behaviour you change. Run the suite headless with `QT_QPA_PLATFORM=offscreen python -m pytest -q`.
- **Dependencies**: the runtime needs only PySide6-Essentials and certifi, and should stay that way. Heavier ideas need to be optional.

## Star history

If the widget has saved you from a surprise limit, a ⭐ helps other Claude Code users find it.

<a href="https://www.star-history.com/#bozdemir/claude-usage-widget&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=bozdemir/claude-usage-widget&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=bozdemir/claude-usage-widget&type=Date" />
    <img alt="Star history of bozdemir/claude-usage-widget" src="https://api.star-history.com/svg?repos=bozdemir/claude-usage-widget&type=Date" />
  </picture>
</a>

## License

[MIT](https://github.com/bozdemir/claude-usage-widget/blob/main/LICENSE). Not affiliated with or endorsed by Anthropic. Claude is a trademark of Anthropic.
