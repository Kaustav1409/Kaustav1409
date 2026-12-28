"""
Generate bold sapphire-cobalt & mint-teal About / Editorial SVG.

Output:
    assets/about.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "about.svg"

WIDTH = 960
HEIGHT = 182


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
            .lead {{ font-family: "Syne", "Arial Black", "Space Grotesk", "Segoe UI", sans-serif; font-size: 27px; font-weight: 900; fill: #FFFFFF; }}
            .serif {{ font-family: Georgia, "Times New Roman", serif; font-size: 16.5px; font-weight: 700; font-style: italic; fill: #D0E5FF; }}
            .tag {{ font-family: "Sora", "Outfit", "Segoe UI", sans-serif; font-size: 13.5px; font-weight: 800; fill: #FFFFFF; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>
    <text x="54" y="42" class="eyebrow">ENGINEERING WITH INTENT</text>
    <text x="54" y="80" class="lead">Building <tspan fill="url(#duotone)">reliable</tspan> full-stack products.</text>
    <text x="54" y="112" class="serif">Practical engineering, continuous learning, and growing curiosity in AI and application security.</text>

    <line x1="680" y1="28" x2="680" y2="122" stroke="#2CE0B8" stroke-width="1.4" opacity="0.7"/>
    <text x="710" y="46" class="tag">·  B.Tech CSE</text>
    <text x="710" y="69" class="tag">·  Backend Systems</text>
    <text x="710" y="92" class="tag">·  Full-Stack Product Dev</text>
    <text x="710" y="115" class="tag">·  AI &amp; Application Security</text>

    <text x="54" y="152" class="eyebrow" fill="#5CA9FF">RELIABLE ARCHITECTURE  ·  MAINTAINABLE CODE  ·  THOUGHTFUL UX  ·  PRACTICAL ENGINEERING</text>
    <line x1="54" y1="{HEIGHT - 1}" x2="{WIDTH - 54}" y2="{HEIGHT - 1}" stroke="url(#duotone)" stroke-width="1.4"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated bold sapphire-mint about SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
