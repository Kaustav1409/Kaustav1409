"""
Generate compact secondary glassmorphism card for Cravio / Midnight Mano.

Output:
    assets/projects/cravio.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "cravio.svg"

WIDTH = 960
HEIGHT = 134


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Cravio / Midnight Mano — Secondary project card"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#030712"/>
            <stop offset="100%" stop-color="#0A1328"/>
        </linearGradient>
        <linearGradient id="glassEdge" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
            <stop offset="45%" stop-color="#22D3EE" stop-opacity="0.35"/>
            <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #8CA9C7; letter-spacing: 1.4px; }}
            .title {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 24px; font-weight: 800; fill: #F0F7FF; }}
            .desc {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 14.5px; fill: #B8CBE3; }}
            .stack {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11.5px; fill: #22D3EE; }}
            .cta {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #E6F2FF; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="16" fill="url(#bg)" stroke="#1E3054" stroke-width="1.3"/>
    <rect x="6" y="6" width="{WIDTH - 12}" height="{HEIGHT - 12}" rx="12" fill="#FFFFFF" fill-opacity="0.02"/>
    <line x1="28" y1="2" x2="{WIDTH - 28}" y2="2" stroke="url(#glassEdge)" stroke-width="1.8"/>

    <text x="34" y="34" class="eyebrow">ALSO BUILT  //  SECONDARY PROJECT</text>
    <text x="34" y="68" class="title">Cravio <tspan fill="#8CA9C7" font-weight="500" font-size="18">/ Midnight Mano</tspan></text>
    <text x="34" y="94" class="desc">Hostel-focused snack marketplace built around late-night student needs.</text>
    <text x="34" y="114" class="stack">React  ·  Node.js  ·  MongoDB</text>

    <rect x="742" y="48" width="184" height="38" rx="9" fill="#0B1933" stroke="#22D3EE" stroke-width="1.2"/>
    <text x="834" y="72" text-anchor="middle" class="cta">VIEW REPOSITORY →</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated compact Cravio card: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
