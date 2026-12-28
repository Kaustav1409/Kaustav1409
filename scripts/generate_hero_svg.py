"""
Generate high-visibility sapphire-cobalt & mint-teal 3D Hero SVG.

Inspired directly by the user's supplied reference:
- Vibrant electric-blue -> mint-teal (#1D6BFF -> #2CE0B8) duotone gradient accents
- High-contrast pure white bold display typography (zero muted haze)
- Multiple bold font voices: Syne/Arial Black display, Sora/Outfit subhead,
  Georgia bold-italic serif statement, JetBrains Mono bold kicker.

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
    return f"data:image/jpeg;base64,{base64.b64encode(RENDER_FILE.read_bytes()).decode('ascii')}"


def generate_svg() -> str:
    bg_uri = load_render_uri()

    particles = "\n    ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op}">'
        f'<animate attributeName="cy" values="{y};{y - 26};{y}" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="{op * 0.4:.2f};{op:.2f};{op * 0.4:.2f}" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>'
        f'</circle>'
        for x, y, r, c, dur, b, op in [
            (350, 290, 1.8, "#2CE0B8", 11, 0.0, 0.85),
            (614, 304, 1.6, "#5CA9FF", 13, 1.2, 0.80),
            (418, 172, 1.5, "#FFFFFF", 14, 2.0, 0.72),
            (548, 164, 1.7, "#2CE0B8", 12, 0.6, 0.82),
            (286, 224, 1.3, "#1D6BFF", 15, 1.8, 0.68),
            (678, 218, 1.3, "#2CE0B8", 16, 2.8, 0.68),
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
        <!-- Signature Electric Blue -> Mint-Teal duotone gradient -->
        <linearGradient id="duotone" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#2F80FF"/>
            <stop offset="55%" stop-color="#19D9FF"/>
            <stop offset="100%" stop-color="#2CE0B8"/>
        </linearGradient>

        <linearGradient id="sapphireWash" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#124BE5" stop-opacity="0.28"/>
            <stop offset="55%" stop-color="#050C24" stop-opacity="0.06"/>
            <stop offset="100%" stop-color="#2CE0B8" stop-opacity="0.16"/>
        </linearGradient>

        <linearGradient id="centerBand" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#050C24" stop-opacity="0"/>
            <stop offset="32%" stop-color="#050C24" stop-opacity="0.68"/>
            <stop offset="68%" stop-color="#050C24" stop-opacity="0.68"/>
            <stop offset="100%" stop-color="#050C24" stop-opacity="0"/>
        </linearGradient>

        <linearGradient id="bottomFade" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#050C24" stop-opacity="0"/>
            <stop offset="52%" stop-color="#050C24" stop-opacity="0.76"/>
            <stop offset="100%" stop-color="#050C24" stop-opacity="1"/>
        </linearGradient>

        <linearGradient id="topFade" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#050C24" stop-opacity="0.82"/>
            <stop offset="100%" stop-color="#050C24" stop-opacity="0"/>
        </linearGradient>

        <style>
            .kicker {{ font-family: "JetBrains Mono", "IBM Plex Mono", Consolas, monospace; font-size: 11.5px; font-weight: 800; fill: #2CE0B8; letter-spacing: 3.4px; }}
            .shadow {{ font-family: "Syne", "Arial Black", "Space Grotesk", "Segoe UI", sans-serif; font-size: 76px; font-weight: 900; fill: #030714; opacity: 0.94; letter-spacing: 3px; }}
            .display {{ font-family: "Syne", "Arial Black", "Space Grotesk", "Segoe UI", sans-serif; font-size: 76px; font-weight: 900; fill: #FFFFFF; letter-spacing: 3px; }}
            .role {{ font-family: "Sora", "Outfit", "Segoe UI", sans-serif; font-size: 19px; font-weight: 700; fill: #FFFFFF; letter-spacing: 0.5px; }}
            .focus {{ font-family: "JetBrains Mono", "IBM Plex Mono", Consolas, monospace; font-size: 12.5px; font-weight: 800; fill: url(#duotone); letter-spacing: 2.2px; }}
            .stmt {{ font-family: Georgia, "Times New Roman", serif; font-size: 17px; font-weight: 700; font-style: italic; fill: #D9ECFF; }}
        </style>
    </defs>

    <!-- Photorealistic 3D Crystalline Core Chamber -->
    <image href="{bg_uri}" x="0" y="0" width="{WIDTH}" height="{HEIGHT}" preserveAspectRatio="xMidYMid slice"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#sapphireWash)"/>
    <rect width="{WIDTH}" height="96" fill="url(#topFade)"/>
    <rect y="182" width="{WIDTH}" height="174" fill="url(#centerBand)"/>
    <rect y="362" width="{WIDTH}" height="178" fill="url(#bottomFade)"/>

    {particles}

    <!-- Top Centered Kicker -->
    <text x="480" y="42" text-anchor="middle" class="kicker">CYBER DECK  //  DEVELOPER UNIVERSE</text>

    <!-- Bold Duotone-Accented Centered Name -->
    <text x="480" y="294" text-anchor="middle" class="shadow">KAUSTAV GHOSH</text>
    <text x="480" y="290" text-anchor="middle" class="display"><tspan fill="url(#duotone)">KAUSTAV</tspan> GHOSH</text>

    <!-- High-Visibility Bold Multi-Font Identity -->
    <text x="480" y="444" text-anchor="middle" class="role">Computer Science Student  |  Full-Stack Developer</text>
    <text x="480" y="474" text-anchor="middle" class="focus">JAVA  ·  SPRING BOOT  ·  REACT  ·  POSTGRESQL</text>
    <text x="480" y="506" text-anchor="middle" class="stmt">“Engineering software with depth, intent, and reliability.”</text>

    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="url(#duotone)" stroke-width="1.4" opacity="0.75"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated bold sapphire-mint hero SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
