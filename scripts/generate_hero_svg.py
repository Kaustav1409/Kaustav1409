"""
Generate a flagship, abstract cinematic Hero SVG for Kaustav Ghosh.

Design direction:
- NO portrait / NO face / NO KG cube / NO generic avatar
- High-end tech-brand launch banner aesthetic: sweeping layered signal-wave
  ribbons curving through deep midnight navy with restrained icy-cyan, muted
  teal, and subtle champagne/ultraviolet atmospheric highlights.
- Sculpted metallic KAUSTAV GHOSH wordmark + crisp recruiter positioning.

Output:
    assets/hero.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "hero.svg"

WIDTH = 960
HEIGHT = 380


def build_wave_ribbons() -> str:
    """Layered perspective Bezier light ribbons evoking signal architecture & depth."""
    ribbons = [
        ("M -40 310 C 210 190, 440 360, 690 150 C 810 50, 910 110, 1010 40", "#294656", 1.2, 0.35, "0,0;0,-6;0,0", 12),
        ("M -40 288 C 230 165, 450 335, 705 130 C 820 38, 920 96, 1010 30", "#3D777D", 1.3, 0.42, "0,0;0,-8;0,0", 10),
        ("M -40 264 C 245 140, 465 305, 720 112 C 835 28, 930 82, 1010 18", "#70DDF4", 1.4, 0.55, "0,0;0,-10;0,0", 11),
        ("M -40 334 C 200 220, 435 385, 675 182 C 805 72, 905 132, 1010 68", "#8178C9", 1.0, 0.28, "0,0;0,6;0,0", 14),
        ("M -40 356 C 210 250, 440 400, 685 212 C 815 102, 915 156, 1010 96", "#E7A18F", 0.85, 0.22, "0,0;0,5;0,0", 16),
    ]
    nodes = []
    for d, color, sw, op, drift, dur in ribbons:
        nodes.append(
            f'<g><animateTransform attributeName="transform" type="translate" values="{drift}" dur="{dur}s" repeatCount="indefinite"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" opacity="{op}"/></g>'
        )
    return "\n    ".join(nodes)


def build_signal_nodes() -> str:
    """Restrained luminous focal nodes seated along the ribbon trajectory."""
    pts = [
        (690, 150, 3.2, "#70DDF4", 4.2),
        (720, 112, 4.0, "#EAF2F7", 3.6),
        (820, 74, 2.6, "#8178C9", 5.0),
        (560, 214, 2.5, "#3D777D", 4.8),
        (868, 128, 2.4, "#E7A18F", 5.4),
    ]
    return "\n    ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="0.88">'
        f'<animate attributeName="opacity" values="0.38;1;0.38" dur="{dur}s" repeatCount="indefinite"/></circle>'
        for x, y, r, c, dur in pts
    )


def generate_svg() -> str:
    ribbons = build_wave_ribbons()
    nodes = build_signal_nodes()

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Computer Science Student and Full-Stack Developer"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040A13"/>
            <stop offset="52%" stop-color="#06111F"/>
            <stop offset="100%" stop-color="#0B1C2F"/>
        </linearGradient>

        <radialGradient id="topRightLight" cx="80%" cy="28%" r="54%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.22"/>
            <stop offset="35%" stop-color="#3D777D" stop-opacity="0.12"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="warmTouch" cx="86%" cy="72%" r="36%">
            <stop offset="0%" stop-color="#E7A18F" stop-opacity="0.10"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="violetTouch" cx="14%" cy="18%" r="45%">
            <stop offset="0%" stop-color="#8178C9" stop-opacity="0.11"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>

        <linearGradient id="wordmark" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="60%" stop-color="#EAF2F7"/>
            <stop offset="100%" stop-color="#8CA4B4"/>
        </linearGradient>

        <style>
            .kicker {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #70DDF4; letter-spacing: 3px; }}
            .display {{ font-family: "Syne", "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 74px; font-weight: 800; fill: url(#wordmark); letter-spacing: -1.8px; }}
            .role {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 17.5px; font-weight: 500; fill: #EAF2F7; }}
            .tech {{ font-family: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #70DDF4; letter-spacing: 1.5px; }}
            .stmt {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 14px; font-style: italic; fill: #9AAEBB; }}
            .coord {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 9.5px; fill: #6B8293; letter-spacing: 1.5px; }}
        </style>
    </defs>

    <!-- Atmospheric Midnight Canvas -->
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#topRightLight)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#warmTouch)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#violetTouch)"/>

    <!-- Abstract Layered Signal-Wave Architecture (depth + gentle ambient motion) -->
    {ribbons}
    {nodes}

    <!-- Subtle Editorial Top Line -->
    <text x="54" y="46" class="kicker">KAUSTAV1409  //  PORTFOLIO</text>
    <text x="{WIDTH - 54}" y="46" text-anchor="end" class="coord">B.TECH CSE  ·  FULL-STACK</text>

    <!-- Monumental Wordmark -->
    <text x="50" y="152" class="display">KAUSTAV</text>
    <text x="50" y="218" class="display">GHOSH</text>

    <!-- Recruiter-First Positioning -->
    <text x="54" y="268" class="role">Computer Science Student  |  Full-Stack Developer</text>
    <text x="54" y="297" class="tech">JAVA  ·  SPRING BOOT  ·  REACT  ·  POSTGRESQL  ·  AI  ·  SECURITY</text>
    <text x="54" y="330" class="stmt">“Engineering software with depth, intent, and reliability.”</text>

    <text x="54" y="362" class="coord">FLAGSHIP: KHEYAL  ·  22.57° N / IN</text>

    <!-- Seamless Bottom Divider -->
    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="#294656" stroke-width="0.8" opacity="0.6"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    size_kb = OUTPUT_FILE.stat().st_size / 1024
    print(f"Generated abstract signal-wave hero SVG: {OUTPUT_FILE} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
