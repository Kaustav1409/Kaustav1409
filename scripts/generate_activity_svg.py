"""
Generate a crisp, responsive GitHub Stats & Recent Activity SVG.

- Compact honest banner (960x116) when data/github_stats.json is awaiting
  its first GitHub Actions sync.
- Full telemetry dashboard (960x270) when real API data is available.

Output:
    assets/activity.svg
"""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / "data" / "github_stats.json"
OUTPUT_FILE = ROOT / "assets" / "activity.svg"

WIDTH = 960

TYPE_COLORS = {
    "PUSH": "#48D7FF",
    "PR": "#00E7A4",
    "ISSUE": "#FFBD2E",
    "RELEASE": "#A78BFA",
    "CREATE": "#168BFF",
    "STAR": "#48D7FF",
}


def escape_xml(value: object) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def truncate(text: str, limit: int = 58) -> str:
    return text if len(text) <= limit else text[: limit - 1] + "…"


def load_data() -> dict | None:
    if not INPUT_FILE.exists():
        return None
    try:
        return json.loads(INPUT_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def render_pending() -> str:
    height = 112
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{height}"
    viewBox="0 0 {WIDTH} {height}"
    role="img"
    aria-label="GitHub live stats and activity awaiting initial workflow sync"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#04070D"/>
            <stop offset="58%" stop-color="#07111F"/>
            <stop offset="100%" stop-color="#0B1A2B"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #48D7FF; letter-spacing: 1.4px; }}
            .pill {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #FFBD2E; letter-spacing: 0.8px; }}
            .msg {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 16px; fill: #DCEBFF; font-weight: 600; }}
            .sub {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 13.5px; fill: #84A3C2; }}
        </style>
    </defs>
    <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="16" fill="url(#bg)" stroke="#1E3F66" stroke-width="1.4"/>
    <text x="34" y="38" class="eyebrow">GITHUB STATS &amp; RECENT ACTIVITY</text>
    <text x="{WIDTH - 34}" y="38" text-anchor="end" class="pill">SYNC PENDING</text>
    <line x1="34" y1="50" x2="{WIDTH - 34}" y2="50" stroke="#1A3556" stroke-width="1"/>
    <text x="34" y="76" class="msg">Live repository stats and public event log populate automatically on workflow run.</text>
    <text x="34" y="96" class="sub">Source: api.github.com  ·  Schedule: every 6 hours  ·  No fabricated metrics</text>
</svg>
'''


def generate_svg(data: dict | None) -> str:
    if not data:
        return render_pending()

    height = 276
    stats = data.get("stats", {})
    fetched_at = data.get("fetched_at", "")
    stats_cards = [
        ("REPOS", str(stats.get("public_repos", 0))),
        ("STARS", str(stats.get("total_stars", 0))),
        ("FOLLOWERS", str(stats.get("followers", 0))),
        ("RECENT PRs", str(stats.get("recent_prs", 0))),
    ]

    events = data.get("recent_events", [])
    if events:
        feed_lines = [
            (
                ev.get("type", "EVENT"),
                truncate(ev.get("summary", ""), 56),
                (ev.get("created_at") or "")[:10],
            )
            for ev in events[:4]
        ]
    else:
        repos = data.get("recent_repos", [])
        feed_lines = [
            (
                "REPO",
                truncate(f"Updated {r.get('name', '')} ({r.get('language') or 'code'})", 56),
                (r.get("updated_at") or "")[:10],
            )
            for r in repos[:4]
        ] or [("INFO", "No recent public events returned by GitHub API.", "")]

    stat_markup = []
    for i, (label, val) in enumerate(stats_cards):
        col = i % 2
        row = i // 2
        x = 34 + col * 158
        y = 70 + row * 82
        stat_markup.append(
            f'''
    <rect x="{x}" y="{y}" width="146" height="70" rx="10" fill="#0B1C31" stroke="#1C3A5E" stroke-width="1.2"/>
    <text x="{x + 16}" y="{y + 24}" class="kpi-lbl">{label}</text>
    <text x="{x + 16}" y="{y + 54}" class="kpi-val">{escape_xml(val)}</text>'''
        )

    feed_markup = []
    for idx, (tag, text, ts) in enumerate(feed_lines):
        y = 104 + idx * 32
        color = TYPE_COLORS.get(tag, "#48D7FF")
        feed_markup.append(
            f'''
    <rect x="382" y="{y - 13}" width="66" height="20" rx="5" fill="#0B1C31" stroke="{color}" stroke-width="1"/>
    <text x="415" y="{y + 1}" text-anchor="middle" class="tag" fill="{color}">{escape_xml(tag)}</text>
    <text x="460" y="{y + 2}" class="feed">{escape_xml(text)}</text>
    <text x="{WIDTH - 48}" y="{y + 2}" text-anchor="end" class="ts">{escape_xml(ts)}</text>'''
        )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{height}"
    viewBox="0 0 {WIDTH} {height}"
    role="img"
    aria-label="GitHub statistics and recent activity feed"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#050B14"/>
            <stop offset="100%" stop-color="#091526"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #48D7FF; letter-spacing: 1.4px; }}
            .live {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #00E7A4; letter-spacing: 0.8px; }}
            .kpi-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #7E9AB8; letter-spacing: 0.8px; }}
            .kpi-val {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 28px; font-weight: 800; fill: #E6F2FF; }}
            .tag {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 10px; font-weight: 700; }}
            .feed {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 13.5px; fill: #DCEBFF; }}
            .ts {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11.5px; fill: #7E9AB8; }}
            .footer {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #7E9AB8; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="18" fill="url(#bg)" stroke="#1E3F66" stroke-width="1.4"/>
    <text x="34" y="40" class="eyebrow">GITHUB STATS &amp; RECENT ACTIVITY</text>
    <text x="{WIDTH - 34}" y="40" text-anchor="end" class="live">LIVE SYNCED</text>
    <line x1="34" y1="54" x2="{WIDTH - 34}" y2="54" stroke="#1A3556" stroke-width="1"/>

    {"".join(stat_markup)}

    <rect x="366" y="70" width="560" height="152" rx="12" fill="#071220" stroke="#1A3556" stroke-width="1.2"/>
    {"".join(feed_markup)}

    <text x="34" y="252" class="footer">SYNCED {escape_xml(fetched_at[:16].replace("T", " "))} UTC  ·  SOURCE: api.github.com</text>
</svg>
'''


def main() -> None:
    data = load_data()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(data), encoding="utf-8")
    mode = "real data" if data else "compact sync-pending banner"
    print(f"Generated activity SVG ({mode}): {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
