"""
Generate a crisp, ultra-readable, museum-grade 3D Technology Arsenal SVG.

Uses the photorealistic 3D sci-fi installation room (assets/renders/tech_world.jpg)
as dramatic framing atmosphere, with dark frosted-slate backing plates behind
every row so 100% of icons and labels stay RAZOR-SHARP and never collide with
bright floor conduit rings.

Output:
    assets/tech-stack.svg
"""

from __future__ import annotations

import base64
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
RENDER_FILE = ROOT / "assets" / "renders" / "tech_world.jpg"
OUTPUT_FILE = ROOT / "assets" / "tech-stack.svg"

WIDTH = 960
HEIGHT = 500

ICONS: dict[str, tuple[str, str]] = {
    "HTML5": ("#E34F26", '<path d="M3 2l1.6 18L12 22l7.4-2L21 2H3zm14.3 5.5H8.8l.2 2.4h8.1l-.6 6.8L12 18l-4.5-1.3-.3-3.4h2.2l.2 1.7 2.4.7 2.4-.7.3-2.9H7.1L6.5 5.3h11l-.2 2.2z"/>'),
    "CSS3": ("#38BDF8", '<path d="M3 2l1.6 18L12 22l7.4-2L21 2H3zm14.1 5.5H7.2l.2 2.2h9.5l-.2 2.2H9.6l.2 2.2h6.7l-.4 3.5L12 18.8l-4.1-1.2-.3-2.9h2.2l.1 1.4 2.1.6 2.1-.6.2-2H7.6L6.9 5.3h10.4l-.2 2.2z"/>'),
    "JavaScript": ("#FACC15", '<rect x="3" y="3" width="18" height="18" rx="3" fill="#FACC15"/><path fill="#0F172A" d="M12.2 17.5c0 1.3-.8 2-2.2 2-1.1 0-1.9-.5-2.3-1.4l1.3-.8c.2.4.5.7 1 .7.5 0 .8-.2.8-.9V11h1.4v6.5zm6.6-.4c0 1.5-1.1 2.4-2.8 2.4-1.4 0-2.4-.6-2.9-1.6l1.3-.8c.3.5.7.9 1.5.9.7 0 1.2-.3 1.2-.8 0-.6-.5-.8-1.4-1.2l-.5-.2c-1.3-.5-2.1-1.2-2.1-2.6 0-1.4 1.1-2.3 2.6-2.3 1.1 0 1.9.4 2.4 1.3l-1.3.8c-.3-.4-.6-.6-1.1-.6-.5 0-.9.3-.9.7 0 .5.4.7 1.2 1.1l.5.2c1.5.6 2.3 1.3 2.3 2.7z"/>'),
    "React": ("#19D9FF", '<circle cx="12" cy="12" r="2.1" fill="#19D9FF"/><g fill="none" stroke="#19D9FF" stroke-width="1.4"><ellipse cx="12" cy="12" rx="9.5" ry="3.8"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(120 12 12)"/></g>'),
    "Vite": ("#A78BFA", '<path fill="#A78BFA" d="M21 4.2L12.5 20a.6.6 0 0 1-1 0L3 4.2a.6.6 0 0 1 .6-.9l8.4 1.5 8.4-1.5a.6.6 0 0 1 .6.9z"/><path fill="#FACC15" d="M14.7 2.5L9.4 12.2h3.1l-1 6 5.6-8.4h-3.2l.8-7.3z"/>'),
    "TypeScript": ("#60A5FA", '<rect x="3" y="3" width="18" height="18" rx="3" fill="#2563EB"/><text x="12" y="16.5" text-anchor="middle" font-family="sans-serif" font-size="9.5" font-weight="800" fill="#FFFFFF">TS</text>'),
    "Next.js": ("#FFFFFF", '<circle cx="12" cy="12" r="9.2" fill="none" stroke="#FFFFFF" stroke-width="1.5"/><path fill="none" stroke="#FFFFFF" stroke-width="1.7" stroke-linecap="round" d="M8.5 16V8l7.8 10.2M15.5 8v5"/>'),
    "Java": ("#8FEAFF", '<path d="M9 17.5c2 .6 5.5.4 6.8-.4M8 14.5c2.2.8 6.8.7 8.4-.2M7 19.5c2.8 1.2 8.2 1 10.5-.4" fill="none" stroke="#8FEAFF" stroke-width="1.7" stroke-linecap="round"/><path d="M12.5 4c1 1.6-.6 2.4-.2 4 .3 1.3 1.5 1.8 1 3.5M10 6.5c.6 1-.3 1.7 0 2.7" fill="none" stroke="#FF9F5A" stroke-width="1.6" stroke-linecap="round"/>'),
    "Spring Boot": ("#2CE0B8", '<path fill="#2CE0B8" d="M19.8 4.4c-1.1 2-2.6 2.7-4.7 2.9-3.4.3-6.6 2-8.2 5-.9 1.7-1.1 3.6-.6 5.4l1.3-1.3c-.3-1.1-.2-2.2.4-3.3 1.2-2.3 3.8-3.6 6.5-3.9l-6.1 6.1a5.4 5.4 0 0 0 6.9.7c3.2-2 4.9-6.6 4.5-11.6z"/>'),
    "Node.js": ("#4ADE80", '<path fill="none" stroke="#4ADE80" stroke-width="1.7" stroke-linejoin="round" d="M12 2.5l8 4.6v9.8L12 21.5l-8-4.6V7.1z"/><text x="12" y="15" text-anchor="middle" font-family="monospace" font-size="7.5" font-weight="800" fill="#4ADE80">JS</text>'),
    "Express": ("#FFFFFF", '<text x="12" y="16" text-anchor="middle" font-family="monospace" font-size="11.5" font-weight="700" fill="#FFFFFF">ex</text>'),
    "MySQL": ("#38BDF8", '<ellipse cx="12" cy="7" rx="7" ry="2.6" fill="none" stroke="#38BDF8" stroke-width="1.6"/><path d="M5 7v10c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V7M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6" fill="none" stroke="#38BDF8" stroke-width="1.6"/>'),
    "MongoDB": ("#2CE0B8", '<path d="M12.2 2.4c-.3 1-1.3 2.1-2.5 3.4C7.9 7.8 6.5 10.3 6.5 13c0 3.7 2.2 6.5 5 7.6v1.4h1v-1.4c2.8-1.1 5-3.9 5-7.6 0-2.7-1.4-5.2-3.2-7.2-1.2-1.3-2.1-2.4-2.1-3.4z"/>'),
    "SQLite": ("#8FEAFF", '<rect x="4" y="4" width="16" height="16" rx="3" fill="none" stroke="#8FEAFF" stroke-width="1.6"/><path d="M8 9h8M8 12.5h5M8 16h7" stroke="#8FEAFF" stroke-width="1.6" stroke-linecap="round"/>'),
    "PostgreSQL": ("#938BFF", '<ellipse cx="12" cy="11.5" rx="6.5" ry="6" fill="none" stroke="#938BFF" stroke-width="1.7"/><circle cx="10" cy="10.2" r="1.1" fill="#938BFF"/><circle cx="14" cy="10.2" r="1.1" fill="#938BFF"/><path d="M12 13v5.5c0 1 .9 1.6 1.8 1.2" fill="none" stroke="#938BFF" stroke-width="1.6" stroke-linecap="round"/>'),
    "Git": ("#F97316", '<path fill="none" stroke="#F97316" stroke-width="1.8" stroke-linecap="round" d="M6 6v12M18 8v3c0 2-2 3-4 3H6"/><circle cx="6" cy="5.5" r="2.1"/><circle cx="6" cy="18.5" r="2.1"/><circle cx="18" cy="7.5" r="2.1"/>'),
    "GitHub": ("#FFFFFF", '<path d="M12 2.2a9.8 9.8 0 0 0-3.1 19.1c.5.1.7-.2.7-.5v-1.8c-2.7.6-3.3-1.2-3.3-1.2-.4-1.1-1.1-1.4-1.1-1.4-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.2-4.5-1.1-4.5-4.9 0-1.1.4-2 1-2.7-.1-.2-.4-1.2.1-2.6 0 0 .8-.3 2.7 1a9.4 9.4 0 0 1 5 0c1.9-1.3 2.7-1 2.7-1 .5 1.4.2 2.4.1 2.6.6.7 1 1.6 1 2.7 0 3.8-2.3 4.7-4.5 4.9.4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A9.8 9.8 0 0 0 12 2.2z"/>'),
    "REST APIs": ("#19D9FF", '<path fill="none" stroke="#19D9FF" stroke-width="1.7" stroke-linecap="round" d="M8 7L4 12l4 5M16 7l4 5-4 5M13.5 6l-3 12"/>'),
    "JWT": ("#2CE0B8", '<path fill="none" stroke="#2CE0B8" stroke-width="1.8" stroke-linecap="round" d="M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9"/>'),
    "VS Code": ("#3B82F6", '<path d="M17.6 3.2L20.5 4.6v14.8l-2.9 1.4-7.9-7.2-4.2 3.2-1.9-.9V8.1l1.9-.9 4.2 3.2 7.9-7.2zm0 3.6L11.8 12l5.8 5.2V6.8z"/>'),
}


def load_render_uri() -> str:
    return f"data:image/jpeg;base64,{base64.b64encode(RENDER_FILE.read_bytes()).decode('ascii')}"


def icon_tile(name: str, x: float, y: float, w: float, h: float, scale: float, is_core: bool) -> str:
    color, path_markup = ICONS[name]
    cx = x + w / 2
    cy = y + (34 if is_core else 27)
    off = 12 * scale
    cls = "core-lbl" if is_core else "sub-lbl"
    lbl_y = y + (h - 14 if is_core else h - 11)
    safe = name.replace("&", "&amp;")
    return (
        f'<g transform="translate({cx - off:.1f}, {cy - off:.1f}) scale({scale:.2f})" fill="{color}">{path_markup}</g>'
        f'<text x="{cx:.1f}" y="{lbl_y:.1f}" text-anchor="middle" class="{cls}">{safe}</text>'
    )


def generate_svg() -> str:
    bg_uri = load_render_uri()

    # Row 1: 4 Primary Core technologies — perfectly level, centered, crisp glass pedestals
    core_names = ["Java", "Spring Boot", "React", "PostgreSQL"]
    cw, ch, cgap = 186, 86, 20
    c_start = (WIDTH - (len(core_names) * cw + (len(core_names) - 1) * cgap)) / 2
    core_markup = []
    for i, name in enumerate(core_names):
        x = c_start + i * (cw + cgap)
        y = 114
        color, _ = ICONS[name]
        core_markup.append(
            f'<rect x="{x:.1f}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="#050E26" fill-opacity="0.82" stroke="{color}" stroke-width="1.2" stroke-opacity="0.58"/>'
            + icon_tile(name, x, y, cw, ch, 1.55, True)
        )

    # Row 2: Two perfectly balanced frosted-glass panels (Frontend | Backend & Databases)
    fe_names = ["HTML5", "CSS3", "JavaScript", "Vite", "TypeScript", "Next.js"]
    be_names = ["Node.js", "Express", "MySQL", "MongoDB", "SQLite"]

    panel_y, panel_h = 236, 114
    fe_x, fe_w = 52, 468
    be_x, be_w = 540, 368

    fe_items = [
        icon_tile(n, fe_x + 12 + i * 74, panel_y + 34, 74, 70, 1.15, False)
        for i, n in enumerate(fe_names)
    ]
    be_items = [
        icon_tile(n, be_x + 12 + i * 69, panel_y + 34, 69, 70, 1.15, False)
        for i, n in enumerate(be_names)
    ]

    # Row 3: Centered frosted-glass strip (Tools & Engineering)
    tool_names = ["Git", "GitHub", "REST APIs", "JWT", "VS Code"]
    t_x, t_y, t_w, t_h = 200, 374, 560, 96
    tool_items = [
        icon_tile(n, t_x + 30 + i * 100, t_y + 28, 100, 62, 1.12, False)
        for i, n in enumerate(tool_names)
    ]

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Technical Arsenal — Java, Spring Boot, React, PostgreSQL, Frontend, Backend, Tools"
>
    <defs>
        <linearGradient id="duotone" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#2F80FF"/>
            <stop offset="100%" stop-color="#2CE0B8"/>
        </linearGradient>
        <linearGradient id="scrim" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#050C24" stop-opacity="0.88"/>
            <stop offset="50%" stop-color="#050C24" stop-opacity="0.52"/>
            <stop offset="100%" stop-color="#050C24" stop-opacity="0.86"/>
        </linearGradient>
        <style>
            .kicker {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 800; fill: #2CE0B8; letter-spacing: 2.6px; }}
            .heading {{ font-family: "Syne", "Arial Black", "Space Grotesk", "Segoe UI", sans-serif; font-size: 36px; font-weight: 900; fill: #FFFFFF; letter-spacing: 1px; }}
            .panel-lbl {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 800; fill: #5CA9FF; letter-spacing: 2px; }}
            .core-lbl {{ font-family: "Sora", "Space Grotesk", "Segoe UI", sans-serif; font-size: 14.5px; font-weight: 800; fill: #FFFFFF; }}
            .sub-lbl {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 11.5px; font-weight: 700; fill: #E8F4FF; }}
        </style>
    </defs>

    <!-- 3D Sci-Fi Installation Room Backdrop -->
    <image href="{bg_uri}" x="0" y="0" width="{WIDTH}" height="{HEIGHT}" preserveAspectRatio="xMidYMid slice"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#scrim)"/>

    <!-- Title -->
    <text x="480" y="42" text-anchor="middle" class="kicker">PRIMARY CORE &amp; ECOSYSTEM</text>
    <text x="480" y="80" text-anchor="middle" class="heading">TECHNICAL <tspan fill="url(#duotone)">ARSENAL</tspan></text>

    <!-- Row 1: 4 Primary Core Pedestals -->
    {"".join(core_markup)}

    <!-- Row 2: Frosted Glass Panels (Frontend | Backend & Databases) -->
    <rect x="{fe_x}" y="{panel_y}" width="{fe_w}" height="{panel_h}" rx="14" fill="#050E26" fill-opacity="0.80" stroke="#1D6BFF" stroke-width="1" stroke-opacity="0.48"/>
    <text x="{fe_x + 24}" y="{panel_y + 24}" class="panel-lbl">FRONTEND</text>
    {"".join(fe_items)}

    <rect x="{be_x}" y="{panel_y}" width="{be_w}" height="{panel_h}" rx="14" fill="#050E26" fill-opacity="0.80" stroke="#2CE0B8" stroke-width="1" stroke-opacity="0.48"/>
    <text x="{be_x + 24}" y="{panel_y + 24}" class="panel-lbl" fill="#2CE0B8">BACKEND &amp; DATABASES</text>
    {"".join(be_items)}

    <!-- Row 3: Frosted Glass Strip (Tools & Engineering) -->
    <rect x="{t_x}" y="{t_y}" width="{t_w}" height="{t_h}" rx="14" fill="#050E26" fill-opacity="0.80" stroke="#5CA9FF" stroke-width="1" stroke-opacity="0.42"/>
    <text x="480" y="{t_y + 22}" text-anchor="middle" class="panel-lbl">TOOLS &amp; ENGINEERING</text>
    {"".join(tool_items)}

    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="url(#duotone)" stroke-width="1.4" opacity="0.75"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated crisp aligned tech-stack SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
