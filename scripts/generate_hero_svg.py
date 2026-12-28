"""
Generate seamless, continuously animated cinematic 3D Hero SVG.

Motion techniques (GitHub-safe SMIL):
- Floating isometric 3D KG monolith (gentle vertical hover)
- Sweeping volumetric light beam
- Drifting atmospheric dust particles
- Counter-rotating orbital rings & pulsing core beacon

Seamless canvas: no heavy box border; bottom edge blends directly into #06111F.

Output:
    assets/hero.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "hero.svg"

WIDTH = 960
HEIGHT = 410


def build_perspective_grid() -> str:
    vx, vy = 720, 232
    lines: list[str] = []
    for tx in range(-120, WIDTH + 280, 76):
        lines.append(
            f'<line x1="{vx}" y1="{vy}" x2="{tx}" y2="{HEIGHT}" stroke="#294656" stroke-width="0.7" opacity="0.34"/>'
        )
    for i in range(1, 9):
        t = (i / 8.0) ** 2.05
        y = vy + (HEIGHT - vy) * t
        op = 0.08 + 0.22 * (i / 8.0)
        lines.append(
            f'<line x1="0" y1="{y:.1f}" x2="{WIDTH}" y2="{y:.1f}" stroke="#3D777D" stroke-width="0.65" opacity="{op:.2f}"/>'
        )
    return "\n    ".join(lines)


def build_drifting_particles() -> str:
    particles = [
        (110, 74, 1.3, 14, 0.0, 0.45),
        (252, 118, 1.0, 18, 2.0, 0.35),
        (398, 66, 1.2, 16, 1.0, 0.42),
        (548, 142, 0.9, 20, 3.0, 0.30),
        (648, 86, 1.4, 15, 0.5, 0.50),
        (828, 112, 1.1, 17, 1.8, 0.40),
        (886, 166, 1.0, 19, 2.6, 0.32),
        (488, 92, 0.8, 22, 4.0, 0.28),
        (764, 58, 1.2, 13, 0.8, 0.48),
    ]
    nodes = []
    for x, y, r, dur, begin, op in particles:
        nodes.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#70DDF4" opacity="{op}">'
            f'<animate attributeName="cy" values="{y};{y - 26};{y}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="{op * 0.4:.2f};{op:.2f};{op * 0.4:.2f}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
            f'</circle>'
        )
    return "\n    ".join(nodes)


def generate_svg() -> str:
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
            <stop offset="50%" stop-color="#06111F"/>
            <stop offset="100%" stop-color="#0B1B2D"/>
        </linearGradient>

        <radialGradient id="atmoCore" cx="75%" cy="55%" r="54%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.28"/>
            <stop offset="30%" stop-color="#3D777D" stop-opacity="0.18"/>
            <stop offset="68%" stop-color="#294656" stop-opacity="0.09"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="violetHaze" cx="16%" cy="22%" r="48%">
            <stop offset="0%" stop-color="#8178C9" stop-opacity="0.12"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>

        <linearGradient id="beam" x1="75%" y1="0%" x2="55%" y2="100%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.18"/>
            <stop offset="55%" stop-color="#3D777D" stop-opacity="0.05"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </linearGradient>

        <linearGradient id="nameMetal" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="58%" stop-color="#EAF2F7"/>
            <stop offset="100%" stop-color="#8CA4B4"/>
        </linearGradient>

        <linearGradient id="facetL" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#1E3B4F"/>
            <stop offset="100%" stop-color="#071320"/>
        </linearGradient>

        <linearGradient id="facetR" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#3D777D" stop-opacity="0.95"/>
            <stop offset="100%" stop-color="#0A1B2C"/>
        </linearGradient>

        <linearGradient id="facetTop" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.62"/>
            <stop offset="100%" stop-color="#3D777D" stop-opacity="0.32"/>
        </linearGradient>

        <linearGradient id="horizonLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#294656" stop-opacity="0"/>
            <stop offset="58%" stop-color="#3D777D" stop-opacity="0.5"/>
            <stop offset="75%" stop-color="#70DDF4" stop-opacity="0.95"/>
            <stop offset="100%" stop-color="#294656" stop-opacity="0"/>
        </linearGradient>

        <style>
            .kicker {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #70DDF4; letter-spacing: 3px; }}
            .display {{ font-family: "Syne", "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 76px; font-weight: 800; fill: url(#nameMetal); letter-spacing: -1.8px; }}
            .role {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 17.5px; font-weight: 500; fill: #EAF2F7; }}
            .tech {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #70DDF4; letter-spacing: 1.5px; }}
            .stmt {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 14px; font-style: italic; fill: #9AAEBB; }}
            .coord {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 9.5px; fill: #6B8293; letter-spacing: 1.6px; }}
            .mono-id {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 20px; font-weight: 800; fill: #EAF2F7; letter-spacing: 3px; }}
        </style>
    </defs>

    <!-- Seamless Atmospheric Backdrop -->
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#sky)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#atmoCore)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#violetHaze)"/>

    <!-- Drifting Dust / Starfield -->
    {particles}

    <!-- Distant Architectural Horizon Silhouettes -->
    <path d="M0 232 L130 232 L172 192 L248 192 L272 232 L442 232 L488 182 L560 182 L594 232 L960 232 L960 242 L0 242 Z" fill="#040C16" opacity="0.72"/>

    <!-- Slowly Sweeping Volumetric Light Shaft -->
    <g>
        <animateTransform attributeName="transform" type="translate" values="-28,0;28,0;-28,0" dur="14s" repeatCount="indefinite"/>
        <polygon points="618,0 872,0 786,410 470,410" fill="url(#beam)"/>
    </g>

    <!-- 3D Perspective Floor Grid -->
    {grid}
    <line x1="0" y1="232" x2="{WIDTH}" y2="232" stroke="url(#horizonLine)" stroke-width="1.3"/>

    <!-- Floating 3D Isometric Monolith -->
    <g transform="translate(720, 174)">
        <!-- Grounded ambient shadow -->
        <ellipse cx="0" cy="76" rx="76" ry="12" fill="#02060B" opacity="0.65">
            <animate attributeName="rx" values="76;64;76" dur="6.5s" repeatCount="indefinite"/>
            <animate attributeName="opacity" values="0.68;0.42;0.68" dur="6.5s" repeatCount="indefinite"/>
        </ellipse>

        <!-- Counter-rotating orbital rings -->
        <g>
            <animateTransform attributeName="transform" type="rotate" from="0 0 6" to="360 0 6" dur="36s" repeatCount="indefinite"/>
            <ellipse cx="0" cy="6" rx="122" ry="30" fill="none" stroke="#70DDF4" stroke-width="0.9" stroke-dasharray="48 26" opacity="0.48" transform="rotate(-14 0 6)"/>
        </g>
        <g>
            <animateTransform attributeName="transform" type="rotate" from="360 0 6" to="0 0 6" dur="44s" repeatCount="indefinite"/>
            <ellipse cx="0" cy="6" rx="140" ry="36" fill="none" stroke="#8178C9" stroke-width="0.7" stroke-dasharray="6 11" opacity="0.38" transform="rotate(14 0 6)"/>
        </g>

        <!-- Hovering isometric prism -->
        <g>
            <animateTransform attributeName="transform" type="translate" values="0,0;0,-10;0,0" dur="6.5s" repeatCount="indefinite"/>
            <polygon points="0,-64 58,-31 0,2 -58,-31" fill="url(#facetTop)" stroke="#70DDF4" stroke-width="1" stroke-opacity="0.75"/>
            <polygon points="-58,-31 0,2 0,68 -58,35" fill="url(#facetL)" stroke="#294656" stroke-width="0.8"/>
            <polygon points="0,2 58,-31 58,35 0,68" fill="url(#facetR)" stroke="#70DDF4" stroke-width="0.8" stroke-opacity="0.5"/>
            <text x="0" y="-23" text-anchor="middle" class="mono-id">KG</text>
            <circle cx="0" cy="2" r="3.4" fill="#70DDF4">
                <animate attributeName="opacity" values="0.35;1;0.35" dur="2.8s" repeatCount="indefinite"/>
            </circle>
        </g>
    </g>

    <!-- Editorial Anchor Typography -->
    <text x="58" y="46" class="kicker">KAUSTAV1409  //  PORTFOLIO</text>
    <text x="{WIDTH - 58}" y="46" text-anchor="end" class="coord">B.TECH CSE  ·  FULL-STACK</text>

    <text x="54" y="156" class="display">KAUSTAV</text>
    <text x="54" y="222" class="display">GHOSH</text>

    <text x="58" y="272" class="role">Computer Science Student  |  Full-Stack Developer</text>
    <text x="58" y="301" class="tech">JAVA  ·  SPRING BOOT  ·  REACT  ·  POSTGRESQL  ·  AI  ·  SECURITY</text>
    <text x="58" y="334" class="stmt">“Engineering software with depth, intent, and reliability.”</text>

    <text x="58" y="384" class="coord">FLAGSHIP: KHEYAL  ·  OPEN TO ROLES</text>
    <text x="{WIDTH - 58}" y="384" text-anchor="end" class="coord">22.57° N  /  IN</text>

    <!-- Seamless Bottom Fade Hairline -->
    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="#294656" stroke-width="0.8" opacity="0.6"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated living 3D hero SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
