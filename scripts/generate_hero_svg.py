"""
Generate a cinematic, Star Wars-inspired film-poster Developer Hero SVG.

Design direction:
- Deep midnight navy, atmospheric blue-grey, desaturated steel blue, muted teal
- Silver-white editorial display typography with dramatic negative space
- Simulated 3D perspective horizon grid & volumetric atmospheric light beams
- Asymmetrical film-poster composition (NO generic avatar-in-a-box banner)

Output:
    assets/hero.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "hero.svg"

WIDTH = 960
HEIGHT = 400


def build_perspective_grid() -> str:
    """Create a subtle receding 3D floor grid converging toward a horizon point."""
    vx, vy = 735, 224  # vanishing point off-center for cinematic asymmetry
    lines: list[str] = []

    # Converging radial perspective lines toward bottom & right
    for tx in range(-80, WIDTH + 240, 80):
        lines.append(
            f'<line x1="{vx}" y1="{vy}" x2="{tx}" y2="{HEIGHT}" stroke="#3B6D8C" stroke-width="0.7" opacity="0.22"/>'
        )

    # Horizontal depth lines spaced quadratically for real 3D foreshortening
    for i in range(1, 9):
        t = (i / 8.0) ** 2.05
        y = vy + (HEIGHT - vy) * t
        opacity = 0.08 + 0.18 * (i / 8.0)
        lines.append(
            f'<line x1="0" y1="{y:.1f}" x2="{WIDTH}" y2="{y:.1f}" stroke="#2AB8A8" stroke-width="0.65" opacity="{opacity:.2f}"/>'
        )

    return "\n    ".join(lines)


def build_starfield() -> str:
    """Subtle, restrained atmospheric dust/star specks in upper sky."""
    pts = [
        (82, 46, 0.9, 0.45), (168, 72, 0.7, 0.3), (290, 38, 1.0, 0.5),
        (412, 88, 0.7, 0.25), (528, 52, 0.9, 0.4), (618, 108, 0.8, 0.35),
        (704, 42, 1.1, 0.55), (788, 76, 0.7, 0.3), (866, 56, 1.0, 0.48),
        (912, 128, 0.8, 0.35), (654, 152, 0.6, 0.25), (824, 146, 0.9, 0.42),
        (472, 134, 0.6, 0.22), (344, 104, 0.7, 0.28), (754, 114, 0.7, 0.32),
        (134, 116, 0.6, 0.22), (892, 92, 0.7, 0.26), (576, 78, 0.6, 0.25),
    ]
    return "\n    ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E2E8F0" opacity="{o}"/>'
        for x, y, r, o in pts
    )


def generate_svg() -> str:
    grid_markup = build_perspective_grid()
    stars_markup = build_starfield()

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Full-Stack Developer"
>
    <defs>
        <!-- Deep atmospheric midnight blue-grey grade -->
        <linearGradient id="skyBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#030710"/>
            <stop offset="48%" stop-color="#07131E"/>
            <stop offset="100%" stop-color="#0D202F"/>
        </linearGradient>

        <!-- Volumetric horizon glow (Star Wars film-poster teal/steel) -->
        <radialGradient id="horizonGlow" cx="76%" cy="56%" r="54%">
            <stop offset="0%" stop-color="#7DD3FC" stop-opacity="0.28"/>
            <stop offset="28%" stop-color="#2AB8A8" stop-opacity="0.16"/>
            <stop offset="68%" stop-color="#1B3B54" stop-opacity="0.08"/>
            <stop offset="100%" stop-color="#030710" stop-opacity="0"/>
        </radialGradient>

        <!-- Subtle secondary ultraviolet rim -->
        <radialGradient id="violetRim" cx="18%" cy="18%" r="48%">
            <stop offset="0%" stop-color="#818CF8" stop-opacity="0.10"/>
            <stop offset="100%" stop-color="#030710" stop-opacity="0"/>
        </radialGradient>

        <!-- Dramatic diagonal light shaft -->
        <linearGradient id="lightShaft" x1="76%" y1="0%" x2="54%" y2="100%">
            <stop offset="0%" stop-color="#7DD3FC" stop-opacity="0.14"/>
            <stop offset="50%" stop-color="#2AB8A8" stop-opacity="0.05"/>
            <stop offset="100%" stop-color="#030710" stop-opacity="0"/>
        </linearGradient>

        <!-- Sculpted silver-white display typography -->
        <linearGradient id="titleGrad" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#F8FAFC"/>
            <stop offset="62%" stop-color="#CBD5E1"/>
            <stop offset="100%" stop-color="#64748B"/>
        </linearGradient>

        <linearGradient id="horizonLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#3B6D8C" stop-opacity="0"/>
            <stop offset="65%" stop-color="#2AB8A8" stop-opacity="0.55"/>
            <stop offset="77%" stop-color="#7DD3FC" stop-opacity="0.9"/>
            <stop offset="100%" stop-color="#3B6D8C" stop-opacity="0"/>
        </linearGradient>

        <!-- Layered 3D silhouette rings on right side -->
        <linearGradient id="ringGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#7DD3FC" stop-opacity="0.65"/>
            <stop offset="55%" stop-color="#2AB8A8" stop-opacity="0.3"/>
            <stop offset="100%" stop-color="#818CF8" stop-opacity="0.08"/>
        </linearGradient>

        <style>
            .kicker {{
                font-family: "JetBrains Mono", "IBM Plex Mono", "Cascadia Code", Consolas, monospace;
                font-size: 10.5px;
                font-weight: 600;
                fill: #7DD3FC;
                letter-spacing: 3px;
            }}
            .display {{
                font-family: "Space Grotesk", "Sora", "Outfit", "Segoe UI", -apple-system, sans-serif;
                font-size: 72px;
                font-weight: 800;
                fill: url(#titleGrad);
                letter-spacing: -1.5px;
            }}
            .role {{
                font-family: "Manrope", "Outfit", "Segoe UI", sans-serif;
                font-size: 17px;
                font-weight: 500;
                fill: #E2E8F0;
                letter-spacing: 0.4px;
            }}
            .stack {{
                font-family: "JetBrains Mono", "IBM Plex Mono", "Cascadia Code", Consolas, monospace;
                font-size: 11.5px;
                font-weight: 500;
                fill: #2AB8A8;
                letter-spacing: 1.5px;
            }}
            .tagline {{
                font-family: "Manrope", "Segoe UI", sans-serif;
                font-size: 13.5px;
                font-style: italic;
                fill: #94A3B8;
            }}
            .coord {{
                font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace;
                font-size: 9.5px;
                fill: #64748B;
                letter-spacing: 1.6px;
            }}
        </style>
    </defs>

    <!-- Atmospheric Canvas -->
    <rect width="{WIDTH}" height="{HEIGHT}" rx="18" fill="url(#skyBg)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" rx="18" fill="url(#horizonGlow)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" rx="18" fill="url(#violetRim)"/>

    <!-- Subtle Sky Starfield -->
    {stars_markup}

    <!-- Volumetric Diagonal Shaft -->
    <polygon points="620,0 890,0 740,400 410,400" fill="url(#lightShaft)"/>

    <!-- Cinematic Right-Side Orbital Monolith (3D layered depth) -->
    <ellipse cx="735" cy="196" rx="158" ry="158" fill="none" stroke="url(#ringGrad)" stroke-width="0.9" opacity="0.4"/>
    <ellipse cx="735" cy="196" rx="126" ry="38" fill="none" stroke="#7DD3FC" stroke-width="1.1" opacity="0.38" transform="rotate(-18 735 196)">
        <animate attributeName="opacity" values="0.28;0.5;0.28" dur="7s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="735" cy="196" rx="146" ry="44" fill="none" stroke="#2AB8A8" stroke-width="0.8" stroke-dasharray="6 10" opacity="0.32" transform="rotate(14 735 196)"/>
    <circle cx="735" cy="196" r="56" fill="#071522" fill-opacity="0.72" stroke="#3B6D8C" stroke-width="1.1"/>
    <circle cx="735" cy="196" r="32" fill="none" stroke="#7DD3FC" stroke-width="0.7" opacity="0.45"/>
    <circle cx="735" cy="196" r="4" fill="#7DD3FC">
        <animate attributeName="opacity" values="0.45;1;0.45" dur="3.4s" repeatCount="indefinite"/>
    </circle>

    <!-- 3D Perspective Floor Grid -->
    {grid_markup}

    <!-- Razor Horizon Line -->
    <line x1="0" y1="224" x2="{WIDTH}" y2="224" stroke="url(#horizonLine)" stroke-width="1.3"/>

    <!-- Minimal Framing Coordinates -->
    <text x="58" y="44" class="kicker">PORTFOLIO // 2026</text>
    <text x="{WIDTH - 58}" y="44" text-anchor="end" class="coord">B.TECH CSE · @KAUSTAV1409</text>

    <!-- Sculpted Film-Poster Name -->
    <text x="56" y="156" class="display">KAUSTAV</text>
    <text x="56" y="220" class="display">GHOSH</text>

    <!-- Grounded Foreground Editorial Meta -->
    <text x="58" y="266" class="role">Full-Stack Developer &amp; Computer Science Student</text>
    <text x="58" y="294" class="stack">JAVA  ·  REACT  ·  BACKEND SYSTEMS  ·  AI / CYBERSECURITY</text>
    <text x="58" y="330" class="tagline">Building resilient software at the intersection of craft, architecture, and security.</text>

    <!-- Subtle Bottom Coordinate Strip -->
    <text x="58" y="372" class="coord">SCROLL FOR DOSSIER  ·  ARSENAL  ·  KHEYAL  ·  TELEMETRY</text>
    <text x="{WIDTH - 58}" y="372" text-anchor="end" class="coord">22.57° N  /  IN</text>

    <!-- Outer Hairline Frame -->
    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="18" fill="none" stroke="#1B3B54" stroke-width="1"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated cinematic 3D hero SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
