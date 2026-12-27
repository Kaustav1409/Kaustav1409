"""
Generate a cyber-ops animated GitHub contribution calendar SVG.

Input:
    data/contributions.json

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

CELL_SIZE = 13
CELL_GAP = 4
CELL_STEP = CELL_SIZE + CELL_GAP

PADDING_X = 36
PADDING_TOP = 24
HEADER_HEIGHT = 96
FOOTER_HEIGHT = 44
PADDING_BOTTOM = 20
CORNER_RADIUS = 18

# Cyber Deck palette (midnight navy -> laser blue -> electric cyan -> ultraviolet peak)
LEVEL_COLORS = {
    0: "#0C1628",
    1: "#1D3B8B",
    2: "#2563EB",
    3: "#22D3EE",
    4: "#A78BFA",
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
    current_week: list[dict | None] = [None] * sunday_offset

    for day in days:
        current_week.append(day)
        if len(current_week) == 7:
            weeks.append(current_week)
            current_week = []

    if current_week:
        while len(current_week) < 7:
            current_week.append(None)
        weeks.append(current_week)

    return weeks


def build_month_labels(weeks: list[list[dict | None]]) -> list[tuple[int, str]]:
    labels: list[tuple[int, str]] = []
    seen: set[tuple[int, int]] = set()

    for week_index, week in enumerate(weeks):
        for day in week:
            if day is None:
                continue
            current_date = date.fromisoformat(day["date"])
            key = (current_date.year, current_date.month)
            if key not in seen:
                seen.add(key)
                labels.append((week_index, current_date.strftime("%b")))
            break

    return labels


def choose_pacman_row(weeks: list[list[dict | None]]) -> int:
    """Pick the calendar row with the fewest active cells to avoid obscuring real data."""
    best_row = 0
    best_count = float("inf")
    for row in range(7):
        active = sum(
            1
            for week in weeks
            if week[row] is not None and int(week[row].get("count", 0)) > 0
        )
        if active < best_count:
            best_count = active
            best_row = row
    return best_row


def build_pacman_markup(
    grid_x: int,
    grid_y: int,
    week_count: int,
    row: int,
) -> str:
    """
    A single, subtle Pac-Man-inspired cyan glider traversing the quietest row
    with low opacity so real contribution cells stay clearly readable.
    """
    if week_count < 8:
        return ""

    start_x = grid_x - 10
    end_x = grid_x + week_count * CELL_STEP + 6
    center_y = grid_y + row * CELL_STEP + CELL_SIZE / 2
    r = 6.2

    return f'''
    <!-- Subtle single Pac-Man-inspired glider along quietest row -->
    <g opacity="0.62">
        <g transform="translate({start_x}, {center_y:.1f})">
            <animateTransform
                attributeName="transform"
                type="translate"
                values="{start_x},{center_y:.1f}; {end_x},{center_y:.1f}"
                dur="22s"
                repeatCount="indefinite"
            />
            <path d="M 0 0 L {r:.1f} {-r * 0.55:.1f} A {r:.1f} {r:.1f} 0 1 0 {r:.1f} {r * 0.55:.1f} Z" fill="#48D7FF" filter="url(#softGlow)">
                <animate
                    attributeName="d"
                    values="
                        M 0 0 L {r:.1f} {-r * 0.55:.1f} A {r:.1f} {r:.1f} 0 1 0 {r:.1f} {r * 0.55:.1f} Z;
                        M 0 0 L {r:.1f} {-0.4:.1f} A {r:.1f} {r:.1f} 0 1 0 {r:.1f} {0.4:.1f} Z;
                        M 0 0 L {r:.1f} {-r * 0.55:.1f} A {r:.1f} {r:.1f} 0 1 0 {r:.1f} {r * 0.55:.1f} Z"
                    dur="0.48s"
                    repeatCount="indefinite"
                />
            </path>
            <circle cx="0.8" cy="-2.8" r="1.0" fill="#050B14"/>
        </g>
    </g>
    '''


def generate_svg(data: dict) -> str:
    days = data.get("days", [])
    statistics = data.get("statistics", {})
    username = data.get("username", "Kaustav1409")
    fetched_at = data.get("fetched_at", "")

    weeks = build_calendar(days)
    week_count = len(weeks)

    grid_width = week_count * CELL_STEP - CELL_GAP
    width = max(920, PADDING_X * 2 + 28 + grid_width)
    grid_x = (width - grid_width) // 2 + 10
    grid_y = PADDING_TOP + HEADER_HEIGHT + 16
    height = grid_y + 7 * CELL_STEP + FOOTER_HEIGHT + PADDING_BOTTOM

    total = int(statistics.get("total", 0))
    current_streak = int(statistics.get("current_streak", 0))
    longest_streak = int(statistics.get("longest_streak", 0))
    best_day = statistics.get("best_day") or {}
    best_day_date = best_day.get("date", "N/A")
    best_day_count = int(best_day.get("count", 0))

    kpis = [
        ("TOTAL", f"{total:,}", "#48D7FF"),
        ("CURRENT STREAK", f"{current_streak}d", "#00E7A4"),
        ("LONGEST STREAK", f"{longest_streak}d", "#168BFF"),
        ("BEST DAY", f"{best_day_count}", "#E6F2FF"),
    ]

    kpi_width = 128
    kpi_gap = 12
    kpi_total_w = len(kpis) * kpi_width + (len(kpis) - 1) * kpi_gap
    kpi_start_x = width - PADDING_X - kpi_total_w

    kpi_markup = []
    for idx, (label, value, accent) in enumerate(kpis):
        x = kpi_start_x + idx * (kpi_width + kpi_gap)
        sub = f'<text x="{x + kpi_width / 2:.1f}" y="79" text-anchor="middle" class="kpi-sub">{escape_xml(best_day_date)}</text>' if label == "BEST DAY" else ""
        value_y = "66" if label == "BEST DAY" else "72"
        kpi_markup.append(
            f'''
        <rect x="{x}" y="28" width="{kpi_width}" height="58" rx="10" fill="#0A1625" stroke="#1A3556" stroke-width="1"/>
        <text x="{x + kpi_width / 2:.1f}" y="46" text-anchor="middle" class="kpi-label">{label}</text>
        <text x="{x + kpi_width / 2:.1f}" y="{value_y}" text-anchor="middle" class="kpi-value" fill="{accent}">{escape_xml(value)}</text>
        {sub}'''
        )

    month_markup = []
    for week_index, month_name in build_month_labels(weeks):
        x = grid_x + week_index * CELL_STEP
        month_markup.append(
            f'<text x="{x}" y="{grid_y - 10}" class="month">{escape_xml(month_name)}</text>'
        )

    day_markup = []
    for label, row in [("Mon", 1), ("Wed", 3), ("Fri", 5)]:
        y = grid_y + row * CELL_STEP + 10
        day_markup.append(
            f'<text x="{grid_x - 30}" y="{y}" class="month">{label}</text>'
        )

    cells_markup = []
    for week_index, week in enumerate(weeks):
        x = grid_x + week_index * CELL_STEP
        for day_index, day in enumerate(week):
            if day is None:
                continue
            y = grid_y + day_index * CELL_STEP
            level = max(0, min(4, int(day.get("level", 0))))
            count = int(day.get("count", 0))
            d_str = day.get("date", "")
            color = LEVEL_COLORS.get(level, LEVEL_COLORS[0])

            anim = ""
            extra_attr = ""
            if count > 0 and level >= 3:
                dur = 2.8 + (week_index % 5) * 0.4
                begin = (week_index * 0.04 + day_index * 0.07) % 3.0
                anim = f'<animate attributeName="opacity" values="0.78;1;0.78" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
            if level >= 4:
                extra_attr = ' filter="url(#softGlow)"'

            cells_markup.append(
                f'<rect x="{x}" y="{y}" width="{CELL_SIZE}" height="{CELL_SIZE}" rx="3" fill="{color}"{extra_attr}>'
                f'<title>{count} contributions on {escape_xml(d_str)}</title>{anim}</rect>'
            )

    quiet_row = choose_pacman_row(weeks)
    pacman_markup = build_pacman_markup(grid_x, grid_y, week_count, quiet_row)

    footer_y = grid_y + 7 * CELL_STEP + 26
    legend_x = width - PADDING_X - 156
    legend_cells = "".join(
        f'<rect x="{legend_x + 34 + lvl * CELL_STEP}" y="{footer_y - 10}" width="{CELL_SIZE}" height="{CELL_SIZE}" rx="3" fill="{LEVEL_COLORS[lvl]}"/>'
        for lvl in range(5)
    )

    sync_note = f"UPDATED {escape_xml(fetched_at[:10])}" if fetched_at else "SOURCE: data/contributions.json"

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{width}"
    height="{height}"
    viewBox="0 0 {width} {height}"
    role="img"
    aria-label="GitHub contribution heatmap for @{escape_xml(username)}: {total:,} contributions"
>
    <defs>
        <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="55%" stop-color="#081224"/>
            <stop offset="100%" stop-color="#110E2D"/>
        </linearGradient>

        <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.3"/>
            <stop offset="50%" stop-color="#8B5CF6" stop-opacity="0.88"/>
            <stop offset="100%" stop-color="#22D3EE" stop-opacity="0.3"/>
            <animate attributeName="x1" values="-100%;100%;-100%" dur="10s" repeatCount="indefinite"/>
            <animate attributeName="x2" values="0%;200%;0%" dur="10s" repeatCount="indefinite"/>
        </linearGradient>

        <filter id="softGlow" x="-80%" y="-80%" width="260%" height="260%">
            <feGaussianBlur stdDeviation="2.2" result="blur"/>
            <feMerge>
                <feMergeNode in="blur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>

        <style>
            .title {{
                font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
                font-size: 20px;
                font-weight: 800;
                fill: #E6F2FF;
                letter-spacing: 0.4px;
            }}
            .sub {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 11px;
                fill: #7E9AB8;
            }}
            .kpi-label {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 9.5px;
                fill: #7E9AB8;
                letter-spacing: 0.8px;
            }}
            .kpi-value {{
                font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
                font-size: 20px;
                font-weight: 800;
            }}
            .kpi-sub {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 9px;
                fill: #7E9AB8;
            }}
            .month {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 10px;
                fill: #6482A3;
            }}
        </style>
    </defs>

    <!-- Outer Panel -->
    <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="{CORNER_RADIUS}" fill="url(#bgGrad)" stroke="url(#borderGrad)" stroke-width="1.3"/>

    <!-- HUD Corner Brackets -->
    <path d="M 16 32 L 16 16 L 32 16" fill="none" stroke="#48D7FF" stroke-width="1.4" opacity="0.5"/>
    <path d="M {width - 32} 16 L {width - 16} 16 L {width - 16} 32" fill="none" stroke="#48D7FF" stroke-width="1.4" opacity="0.5"/>
    <path d="M 16 {height - 32} L 16 {height - 16} L 32 {height - 16}" fill="none" stroke="#48D7FF" stroke-width="1.4" opacity="0.5"/>
    <path d="M {width - 32} {height - 16} L {width - 16} {height - 16} L {width - 16} {height - 32}" fill="none" stroke="#48D7FF" stroke-width="1.4" opacity="0.5"/>

    <!-- Header Title -->
    <circle cx="{PADDING_X + 4}" cy="44" r="3.5" fill="#00E7A4" filter="url(#softGlow)">
        <animate attributeName="opacity" values="0.35;1;0.35" dur="2.4s" repeatCount="indefinite"/>
    </circle>
    <text x="{PADDING_X + 16}" y="48" class="sub">CONTRIBUTION MATRIX</text>
    <text x="{PADDING_X}" y="76" class="title">{escape_xml(f"{total:,} contributions")}</text>
    <text x="{PADDING_X}" y="94" class="sub">@{escape_xml(username)} · {len(days)} days indexed</text>

    <!-- Real KPI Cards -->
    {"".join(kpi_markup)}

    <!-- Heatmap Background Well -->
    <rect x="{grid_x - 38}" y="{grid_y - 24}" width="{grid_width + 52}" height="{7 * CELL_STEP + 34}" rx="12" fill="#071220" stroke="#162F4F" stroke-width="1"/>

    <!-- Labels -->
    {"".join(month_markup)}
    {"".join(day_markup)}

    <!-- Contribution Cells -->
    {"".join(cells_markup)}

    <!-- Subtle Pac-Man-inspired Glider -->
    {pacman_markup}

    <!-- Footer -->
    <text x="{PADDING_X}" y="{footer_y}" class="sub">{sync_note}</text>
    <text x="{legend_x}" y="{footer_y}" class="sub">Less</text>
    {legend_cells}
    <text x="{legend_x + 38 + 5 * CELL_STEP}" y="{footer_y}" class="sub">More</text>
</svg>
'''


def main() -> None:
    print("Loading contribution data...")
    data = load_data()
    svg = generate_svg(data)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(svg, encoding="utf-8")
    print(f"Generated cyber-ops contributions SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
