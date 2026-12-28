"""
Generate atmospheric Mission-Control Commit Constellation SVG.

Uses genuine GitHub contribution data from data/contributions.json.
Zero Pac-Man, zero fake games, restrained steel-blue / teal / icy-cyan palette.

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
HEIGHT = 286

LEVEL_COLORS = {
    0: "#101E2E",
    1: "#1B4A5E",
    2: "#227D7A",
    3: "#38BDF8",
    4: "#E2E8F0",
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
    for w_idx, week in enumerate(weeks):
        for day in week:
            if day is None:
                continue
            d = date.fromisoformat(day["date"])
            key = (d.year, d.month)
            if key not in seen:
                seen.add(key)
                labels.append((w_idx, d.strftime("%b").upper()))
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
    grid_y = 122
    grid_w = WIDTH - grid_x - 36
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
                    f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.0" fill="{color}" opacity="0.62">'
                    f'<title>0 contributions on {escape_xml(d_str)}</title></circle>'
                )
            else:
                r = 2.7 + level * 1.15
                if d_str == best_date and best_count > 0:
                    peak_coords = (cx, cy)
                if prev is not None and w_idx - prev[2] <= 1 and abs(cy - prev[1]) <= step_y * 2.2:
                    links.append(
                        f'<line x1="{prev[0]:.1f}" y1="{prev[1]:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="#2AB8A8" stroke-width="0.85" opacity="0.26"/>'
                    )
                prev = (cx, cy, w_idx)
                nodes.append(
                    f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}" opacity="0.95">'
                    f'<title>{count} contributions on {escape_xml(d_str)}</title></circle>'
                )

    peak_ring = ""
    if peak_coords:
        px, py = peak_coords
        peak_ring = (
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="11" fill="none" stroke="#7DD3FC" stroke-width="1" opacity="0.75">'
            f'<animate attributeName="r" values="8;14;8" dur="3.6s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.75;0.2;0.75" dur="3.6s" repeatCount="indefinite"/></circle>'
        )

    month_labels = [
        f'<text x="{grid_x + w_idx * step_x:.1f}" y="{grid_y - 18}" class="month">{lbl}</text>'
        for w_idx, lbl in build_month_labels(weeks)
    ]

    legend = "".join(
        f'<circle cx="{808 + lvl * 20}" cy="264" r="{2.2 + lvl * 0.85:.1f}" fill="{LEVEL_COLORS[lvl]}"/>'
        for lvl in range(5)
    )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="GitHub contribution constellation for @{escape_xml(username)}: {total:,} contributions"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#030710"/>
            <stop offset="60%" stop-color="#07131E"/>
            <stop offset="100%" stop-color="#0B1E2E"/>
        </linearGradient>
        <radialGradient id="depthGlow" cx="50%" cy="62%" r="55%">
            <stop offset="0%" stop-color="#2AB8A8" stop-opacity="0.11"/>
            <stop offset="100%" stop-color="#030710" stop-opacity="0"/>
        </radialGradient>
        <style>
            .num {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #2AB8A8; letter-spacing: 2px; }}
            .big {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 32px; font-weight: 800; fill: #F8FAFC; }}
            .unit {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 13.5px; fill: #94A3B8; }}
            .kpi {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #94A3B8; letter-spacing: 0.8px; }}
            .month {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 9px; fill: #64748B; letter-spacing: 0.6px; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" rx="18" fill="url(#bg)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" rx="18" fill="url(#depthGlow)"/>

    <!-- Header -->
    <text x="40" y="36" class="num">04  —  CONTRIBUTIONS</text>
    <text x="40" y="74" class="big">{total:,} <tspan class="unit">contributions in the last year</tspan></text>
    <text x="{WIDTH - 40}" y="70" text-anchor="end" class="kpi">STREAK {current_streak}D  ·  BEST {longest_streak}D  ·  PEAK {best_count}</text>

    <!-- Orbital Horizon Ring -->
    <ellipse cx="{WIDTH / 2:.0f}" cy="176" rx="380" ry="56" fill="none" stroke="#1B3B54" stroke-width="0.7" stroke-dasharray="3 8" opacity="0.6"/>

    <!-- Month Ticks & Nodes -->
    {"".join(month_labels)}
    {"".join(links)}
    {"".join(nodes)}
    {peak_ring}

    <!-- Minimal Footer -->
    <text x="40" y="268" class="month">@{escape_xml(username)}  ·  {len(days)} DAYS MAPPED</text>
    <text x="760" y="268" class="month">LESS</text>
    {legend}
    <text x="904" y="268" class="month">MORE</text>

    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="18" fill="none" stroke="#1B3B54" stroke-width="1"/>
</svg>
'''


def main() -> None:
    data = load_data()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(data), encoding="utf-8")
    print(f"Generated cinematic contribution constellation SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
