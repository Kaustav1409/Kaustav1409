"""
Generate a premium animated GitHub contribution calendar SVG.

Input:
    data/contributions.json

Output:
    assets/contributions.svg
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path


# =========================================================
# PATHS
# =========================================================

ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = ROOT / "data" / "contributions.json"
OUTPUT_FILE = ROOT / "assets" / "contributions.svg"


# =========================================================
# CONFIGURATION
# =========================================================

CELL_SIZE = 13
CELL_GAP = 4
CELL_STEP = CELL_SIZE + CELL_GAP

PADDING_X = 34
PADDING_TOP = 28
PADDING_BOTTOM = 32

HEADER_HEIGHT = 82
FOOTER_HEIGHT = 30

CORNER_RADIUS = 18


# =========================================================
# COLORS
# =========================================================

BACKGROUND = "#080b12"
BACKGROUND_2 = "#0d1117"

TEXT_PRIMARY = "#f0f6fc"
TEXT_SECONDARY = "#8b949e"

BORDER = "#21262d"

EMPTY_CELL = "#151b24"

LEVEL_COLORS = {
    0: "#151b24",
    1: "#123b35",
    2: "#096b55",
    3: "#00a878",
    4: "#39ff88",
}


# =========================================================
# LOAD DATA
# =========================================================

def load_data() -> dict:
    """Load contribution data from JSON."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Could not find: {INPUT_FILE}"
        )

    with INPUT_FILE.open(
        "r",
        encoding="utf-8",
    ) as file:
        return json.load(file)


# =========================================================
# CALENDAR
# =========================================================

def build_calendar(days: list[dict]) -> list[list[dict | None]]:
    """
    Convert chronological contribution data into
    Sunday -> Saturday calendar columns.
    """

    if not days:
        return []

    first_date = date.fromisoformat(
        days[0]["date"]
    )

    # Monday = 0
    # Sunday = 6
    sunday_offset = (
        first_date.weekday() + 1
    ) % 7

    weeks = []
    current_week = []

    # Empty cells before first contribution day
    for _ in range(sunday_offset):
        current_week.append(None)

    for day in days:

        current_week.append(day)

        if len(current_week) == 7:

            weeks.append(current_week)

            current_week = []

    # Complete final week
    if current_week:

        while len(current_week) < 7:
            current_week.append(None)

        weeks.append(current_week)

    return weeks


# =========================================================
# XML ESCAPE
# =========================================================

def escape_xml(value: str) -> str:
    """Escape text for safe SVG output."""

    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


# =========================================================
# MONTH LABELS
# =========================================================

def build_month_labels(
    days: list[dict],
    weeks: list[list[dict | None]],
) -> list[tuple[int, str]]:

    labels = []

    seen = set()

    for week_index, week in enumerate(weeks):

        for day in week:

            if day is None:
                continue

            current_date = date.fromisoformat(
                day["date"]
            )

            key = (
                current_date.year,
                current_date.month,
            )

            if key not in seen:

                seen.add(key)

                month_name = current_date.strftime(
                    "%b"
                )

                labels.append(
                    (
                        week_index,
                        month_name,
                    )
                )

            break

    return labels


# =========================================================
# SVG GENERATION
# =========================================================

def generate_svg(data: dict) -> str:

    days = data.get(
        "days",
        [],
    )

    statistics = data.get(
        "statistics",
        {},
    )

    username = data.get(
        "username",
        "GitHub User",
    )

    weeks = build_calendar(days)

    week_count = len(weeks)

    width = (
        PADDING_X * 2
        + week_count * CELL_STEP
    )

    height = (
        PADDING_TOP
        + HEADER_HEIGHT
        + 7 * CELL_STEP
        + FOOTER_HEIGHT
        + PADDING_BOTTOM
    )

    total = statistics.get(
        "total",
        0,
    )

    current_streak = statistics.get(
        "current_streak",
        0,
    )

    longest_streak = statistics.get(
        "longest_streak",
        0,
    )

    best_day = statistics.get(
        "best_day",
        {},
    )

    best_day_date = best_day.get(
        "date",
        "N/A",
    )

    best_day_count = best_day.get(
        "count",
        0,
    )

    # -----------------------------------------------------
    # SVG START
    # -----------------------------------------------------

    svg = []

    svg.append(
        f'''<svg
xmlns="http://www.w3.org/2000/svg"
width="{width}"
height="{height}"
viewBox="0 0 {width} {height}"
role="img"
aria-label="Animated GitHub contribution calendar for @{escape_xml(username)}"
>'''
    )

    # =====================================================
    # DEFINITIONS
    # =====================================================

    svg.append(
        """
<defs>

    <!-- Main background gradient -->

    <linearGradient
        id="backgroundGradient"
        x1="0%"
        y1="0%"
        x2="100%"
        y2="100%"
    >
        <stop
            offset="0%"
            stop-color="#080b12"
        />

        <stop
            offset="50%"
            stop-color="#0d1117"
        />

        <stop
            offset="100%"
            stop-color="#071713"
        />
    </linearGradient>


    <!-- Neon green gradient -->

    <linearGradient
        id="neonGradient"
        x1="0%"
        y1="100%"
        x2="100%"
        y2="0%"
    >
        <stop
            offset="0%"
            stop-color="#00a878"
        />

        <stop
            offset="55%"
            stop-color="#20e892"
        />

        <stop
            offset="100%"
            stop-color="#8affc1"
        />
    </linearGradient>


    <!-- Animated border gradient -->

    <linearGradient
        id="borderGradient"
        x1="0%"
        y1="0%"
        x2="100%"
        y2="0%"
    >

        <stop
            offset="0%"
            stop-color="#00a878"
            stop-opacity="0.15"
        />

        <stop
            offset="50%"
            stop-color="#39ff88"
            stop-opacity="0.7"
        />

        <stop
            offset="100%"
            stop-color="#00a878"
            stop-opacity="0.15"
        />

        <animate
            attributeName="x1"
            values="0%;100%;0%"
            dur="8s"
            repeatCount="indefinite"
        />

        <animate
            attributeName="x2"
            values="100%;200%;100%"
            dur="8s"
            repeatCount="indefinite"
        />

    </linearGradient>


    <!-- Glow -->

    <filter
        id="glow"
        x="-100%"
        y="-100%"
        width="300%"
        height="300%"
    >

        <feGaussianBlur
            stdDeviation="2.5"
            result="blur"
        />

        <feMerge>

            <feMergeNode
                in="blur"
            />

            <feMergeNode
                in="SourceGraphic"
            />

        </feMerge>

    </filter>


    <!-- Strong glow -->

    <filter
        id="strongGlow"
        x="-200%"
        y="-200%"
        width="400%"
        height="400%"
    >

        <feGaussianBlur
            stdDeviation="4"
            result="blur"
        />

        <feMerge>

            <feMergeNode
                in="blur"
            />

            <feMergeNode
                in="SourceGraphic"
            />

        </feMerge>

    </filter>


    <!-- Text -->

    <style>

        .title {
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 20px;

            font-weight: 750;

            fill: #f0f6fc;
        }


        .subtitle {
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 12px;

            fill: #8b949e;
        }


        .stat {
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 12px;

            font-weight: 600;

            fill: #c9d1d9;
        }


        .month {
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 10px;

            fill: #6e7681;
        }


        .cell {
            rx: 3;
            ry: 3;
        }

    </style>

</defs>
"""
    )

    # =====================================================
    # OUTER CARD
    # =====================================================

    svg.append(
        f'''
<rect
x="1"
y="1"
width="{width - 2}"
height="{height - 2}"
rx="{CORNER_RADIUS}"
fill="url(#backgroundGradient)"
stroke="url(#borderGradient)"
stroke-width="1"
/>
'''
    )

    # =====================================================
    # HEADER
    # =====================================================

    svg.append(
        f'''
<text
x="{PADDING_X}"
y="34"
class="title"
>
{escape_xml(f"{total:,} contributions")}
</text>
'''
    )

    svg.append(
        f'''
<text
x="{PADDING_X}"
y="54"
class="subtitle"
>
@{escape_xml(username)}
</text>
'''
    )

    # =====================================================
    # STATISTICS
    # =====================================================

    stats_x = width - PADDING_X

    svg.append(
        f'''
<text
x="{stats_x}"
y="34"
text-anchor="end"
class="stat"
>
🔥 {current_streak} day streak
</text>
'''
    )

    svg.append(
        f'''
<text
x="{stats_x}"
y="54"
text-anchor="end"
class="subtitle"
>
Best: {best_day_count} • {escape_xml(best_day_date)}
</text>
'''
    )

    # =====================================================
    # GRID
    # =====================================================

    grid_x = PADDING_X

    grid_y = (
        PADDING_TOP
        + HEADER_HEIGHT
    )

    # -----------------------------------------------------
    # Month labels
    # -----------------------------------------------------

    month_labels = build_month_labels(
        days,
        weeks,
    )

    for week_index, month_name in month_labels:

        x = (
            grid_x
            + week_index * CELL_STEP
        )

        svg.append(
            f'''
<text
x="{x}"
y="{grid_y - 10}"
class="month"
>
{escape_xml(month_name)}
</text>
'''
        )

    # -----------------------------------------------------
    # Day labels
    # -----------------------------------------------------

    day_names = [
        ("Mon", 1),
        ("Wed", 3),
        ("Fri", 5),
    ]

    for label, row in day_names:

        y = (
            grid_y
            + row * CELL_STEP
            + 10
        )

        svg.append(
            f'''
<text
x="6"
y="{y}"
class="month"
>
{label}
</text>
'''
        )

    # =====================================================
    # CELLS
    # =====================================================

    for week_index, week in enumerate(weeks):

        x = (
            grid_x
            + week_index * CELL_STEP
        )

        for day_index, day in enumerate(week):

            if day is None:
                continue

            y = (
                grid_y
                + day_index * CELL_STEP
            )

            level = int(
                day.get(
                    "level",
                    0,
                )
            )

            count = int(
                day.get(
                    "count",
                    0,
                )
            )

            contribution_date = day.get(
                "date",
                "",
            )

            color = LEVEL_COLORS.get(
                level,
                EMPTY_CELL,
            )

            # -------------------------------------------------
            # Animation
            # -------------------------------------------------

            animation = ""

            if count > 0:

                delay = (
                    week_index * 0.045
                    + day_index * 0.08
                )

                duration = (
                    2.2
                    + (week_index % 4) * 0.35
                )

                animation = f'''
<animate
attributeName="opacity"
values="0.65;1;0.65"
dur="{duration:.2f}s"
begin="{delay:.2f}s"
repeatCount="indefinite"
/>
'''

            # -------------------------------------------------
            # Cell group
            # -------------------------------------------------

            svg.append(
                f'''
<g>

    <title>
        {escape_xml(str(count))}
        contributions on
        {escape_xml(contribution_date)}
    </title>

    <rect
        x="{x}"
        y="{y}"
        width="{CELL_SIZE}"
        height="{CELL_SIZE}"
        rx="3"
        fill="{color}"
        class="cell"
        opacity="0.95"
        {'filter="url(#strongGlow)"' if level >= 4 else ''}
    >
        {animation}
    </rect>

</g>
'''
            )

    # =====================================================
    # FOOTER
    # =====================================================

    footer_y = (
        grid_y
        + 7 * CELL_STEP
        + 18
    )

    svg.append(
        f'''
<text
x="{PADDING_X}"
y="{footer_y}"
class="subtitle"
>
Contribution activity
</text>
'''
    )

    # =====================================================
    # LEGEND
    # =====================================================

    legend_x = (
        width
        - PADDING_X
        - 150
    )

    svg.append(
        f'''
<text
x="{legend_x}"
y="{footer_y}"
class="subtitle"
>
Less
</text>
'''
    )

    for level in range(5):

        x = (
            legend_x
            + 28
            + level * CELL_STEP
        )

        svg.append(
            f'''
<rect
x="{x}"
y="{footer_y - 10}"
width="{CELL_SIZE}"
height="{CELL_SIZE}"
rx="3"
fill="{LEVEL_COLORS[level]}"
/>
'''
        )

    svg.append(
        f'''
<text
x="{legend_x + 28 + 5 * CELL_STEP + 5}"
y="{footer_y}"
class="subtitle"
>
More
</text>
'''
    )

    # =====================================================
    # DECORATIVE GLOW
    # =====================================================

    svg.append(
        f'''
<circle
cx="{width - 18}"
cy="18"
r="2"
fill="#39ff88"
filter="url(#glow)"
>
    <animate
        attributeName="opacity"
        values="0.2;1;0.2"
        dur="2s"
        repeatCount="indefinite"
    />
</circle>
'''
    )

    # =====================================================
    # CLOSE SVG
    # =====================================================

    svg.append("</svg>")

    return "\n".join(svg)


# =========================================================
# SAVE
# =========================================================

def save_svg(svg: str) -> None:

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    OUTPUT_FILE.write_text(
        svg,
        encoding="utf-8",
    )

    print(
        f"Generated: {OUTPUT_FILE}"
    )


# =========================================================
# MAIN
# =========================================================

def main() -> None:

    print(
        "Loading contribution data..."
    )

    data = load_data()

    print(
        f"Generating premium contribution SVG "
        f"for @{data.get('username', 'unknown')}..."
    )

    svg = generate_svg(data)

    save_svg(svg)

    print(
        "Premium SVG generation complete!"
    )


if __name__ == "__main__":
    main()