"""
Generate responsive cyber-ops project card for MindVault AI.

Output:
    assets/projects/mindvault.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "mindvault.svg"

WIDTH = 960
HEIGHT = 250


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="MindVault AI — AI-powered knowledge and note management platform"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="58%" stop-color="#0A1228"/>
            <stop offset="100%" stop-color="#0C1F2E"/>
        </linearGradient>
        <linearGradient id="topLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#00E7A4" stop-opacity="0.9"/>
            <stop offset="55%" stop-color="#22D3EE" stop-opacity="0.75"/>
            <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0.25"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #00E7A4; letter-spacing: 1.5px; }}
            .title {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 36px; font-weight: 800; fill: #E6F2FF; }}
            .desc {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 17px; fill: #B6CFE8; }}
            .meta-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #7E9AB8; letter-spacing: 1px; }}
            .meta-val {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 15px; font-weight: 600; fill: #E6F2FF; }}
            .cta {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 13px; font-weight: 700; fill: #050B14; letter-spacing: 0.6px; }}
            .node-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 10.5px; fill: #E6F2FF; font-weight: 700; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="18" fill="url(#bg)" stroke="#1E3F66" stroke-width="1.5"/>
    <line x1="28" y1="2" x2="{WIDTH - 28}" y2="2" stroke="url(#topLine)" stroke-width="2.5"/>

    <!-- Left Content -->
    <text x="38" y="42" class="eyebrow">PROJECT 03 · AI &amp; KNOWLEDGE</text>
    <text x="38" y="88" class="title">MINDVAULT AI</text>
    <text x="38" y="120" class="desc">AI-powered knowledge and note management platform.</text>

    <text x="38" y="160" class="meta-lbl">STACK</text>
    <text x="38" y="182" class="meta-val">Node.js  ·  Express  ·  SQLite</text>

    <text x="340" y="160" class="meta-lbl">FOCUS</text>
    <text x="340" y="182" class="meta-val">AI  ·  Knowledge  ·  Notes</text>

    <!-- Action Button -->
    <rect x="38" y="198" width="190" height="34" rx="8" fill="#00E7A4"/>
    <text x="133" y="220" text-anchor="middle" class="cta">VIEW REPOSITORY →</text>

    <!-- Right Visual Panel -->
    <rect x="706" y="26" width="224" height="198" rx="14" fill="#071220" stroke="#1F456F" stroke-width="1.2"/>
    <line x1="818" y1="114" x2="764" y2="74" stroke="#48D7FF" stroke-width="1.4" opacity="0.6"/>
    <line x1="818" y1="114" x2="872" y2="76" stroke="#00E7A4" stroke-width="1.4" opacity="0.6"/>
    <line x1="818" y1="114" x2="764" y2="154" stroke="#168BFF" stroke-width="1.4" opacity="0.6"/>
    <line x1="818" y1="114" x2="872" y2="154" stroke="#48D7FF" stroke-width="1.4" opacity="0.6"/>

    <circle cx="818" cy="114" r="24" fill="#0D223D" stroke="#00E7A4" stroke-width="2"/>
    <text x="818" y="119" text-anchor="middle" class="node-lbl" fill="#00E7A4">AI</text>

    <circle cx="764" cy="74" r="16" fill="#0B1C31" stroke="#48D7FF" stroke-width="1.3"/>
    <text x="764" y="78" text-anchor="middle" class="node-lbl">NOTE</text>

    <circle cx="872" cy="76" r="16" fill="#0B1C31" stroke="#00E7A4" stroke-width="1.3"/>
    <text x="872" y="80" text-anchor="middle" class="node-lbl">TAG</text>

    <circle cx="764" cy="154" r="16" fill="#0B1C31" stroke="#168BFF" stroke-width="1.3"/>
    <text x="764" y="158" text-anchor="middle" class="node-lbl">LINK</text>

    <circle cx="872" cy="154" r="16" fill="#0B1C31" stroke="#48D7FF" stroke-width="1.3"/>
    <text x="872" y="158" text-anchor="middle" class="node-lbl">IDEA</text>

    <text x="818" y="204" text-anchor="middle" class="meta-lbl">KNOWLEDGE GRAPH</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated MindVault AI card: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
