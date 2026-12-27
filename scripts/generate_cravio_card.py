"""
Generate responsive cyber-ops project card for Cravio (Midnight-Mano).

Designed as a wide horizontal card (960x250) so full-width stacked display
remains sharp and highly legible on both desktop and narrow mobile screens.

Output:
    assets/projects/cravio.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "cravio.svg"

WIDTH = 960
HEIGHT = 250


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Cravio — Hostel-focused snack marketplace"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="58%" stop-color="#091229"/>
            <stop offset="100%" stop-color="#140F33"/>
        </linearGradient>
        <linearGradient id="topLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.9"/>
            <stop offset="60%" stop-color="#8B5CF6" stop-opacity="0.7"/>
            <stop offset="100%" stop-color="#2563EB" stop-opacity="0.15"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #48D7FF; letter-spacing: 1.5px; }}
            .title {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 36px; font-weight: 800; fill: #E6F2FF; }}
            .desc {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 17px; fill: #B6CFE8; }}
            .meta-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #7E9AB8; letter-spacing: 1px; }}
            .meta-val {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 15px; font-weight: 600; fill: #E6F2FF; }}
            .cta {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 13px; font-weight: 700; fill: #050B14; letter-spacing: 0.6px; }}
            .node-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #CBE4FF; font-weight: 700; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="18" fill="url(#bg)" stroke="#1E3F66" stroke-width="1.5"/>
    <line x1="28" y1="2" x2="{WIDTH - 28}" y2="2" stroke="url(#topLine)" stroke-width="2.5"/>

    <!-- Left Content -->
    <text x="38" y="42" class="eyebrow">PROJECT 01 · FULL-STACK</text>
    <text x="38" y="88" class="title">CRAVIO</text>
    <text x="38" y="120" class="desc">Hostel-focused snack marketplace built around late-night student needs.</text>

    <text x="38" y="160" class="meta-lbl">STACK</text>
    <text x="38" y="182" class="meta-val">React  ·  Node.js  ·  MongoDB</text>

    <text x="340" y="160" class="meta-lbl">FOCUS</text>
    <text x="340" y="182" class="meta-val">Marketplace  ·  Delivery  ·  Community</text>

    <!-- Action Button -->
    <rect x="38" y="198" width="190" height="34" rx="8" fill="#48D7FF"/>
    <text x="133" y="220" text-anchor="middle" class="cta">VIEW REPOSITORY →</text>

    <!-- Right Visual Panel -->
    <rect x="706" y="26" width="224" height="198" rx="14" fill="#071220" stroke="#1F456F" stroke-width="1.2"/>
    <circle cx="818" cy="116" r="58" fill="none" stroke="#168BFF" stroke-width="1.2" opacity="0.28"/>
    <circle cx="818" cy="116" r="38" fill="none" stroke="#48D7FF" stroke-width="1.2" opacity="0.4" stroke-dasharray="5 5">
        <animateTransform attributeName="transform" type="rotate" from="0 818 116" to="360 818 116" dur="22s" repeatCount="indefinite"/>
    </circle>
    <line x1="818" y1="116" x2="772" y2="80" stroke="#48D7FF" stroke-width="1.4" opacity="0.6"/>
    <line x1="818" y1="116" x2="866" y2="84" stroke="#00E7A4" stroke-width="1.4" opacity="0.6"/>
    <line x1="818" y1="116" x2="776" y2="154" stroke="#168BFF" stroke-width="1.4" opacity="0.6"/>
    <line x1="818" y1="116" x2="862" y2="152" stroke="#48D7FF" stroke-width="1.4" opacity="0.6"/>
    <circle cx="818" cy="116" r="22" fill="#0D223D" stroke="#48D7FF" stroke-width="2"/>
    <text x="818" y="121" text-anchor="middle" class="node-lbl">HUB</text>
    <circle cx="772" cy="80" r="7" fill="#0B1C31" stroke="#48D7FF" stroke-width="1.5"/>
    <circle cx="866" cy="84" r="7" fill="#0B1C31" stroke="#00E7A4" stroke-width="1.5"/>
    <circle cx="776" cy="154" r="7" fill="#0B1C31" stroke="#168BFF" stroke-width="1.5"/>
    <circle cx="862" cy="152" r="7" fill="#0B1C31" stroke="#48D7FF" stroke-width="1.5"/>
    <text x="818" y="204" text-anchor="middle" class="meta-lbl">CAMPUS DISPATCH</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated Cravio card: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
