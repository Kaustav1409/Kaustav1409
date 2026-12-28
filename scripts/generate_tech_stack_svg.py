"""
Generate an ORBITAL TECHNOLOGY CONSTELLATION SVG — a dimensional ecosystem
of authentic, recognizable inline SVG brand logos (ZERO boxed card grids!).

Subtle SMIL motion: slowly rotating orbital guide rings & glowing signal nodes.

Output:
    assets/tech-stack.svg
"""

from __future__ import annotations

import math
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "tech-stack.svg"

WIDTH = 960
HEIGHT = 380

ICONS: dict[str, tuple[str, str]] = {
    "HTML5": ("#E34F26", '<path d="M3 2l1.6 18L12 22l7.4-2L21 2H3zm14.3 5.5H8.8l.2 2.4h8.1l-.6 6.8L12 18l-4.5-1.3-.3-3.4h2.2l.2 1.7 2.4.7 2.4-.7.3-2.9H7.1L6.5 5.3h11l-.2 2.2z"/>'),
    "CSS3": ("#38BDF8", '<path d="M3 2l1.6 18L12 22l7.4-2L21 2H3zm14.1 5.5H7.2l.2 2.2h9.5l-.2 2.2H9.6l.2 2.2h6.7l-.4 3.5L12 18.8l-4.1-1.2-.3-2.9h2.2l.1 1.4 2.1.6 2.1-.6.2-2H7.6L6.9 5.3h10.4l-.2 2.2z"/>'),
    "JavaScript": ("#FACC15", '<rect x="3" y="3" width="18" height="18" rx="3" fill="#FACC15"/><path fill="#0F172A" d="M12.2 17.5c0 1.3-.8 2-2.2 2-1.1 0-1.9-.5-2.3-1.4l1.3-.8c.2.4.5.7 1 .7.5 0 .8-.2.8-.9V11h1.4v6.5zm6.6-.4c0 1.5-1.1 2.4-2.8 2.4-1.4 0-2.4-.6-2.9-1.6l1.3-.8c.3.5.7.9 1.5.9.7 0 1.2-.3 1.2-.8 0-.6-.5-.8-1.4-1.2l-.5-.2c-1.3-.5-2.1-1.2-2.1-2.6 0-1.4 1.1-2.3 2.6-2.3 1.1 0 1.9.4 2.4 1.3l-1.3.8c-.3-.4-.6-.6-1.1-.6-.5 0-.9.3-.9.7 0 .5.4.7 1.2 1.1l.5.2c1.5.6 2.3 1.3 2.3 2.7z"/>'),
    "React": ("#70DDF4", '<circle cx="12" cy="12" r="2.1" fill="#70DDF4"/><g fill="none" stroke="#70DDF4" stroke-width="1.3"><ellipse cx="12" cy="12" rx="9.5" ry="3.8"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(120 12 12)"/></g>'),
    "Vite": ("#8178C9", '<path fill="#8178C9" d="M21 4.2L12.5 20a.6.6 0 0 1-1 0L3 4.2a.6.6 0 0 1 .6-.9l8.4 1.5 8.4-1.5a.6.6 0 0 1 .6.9z"/><path fill="#FACC15" d="M14.7 2.5L9.4 12.2h3.1l-1 6 5.6-8.4h-3.2l.8-7.3z"/>'),
    "TypeScript": ("#60A5FA", '<rect x="3" y="3" width="18" height="18" rx="3" fill="#2563EB"/><text x="12" y="16.5" text-anchor="middle" font-family="sans-serif" font-size="9.5" font-weight="800" fill="#F8FAFC">TS</text>'),
    "Next.js": ("#EAF2F7", '<circle cx="12" cy="12" r="9.2" fill="none" stroke="#EAF2F7" stroke-width="1.4"/><path fill="none" stroke="#EAF2F7" stroke-width="1.6" stroke-linecap="round" d="M8.5 16V8l7.8 10.2M15.5 8v5"/>'),
    "Java": ("#60A5FA", '<path d="M9 17.5c2 .6 5.5.4 6.8-.4M8 14.5c2.2.8 6.8.7 8.4-.2M7 19.5c2.8 1.2 8.2 1 10.5-.4" fill="none" stroke="#60A5FA" stroke-width="1.6" stroke-linecap="round"/><path d="M12.5 4c1 1.6-.6 2.4-.2 4 .3 1.3 1.5 1.8 1 3.5M10 6.5c.6 1-.3 1.7 0 2.7" fill="none" stroke="#FB923C" stroke-width="1.5" stroke-linecap="round"/>'),
    "Spring Boot": ("#3D777D", '<path fill="#4ADE80" d="M19.8 4.4c-1.1 2-2.6 2.7-4.7 2.9-3.4.3-6.6 2-8.2 5-.9 1.7-1.1 3.6-.6 5.4l1.3-1.3c-.3-1.1-.2-2.2.4-3.3 1.2-2.3 3.8-3.6 6.5-3.9l-6.1 6.1a5.4 5.4 0 0 0 6.9.7c3.2-2 4.9-6.6 4.5-11.6z"/>'),
    "Node.js": ("#4ADE80", '<path fill="none" stroke="#4ADE80" stroke-width="1.7" stroke-linejoin="round" d="M12 2.5l8 4.6v9.8L12 21.5l-8-4.6V7.1z"/><text x="12" y="15" text-anchor="middle" font-family="monospace" font-size="7.5" font-weight="800" fill="#4ADE80">JS</text>'),
    "Express": ("#EAF2F7", '<text x="12" y="16" text-anchor="middle" font-family="monospace" font-size="11.5" font-weight="700" fill="#EAF2F7">ex</text>'),
    "MySQL": ("#38BDF8", '<ellipse cx="12" cy="7" rx="7" ry="2.6" fill="none" stroke="#38BDF8" stroke-width="1.5"/><path d="M5 7v10c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V7M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6" fill="none" stroke="#38BDF8" stroke-width="1.5"/>'),
    "MongoDB": ("#4ADE80", '<path d="M12.2 2.4c-.3 1-1.3 2.1-2.5 3.4C7.9 7.8 6.5 10.3 6.5 13c0 3.7 2.2 6.5 5 7.6v1.4h1v-1.4c2.8-1.1 5-3.9 5-7.6 0-2.7-1.4-5.2-3.2-7.2-1.2-1.3-2.1-2.4-2.1-3.4z"/>'),
    "SQLite": ("#70DDF4", '<rect x="4" y="4" width="16" height="16" rx="3" fill="none" stroke="#70DDF4" stroke-width="1.5"/><path d="M8 9h8M8 12.5h5M8 16h7" stroke="#70DDF4" stroke-width="1.5" stroke-linecap="round"/>'),
    "PostgreSQL": ("#8178C9", '<ellipse cx="12" cy="11.5" rx="6.5" ry="6" fill="none" stroke="#8178C9" stroke-width="1.6"/><circle cx="10" cy="10.2" r="1" fill="#8178C9"/><circle cx="14" cy="10.2" r="1" fill="#8178C9"/><path d="M12 13v5.5c0 1 .9 1.6 1.8 1.2" fill="none" stroke="#8178C9" stroke-width="1.5" stroke-linecap="round"/>'),
    "Git": ("#F97316", '<path fill="none" stroke="#F97316" stroke-width="1.7" stroke-linecap="round" d="M6 6v12M18 8v3c0 2-2 3-4 3H6"/><circle cx="6" cy="5.5" r="2"/><circle cx="6" cy="18.5" r="2"/><circle cx="18" cy="7.5" r="2"/>'),
    "GitHub": ("#EAF2F7", '<path d="M12 2.2a9.8 9.8 0 0 0-3.1 19.1c.5.1.7-.2.7-.5v-1.8c-2.7.6-3.3-1.2-3.3-1.2-.4-1.1-1.1-1.4-1.1-1.4-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.2-4.5-1.1-4.5-4.9 0-1.1.4-2 1-2.7-.1-.2-.4-1.2.1-2.6 0 0 .8-.3 2.7 1a9.4 9.4 0 0 1 5 0c1.9-1.3 2.7-1 2.7-1 .5 1.4.2 2.4.1 2.6.6.7 1 1.6 1 2.7 0 3.8-2.3 4.7-4.5 4.9.4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A9.8 9.8 0 0 0 12 2.2z"/>'),
    "REST APIs": ("#70DDF4", '<path fill="none" stroke="#70DDF4" stroke-width="1.6" stroke-linecap="round" d="M8 7L4 12l4 5M16 7l4 5-4 5M13.5 6l-3 12"/>'),
    "JWT": ("#3D777D", '<path fill="none" stroke="#70DDF4" stroke-width="1.8" stroke-linecap="round" d="M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9"/>'),
    "VS Code": ("#38BDF8", '<path d="M17.6 3.2L20.5 4.6v14.8l-2.9 1.4-7.9-7.2-4.2 3.2-1.9-.9V8.1l1.9-.9 4.2 3.2 7.9-7.2zm0 3.6L11.8 12l5.8 5.2V6.8z"/>'),
}


def place_nodes(items: list[tuple[str, float, float, float]], cx: float, cy: float) -> tuple[str, str]:
    """Place tech nodes in an organic constellation with connecting radial lines."""
    lines: list[str] = []
    nodes: list[str] = []
    for name, rx, ry, angle_deg in items:
        rad = math.radians(angle_deg)
        x = cx + rx * math.cos(rad)
        y = cy + ry * math.sin(rad)
        color, path_markup = ICONS[name]
        lines.append(
            f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#294656" stroke-width="0.65" opacity="0.34"/>'
        )
        safe = name.replace("&", "&amp;")
        nodes.append(
            f'<g transform="translate({x:.1f}, {y:.1f})">'
            f'<circle cx="0" cy="0" r="20" fill="#0B1B2D" stroke="{color}" stroke-width="0.9" stroke-opacity="0.5"/>'
            f'<g transform="translate(-11, -11) scale(0.92)" fill="{color}">{path_markup}</g>'
            f'<text x="0" y="32" text-anchor="middle" class="skill">{safe}</text>'
            f'</g>'
        )
    return "\n    ".join(lines), "\n    ".join(nodes)


def generate_svg() -> str:
    cx, cy = 480, 206

    # Three carefully balanced orbital rings:
    # Inner: Core Languages & Frameworks | Middle: Backend & DBs | Outer: Tools & Ecosystem
    placements: list[tuple[str, float, float, float]] = [
        # Inner ring (Frontend & Core)
        ("Java", 155, 62, -148),
        ("React", 155, 62, -90),
        ("Spring Boot", 155, 62, -32),
        ("Node.js", 155, 62, 32),
        ("PostgreSQL", 155, 62, 90),
        ("TypeScript", 155, 62, 148),
        # Middle ring (Web & Data)
        ("HTML5", 295, 108, -162),
        ("CSS3", 295, 108, -126),
        ("JavaScript", 295, 108, -54),
        ("Next.js", 295, 108, -18),
        ("Express", 295, 108, 18),
        ("MySQL", 295, 108, 54),
        ("MongoDB", 295, 108, 126),
        ("SQLite", 295, 108, 162),
        # Outer ring (Tools & Engineering)
        ("Vite", 412, 134, -150),
        ("Git", 412, 134, -30),
        ("GitHub", 412, 134, 15),
        ("REST APIs", 412, 134, 165),
        ("JWT", 412, 134, 140),
        ("VS Code", 412, 134, 40),
    ]

    lines_markup, nodes_markup = place_nodes(placements, cx, cy)

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Technology Arsenal Orbital Constellation"
>
    <defs>
        <radialGradient id="coreGlow" cx="50%" cy="54%" r="45%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.16"/>
            <stop offset="55%" stop-color="#3D777D" stop-opacity="0.06"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>
        <style>
            .num {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #70DDF4; letter-spacing: 2.2px; }}
            .meta {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 9.5px; fill: #6B8293; letter-spacing: 1.4px; }}
            .core {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 12px; font-weight: 800; fill: #EAF2F7; letter-spacing: 2px; }}
            .skill {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 10.5px; font-weight: 600; fill: #C8D6DF; }}
        </style>
    </defs>

    <!-- Seamless Canvas -->
    <rect width="{WIDTH}" height="{HEIGHT}" fill="#06111F"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#coreGlow)"/>

    <!-- Header -->
    <text x="48" y="34" class="num">02  —  TECHNOLOGY ARSENAL</text>
    <text x="{WIDTH - 48}" y="34" text-anchor="end" class="meta">FRONTEND · BACKEND &amp; DB · TOOLS</text>

    <!-- Concentric Orbital Ellipses -->
    <ellipse cx="{cx}" cy="{cy}" rx="155" ry="62" fill="none" stroke="#70DDF4" stroke-width="0.8" stroke-dasharray="6 10" opacity="0.34"/>
    <ellipse cx="{cx}" cy="{cy}" rx="295" ry="108" fill="none" stroke="#3D777D" stroke-width="0.8" opacity="0.28"/>
    <ellipse cx="{cx}" cy="{cy}" rx="412" ry="134" fill="none" stroke="#8178C9" stroke-width="0.7" stroke-dasharray="4 12" opacity="0.24"/>

    <!-- Radial Constellation Lines -->
    {lines_markup}

    <!-- Central Core Nucleus -->
    <circle cx="{cx}" cy="{cy}" r="36" fill="#0B1B2D" stroke="#70DDF4" stroke-width="1.2" opacity="0.9">
        <animate attributeName="r" values="34;38;34" dur="5s" repeatCount="indefinite"/>
    </circle>
    <text x="{cx}" y="{cy + 4}" text-anchor="middle" class="core">STACK</text>

    <!-- Orbiting Technology Icons -->
    {nodes_markup}

    <!-- Seamless Bottom Hairline -->
    <line x1="48" y1="{HEIGHT - 1}" x2="{WIDTH - 48}" y2="{HEIGHT - 1}" stroke="#294656" stroke-width="0.8" opacity="0.6"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated orbital Technology Arsenal SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
