"""
Generate a premium, film-poster-grade cinematic 3D Developer Hero SVG.

Visual architecture:
- Deep midnight navy, desaturated steel blue, atmospheric blue-gray, petrol teal
- Receding twin-plane 3D perspective floor grid + distant architectural silhouettes
- Volumetric diagonal light cone illuminating a sculpted isometric KG monolith
- Dramatic silver-white display typography with recruiter-first clarity

Output:
    assets/hero.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "hero.svg"

WIDTH = 960
HEIGHT = 420


def build_perspective_grid() -> str:
    vx, vy = 720, 236
    lines: list[str] = []
    for tx in range(-120, WIDTH + 280, 72):
        lines.append(
            f'<line x1="{vx}" y1="{vy}" x2="{tx}" y2="{HEIGHT}" stroke="#355F7D" stroke-width="0.65" opacity="0.24"/>'
        )
    for i in range(1, 10):
        t = (i / 9.0) ** 2.1
        y = vy + (HEIGHT - vy) * t
        op = 0.06 + 0.19 * (i / 9.0)
        lines.append(
            f'<line x1="0" y1="{y:.1f}" x2="{WIDTH}" y2="{y:.1f}" stroke="#2AB8A8" stroke-width="0.6" opacity="{op:.2f}"/>'
        )
    return "\n    ".join(lines)


def build_stars() -> str:
    pts = [
        (68, 42, 0.9, 0.42), (144, 86, 0.7, 0.28), (236, 36, 1.0, 0.48),
        (338, 72, 0.7, 0.26), (446, 44, 0.9, 0.36), (542, 92, 0.8, 0.32),
        (618, 38, 1.0, 0.50), (696, 78, 0.7, 0.30), (794, 48, 1.1, 0.52),
        (872, 82, 0.8, 0.34), (918, 134, 0.8, 0.32), (836, 138, 0.9, 0.40),
        (586, 136, 0.6, 0.22), (488, 118, 0.7, 0.25), (392, 128, 0.6, 0.20),
    ]
    return "\n    ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E2E8F0" opacity="{o}"/>'
        for x, y, r, o in pts
    )


def generate_svg() -> str:
    grid = build_perspective_grid()
    stars = build_stars()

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
            <stop offset="0%" stop-color="#030710"/>
            <stop offset="46%" stop-color="#07121E"/>
            <stop offset="100%" stop-color="#0D2030"/>
        </linearGradient>

        <radialGradient id="atmoCore" cx="75%" cy="56%" r="54%">
            <stop offset="0%" stop-color="#7DD3FC" stop-opacity="0.30"/>
            <stop offset="28%" stop-color="#2AB8A8" stop-opacity="0.16"/>
            <stop offset="68%" stop-color="#1B3B54" stop-opacity="0.08"/>
            <stop offset="100%" stop-color="#030710" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="leftVignette" cx="12%" cy="14%" r="52%">
            <stop offset="0%" stop-color="#0E2136" stop-opacity="0.35"/>
            <stop offset="100%" stop-color="#030710" stop-opacity="0"/>
        </radialGradient>

        <linearGradient id="beam" x1="76%" y1="0%" x2="62%" y2="100%">
            <stop offset="0%" stop-color="#7DD3FC" stop-opacity="0.15"/>
            <stop offset="52%" stop-color="#2AB8A8" stop-opacity="0.06"/>
            <stop offset="100%" stop-color="#030710" stop-opacity="0"/>
        </linearGradient>

        <linearGradient id="nameMetal" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="58%" stop-color="#DCE6F2"/>
            <stop offset="100%" stop-color="#7A8FA6"/>
        </linearGradient>

        <linearGradient id="facetL" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#18344E"/>
            <stop offset="100%" stop-color="#081421"/>
        </linearGradient>

        <linearGradient id="facetR" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#25627A" stop-opacity="0.9"/>
            <stop offset="100%" stop-color="#091726"/>
        </linearGradient>

        <linearGradient id="facetTop" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#7DD3FC" stop-opacity="0.55"/>
            <stop offset="100%" stop-color="#2AB8A8" stop-opacity="0.25"/>
        </linearGradient>

        <linearGradient id="horizonLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#355F7D" stop-opacity="0"/>
            <stop offset="62%" stop-color="#2AB8A8" stop-opacity="0.5"/>
            <stop offset="75%" stop-color="#7DD3FC" stop-opacity="0.92"/>
            <stop offset="100%" stop-color="#355F7D" stop-opacity="0"/>
        </linearGradient>

        <style>
            .kicker {{ font-family: "JetBrains Mono", "IBM Plex Mono", "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #7DD3FC; letter-spacing: 3px; }}
            .display {{ font-family: "Space Grotesk", "Sora", "Outfit", "Segoe UI", sans-serif; font-size: 76px; font-weight: 800; fill: url(#nameMetal); letter-spacing: -1.8px; }}
            .role {{ font-family: "Manrope", "Outfit", "Segoe UI", sans-serif; font-size: 17.5px; font-weight: 500; fill: #E2E8F0; letter-spacing: 0.2px; }}
            .tech {{ font-family: "JetBrains Mono", "IBM Plex Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #2AB8A8; letter-spacing: 1.6px; }}
            .statement {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 13.5px; fill: #94A3B8; }}
            .coord {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 9.5px; fill: #64748B; letter-spacing: 1.6px; }}
            .mono-id {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 20px; font-weight: 800; fill: #E2E8F0; letter-spacing: 3px; }}
        </style>
    </defs>

    <!-- Atmospheric Sky -->
    <rect width="{WIDTH}" height="{HEIGHT}" rx="18" fill="url(#sky)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" rx="18" fill="url(#atmoCore)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" rx="18" fill="url(#leftVignette)"/>
    {stars}

    <!-- Distant Architectural Horizon Silhouettes (depth layer) -->
    <path d="M0 236 L140 236 L175 198 L245 198 L268 236 L440 236 L485 184 L558 184 L592 236 L960 236 L960 248 L0 248 Z" fill="#050D18" opacity="0.72"/>
    <path d="M510 236 L548 164 L574 164 L598 236 Z" fill="#081626" opacity="0.8"/>
    <path d="M842 236 L868 176 L916 176 L938 236 Z" fill="#081626" opacity="0.8"/>

    <!-- Volumetric Diagonal Light Beam -->
    <polygon points="628,0 872,0 790,420 470,420" fill="url(#beam)"/>

    <!-- 3D Perspective Floor Plane -->
    {grid}
    <line x1="0" y1="236" x2="{WIDTH}" y2="236" stroke="url(#horizonLine)" stroke-width="1.3"/>

    <!-- Sculpted Isometric Monolith Insignia (simulated 3D centerpiece) -->
    <g transform="translate(720, 178)">
        <!-- Ambient shadow ellipse grounded on horizon plane -->
        <ellipse cx="0" cy="76" rx="74" ry="12" fill="#02060C" opacity="0.65"/>
        <!-- Subtle orbital arcs -->
        <ellipse cx="0" cy="6" rx="116" ry="30" fill="none" stroke="#7DD3FC" stroke-width="0.9" opacity="0.42" transform="rotate(-14)"/>
        <ellipse cx="0" cy="6" rx="134" ry="36" fill="none" stroke="#2AB8A8" stroke-width="0.7" stroke-dasharray="5 9" opacity="0.34" transform="rotate(12)"/>
        <!-- 3D Isometric Cube Faces -->
        <polygon points="0,-62 56,-30 0,2 -56,-30" fill="url(#facetTop)" stroke="#7DD3FC" stroke-width="0.9" stroke-opacity="0.7"/>
        <polygon points="-56,-30 0,2 0,68 -56,36" fill="url(#facetL)" stroke="#355F7D" stroke-width="0.8"/>
        <polygon points="0,2 56,-30 56,36 0,68" fill="url(#facetR)" stroke="#7DD3FC" stroke-width="0.8" stroke-opacity="0.5"/>
        <!-- Crisp Insignia -->
        <text x="0" y="-22" text-anchor="middle" class="mono-id">KG</text>
        <!-- Subtle pulsing core beacon -->
        <circle cx="0" cy="2" r="3" fill="#7DD3FC">
            <animate attributeName="opacity" values="0.4;1;0.4" dur="3.4s" repeatCount="indefinite"/>
        </circle>
    </g>

    <!-- Editorial Framing Strip -->
    <text x="58" y="46" class="kicker">KAUSTAV1409  //  PORTFOLIO</text>
    <text x="{WIDTH - 58}" y="46" text-anchor="end" class="coord">B.TECH CSE  ·  FULL-STACK</text>

    <!-- Sculpted Film-Poster Identity -->
    <text x="54" y="160" class="display">KAUSTAV</text>
    <text x="54" y="226" class="display">GHOSH</text>

    <!-- Grounded Recruiter Value Proposition -->
    <text x="58" y="276" class="role">Computer Science Student  |  Full-Stack Developer</text>
    <text x="58" y="305" class="tech">JAVA  ·  SPRING BOOT  ·  REACT  ·  POSTGRESQL  ·  AI / SECURITY</text>
    <text x="58" y="338" class="statement">Designing reliable backend architectures and calm, thoughtful software products.</text>

    <!-- Bottom Cinema Coords -->
    <text x="58" y="388" class="coord">FLAGSHIP: KHEYAL  ·  OPEN TO ENGINEERING ROLES</text>
    <text x="{WIDTH - 58}" y="388" text-anchor="end" class="coord">22.57° N  /  IN</text>

    <!-- Subtle Hairline Frame -->
    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="18" fill="none" stroke="#1B3B54" stroke-width="1"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated architectural 3D hero SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
