"""
Generate a monumental, CENTER-ALIGNED cinematic title-sequence Hero SVG.

Design principles:
- KAUSTAV GHOSH is centered and dominates the canvas.
- NO portrait, NO KG cube, NO generic monolith.
- Symmetric sci-fi film opening composition: deep atmospheric light dome,
  receding perspective floor plane, drifting subtle dust particles, and
  sweeping orbital horizon arcs.

Output:
    assets/hero.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "hero.svg"

WIDTH = 960
HEIGHT = 386


def build_perspective_floor() -> str:
    vx, vy = WIDTH / 2, 218
    lines: list[str] = []
    for offset in range(-560, 640, 80):
        tx = vx + offset * 1.4
        lines.append(
            f'<line x1="{vx:.0f}" y1="{vy}" x2="{tx:.0f}" y2="{HEIGHT}" stroke="#294656" stroke-width="0.65" opacity="0.28"/>'
        )
    for i in range(1, 8):
        t = (i / 7.0) ** 2.05
        y = vy + (HEIGHT - vy) * t
        op = 0.06 + 0.2 * (i / 7.0)
        lines.append(
            f'<line x1="0" y1="{y:.1f}" x2="{WIDTH}" y2="{y:.1f}" stroke="#3D777D" stroke-width="0.6" opacity="{op:.2f}"/>'
        )
    return "\n    ".join(lines)


def build_ambient_particles() -> str:
    pts = [
        (118, 72, 1.2, 14, 0.0, 0.45),
        (246, 128, 1.0, 18, 1.4, 0.34),
        (366, 62, 1.1, 15, 0.7, 0.42),
        (594, 58, 1.3, 16, 2.1, 0.48),
        (718, 134, 1.0, 19, 1.0, 0.36),
        (842, 76, 1.2, 15, 2.6, 0.44),
        (164, 192, 0.9, 17, 3.0, 0.28),
        (796, 186, 0.9, 18, 0.4, 0.30),
    ]
    return "\n    ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#70DDF4" opacity="{op}">'
        f'<animate attributeName="cy" values="{y};{y - 24};{y}" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="{op * 0.35:.2f};{op:.2f};{op * 0.35:.2f}" dur="{dur}s" begin="{b}s" repeatCount="indefinite"/>'
        f'</circle>'
        for x, y, r, dur, b, op in pts
    )


def generate_svg() -> str:
    floor = build_perspective_floor()
    particles = build_ambient_particles()

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Computer Science Student | Full-Stack Developer"
>
    <defs>
        <linearGradient id="sky" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#030811"/>
            <stop offset="56%" stop-color="#06111F"/>
            <stop offset="100%" stop-color="#0B1B2D"/>
        </linearGradient>

        <radialGradient id="centerDome" cx="50%" cy="54%" r="50%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.22"/>
            <stop offset="38%" stop-color="#3D777D" stop-opacity="0.14"/>
            <stop offset="72%" stop-color="#294656" stop-opacity="0.06"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="violetEdge" cx="50%" cy="18%" r="48%">
            <stop offset="0%" stop-color="#8178C9" stop-opacity="0.10"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>

        <linearGradient id="wordmark" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="56%" stop-color="#EAF2F7"/>
            <stop offset="100%" stop-color="#8EA5B5"/>
        </linearGradient>

        <linearGradient id="horizonGlow" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#294656" stop-opacity="0"/>
            <stop offset="30%" stop-color="#3D777D" stop-opacity="0.5"/>
            <stop offset="50%" stop-color="#70DDF4" stop-opacity="0.95"/>
            <stop offset="70%" stop-color="#3D777D" stop-opacity="0.5"/>
            <stop offset="100%" stop-color="#294656" stop-opacity="0"/>
            <animate attributeName="x1" values="-40%;40%;-40%" dur="12s" repeatCount="indefinite"/>
            <animate attributeName="x2" values="60%;140%;60%" dur="12s" repeatCount="indefinite"/>
        </linearGradient>

        <style>
            .kicker {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #70DDF4; letter-spacing: 3.4px; }}
            .display {{ font-family: "Syne", "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 76px; font-weight: 800; fill: url(#wordmark); letter-spacing: 3px; }}
            .role {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 18px; font-weight: 500; fill: #EAF2F7; letter-spacing: 0.4px; }}
            .focus {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 11.5px; font-weight: 600; fill: #70DDF4; letter-spacing: 2px; }}
            .stmt {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 14px; font-style: italic; fill: #9AAEBB; }}
            .coord {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 9.5px; fill: #6B8293; letter-spacing: 1.6px; }}
        </style>
    </defs>

    <!-- Atmospheric Background -->
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#sky)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#centerDome)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#violetEdge)"/>

    <!-- Subtle Sweeping Orbital Arcs Framing the Centered Name -->
    <ellipse cx="{WIDTH / 2:.0f}" cy="178" rx="410" ry="96" fill="none" stroke="#294656" stroke-width="0.9" opacity="0.48"/>
    <ellipse cx="{WIDTH / 2:.0f}" cy="178" rx="340" ry="74" fill="none" stroke="#70DDF4" stroke-width="0.9" stroke-dasharray="60 32" opacity="0.34">
        <animate attributeName="stroke-dashoffset" values="0;184" dur="22s" repeatCount="indefinite"/>
    </ellipse>

    <!-- Receding Perspective Floor Plane -->
    {floor}
    <line x1="0" y1="218" x2="{WIDTH}" y2="218" stroke="url(#horizonGlow)" stroke-width="1.3"/>

    <!-- Ambient Drifting Particles -->
    {particles}

    <!-- Top Centered Kicker -->
    <text x="{WIDTH / 2:.0f}" y="72" text-anchor="middle" class="kicker">CYBER DECK  //  DEVELOPER UNIVERSE</text>

    <!-- Monumental CENTER-ALIGNED Name -->
    <text x="{WIDTH / 2:.0f}" y="180" text-anchor="middle" class="display">KAUSTAV GHOSH</text>

    <!-- Crisp Centered Role & Identity -->
    <text x="{WIDTH / 2:.0f}" y="252" text-anchor="middle" class="role">Computer Science Student  |  Full-Stack Developer</text>
    <text x="{WIDTH / 2:.0f}" y="284" text-anchor="middle" class="focus">JAVA  ·  SPRING BOOT  ·  REACT  ·  POSTGRESQL</text>
    <text x="{WIDTH / 2:.0f}" y="318" text-anchor="middle" class="stmt">“Engineering software with depth, intent, and reliability.”</text>

    <!-- Subtle Bottom Anchors -->
    <text x="52" y="362" class="coord">@KAUSTAV1409</text>
    <text x="{WIDTH - 52}" y="362" text-anchor="end" class="coord">B.TECH CSE  ·  22.57° N / IN</text>

    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="#294656" stroke-width="0.8" opacity="0.6"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated centered cinematic hero SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
