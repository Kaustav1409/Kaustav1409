"""
Generate CommitGrid-inspired Glassmorphism project card for HireNest (Primary #1).

Output:
    assets/projects/hirenest.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "hirenest.svg"

WIDTH = 960
HEIGHT = 310


def generate_svg() -> str:
    highlights = [
        ("Explainable skill matching", 38, 178),
        ("Assessments &amp; learning paths", 38, 206),
        ("Application &amp; pipeline tracking", 38, 234),
        ("Hiring analytics &amp; rankings", 342, 178),
        ("Resume &amp; project links", 342, 206),
        ("JWT role-based security", 342, 234),
    ]
    bullet_markup = "\n".join(
        f'''
    <circle cx="{x + 5}" cy="{y - 4}" r="3" fill="#22D3EE"/>
    <text x="{x + 16}" y="{y}" class="bullet">{label}</text>'''
        for label, x, y in highlights
    )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="HireNest — Intelligent skill-first hiring platform"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#030712"/>
            <stop offset="55%" stop-color="#071124"/>
            <stop offset="100%" stop-color="#110E2D"/>
        </linearGradient>
        <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.65"/>
            <stop offset="50%" stop-color="#8B5CF6" stop-opacity="0.55"/>
            <stop offset="100%" stop-color="#2563EB" stop-opacity="0.25"/>
        </linearGradient>
        <linearGradient id="glassEdge" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
            <stop offset="35%" stop-color="#FFFFFF" stop-opacity="0.18"/>
            <stop offset="70%" stop-color="#22D3EE" stop-opacity="0.25"/>
            <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
        </linearGradient>
        <radialGradient id="glow">
            <stop offset="0%" stop-color="#2563EB" stop-opacity="0.22"/>
            <stop offset="100%" stop-color="#2563EB" stop-opacity="0"/>
        </radialGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11.5px; font-weight: 700; fill: #22D3EE; letter-spacing: 1.5px; }}
            .badge {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 700; fill: #00E7A4; letter-spacing: 0.9px; }}
            .title {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 36px; font-weight: 800; fill: #F0F7FF; }}
            .desc {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 15.5px; fill: #B8CBE3; }}
            .bullet {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 13.5px; fill: #DCEBFF; font-weight: 500; }}
            .stack-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11.5px; fill: #8CA9C7; }}
            .cta {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12.5px; font-weight: 700; fill: #030712; letter-spacing: 0.6px; }}
            .node-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #E6F2FF; font-weight: 700; }}
            .node-sub {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 9.5px; fill: #8CA9C7; letter-spacing: 0.8px; }}
        </style>
    </defs>

    <!-- Base & Glass Layer -->
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="20" fill="url(#bg)" stroke="url(#borderGrad)" stroke-width="1.5"/>
    <rect x="8" y="8" width="{WIDTH - 16}" height="{HEIGHT - 16}" rx="16" fill="#FFFFFF" fill-opacity="0.025" stroke="#FFFFFF" stroke-opacity="0.05"/>
    <line x1="36" y1="2" x2="{WIDTH - 36}" y2="2" stroke="url(#glassEdge)" stroke-width="2"/>
    <circle cx="810" cy="155" r="180" fill="url(#glow)"/>

    <!-- Header -->
    <text x="38" y="42" class="eyebrow">FEATURED 01  //  SKILL-FIRST HIRING PLATFORM</text>
    <rect x="492" y="24" width="142" height="24" rx="6" fill="#091B2D" stroke="#00E7A4" stroke-width="1" stroke-opacity="0.6"/>
    <text x="563" y="40" text-anchor="middle" class="badge">FULL-STACK JAVA</text>

    <text x="38" y="88" class="title">HireNest</text>
    <text x="38" y="118" class="desc">Connecting candidates and recruiters through explainable skill-based</text>
    <text x="38" y="140" class="desc">matching, structured assessments, and actionable hiring analytics.</text>

    {bullet_markup}

    <!-- Stack Strip -->
    <rect x="38" y="254" width="596" height="32" rx="8" fill="#060D1C" stroke="#1E3054" stroke-width="1"/>
    <text x="52" y="274" class="stack-lbl">Java 17 · Spring Boot 3.3 · Spring Security · JWT · JPA/Hibernate · H2 · Chart.js</text>

    <!-- Right Glass Pipeline Panel -->
    <rect x="664" y="28" width="262" height="254" rx="14" fill="#060E1E" fill-opacity="0.88" stroke="#1F365E" stroke-width="1.2"/>
    <text x="795" y="54" text-anchor="middle" class="node-sub">HIRING INTELLIGENCE PIPELINE</text>

    <rect x="690" y="70" width="210" height="38" rx="9" fill="#0B1933" stroke="#22D3EE" stroke-width="1.2"/>
    <text x="795" y="93" text-anchor="middle" class="node-lbl">JWT &amp; SPRING SECURITY</text>
    <line x1="795" y1="108" x2="795" y2="124" stroke="#22D3EE" stroke-width="1.3" stroke-dasharray="3 3"/>

    <rect x="690" y="124" width="210" height="38" rx="9" fill="#0B1933" stroke="#8B5CF6" stroke-width="1.2"/>
    <text x="795" y="147" text-anchor="middle" class="node-lbl">EXPLAINABLE MATCHING</text>
    <line x1="795" y1="162" x2="795" y2="178" stroke="#8B5CF6" stroke-width="1.3" stroke-dasharray="3 3"/>

    <rect x="690" y="178" width="210" height="38" rx="9" fill="#0B1933" stroke="#00E7A4" stroke-width="1.2"/>
    <text x="795" y="201" text-anchor="middle" class="node-lbl">ASSESSMENTS &amp; ANALYTICS</text>

    <rect x="700" y="232" width="190" height="32" rx="8" fill="#22D3EE"/>
    <text x="795" y="253" text-anchor="middle" class="cta">VIEW REPOSITORY →</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated HireNest glass card: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
