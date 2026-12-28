"""
Generate PlayStation-trophy-inspired floating 3D showcase SVG for Kheyal.

Seamless #06111F canvas blending directly with surrounding sections.
Includes continuous gentle floating motion on the layered 3D workspace planes.

Output:
    assets/projects/kheyal.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "kheyal.svg"

WIDTH = 960
HEIGHT = 368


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
        <radialGradient id="trophySpot" cx="74%" cy="56%" r="48%">
            <stop offset="0%" stop-color="#E7A18F" stop-opacity="0.18"/>
            <stop offset="45%" stop-color="#3D777D" stop-opacity="0.14"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="pedestalGlow" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.34"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>
        <linearGradient id="wordmark" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="100%" stop-color="#B9CDD9"/>
        </linearGradient>
        <style>
            .num {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #E7A18F; letter-spacing: 2.2px; }}
            .title {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 62px; font-weight: 800; fill: url(#wordmark); letter-spacing: 0.5px; }}
            .tagline {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 17px; font-weight: 700; fill: #E7A18F; }}
            .sub {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 13.5px; fill: #9AAEBB; }}
            .feat {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 13px; fill: #DCE6EE; }}
            .stack {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; fill: #70DDF4; letter-spacing: 0.8px; }}
            .cta {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #06111F; letter-spacing: 1px; }}
            .ui-k {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 9px; fill: #70DDF4; letter-spacing: 1.3px; }}
            .ui-t {{ font-family: "Space Grotesk", "Segoe UI", sans-serif; font-size: 13.5px; font-weight: 700; fill: #EAF2F7; }}
            .ui-s {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 11px; fill: #9AAEBB; }}
        </style>
    </defs>

    <!-- Seamless Canvas -->
    <rect width="{WIDTH}" height="{HEIGHT}" fill="#06111F"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#trophySpot)"/>

    <!-- Left Flagship Story -->
    <text x="48" y="42" class="num">03  —  FEATURED PROJECT</text>
    <text x="46" y="112" class="title">KHEYAL</text>
    <text x="48" y="142" class="tagline">“Socho. Plan karo. Kar dikhao.”</text>
    <text x="48" y="168" class="sub">Plan Smart. Move Forward.  ·  Calm student workspace for deadlines.</text>

    <text x="48" y="208" class="feat">·  Natural-language task capture &amp; preview</text>
    <text x="48" y="231" class="feat">·  Priority-based “Do This Next” slack engine</text>
    <text x="48" y="254" class="feat">·  Smart deadline reminders &amp; planning workflow</text>
    <text x="48" y="277" class="feat">·  Reliable full-stack web &amp; PostgreSQL core</text>

    <text x="48" y="310" class="stack">NEXT.JS 14 · REACT 18 · TYPESCRIPT · EXPRESS · POSTGRESQL 18</text>
    <rect x="48" y="324" width="210" height="30" rx="6" fill="#E7A18F"/>
    <text x="153" y="343" text-anchor="middle" class="cta">VIEW ON GITHUB  →</text>

    <!-- Right: PlayStation-Trophy-Inspired Floating 3D Showcase -->
    <!-- Spotlight Pedestal -->
    <ellipse cx="728" cy="316" rx="158" ry="22" fill="url(#pedestalGlow)"/>
    <ellipse cx="728" cy="316" rx="116" ry="12" fill="none" stroke="#70DDF4" stroke-width="0.9" opacity="0.45"/>

    <!-- Back Floating Plane (asynchronous drift) -->
    <g transform="translate(612, 68)">
        <g>
            <animateTransform attributeName="transform" type="translate" values="0,0;0,-7;0,0" dur="7.2s" repeatCount="indefinite"/>
            <g transform="rotate(4.5)">
                <rect x="6" y="10" width="272" height="98" rx="14" fill="#02060B" opacity="0.48"/>
                <rect width="272" height="98" rx="14" fill="#0B1B2D" stroke="#294656" stroke-width="1"/>
                <text x="18" y="28" class="ui-k">NATURAL CAPTURE</text>
                <text x="18" y="54" class="ui-t">DBMS lab tomorrow 5 PM ~3h</text>
                <text x="18" y="76" class="ui-s">Editable preview before saving</text>
            </g>
        </g>
    </g>

    <!-- Focal Floating Plane -->
    <g transform="translate(566, 158)">
        <g>
            <animateTransform attributeName="transform" type="translate" values="0,0;0,-10;0,0" dur="5.8s" begin="0.8s" repeatCount="indefinite"/>
            <g transform="rotate(-2)">
                <rect x="8" y="12" width="318" height="106" rx="14" fill="#02060B" opacity="0.6"/>
                <rect width="318" height="106" rx="14" fill="#0E2235" stroke="#70DDF4" stroke-width="1.2"/>
                <text x="20" y="30" class="ui-k">DO THIS NEXT</text>
                <text x="20" y="56" class="ui-t">Highest-urgency task surfaced first</text>
                <text x="20" y="78" class="ui-s">Smart slack &amp; start-by suggestion</text>
                <rect x="20" y="90" width="112" height="3.5" rx="2" fill="#70DDF4" opacity="0.85"/>
            </g>
        </g>
    </g>

    <!-- Seamless Bottom Hairline -->
    <line x1="48" y1="{HEIGHT - 1}" x2="{WIDTH - 48}" y2="{HEIGHT - 1}" stroke="#294656" stroke-width="0.8" opacity="0.6"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated floating 3D Kheyal showcase SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
