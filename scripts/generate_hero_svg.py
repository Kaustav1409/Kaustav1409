"""
Generate the flagship cinematic Hero SVG featuring Kaustav Ghosh's REAL portrait.

Features:
- Embeds assets/portrait.jpg (or .png/.jpeg/.webp) seamlessly using a feathered
  SVG mask so his face and studio rim lighting emerge directly from the
  midnight-navy 3D horizon — NO circular avatar crop, NO KG monogram, NO cube.
- Preserves realistic facial identity and details completely untouched.
- Sweeping volumetric light shaft, drifting atmospheric dust, receding 3D
  perspective floor grid, and sculpted silver-white display typography.

Output:
    assets/hero.svg
"""

from __future__ import annotations

import base64
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
OUTPUT_FILE = ASSETS_DIR / "hero.svg"

WIDTH = 960
HEIGHT = 430

PORTRAIT_CANDIDATES = [
    ("portrait.jpg", "image/jpeg"),
    ("portrait.jpeg", "image/jpeg"),
    ("portrait.png", "image/png"),
    ("portrait.webp", "image/webp"),
]


def load_portrait_data_uri() -> str:
    for filename, mime_type in PORTRAIT_CANDIDATES:
        candidate = ASSETS_DIR / filename
        if candidate.is_file():
            encoded = base64.b64encode(candidate.read_bytes()).decode("ascii")
            return f"data:{mime_type};base64,{encoded}"
    raise FileNotFoundError(
        "No portrait found in assets/ (expected portrait.jpg, .jpeg, .png, or .webp)."
    )


def build_perspective_grid() -> str:
    vx, vy = 320, 268
    lines: list[str] = []
    for tx in range(-180, WIDTH + 120, 86):
        lines.append(
            f'<line x1="{vx}" y1="{vy}" x2="{tx}" y2="{HEIGHT}" stroke="#294656" stroke-width="0.65" opacity="0.28"/>'
        )
    for i in range(1, 8):
        t = (i / 7.0) ** 2.0
        y = vy + (HEIGHT - vy) * t
        op = 0.06 + 0.16 * (i / 7.0)
        lines.append(
            f'<line x1="0" y1="{y:.1f}" x2="{WIDTH}" y2="{y:.1f}" stroke="#3D777D" stroke-width="0.6" opacity="{op:.2f}"/>'
        )
    return "\n    ".join(lines)


def build_drifting_particles() -> str:
    particles = [
        (78, 84, 1.2, 14, 0.0, 0.42),
        (214, 62, 1.0, 17, 1.5, 0.36),
        (368, 96, 1.3, 15, 0.8, 0.45),
        (468, 56, 1.0, 19, 2.2, 0.34),
        (520, 176, 0.9, 16, 1.1, 0.30),
        (912, 92, 1.2, 18, 2.6, 0.40),
        (884, 214, 1.0, 15, 0.4, 0.32),
        (146, 198, 0.9, 20, 3.0, 0.28),
    ]
    nodes = []
    for x, y, r, dur, begin, op in particles:
        nodes.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#70DDF4" opacity="{op}">'
            f'<animate attributeName="cy" values="{y};{y - 24};{y}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="{op * 0.35:.2f};{op:.2f};{op * 0.35:.2f}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
            f'</circle>'
        )
    return "\n    ".join(nodes)


def generate_svg() -> str:
    portrait_uri = load_portrait_data_uri()
    grid = build_perspective_grid()
    particles = build_drifting_particles()

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Computer Science Student and Full-Stack Developer"
>
    <defs>
        <linearGradient id="sky" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040B14"/>
            <stop offset="52%" stop-color="#06111F"/>
            <stop offset="100%" stop-color="#0B1B2D"/>
        </linearGradient>

        <radialGradient id="rimGlow" cx="76%" cy="46%" r="48%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.22"/>
            <stop offset="38%" stop-color="#3D777D" stop-opacity="0.14"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="violetRim" cx="14%" cy="18%" r="46%">
            <stop offset="0%" stop-color="#8178C9" stop-opacity="0.11"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>

        <linearGradient id="beam" x1="65%" y1="0%" x2="45%" y2="100%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.14"/>
            <stop offset="55%" stop-color="#3D777D" stop-opacity="0.04"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </linearGradient>

        <linearGradient id="nameMetal" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="58%" stop-color="#EAF2F7"/>
            <stop offset="100%" stop-color="#8CA4B4"/>
        </linearGradient>

        <!-- Seamless left & bottom feather masks so the portrait melts into the canvas -->
        <linearGradient id="fadeLeft" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#000000"/>
            <stop offset="28%" stop-color="#FFFFFF"/>
            <stop offset="100%" stop-color="#FFFFFF"/>
        </linearGradient>

        <linearGradient id="fadeBottom" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="76%" stop-color="#FFFFFF"/>
            <stop offset="100%" stop-color="#000000"/>
        </linearGradient>

        <linearGradient id="leftScrim" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#06111F" stop-opacity="1"/>
            <stop offset="68%" stop-color="#06111F" stop-opacity="0.92"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </linearGradient>

        <linearGradient id="bottomScrim" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#06111F" stop-opacity="0"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0.98"/>
        </linearGradient>

        <mask id="portraitMaskX">
            <rect x="470" y="0" width="490" height="{HEIGHT}" fill="url(#fadeLeft)"/>
        </mask>

        <mask id="portraitMaskY">
            <rect x="470" y="0" width="490" height="{HEIGHT}" fill="url(#fadeBottom)"/>
        </mask>

        <style>
            .kicker {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #70DDF4; letter-spacing: 3px; }}
            .display {{ font-family: "Syne", "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 78px; font-weight: 800; fill: url(#nameMetal); letter-spacing: -1.8px; }}
            .role {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 17.5px; font-weight: 500; fill: #EAF2F7; }}
            .tech {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #70DDF4; letter-spacing: 1.5px; }}
            .stmt {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 14px; font-style: italic; fill: #9AAEBB; }}
            .coord {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 9.5px; fill: #6B8293; letter-spacing: 1.6px; }}
        </style>
    </defs>

    <!-- Atmospheric Midnight Backdrop -->
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#sky)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#rimGlow)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#violetRim)"/>

    <!-- Subtle Orbital Arcs Behind Portrait (never obscure face) -->
    <ellipse cx="735" cy="210" rx="220" ry="62" fill="none" stroke="#70DDF4" stroke-width="0.9" opacity="0.28" transform="rotate(-14 735 210)">
        <animate attributeName="opacity" values="0.2;0.38;0.2" dur="7s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="735" cy="210" rx="255" ry="74" fill="none" stroke="#8178C9" stroke-width="0.7" stroke-dasharray="6 12" opacity="0.22" transform="rotate(10 735 210)"/>

    <!-- Real Portrait — feathered seamlessly into the cinematic scene -->
    <g mask="url(#portraitMaskY)">
        <g mask="url(#portraitMaskX)">
            <image
                href="{portrait_uri}"
                x="490"
                y="0"
                width="470"
                height="470"
                preserveAspectRatio="xMidYMin slice"
            />
        </g>
    </g>

    <!-- Seamless color-grading scrims for cinematic integration & text contrast -->
    <rect x="0" y="0" width="600" height="{HEIGHT}" fill="url(#leftScrim)"/>
    <rect x="0" y="310" width="{WIDTH}" height="120" fill="url(#bottomScrim)"/>

    <!-- Sweeping Volumetric Light Shaft -->
    <g>
        <animateTransform attributeName="transform" type="translate" values="-22,0;22,0;-22,0" dur="15s" repeatCount="indefinite"/>
        <polygon points="480,0 690,0 590,430 330,430" fill="url(#beam)"/>
    </g>

    <!-- Subtle 3D Perspective Floor Grid (foreground left/bottom) -->
    {grid}

    <!-- Drifting Atmospheric Dust -->
    {particles}

    <!-- Editorial Anchor Typography -->
    <text x="54" y="48" class="kicker">KAUSTAV1409  //  PORTFOLIO</text>

    <text x="50" y="166" class="display">KAUSTAV</text>
    <text x="50" y="234" class="display">GHOSH</text>

    <text x="54" y="286" class="role">Computer Science Student  |  Full-Stack Developer</text>
    <text x="54" y="315" class="tech">JAVA  ·  SPRING BOOT  ·  REACT  ·  POSTGRESQL  ·  AI  ·  SECURITY</text>
    <text x="54" y="348" class="stmt">“Engineering software with depth, intent, and reliability.”</text>

    <text x="54" y="396" class="coord">FLAGSHIP: KHEYAL  ·  OPEN TO ROLES</text>
    <text x="{WIDTH - 48}" y="396" text-anchor="end" class="coord">22.57° N  /  IN</text>

    <!-- Seamless Bottom Hairline -->
    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="#294656" stroke-width="0.8" opacity="0.6"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    size_kb = OUTPUT_FILE.stat().st_size / 1024
    print(f"Generated real-portrait cinematic hero SVG: {OUTPUT_FILE} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
