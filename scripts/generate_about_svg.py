"""
Generate CYBER DECK 4.0 About / Editorial SVG with bold multi-voice typography.

Output:
    assets/about.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "about.svg"

WIDTH = 960
HEIGHT = 178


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
            <stop offset="0%" stop-color="#050914"/>
            <stop offset="65%" stop-color="#07152A"/>
            <stop offset="100%" stop-color="#0A1E3D"/>
        </linearGradient>
        <linearGradient id="edge" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#19D9FF" stop-opacity="0.85"/>
            <stop offset="45%" stop-color="#124BE5" stop-opacity="0.65"/>
            <stop offset="100%" stop-color="#050914" stop-opacity="0"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 700; fill: #19D9FF; letter-spacing: 2.4px; }}
            .lead {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 24px; font-weight: 800; fill: #EAF5FF; }}
            .serif {{ font-family: Georgia, "Times New Roman", serif; font-size: 15.5px; font-style: italic; fill: #A9C3DA; }}
            .tag {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 12.5px; font-weight: 600; fill: #EAF5FF; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>
    <text x="54" y="42" class="eyebrow">ENGINEERING WITH INTENT</text>
    <text x="54" y="78" class="lead">Building reliable full-stack products through thoughtful architecture.</text>
    <text x="54" y="108" class="serif">Practical engineering, continuous learning, and growing curiosity in AI and application security.</text>

    <line x1="680" y1="30" x2="680" y2="118" stroke="#167BFF" stroke-width="1.2" opacity="0.55"/>
    <text x="710" y="46" class="tag">·  B.Tech CSE</text>
    <text x="710" y="68" class="tag">·  Backend Systems</text>
    <text x="710" y="90" class="tag">·  Full-Stack Product Dev</text>
    <text x="710" y="112" class="tag">·  AI &amp; Application Security</text>

    <text x="54" y="148" class="eyebrow" fill="#8FEAFF">RELIABLE ARCHITECTURE  ·  MAINTAINABLE CODE  ·  THOUGHTFUL UX  ·  PRACTICAL ENGINEERING</text>
    <line x1="54" y1="{HEIGHT - 1}" x2="{WIDTH - 54}" y2="{HEIGHT - 1}" stroke="url(#edge)" stroke-width="1.2"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated CYBER DECK 4.0 about SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
