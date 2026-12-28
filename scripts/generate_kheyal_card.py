"""
Generate clean Aurora Obsidian Featured Project card for Kheyal (sole featured project).

All details verified from https://github.com/Kaustav1409/Kheyal:
  - Tagline: "Socho. Plan karo. Kar dikhao."
  - Supporting line: "Plan Smart. Move Forward."
  - Stack: Next.js 14, React 18, TypeScript, Express, PostgreSQL 18
  - Flutter mobile client honestly labeled "in development".

Output:
    assets/projects/kheyal.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "kheyal.svg"

WIDTH = 960
HEIGHT = 210


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kheyal — Socho. Plan karo. Kar dikhao. Student workspace project card"
>
    <defs>
        <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#17161D"/>
            <stop offset="100%" stop-color="#12141A"/>
        </linearGradient>
        <linearGradient id="ctaGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#F08A5D"/>
            <stop offset="100%" stop-color="#FFB07C"/>
        </linearGradient>
        <radialGradient id="kGlow" cx="88%" cy="32%" r="45%">
            <stop offset="0%" stop-color="#4FD1C5" stop-opacity="0.16"/>
            <stop offset="100%" stop-color="#17161D" stop-opacity="0"/>
        </radialGradient>
        <style>
            .eyebrow {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #4FD1C5; letter-spacing: 2px; }}
            .title {{ font-family: "Segoe UI", Inter, "Helvetica Neue", Arial, sans-serif; font-size: 30px; font-weight: 800; fill: #F6F3EE; letter-spacing: 0.4px; }}
            .tagline {{ font-family: Georgia, "Times New Roman", serif; font-size: 15px; font-style: italic; font-weight: 700; fill: #FFB07C; }}
            .desc {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 13.5px; fill: #B8B3C4; }}
            .meta {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 700; fill: #868096; letter-spacing: 0.6px; }}
            .cta {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 11.5px; font-weight: 800; fill: #14131A; letter-spacing: 0.8px; }}
            .status {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 700; fill: #B8B3C4; }}
            .mini-k {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 18px; font-weight: 800; fill: #F6F3EE; letter-spacing: 1px; }}
            .mini-s {{ font-family: Georgia, serif; font-size: 11.5px; font-style: italic; fill: #4FD1C5; }}
            .mini-item {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 11.5px; fill: #D6D3E0; }}
        </style>
    </defs>

    <rect x="0.8" y="0.8" width="{WIDTH - 1.6}" height="{HEIGHT - 1.6}" rx="12" fill="url(#cardBg)" stroke="#2B2836" stroke-width="1.4"/>
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="12" fill="url(#kGlow)"/>
    <rect x="0.8" y="28" width="4" height="{HEIGHT - 56}" rx="2" fill="#F08A5D"/>

    <!-- Left: project details -->
    <text x="34" y="38" class="eyebrow">FLAGSHIP PROJECT  &#xB7;  01</text>
    <text x="34" y="76" class="title">Kheyal</text>
    <text x="150" y="74" class="tagline">&#x201C;Socho. Plan karo. Kar dikhao.&#x201D;</text>
    <text x="34" y="106" class="desc">A calm, intelligent student workspace for turning deadlines into actionable priorities.</text>

    <text x="34" y="132" class="desc">&#x2022;  Natural-language task capture  &#xB7;  Slack-based &#x201C;Do This Next&#x201D; ranking  &#xB7;  Web Push reminders</text>
    <text x="34" y="156" class="meta">NEXT.JS 14  &#xB7;  REACT 18  &#xB7;  TYPESCRIPT  &#xB7;  EXPRESS  &#xB7;  POSTGRESQL 18</text>

    <rect x="34" y="168" width="174" height="28" rx="6" fill="url(#ctaGrad)"/>
    <text x="121" y="186" text-anchor="middle" class="cta">VIEW REPOSITORY  &#x2197;</text>

    <circle cx="228" cy="182" r="4" fill="#F08A5D"/>
    <text x="238" y="186" class="status">Flutter mobile client &#xB7; in development</text>

    <!-- Right: minimal preview tile -->
    <g transform="translate(652, 26)">
        <rect width="274" height="158" rx="10" fill="#101014" stroke="#322E3F" stroke-width="1.2"/>
        <rect x="18" y="18" width="238" height="3" rx="1.5" fill="#4FD1C5" opacity="0.7"/>
        <text x="18" y="48" class="mini-k">KHEYAL</text>
        <text x="18" y="68" class="mini-s">Plan Smart. Move Forward.</text>
        <line x1="18" y1="84" x2="256" y2="84" stroke="#2B2836" stroke-width="1"/>
        <circle cx="24" cy="104" r="3" fill="#F08A5D"/>
        <text x="36" y="108" class="mini-item">Natural-language capture</text>
        <circle cx="24" cy="126" r="3" fill="#4FD1C5"/>
        <text x="36" y="130" class="mini-item">Smart deadline reminders</text>
        <circle cx="24" cy="148" r="3" fill="#A78BFA"/>
        <text x="36" y="152" class="mini-item">Full-stack &amp; PostgreSQL core</text>
    </g>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated Aurora Obsidian Kheyal card SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
