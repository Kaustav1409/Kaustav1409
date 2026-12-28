"""
Generate bold sapphire-cobalt & mint-teal About / Editorial SVG.

Zero-overlap layout: left column max width ~580px (wraps onto 2 clean lines),
vertical divider at x=668, right column starts at x=698. Safe across all
system fallback fonts.

Output:
    assets/about.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "about.svg"

WIDTH = 960
HEIGHT = 196


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Engineering with Intent — About Kaustav Ghosh"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#050C24"/>
            <stop offset="60%" stop-color="#091840"/>
            <stop offset="100%" stop-color="#0D2356"/>
        </linearGradient>
        <linearGradient id="duotone" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#2F80FF"/>
            <stop offset="100%" stop-color="#2CE0B8"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 800; fill: #2CE0B8; letter-spacing: 2.4px; }}
            .lead {{ font-family: "Syne", "Arial Black", "Space Grotesk", "Segoe UI", sans-serif; font-size: 25px; font-weight: 900; fill: #FFFFFF; }}
            .serif {{ font-family: Georgia, "Times New Roman", serif; font-size: 15.5px; font-weight: 700; font-style: italic; fill: #D0E5FF; }}
            .tag {{ font-family: "Sora", "Outfit", "Segoe UI", sans-serif; font-size: 13.5px; font-weight: 800; fill: #FFFFFF; }}
            .prin {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 800; fill: #5CA9FF; letter-spacing: 1.8px; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>
    <text x="52" y="42" class="eyebrow">ENGINEERING WITH INTENT</text>

    <!-- Wrapped cleanly within x=52..620 so fallback fonts never overlap the right column -->
    <text x="52" y="78" class="lead">Building <tspan fill="url(#duotone)">reliable</tspan> full-stack products</text>
    <text x="52" y="106" class="serif">Practical engineering, continuous learning, and growing</text>
    <text x="52" y="128" class="serif">curiosity in AI and application security.</text>

    <!-- Generous clear margin before divider -->
    <line x1="668" y1="32" x2="668" y2="132" stroke="#2CE0B8" stroke-width="1.4" opacity="0.7"/>
    <text x="698" y="48" class="tag">·  B.Tech CSE</text>
    <text x="698" y="73" class="tag">·  Backend Systems</text>
    <text x="698" y="98" class="tag">·  Full-Stack Product Dev</text>
    <text x="698" y="123" class="tag">·  AI &amp; Application Security</text>

    <text x="52" y="166" class="prin">RELIABLE ARCHITECTURE  ·  MAINTAINABLE CODE  ·  THOUGHTFUL UX  ·  PRACTICAL ENGINEERING</text>
    <line x1="52" y1="{HEIGHT - 1}" x2="{WIDTH - 52}" y2="{HEIGHT - 1}" stroke="url(#duotone)" stroke-width="1.4"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated zero-overlap about SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
