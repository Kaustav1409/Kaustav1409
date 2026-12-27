"""
Generate CommitGrid-inspired Glassmorphism project card for MindVault AI (Primary #2).

Honest representation: describes the cinematic landing page and Express/SQLite
waitlist backend without claiming unimplemented AI backend features.

Output:
    assets/projects/mindvault.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "mindvault.svg"

WIDTH = 960
HEIGHT = 310


def generate_svg() -> str:
    highlights = [
        ("7-phase cinematic scroll UI", 38, 178),
        ("Interactive feature showcases", 38, 206),
        ("Dark glassmorphism design", 38, 234),
        ("Express waitlist REST API", 342, 178),
        ("SQLite + duplicate detection", 342, 206),
        ("Optional Resend email integration", 342, 234),
    ]
    bullet_markup = "\n".join(
        f'''
    <circle cx="{x + 5}" cy="{y - 4}" r="3" fill="#8B5CF6"/>
    <text x="{x + 16}" y="{y}" class="bullet">{label}</text>'''
        for label, x, y in highlights
    )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="MindVault AI — AI knowledge-management concept and waitlist backend"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#030712"/>
            <stop offset="55%" stop-color="#0A1026"/>
            <stop offset="100%" stop-color="#0D1F2E"/>
        </linearGradient>
        <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.72"/>
            <stop offset="50%" stop-color="#22D3EE" stop-opacity="0.5"/>
            <stop offset="100%" stop-color="#00E7A4" stop-opacity="0.28"/>
        </linearGradient>
        <linearGradient id="glassEdge" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
            <stop offset="38%" stop-color="#FFFFFF" stop-opacity="0.18"/>
            <stop offset="72%" stop-color="#8B5CF6" stop-opacity="0.32"/>
            <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
        </linearGradient>
        <radialGradient id="glow">
            <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.24"/>
            <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0"/>
        </radialGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11.5px; font-weight: 700; fill: #8B5CF6; letter-spacing: 1.5px; }}
            .badge {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 700; fill: #22D3EE; letter-spacing: 0.9px; }}
            .title {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 36px; font-weight: 800; fill: #F0F7FF; }}
            .desc {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 15.5px; fill: #B8CBE3; }}
            .bullet {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 13.5px; fill: #DCEBFF; font-weight: 500; }}
            .stack-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11.5px; fill: #8CA9C7; }}
            .cta {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12.5px; font-weight: 700; fill: #F0F7FF; letter-spacing: 0.6px; }}
            .node-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 10.5px; fill: #E6F2FF; font-weight: 700; }}
            .node-sub {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 9.5px; fill: #8CA9C7; letter-spacing: 0.8px; }}
        </style>
    </defs>

    <!-- Base & Glass Layer -->
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="20" fill="url(#bg)" stroke="url(#borderGrad)" stroke-width="1.5"/>
    <rect x="8" y="8" width="{WIDTH - 16}" height="{HEIGHT - 16}" rx="16" fill="#FFFFFF" fill-opacity="0.025" stroke="#FFFFFF" stroke-opacity="0.05"/>
    <line x1="36" y1="2" x2="{WIDTH - 36}" y2="2" stroke="url(#glassEdge)" stroke-width="2"/>
    <circle cx="805" cy="140" r="175" fill="url(#glow)"/>

    <!-- Header -->
    <text x="38" y="42" class="eyebrow">FEATURED 02  //  CONCEPT &amp; WAITLIST BACKEND</text>
    <rect x="490" y="24" width="144" height="24" rx="6" fill="#0B152A" stroke="#22D3EE" stroke-width="1" stroke-opacity="0.6"/>
    <text x="562" y="40" text-anchor="middle" class="badge">UI + EXPRESS API</text>

    <text x="38" y="88" class="title">MindVault AI</text>
    <text x="38" y="118" class="desc">AI-powered productivity and knowledge-management concept pairing a</text>
    <text x="38" y="140" class="desc">cinematic glassmorphism landing page with an Express waitlist backend.</text>

    {bullet_markup}

    <!-- Stack Strip -->
    <rect x="38" y="254" width="596" height="32" rx="8" fill="#060D1C" stroke="#1E3054" stroke-width="1"/>
    <text x="52" y="274" class="stack-lbl">HTML5 · CSS3 · JavaScript · Node.js · Express · SQLite · Resend API</text>

    <!-- Right Glass Graph Panel -->
    <rect x="664" y="28" width="262" height="254" rx="14" fill="#060E1E" fill-opacity="0.88" stroke="#1F365E" stroke-width="1.2"/>
    <text x="795" y="54" text-anchor="middle" class="node-sub">CONCEPT &amp; API TOPOLOGY</text>

    <line x1="795" y1="138" x2="730" y2="96" stroke="#22D3EE" stroke-width="1.4" opacity="0.65"/>
    <line x1="795" y1="138" x2="862" y2="98" stroke="#00E7A4" stroke-width="1.4" opacity="0.65"/>
    <line x1="795" y1="138" x2="730" y2="180" stroke="#8B5CF6" stroke-width="1.4" opacity="0.65"/>
    <line x1="795" y1="138" x2="862" y2="180" stroke="#22D3EE" stroke-width="1.4" opacity="0.65"/>

    <circle cx="795" cy="138" r="24" fill="#10183A" stroke="#8B5CF6" stroke-width="2"/>
    <text x="795" y="142" text-anchor="middle" class="node-lbl">CORE</text>

    <circle cx="730" cy="96" r="18" fill="#0A172D" stroke="#22D3EE" stroke-width="1.3"/>
    <text x="730" y="100" text-anchor="middle" class="node-lbl">UI</text>

    <circle cx="862" cy="98" r="18" fill="#0A172D" stroke="#00E7A4" stroke-width="1.3"/>
    <text x="862" y="102" text-anchor="middle" class="node-lbl">API</text>

    <circle cx="730" cy="180" r="18" fill="#0A172D" stroke="#8B5CF6" stroke-width="1.3"/>
    <text x="730" y="184" text-anchor="middle" class="node-lbl">DB</text>

    <circle cx="862" cy="180" r="18" fill="#0A172D" stroke="#22D3EE" stroke-width="1.3"/>
    <text x="862" y="184" text-anchor="middle" class="node-lbl">MAIL</text>

    <rect x="700" y="232" width="190" height="32" rx="8" fill="#8B5CF6"/>
    <text x="795" y="253" text-anchor="middle" class="cta">VIEW REPOSITORY →</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated MindVault AI glass card: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
