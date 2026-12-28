"""
Generate seamless minimal Engineering Signals / GitHub Telemetry strip.

Only 3 high-signal verified metrics (Public Repos · Stars · Followers).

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
    ]

    cols = []
    col_w = WIDTH / 3
    for i, (label, value) in enumerate(items):
        cx = col_w * i + col_w / 2
        divider = (
            f'<line x1="{col_w * i:.0f}" y1="24" x2="{col_w * i:.0f}" y2="76" stroke="#294656" stroke-width="0.9"/>'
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
    aria-label="Engineering Signals — GitHub Telemetry"
>
    <defs>
        <style>
            .lbl {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 800; fill: #2CE0B8; letter-spacing: 2px; }}
            .val {{ font-family: "Syne", "Arial Black", "Space Grotesk", "Segoe UI", sans-serif; font-size: 40px; font-weight: 900; fill: #FFFFFF; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" fill="#050C24"/>
    {"".join(cols)}
    <line x1="52" y1="{HEIGHT - 1}" x2="{WIDTH - 52}" y2="{HEIGHT - 1}" stroke="#1D6BFF" stroke-width="1.2" opacity="0.65"/>
</svg>
'''


def main() -> None:
    data = load_data()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(data), encoding="utf-8")
    print(f"Generated seamless GitHub Signals SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
