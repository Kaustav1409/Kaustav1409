"""
Generate seamless, continuously animated Contribution Constellation SVG.

Uses genuine GitHub contribution data from data/contributions.json.
Zero Pac-Man, zero rounded-rectangle wrapper — blends directly into #06111F.

Output:
    assets/contributions.svg
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / "data" / "contributions.json"
OUTPUT_FILE = ROOT / "assets" / "contributions.svg"

WIDTH = 960
HEIGHT = 278

LEVEL_COLORS = {
    0: "#0D1B33",
    1: "#124BE5",
    2: "#167BFF",
    3: "#19D9FF",
    4: "#EAF5FF",
}


def load_data() -> dict:
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Could not find: {INPUT_FILE}")
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def escape_xml(value: object) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def build_calendar(days: list[dict]) -> list[list[dict | None]]:
    if not days:
        return []
    first_date = date.fromisoformat(days[0]["date"])
    sunday_offset = (first_date.weekday() + 1) % 7
    weeks: list[list[dict | None]] = []
    week: list[dict | None] = [None] * sunday_offset
    for day in days:
        week.append(day)
        if len(week) == 7:
            weeks.append(week)
            week = []
    if week:
        while len(week) < 7:
            week.append(None)
        weeks.append(week)
    return weeks


def build_month_labels(weeks: list[list[dict | None]]) -> list[tuple[int, str]]:
    labels: list[tuple[int, str]] = []
    seen: set[tuple[int, int]] = set()
    last_w = -10
    for w_idx, week in enumerate(weeks):
        for day in week:
            if day is None:
                continue
            d = date.fromisoformat(day["date"])
            key = (d.year, d.month)
            if key not in seen:
                seen.add(key)
                # Prevent adjacent partial-week month labels (e.g. DEC/JAN) from colliding
                if w_idx - last_w >= 3:
                    labels.append((w_idx, d.strftime("%b").upper()))
                    last_w = w_idx
            break
    return labels


def generate_svg(data: dict) -> str:
    days = data.get("days", [])
    stats = data.get("statistics", {})
    username = data.get("username", "Kaustav1409")
    total = int(stats.get("total", 0))
    current_streak = int(stats.get("current_streak", 0))
    longest_streak = int(stats.get("longest_streak", 0))
    best_day = stats.get("best_day") or {}
    best_date = best_day.get("date", "")
    best_count = int(best_day.get("count", 0))

    weeks = build_calendar(days)
    week_count = max(1, len(weeks))

    grid_x = 56
    grid_y = 114
    grid_w = WIDTH - grid_x - 48
    step_x = grid_w / max(1, week_count - 1)
    step_y = 17

    links: list[str] = []
    nodes: list[str] = []
    peak_coords: tuple[float, float] | None = None
    prev: tuple[float, float, int] | None = None

    for w_idx, week in enumerate(weeks):
        cx = grid_x + w_idx * step_x
        for d_idx, day in enumerate(week):
            if day is None:
                continue
            cy = grid_y + d_idx * step_y
            count = int(day.get("count", 0))
            level = max(0, min(4, int(day.get("level", 0))))
            d_str = day.get("date", "")
            color = LEVEL_COLORS[level]

            if count == 0:
                nodes.append(
                    f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="1.9" fill="{color}" opacity="0.58">'
                    f'<title>0 contributions on {escape_xml(d_str)}</title></circle>'
                )
            else:
                r = 2.6 + level * 1.15
                pulse = ""
                if level >= 3:
                    dur = 3.2 + (w_idx % 4) * 0.6
                    begin = (w_idx * 0.05 + d_idx * 0.09) % 3.0
                    pulse = f'<animate attributeName="opacity" values="0.68;1;0.68" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
                if d_str == best_date and best_count > 0:
                    peak_coords = (cx, cy)
                if prev is not None and w_idx - prev[2] <= 1 and abs(cy - prev[1]) <= step_y * 2.2:
                    links.append(
                        f'<line x1="{prev[0]:.1f}" y1="{prev[1]:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="#70DDF4" stroke-width="0.8" opacity="0.28"/>'
                    )
                prev = (cx, cy, w_idx)
                nodes.append(
                    f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}" opacity="0.95">'
                    f'<title>{count} contributions on {escape_xml(d_str)}</title>{pulse}</circle>'
                )

    peak_ring = ""
    if peak_coords:
        px, py = peak_coords
        peak_ring = (
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="11" fill="none" stroke="#70DDF4" stroke-width="1" opacity="0.8">'
            f'<animate attributeName="r" values="8;16;8" dur="3.6s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.8;0.18;0.8" dur="3.6s" repeatCount="indefinite"/></circle>'
        )

    month_labels = [
        f'<text x="{grid_x + w_idx * step_x:.1f}" y="{grid_y - 16}" class="month">{lbl}</text>'
        for w_idx, lbl in build_month_labels(weeks)
    ]

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Contribution Constellation for @{escape_xml(username)}: {total:,} contributions"
>
    <defs>
        <radialGradient id="atmo" cx="50%" cy="62%" r="54%">
            <stop offset="0%" stop-color="#124BE5" stop-opacity="0.28"/>
            <stop offset="55%" stop-color="#19D9FF" stop-opacity="0.08"/>
            <stop offset="100%" stop-color="#050914" stop-opacity="0"/>
        </radialGradient>
        <style>
            .num {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #70DDF4; letter-spacing: 2.2px; }}
            .big {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 32px; font-weight: 800; fill: #EAF2F7; }}
            .unit {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 13.5px; font-weight: 500; fill: #9AAEBB; }}
            .kpi {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 11px; fill: #9AAEBB; letter-spacing: 1px; }}
            .month {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 9px; fill: #6B8293; letter-spacing: 0.6px; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" fill="#050914"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#atmo)"/>

    <text x="52" y="42" class="num">CONTRIBUTION CONSTELLATION</text>
    <text x="52" y="76" class="big">{total:,} <tspan class="unit">contributions</tspan></text>
    <text x="{WIDTH - 52}" y="70" text-anchor="end" class="kpi">STREAK {current_streak}D  ·  LONGEST {longest_streak}D</text>

    <ellipse cx="{WIDTH / 2:.0f}" cy="166" rx="390" ry="56" fill="none" stroke="#294656" stroke-width="0.7" stroke-dasharray="3 8" opacity="0.55"/>

    {"".join(month_labels)}
    {"".join(links)}
    {"".join(nodes)}
    {peak_ring}

    <text x="48" y="254" class="month">@{escape_xml(username)}  ·  REAL GITHUB CONTRIBUTION SIGNAL</text>
    <line x1="48" y1="{HEIGHT - 1}" x2="{WIDTH - 48}" y2="{HEIGHT - 1}" stroke="#294656" stroke-width="0.8" opacity="0.6"/>
</svg>
'''


def main() -> None:
    data = load_data()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(data), encoding="utf-8")
    print(f"Generated seamless Contribution Constellation SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
