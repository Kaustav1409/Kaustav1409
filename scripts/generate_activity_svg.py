"""
Generate ultra-clean, minimal GitHub Statistics strip SVG.

Displays only 4 high-signal verified stats from data/github_stats.json without
repeating contribution counts or overloading with metrics.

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
HEIGHT = 104


def load_data() -> dict | None:
    if not INPUT_FILE.exists():
        return None
    try:
        return json.loads(INPUT_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def generate_svg(data: dict | None) -> str:
    stats = (data or {}).get("stats", {})
    items = [
        ("PUBLIC REPOS", str(stats.get("public_repos", "—"))),
        ("STARS", str(stats.get("total_stars", "—"))),
        ("FOLLOWERS", str(stats.get("followers", "—"))),
        ("RECENT PRs", str(stats.get("recent_prs", "—"))),
    ]

    cols = []
    col_w = WIDTH / 4
    for i, (label, value) in enumerate(items):
        cx = col_w * i + col_w / 2
        divider = (
            f'<line x1="{col_w * i:.0f}" y1="24" x2="{col_w * i:.0f}" y2="80" stroke="#1B3B54" stroke-width="1"/>'
            if i > 0
            else ""
        )
        cols.append(
            f'{divider}'
            f'<text x="{cx:.0f}" y="38" text-anchor="middle" class="lbl">{label}</text>'
            f'<text x="{cx:.0f}" y="76" text-anchor="middle" class="val">{value}</text>'
        )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="GitHub profile statistics"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#040A14"/>
            <stop offset="50%" stop-color="#081523"/>
            <stop offset="100%" stop-color="#040A14"/>
        </linearGradient>
        <style>
            .lbl {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10px; font-weight: 600; fill: #64748B; letter-spacing: 1.8px; }}
            .val {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 32px; font-weight: 800; fill: #F1F5F9; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#bg)"/>
    {"".join(cols)}
    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="16" fill="none" stroke="#1B3B54" stroke-width="1"/>
</svg>
'''


def main() -> None:
    data = load_data()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(data), encoding="utf-8")
    print(f"Generated minimal GitHub stats strip SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
