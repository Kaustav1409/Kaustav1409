"""
Generate flagship architectural showcase SVG for Kheyal (ONLY featured project).

All capabilities verified directly from https://github.com/Kaustav1409/Kheyal.
Flutter/Dart mobile client is honestly labeled "in development".

Output:
    assets/projects/kheyal.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "kheyal.svg"

WIDTH = 960
HEIGHT = 372


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kheyal — Flagship Project Showcase"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#050911"/>
            <stop offset="56%" stop-color="#0C1725"/>
            <stop offset="100%" stop-color="#171627"/>
        </linearGradient>
        <radialGradient id="ambient" cx="76%" cy="48%" r="50%">
            <stop offset="0%" stop-color="#2AB8A8" stop-opacity="0.18"/>
            <stop offset="52%" stop-color="#E7A18F" stop-opacity="0.06"/>
            <stop offset="100%" stop-color="#050911" stop-opacity="0"/>
        </radialGradient>
        <linearGradient id="topEdge" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#E7A18F" stop-opacity="0.8"/>
            <stop offset="50%" stop-color="#2AB8A8" stop-opacity="0.55"/>
            <stop offset="100%" stop-color="#050911" stop-opacity="0"/>
        </linearGradient>
        <linearGradient id="wordmark" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#F8FAFC"/>
            <stop offset="100%" stop-color="#CBD5E1"/>
        </linearGradient>
        <style>
            .num {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #E7A18F; letter-spacing: 2px; }}
            .title {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 58px; font-weight: 800; fill: url(#wordmark); letter-spacing: 1px; }}
            .tagline {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 17px; font-weight: 700; fill: #E7A18F; }}
            .sub {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 14px; fill: #94A3B8; }}
            .feat {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 13px; fill: #CBD5E1; }}
            .stack {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10.8px; fill: #7DD3FC; letter-spacing: 0.7px; }}
            .cta {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11.5px; font-weight: 700; fill: #050911; letter-spacing: 0.9px; }}
            .ui-kicker {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 9px; fill: #2AB8A8; letter-spacing: 1.2px; }}
            .ui-title {{ font-family: "Space Grotesk", "Segoe UI", sans-serif; font-size: 13.5px; font-weight: 700; fill: #F1F5F9; }}
            .ui-sub {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 11px; fill: #94A3B8; }}
        </style>
    </defs>

    <!-- Atmospheric Container -->
    <rect width="{WIDTH}" height="{HEIGHT}" rx="20" fill="url(#bg)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" rx="20" fill="url(#ambient)"/>
    <line x1="48" y1="1.5" x2="{WIDTH - 48}" y2="1.5" stroke="url(#topEdge)" stroke-width="1.6"/>

    <!-- Left Flagship Story -->
    <text x="52" y="46" class="num">03  —  FLAGSHIP PROJECT</text>
    <text x="50" y="114" class="title">KHEYAL</text>
    <text x="52" y="144" class="tagline">“Socho. Plan karo. Kar dikhao.”</text>
    <text x="52" y="170" class="sub">Plan Smart. Move Forward.  ·  Eliminating student deadline panic.</text>

    <text x="52" y="210" class="feat">·  Natural-language capture with mandatory preview card</text>
    <text x="52" y="233" class="feat">·  Dynamic slack-based “Do This Next” priority engine</text>
    <text x="52" y="256" class="feat">·  48h / 24h / 6h Web Push worker · 63 passing tests</text>
    <text x="52" y="279" class="feat">·  HttpOnly crypto-hashed sessions · PostgreSQL 18 migrations</text>

    <text x="52" y="312" class="stack">NEXT.JS 14 · REACT 18 · TYPESCRIPT · EXPRESS · POSTGRESQL 18</text>
    <rect x="52" y="326" width="214" height="32" rx="7" fill="#E7A18F"/>
    <text x="159" y="346" text-anchor="middle" class="cta">EXPLORE REPOSITORY  →</text>

    <!-- Right: Layered 3D-feel Floating Workspace Planes with depth shadows -->
    <!-- Ground shadow -->
    <ellipse cx="732" cy="306" rx="140" ry="12" fill="#02050A" opacity="0.55"/>

    <!-- Back layer -->
    <g transform="translate(616, 62) rotate(4.5)">
        <rect x="6" y="10" width="276" height="106" rx="14" fill="#02050A" opacity="0.45"/>
        <rect width="276" height="106" rx="14" fill="#0B1624" stroke="#1B3B54" stroke-width="1" opacity="0.82"/>
        <text x="18" y="28" class="ui-kicker">NATURAL LANGUAGE CAPTURE</text>
        <text x="18" y="54" class="ui-title">DBMS lab by tomorrow 5 PM ~3h</text>
        <text x="18" y="78" class="ui-sub">Parsed · Day-first · Preview before save</text>
    </g>

    <!-- Middle focal layer -->
    <g transform="translate(570, 152) rotate(-2)">
        <rect x="8" y="12" width="320" height="114" rx="14" fill="#02050A" opacity="0.55"/>
        <rect width="320" height="114" rx="14" fill="#0F1F30" stroke="#2AB8A8" stroke-width="1.2"/>
        <text x="20" y="30" class="ui-kicker">DO THIS NEXT  ·  SLACK ENGINE</text>
        <text x="20" y="58" class="ui-title">Highest-urgency task surfaced first</text>
        <text x="20" y="82" class="ui-sub">Slack = Hours until due − Effort remaining</text>
        <rect x="20" y="94" width="118" height="4" rx="2" fill="#2AB8A8" opacity="0.82"/>
    </g>

    <!-- Foreground status chip -->
    <g transform="translate(646, 294)">
        <rect width="238" height="34" rx="8" fill="#08121E" stroke="#355F7D" stroke-width="1"/>
        <circle cx="18" cy="17" r="3.5" fill="#F59E0B"/>
        <text x="32" y="21" class="ui-sub">Flutter mobile client · in development</text>
    </g>

    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="20" fill="none" stroke="#1B3B54" stroke-width="1"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated elevated Kheyal showcase SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
