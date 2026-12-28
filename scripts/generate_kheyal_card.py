"""
Generate flagship cinematic showcase SVG for Kheyal (ONLY featured project).

Simulates 3D layered depth with offset floating workspace cards. Every claim
matches verified evidence from https://github.com/Kaustav1409/Kheyal.

Output:
    assets/projects/kheyal.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "kheyal.svg"

WIDTH = 960
HEIGHT = 360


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
            <stop offset="0%" stop-color="#060A12"/>
            <stop offset="56%" stop-color="#0C1724"/>
            <stop offset="100%" stop-color="#171626"/>
        </linearGradient>
        <radialGradient id="ambient" cx="76%" cy="50%" r="48%">
            <stop offset="0%" stop-color="#2AB8A8" stop-opacity="0.16"/>
            <stop offset="55%" stop-color="#3B6D8C" stop-opacity="0.08"/>
            <stop offset="100%" stop-color="#060A12" stop-opacity="0"/>
        </radialGradient>
        <linearGradient id="topEdge" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#E7A18F" stop-opacity="0.75"/>
            <stop offset="50%" stop-color="#2AB8A8" stop-opacity="0.55"/>
            <stop offset="100%" stop-color="#060A12" stop-opacity="0"/>
        </linearGradient>
        <linearGradient id="wordmark" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#F8FAFC"/>
            <stop offset="100%" stop-color="#CBD5E1"/>
        </linearGradient>
        <style>
            .num {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #E7A18F; letter-spacing: 2px; }}
            .title {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 56px; font-weight: 800; fill: url(#wordmark); letter-spacing: 1px; }}
            .tagline {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 17px; font-weight: 700; fill: #E7A18F; }}
            .sub {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 14px; fill: #94A3B8; }}
            .feat {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 13px; fill: #CBD5E1; }}
            .stack {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #7DD3FC; letter-spacing: 0.6px; }}
            .cta {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11.5px; font-weight: 700; fill: #060A12; letter-spacing: 0.8px; }}
            .ui-kicker {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 9px; fill: #2AB8A8; letter-spacing: 1.2px; }}
            .ui-title {{ font-family: "Space Grotesk", "Segoe UI", sans-serif; font-size: 14px; font-weight: 700; fill: #F1F5F9; }}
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
    <text x="52" y="170" class="sub">Plan Smart. Move Forward.  ·  A calm student workspace for notes &amp; deadlines.</text>

    <text x="52" y="210" class="feat">·  Natural-language capture with editable preview card</text>
    <text x="52" y="232" class="feat">·  Slack-based “Do This Next” priority engine</text>
    <text x="52" y="254" class="feat">·  48h / 24h / 6h Web Push reminders · 63 passing tests</text>

    <text x="52" y="290" class="stack">NEXT.JS 14 · REACT 18 · TYPESCRIPT · EXPRESS · POSTGRESQL 18</text>
    <rect x="52" y="306" width="210" height="32" rx="7" fill="#E7A18F"/>
    <text x="157" y="326" text-anchor="middle" class="cta">VIEW ON GITHUB  →</text>

    <!-- Right: Layered 3D-feel Floating Workspace Cards -->
    <!-- Back layer (tilted depth) -->
    <g transform="translate(612, 62) rotate(4)">
        <rect width="276" height="106" rx="14" fill="#0B1624" stroke="#1B3B54" stroke-width="1" opacity="0.72"/>
        <text x="18" y="28" class="ui-kicker">NATURAL LANGUAGE CAPTURE</text>
        <text x="18" y="54" class="ui-title">DBMS lab by tomorrow 5 PM ~3h</text>
        <text x="18" y="78" class="ui-sub">Parsed · Day-first · Preview before save</text>
    </g>

    <!-- Middle layer (hero task) -->
    <g transform="translate(572, 146) rotate(-2)">
        <rect width="318" height="112" rx="14" fill="#0F1F30" stroke="#2AB8A8" stroke-width="1.2"/>
        <text x="20" y="30" class="ui-kicker">DO THIS NEXT  ·  SLACK ENGINE</text>
        <text x="20" y="58" class="ui-title">Highest-urgency task surfaced first</text>
        <text x="20" y="82" class="ui-sub">Slack = Hours until due − Effort remaining</text>
        <rect x="20" y="92" width="110" height="4" rx="2" fill="#2AB8A8" opacity="0.75"/>
    </g>

    <!-- Foreground chip (honest mobile status) -->
    <g transform="translate(648, 282)">
        <rect width="234" height="34" rx="8" fill="#08121E" stroke="#3B6D8C" stroke-width="1"/>
        <circle cx="18" cy="17" r="3.5" fill="#F59E0B"/>
        <text x="32" y="21" class="ui-sub">Flutter mobile client · in development</text>
    </g>

    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="20" fill="none" stroke="#1B3B54" stroke-width="1"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated Kheyal flagship showcase SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
