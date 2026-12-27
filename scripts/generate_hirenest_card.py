"""
Generate responsive cyber-ops project card for HireNest.

Output:
    assets/projects/hirenest.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "hirenest.svg"

WIDTH = 960
HEIGHT = 250


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="HireNest — Intelligent recruitment platform"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="58%" stop-color="#08142C"/>
            <stop offset="100%" stop-color="#111033"/>
        </linearGradient>
        <linearGradient id="topLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.9"/>
            <stop offset="58%" stop-color="#2563EB" stop-opacity="0.8"/>
            <stop offset="100%" stop-color="#22D3EE" stop-opacity="0.2"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #48D7FF; letter-spacing: 1.5px; }}
            .title {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 36px; font-weight: 800; fill: #E6F2FF; }}
            .desc {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 17px; fill: #B6CFE8; }}
            .meta-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #7E9AB8; letter-spacing: 1px; }}
            .meta-val {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 15px; font-weight: 600; fill: #E6F2FF; }}
            .cta {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 13px; font-weight: 700; fill: #E6F2FF; letter-spacing: 0.6px; }}
            .node-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #CBE4FF; font-weight: 700; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="18" fill="url(#bg)" stroke="#1E3F66" stroke-width="1.5"/>
    <line x1="28" y1="2" x2="{WIDTH - 28}" y2="2" stroke="url(#topLine)" stroke-width="2.5"/>

    <!-- Left Content -->
    <text x="38" y="42" class="eyebrow">PROJECT 02 · JAVA BACKEND</text>
    <text x="38" y="88" class="title">HIRENEST</text>
    <text x="38" y="120" class="desc">Intelligent recruitment platform connecting talent with opportunity.</text>

    <text x="38" y="160" class="meta-lbl">STACK</text>
    <text x="38" y="182" class="meta-val">Java  ·  Spring Boot  ·  MySQL</text>

    <text x="340" y="160" class="meta-lbl">FEATURES</text>
    <text x="340" y="182" class="meta-val">JWT Auth  ·  Matching  ·  Assessments</text>

    <!-- Action Button -->
    <rect x="38" y="198" width="190" height="34" rx="8" fill="#168BFF"/>
    <text x="133" y="220" text-anchor="middle" class="cta">VIEW REPOSITORY →</text>

    <!-- Right Visual Panel -->
    <rect x="706" y="26" width="224" height="198" rx="14" fill="#071220" stroke="#1F456F" stroke-width="1.2"/>
    <rect x="730" y="48" width="176" height="36" rx="8" fill="#0D223D" stroke="#168BFF" stroke-width="1.3"/>
    <text x="818" y="70" text-anchor="middle" class="node-lbl">JWT AUTH LAYER</text>

    <line x1="818" y1="84" x2="818" y2="100" stroke="#48D7FF" stroke-width="1.4" stroke-dasharray="3 3"/>

    <rect x="730" y="100" width="176" height="36" rx="8" fill="#0D223D" stroke="#48D7FF" stroke-width="1.3"/>
    <text x="818" y="122" text-anchor="middle" class="node-lbl">SKILL MATCHING</text>

    <line x1="818" y1="136" x2="818" y2="152" stroke="#48D7FF" stroke-width="1.4" stroke-dasharray="3 3"/>

    <rect x="730" y="152" width="176" height="36" rx="8" fill="#0D223D" stroke="#00E7A4" stroke-width="1.3"/>
    <text x="818" y="174" text-anchor="middle" class="node-lbl">ASSESSMENT FLOW</text>

    <text x="818" y="210" text-anchor="middle" class="meta-lbl">MATCHING PIPELINE</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated HireNest card: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
