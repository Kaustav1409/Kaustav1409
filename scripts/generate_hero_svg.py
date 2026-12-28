"""
Generate CYBER DECK 3.0 Hero SVG — compositing the real photorealistic 3D
sci-fi engineering facility render (assets/renders/hero_scene.jpg) with
razor-sharp centered metallic typography and subtle SMIL motion.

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
    if not RENDER_FILE.is_file():
        raise FileNotFoundError(f"Missing 3D render: {RENDER_FILE}")
    encoded = base64.b64encode(RENDER_FILE.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def generate_svg() -> str:
    bg_uri = load_render_uri()

    particles = "\n    ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#70DDF4" opacity="{op}">'
        f'<animate attributeName="cy" values="{y};{y - 28};{y}" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="{op * 0.3:.2f};{op:.2f};{op * 0.3:.2f}" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>'
        f'</circle>'
        for x, y, r, dur, b, op in [
            (380, 290, 1.3, 12, 0.0, 0.65),
            (584, 304, 1.1, 14, 1.2, 0.55),
            (436, 192, 1.0, 15, 2.0, 0.50),
            (548, 178, 1.2, 13, 0.6, 0.60),
            (318, 224, 0.9, 16, 1.8, 0.40),
            (646, 218, 0.9, 17, 2.8, 0.40),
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
            <stop offset="52%" stop-color="#EAF2F7"/>
            <stop offset="100%" stop-color="#96B2C4"/>
        </linearGradient>

        <linearGradient id="bottomFade" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#06111F" stop-opacity="0"/>
            <stop offset="68%" stop-color="#06111F" stop-opacity="0.58"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0.98"/>
        </linearGradient>

        <linearGradient id="topFade" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#030811" stop-opacity="0.72"/>
            <stop offset="100%" stop-color="#030811" stop-opacity="0"/>
        </linearGradient>

        <radialGradient id="centerScrim" cx="50%" cy="49%" r="34%">
            <stop offset="0%" stop-color="#02070E" stop-opacity="0.62"/>
            <stop offset="100%" stop-color="#02070E" stop-opacity="0"/>
        </radialGradient>

        <style>
            .kicker {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #70DDF4; letter-spacing: 3.4px; }}
            .display {{ font-family: "Syne", "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 72px; font-weight: 800; fill: url(#metalText); letter-spacing: 4px; }}
            .role {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 18px; font-weight: 600; fill: #EAF2F7; letter-spacing: 0.6px; }}
            .focus {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 12px; font-weight: 600; fill: #70DDF4; letter-spacing: 2.2px; }}
            .stmt {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 13.5px; font-style: italic; fill: #C2D4DF; }}
            .shadow {{ font-family: "Syne", "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 72px; font-weight: 800; fill: #020812; opacity: 0.85; letter-spacing: 4px; }}
        </style>
    </defs>

    <!-- Photorealistic 3D Sci-Fi Engineering Hall -->
    <image href="{bg_uri}" x="0" y="0" width="{WIDTH}" height="{HEIGHT}" preserveAspectRatio="xMidYMid slice"/>

    <!-- Atmospheric scrims for seamless edge blending & razor typography contrast -->
    <rect width="{WIDTH}" height="90" fill="url(#topFade)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#centerScrim)"/>
    <rect y="365" width="{WIDTH}" height="175" fill="url(#bottomFade)"/>

    <!-- Subtle rotating holographic reticle aligned with the glowing portal ring -->
    <g>
        <animateTransform attributeName="transform" type="rotate" from="0 480 272" to="360 480 272" dur="42s" repeatCount="indefinite"/>
        <circle cx="480" cy="272" r="118" fill="none" stroke="#70DDF4" stroke-width="0.9" stroke-dasharray="28 46" opacity="0.48"/>
    </g>

    <!-- Drifting cyan light motes -->
    {particles}

    <!-- Top Centered Kicker -->
    <text x="480" y="42" text-anchor="middle" class="kicker">CYBER DECK  //  DEVELOPER UNIVERSE</text>

    <!-- Monumental Centered Titanium-Silver Name -->
    <text x="480" y="294" text-anchor="middle" class="shadow">KAUSTAV GHOSH</text>
    <text x="480" y="290" text-anchor="middle" class="display">KAUSTAV GHOSH</text>

    <!-- Crisp Centered Supporting Identity -->
    <text x="480" y="446" text-anchor="middle" class="role">Computer Science Student  |  Full-Stack Developer</text>
    <text x="480" y="476" text-anchor="middle" class="focus">JAVA  ·  SPRING BOOT  ·  REACT  ·  POSTGRESQL</text>
    <text x="480" y="506" text-anchor="middle" class="stmt">“Engineering software with depth, intent, and reliability.”</text>

    <!-- Seamless Bottom Seam -->
    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="#294656" stroke-width="0.8" opacity="0.65"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated 3D CYBER DECK 3.0 hero SVG: {OUTPUT_FILE} ({OUTPUT_FILE.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
