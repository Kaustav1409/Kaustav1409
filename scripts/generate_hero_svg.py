"""
Generate CYBER DECK 4.0 Hero SVG — compositing the real photorealistic 3D
crystalline energy core chamber (assets/renders/hero_scene.jpg) with bold
titanium-white display typography and refined italic serif statement.

Output:
    assets/hero.svg
"""

from __future__ import annotations

import base64
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
RENDER_FILE = ROOT / "assets" / "renders" / "hero_scene.jpg"
OUTPUT_FILE = ROOT / "assets" / "hero.svg"

WIDTH = 960
HEIGHT = 540


def load_render_uri() -> str:
    encoded = base64.b64encode(RENDER_FILE.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def generate_svg() -> str:
    bg_uri = load_render_uri()

    particles = "\n    ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8FEAFF" opacity="{op}">'
        f'<animate attributeName="cy" values="{y};{y - 26};{y}" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="{op * 0.3:.2f};{op:.2f};{op * 0.3:.2f}" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>'
        f'</circle>'
        for x, y, r, dur, b, op in [
            (360, 290, 1.4, 11, 0.0, 0.72),
            (604, 304, 1.2, 13, 1.2, 0.62),
            (418, 178, 1.1, 14, 2.0, 0.56),
            (548, 166, 1.3, 12, 0.6, 0.66),
            (296, 224, 1.0, 15, 1.8, 0.45),
            (668, 218, 1.0, 16, 2.8, 0.45),
        ]
    )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Computer Science Student | Full-Stack Developer"
>
    <defs>
        <linearGradient id="metalText" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="56%" stop-color="#EAF5FF"/>
            <stop offset="100%" stop-color="#8FEAFF"/>
        </linearGradient>

        <!-- High-contrast central band scrim so display name pops cleanly over the bright crystal -->
        <linearGradient id="centerBand" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#050914" stop-opacity="0"/>
            <stop offset="35%" stop-color="#050914" stop-opacity="0.72"/>
            <stop offset="65%" stop-color="#050914" stop-opacity="0.72"/>
            <stop offset="100%" stop-color="#050914" stop-opacity="0"/>
        </linearGradient>

        <linearGradient id="cobaltTint" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#124BE5" stop-opacity="0.16"/>
            <stop offset="50%" stop-color="#050914" stop-opacity="0"/>
            <stop offset="100%" stop-color="#19D9FF" stop-opacity="0.12"/>
        </linearGradient>

        <linearGradient id="bottomFade" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#050914" stop-opacity="0"/>
            <stop offset="58%" stop-color="#050914" stop-opacity="0.68"/>
            <stop offset="100%" stop-color="#050914" stop-opacity="1"/>
        </linearGradient>

        <linearGradient id="topFade" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#050914" stop-opacity="0.78"/>
            <stop offset="100%" stop-color="#050914" stop-opacity="0"/>
        </linearGradient>

        <style>
            .kicker {{ font-family: "JetBrains Mono", "IBM Plex Mono", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #19D9FF; letter-spacing: 3.4px; }}
            .shadow {{ font-family: "Syne", "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 74px; font-weight: 800; fill: #030812; opacity: 0.92; letter-spacing: 4px; }}
            .display {{ font-family: "Syne", "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 74px; font-weight: 800; fill: url(#metalText); letter-spacing: 4px; }}
            .role {{ font-family: "Manrope", "DM Sans", "Segoe UI", sans-serif; font-size: 18px; font-weight: 600; fill: #EAF5FF; letter-spacing: 0.4px; }}
            .focus {{ font-family: "JetBrains Mono", "IBM Plex Mono", Consolas, monospace; font-size: 12px; font-weight: 600; fill: #19D9FF; letter-spacing: 2px; }}
            .stmt {{ font-family: Georgia, "Times New Roman", serif; font-size: 16px; font-style: italic; fill: #C8E2F8; }}
        </style>
    </defs>

    <!-- Photorealistic 3D Crystalline Energy Core Chamber -->
    <image href="{bg_uri}" x="0" y="0" width="{WIDTH}" height="{HEIGHT}" preserveAspectRatio="xMidYMid slice"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#cobaltTint)"/>
    <rect width="{WIDTH}" height="96" fill="url(#topFade)"/>
    <rect y="182" width="{WIDTH}" height="170" fill="url(#centerBand)"/>
    <rect y="365" width="{WIDTH}" height="175" fill="url(#bottomFade)"/>

    <!-- Drifting luminous particles -->
    {particles}

    <!-- Top Centered Kicker -->
    <text x="480" y="42" text-anchor="middle" class="kicker">CYBER DECK  //  DEVELOPER UNIVERSE</text>

    <!-- Monumental Centered Titanium-White Name -->
    <text x="480" y="294" text-anchor="middle" class="shadow">KAUSTAV GHOSH</text>
    <text x="480" y="290" text-anchor="middle" class="display">KAUSTAV GHOSH</text>

    <!-- Multi-voice Centered Role, Stack & Editorial Serif Statement -->
    <text x="480" y="446" text-anchor="middle" class="role">Computer Science Student  |  Full-Stack Developer</text>
    <text x="480" y="475" text-anchor="middle" class="focus">JAVA  ·  SPRING BOOT  ·  REACT  ·  POSTGRESQL</text>
    <text x="480" y="506" text-anchor="middle" class="stmt">“Engineering software with depth, intent, and reliability.”</text>

    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="#167BFF" stroke-width="1" opacity="0.55"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated CYBER DECK 4.0 hero SVG: {OUTPUT_FILE} ({OUTPUT_FILE.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
