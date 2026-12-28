"""
Generate CYBER DECK V2 — DEVELOPER MISSION CONTROL (Commit Constellation).

Completely replaces Pac-Man with an original, sophisticated, data-driven
Commit Constellation & Orbital Campaign Timeline built exclusively from real
GitHub contribution data in data/contributions.json.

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
HEIGHT = 318

# Cinematic Midnight -> Steel Blue -> Teal -> Electric Cyan -> Silver peak
LEVEL_COLORS = {
    0: "#101E30",
    1: "#1D4E68",
    2: "#0F766E",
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
    fetched_at = data.get("fetched_at", "")

    total = int(stats.get("total", 0))
    current_streak = int(stats.get("current_streak", 0))
    longest_streak = int(stats.get("longest_streak", 0))
    best_day = stats.get("best_day") or {}
    best_date = best_day.get("date", "N/A")
    best_count = int(best_day.get("count", 0))

    weeks = build_calendar(days)
    week_count = max(1, len(weeks))

    # Map constellation grid nicely across 960px card
    grid_x = 64
    grid_y = 148
    grid_w = WIDTH - grid_x - 42
    step_x = grid_w / max(1, week_count - 1)
    step_y = 17

    # Collect active star nodes + build subtle constellation links between nearby active days
    constellation_lines: list[str] = []
    node_markup: list[str] = []
    peak_coords: tuple[float, float] | None = None
    prev_active: tuple[float, float, int] | None = None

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
                node_markup.append(
                    f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.1" fill="{color}" opacity="0.65">'
                    f'<title>0 contributions on {escape_xml(d_str)}</title></circle>'
                )
            else:
                r = 2.8 + level * 1.15
                extra = ""
                if level >= 3:
                    dur = 3.0 + (w_idx % 5) * 0.45
                    begin = (w_idx * 0.05 + d_idx * 0.08) % 3.0
                    extra = f'<animate attributeName="opacity" values="0.72;1;0.72" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
                if d_str == best_date and best_count > 0:
                    peak_coords = (cx, cy)

                # Connect nearby active nodes into subtle constellation paths
                if prev_active is not None:
                    px, py, pw = prev_active
                    if w_idx - pw <= 1 and abs(cy - py) <= step_y * 2.2:
                        constellation_lines.append(
                            f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="#38BDF8" stroke-width="0.9" opacity="0.28"/>'
                        )
                prev_active = (cx, cy, w_idx)

                node_markup.append(
                    f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}" opacity="0.92">'
                    f'<title>{count} contributions on {escape_xml(d_str)}</title>{extra}</circle>'
                )

    peak_marker = ""
    if peak_coords:
        px, py = peak_coords
        peak_marker = f'''
    <circle cx="{px:.1f}" cy="{py:.1f}" r="11" fill="none" stroke="#2DD4BF" stroke-width="1.2" opacity="0.85">
        <animate attributeName="r" values="8;14;8" dur="3.4s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.85;0.2;0.85" dur="3.4s" repeatCount="indefinite"/>
    </circle>'''

    month_labels = [
        f'<text x="{grid_x + w_idx * step_x:.1f}" y="{grid_y - 16}" class="month">{lbl}</text>'
        for w_idx, lbl in build_month_labels(weeks)
    ]

    day_labels = [
        f'<text x="38" y="{grid_y + row * step_y + 3}" class="month">{lbl}</text>'
        for lbl, row in [("M", 1), ("W", 3), ("F", 5)]
    ]

    kpis = [
        ("TOTAL", f"{total:,}", "#F8FAFC"),
        ("STREAK", f"{current_streak}d", "#2DD4BF"),
        ("LONGEST", f"{longest_streak}d", "#38BDF8"),
        ("PEAK DAY", f"{best_count}", "#E2E8F0"),
    ]
    kpi_nodes = []
    for idx, (label, val, color) in enumerate(kpis):
        x = 468 + idx * 116
        kpi_nodes.append(
            f'''
    <rect x="{x}" y="28" width="106" height="58" rx="10" fill="#091525" stroke="#1E3A5F" stroke-width="1"/>
    <text x="{x + 53}" y="47" text-anchor="middle" class="kpi-lbl">{label}</text>
    <text x="{x + 53}" y="74" text-anchor="middle" class="kpi-val" fill="{color}">{escape_xml(val)}</text>'''
        )

    sync_label = f"SYNCED {escape_xml(fetched_at[:10])}" if fetched_at else "SOURCE: data/contributions.json"
    legend_dots = "".join(
        f'<circle cx="{768 + lvl * 22}" cy="292" r="{2.4 + lvl * 0.9:.1f}" fill="{LEVEL_COLORS[lvl]}"/>'
        for lvl in range(5)
    )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Developer Mission Control — Commit Constellation for @{escape_xml(username)}: {total:,} contributions"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#04070D"/>
            <stop offset="55%" stop-color="#07111F"/>
            <stop offset="100%" stop-color="#0B1A2B"/>
        </linearGradient>
        <linearGradient id="edge" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#2DD4BF" stop-opacity="0.65"/>
            <stop offset="55%" stop-color="#38BDF8" stop-opacity="0.55"/>
            <stop offset="100%" stop-color="#818CF8" stop-opacity="0.2"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #2DD4BF; letter-spacing: 1.6px; }}
            .title {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 24px; font-weight: 800; fill: #F8FAFC; letter-spacing: -0.3px; }}
            .sub {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10.5px; fill: #64748B; letter-spacing: 0.8px; }}
            .kpi-lbl {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 9.5px; fill: #64748B; letter-spacing: 1px; }}
            .kpi-val {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 21px; font-weight: 800; }}
            .month {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 9.5px; fill: #64748B; letter-spacing: 0.6px; }}
        </style>
    </defs>

    <!-- Shell -->
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="20" fill="url(#bg)" stroke="#1E3A5F" stroke-width="1.2"/>
    <line x1="40" y1="2" x2="{WIDTH - 40}" y2="2" stroke="url(#edge)" stroke-width="1.8"/>

    <!-- Header -->
    <text x="40" y="42" class="eyebrow">04 / DEVELOPER MISSION CONTROL</text>
    <text x="40" y="72" class="title">Commit Constellation</text>
    <text x="40" y="92" class="sub">@{escape_xml(username)}  ·  {len(days)} days mapped  ·  Peak: {best_count} on {escape_xml(best_date)}</text>

    <!-- KPI Cards -->
    {"".join(kpi_nodes)}

    <!-- Orbital Field Backdrop -->
    <rect x="28" y="114" width="{WIDTH - 56}" height="158" rx="14" fill="#050B14" stroke="#162A42" stroke-width="1"/>
    <ellipse cx="{WIDTH / 2:.0f}" cy="194" rx="390" ry="62" fill="none" stroke="#1E3A5F" stroke-width="0.7" stroke-dasharray="3 7" opacity="0.55"/>
    <ellipse cx="{WIDTH / 2:.0f}" cy="194" rx="230" ry="44" fill="none" stroke="#2DD4BF" stroke-width="0.6" stroke-dasharray="2 8" opacity="0.28"/>

    <!-- Labels -->
    {"".join(month_labels)}
    {"".join(day_labels)}

    <!-- Constellation Connectors & Nodes -->
    {"".join(constellation_lines)}
    {"".join(node_markup)}
    {peak_marker}

    <!-- Footer Legend -->
    <text x="40" y="296" class="sub">{sync_label}  ·  REAL GITHUB DATA</text>
    <text x="720" y="296" class="sub">QUIET</text>
    {legend_dots}
    <text x="872" y="296" class="sub">INTENSE</text>
</svg>
'''


def main() -> None:
    data = load_data()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(data), encoding="utf-8")
    print(f"Generated V2 Developer Mission Control SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
