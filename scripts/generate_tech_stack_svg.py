"""
Generate a sleek, ultra-readable, ICONS-ONLY Technology Arsenal SVG.

Design:
- NO technology text labels under icons (accessibility via <title> tooltips).
- Properly classified into 3 crisp dark-glass bands:
    FRONTEND | BACKEND & DATABASES | TOOLS & ENGINEERING
- Bold sapphire-cobalt -> electric-blue -> mint-teal theme (#050C24 / #1D6BFF / #2CE0B8).
- Strong dark backdrop plate opacity so every icon pops effortlessly.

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
HEIGHT = 430

ICONS: dict[str, tuple[str, str]] = {
    "HTML5": ("#E34F26", '<path d="M3 2l1.6 18L12 22l7.4-2L21 2H3zm14.3 5.5H8.8l.2 2.4h8.1l-.6 6.8L12 18l-4.5-1.3-.3-3.4h2.2l.2 1.7 2.4.7 2.4-.7.3-2.9H7.1L6.5 5.3h11l-.2 2.2z"/>'),
    "CSS3": ("#38BDF8", '<path d="M3 2l1.6 18L12 22l7.4-2L21 2H3zm14.1 5.5H7.2l.2 2.2h9.5l-.2 2.2H9.6l.2 2.2h6.7l-.4 3.5L12 18.8l-4.1-1.2-.3-2.9h2.2l.1 1.4 2.1.6 2.1-.6.2-2H7.6L6.9 5.3h10.4l-.2 2.2z"/>'),
    "JavaScript": ("#FACC15", '<rect x="3" y="3" width="18" height="18" rx="3" fill="#FACC15"/><path fill="#0F172A" d="M12.2 17.5c0 1.3-.8 2-2.2 2-1.1 0-1.9-.5-2.3-1.4l1.3-.8c.2.4.5.7 1 .7.5 0 .8-.2.8-.9V11h1.4v6.5zm6.6-.4c0 1.5-1.1 2.4-2.8 2.4-1.4 0-2.4-.6-2.9-1.6l1.3-.8c.3.5.7.9 1.5.9.7 0 1.2-.3 1.2-.8 0-.6-.5-.8-1.4-1.2l-.5-.2c-1.3-.5-2.1-1.2-2.1-2.6 0-1.4 1.1-2.3 2.6-2.3 1.1 0 1.9.4 2.4 1.3l-1.3.8c-.3-.4-.6-.6-1.1-.6-.5 0-.9.3-.9.7 0 .5.4.7 1.2 1.1l.5.2c1.5.6 2.3 1.3 2.3 2.7z"/>'),
    "TypeScript": ("#60A5FA", '<rect x="3" y="3" width="18" height="18" rx="3" fill="#2563EB"/><text x="12" y="16.5" text-anchor="middle" font-family="sans-serif" font-size="9.5" font-weight="800" fill="#FFFFFF">TS</text>'),
    "React": ("#19D9FF", '<circle cx="12" cy="12" r="2.1" fill="#19D9FF"/><g fill="none" stroke="#19D9FF" stroke-width="1.4"><ellipse cx="12" cy="12" rx="9.5" ry="3.8"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(120 12 12)"/></g>'),
    "Next.js": ("#FFFFFF", '<circle cx="12" cy="12" r="9.2" fill="none" stroke="#FFFFFF" stroke-width="1.6"/><path fill="none" stroke="#FFFFFF" stroke-width="1.7" stroke-linecap="round" d="M8.5 16V8l7.8 10.2M15.5 8v5"/>'),
    "Vite": ("#A78BFA", '<path fill="#A78BFA" d="M21 4.2L12.5 20a.6.6 0 0 1-1 0L3 4.2a.6.6 0 0 1 .6-.9l8.4 1.5 8.4-1.5a.6.6 0 0 1 .6.9z"/><path fill="#FACC15" d="M14.7 2.5L9.4 12.2h3.1l-1 6 5.6-8.4h-3.2l.8-7.3z"/>'),
    "Java": ("#8FEAFF", '<path d="M9 17.5c2 .6 5.5.4 6.8-.4M8 14.5c2.2.8 6.8.7 8.4-.2M7 19.5c2.8 1.2 8.2 1 10.5-.4" fill="none" stroke="#8FEAFF" stroke-width="1.7" stroke-linecap="round"/><path d="M12.5 4c1 1.6-.6 2.4-.2 4 .3 1.3 1.5 1.8 1 3.5M10 6.5c.6 1-.3 1.7 0 2.7" fill="none" stroke="#FF9F5A" stroke-width="1.6" stroke-linecap="round"/>'),
    "Spring Boot": ("#2CE0B8", '<path fill="#2CE0B8" d="M19.8 4.4c-1.1 2-2.6 2.7-4.7 2.9-3.4.3-6.6 2-8.2 5-.9 1.7-1.1 3.6-.6 5.4l1.3-1.3c-.3-1.1-.2-2.2.4-3.3 1.2-2.3 3.8-3.6 6.5-3.9l-6.1 6.1a5.4 5.4 0 0 0 6.9.7c3.2-2 4.9-6.6 4.5-11.6z"/>'),
    "Node.js": ("#4ADE80", '<path fill="none" stroke="#4ADE80" stroke-width="1.8" stroke-linejoin="round" d="M12 2.5l8 4.6v9.8L12 21.5l-8-4.6V7.1z"/><text x="12" y="15" text-anchor="middle" font-family="monospace" font-size="7.5" font-weight="800" fill="#4ADE80">JS</text>'),
    "Express": ("#FFFFFF", '<text x="12" y="16" text-anchor="middle" font-family="monospace" font-size="11.5" font-weight="800" fill="#FFFFFF">ex</text>'),
    "PostgreSQL": ("#938BFF", '<ellipse cx="12" cy="11.5" rx="6.5" ry="6" fill="none" stroke="#938BFF" stroke-width="1.8"/><circle cx="10" cy="10.2" r="1.1" fill="#938BFF"/><circle cx="14" cy="10.2" r="1.1" fill="#938BFF"/><path d="M12 13v5.5c0 1 .9 1.6 1.8 1.2" fill="none" stroke="#938BFF" stroke-width="1.7" stroke-linecap="round"/>'),
    "MySQL": ("#38BDF8", '<ellipse cx="12" cy="7" rx="7" ry="2.6" fill="none" stroke="#38BDF8" stroke-width="1.6"/><path d="M5 7v10c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V7M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6" fill="none" stroke="#38BDF8" stroke-width="1.6"/>'),
    "MongoDB": ("#2CE0B8", '<path d="M12.2 2.4c-.3 1-1.3 2.1-2.5 3.4C7.9 7.8 6.5 10.3 6.5 13c0 3.7 2.2 6.5 5 7.6v1.4h1v-1.4c2.8-1.1 5-3.9 5-7.6 0-2.7-1.4-5.2-3.2-7.2-1.2-1.3-2.1-2.4-2.1-3.4z"/>'),
    "SQLite": ("#8FEAFF", '<rect x="4" y="4" width="16" height="16" rx="3" fill="none" stroke="#8FEAFF" stroke-width="1.7"/><path d="M8 9h8M8 12.5h5M8 16h7" stroke="#8FEAFF" stroke-width="1.7" stroke-linecap="round"/>'),
    "Git": ("#F97316", '<path fill="none" stroke="#F97316" stroke-width="1.8" stroke-linecap="round" d="M6 6v12M18 8v3c0 2-2 3-4 3H6"/><circle cx="6" cy="5.5" r="2.1"/><circle cx="6" cy="18.5" r="2.1"/><circle cx="18" cy="7.5" r="2.1"/>'),
    "GitHub": ("#FFFFFF", '<path d="M12 2.2a9.8 9.8 0 0 0-3.1 19.1c.5.1.7-.2.7-.5v-1.8c-2.7.6-3.3-1.2-3.3-1.2-.4-1.1-1.1-1.4-1.1-1.4-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.2-4.5-1.1-4.5-4.9 0-1.1.4-2 1-2.7-.1-.2-.4-1.2.1-2.6 0 0 .8-.3 2.7 1a9.4 9.4 0 0 1 5 0c1.9-1.3 2.7-1 2.7-1 .5 1.4.2 2.4.1 2.6.6.7 1 1.6 1 2.7 0 3.8-2.3 4.7-4.5 4.9.4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A9.8 9.8 0 0 0 12 2.2z"/>'),
    "REST APIs": ("#19D9FF", '<path fill="none" stroke="#19D9FF" stroke-width="1.8" stroke-linecap="round" d="M8 7L4 12l4 5M16 7l4 5-4 5M13.5 6l-3 12"/>'),
    "JWT": ("#2CE0B8", '<path fill="none" stroke="#2CE0B8" stroke-width="1.9" stroke-linecap="round" d="M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9"/>'),
    "VS Code": ("#3B82F6", '<path d="M17.6 3.2L20.5 4.6v14.8l-2.9 1.4-7.9-7.2-4.2 3.2-1.9-.9V8.1l1.9-.9 4.2 3.2 7.9-7.2zm0 3.6L11.8 12l5.8 5.2V6.8z"/>'),
}


def load_render_uri() -> str:
    return f"data:image/jpeg;base64,{base64.b64encode(RENDER_FILE.read_bytes()).decode('ascii')}"


def render_band(title: str, accent: str, names: list[str], y: int) -> str:
    bx, bw, bh = 56, 848, 86
    safe_title = title.replace("&", "&amp;")

    count = len(names)
    usable_w = bw - 296
    step = usable_w / max(1, count - 1) if count > 1 else 0
    x_start = bx + 228 if count > 1 else bx + bw / 2
    scale = 1.95
    off = 12 * scale

    icons_markup = []
    for i, name in enumerate(names):
        cx = x_start + i * step
        cy = y + bh / 2
        color, path_markup = ICONS[name]
        safe_name = name.replace("&", "&amp;")
        icons_markup.append(
            f'<g><title>{safe_name}</title>'
            f'<g transform="translate({cx - off:.1f}, {cy - off:.1f}) scale({scale:.2f})" fill="{color}">{path_markup}</g>'
            f'</g>'
        )

    return (
        f'<rect x="{bx}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="#040B20" fill-opacity="0.90" stroke="{accent}" stroke-width="1.2" stroke-opacity="0.58"/>'
        f'<rect x="{bx}" y="{y + 20}" width="4" height="{bh - 40}" rx="2" fill="{accent}"/>'
        f'<text x="{bx + 24}" y="{y + bh / 2 + 5:.0f}" class="band-lbl" fill="{accent}">{safe_title}</text>'
        + "".join(icons_markup)
    )


def generate_svg() -> str:
    bg_uri = load_render_uri()

    frontend = ["HTML5", "CSS3", "JavaScript", "TypeScript", "React", "Next.js", "Vite"]
    backend = ["Java", "Spring Boot", "Node.js", "Express", "PostgreSQL", "MySQL", "MongoDB", "SQLite"]
    tools = ["Git", "GitHub", "REST APIs", "JWT", "VS Code"]

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Technical Arsenal — Frontend, Backend and Databases, Tools and Engineering icons"
>
    <defs>
        <linearGradient id="duotone" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#2F80FF"/>
            <stop offset="100%" stop-color="#2CE0B8"/>
        </linearGradient>
        <linearGradient id="scrim" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#050C24" stop-opacity="0.88"/>
            <stop offset="50%" stop-color="#050C24" stop-opacity="0.68"/>
            <stop offset="100%" stop-color="#050C24" stop-opacity="0.90"/>
        </linearGradient>
        <style>
            .heading {{ font-family: "Syne", "Arial Black", "Space Grotesk", "Segoe UI", sans-serif; font-size: 38px; font-weight: 900; fill: #FFFFFF; letter-spacing: 1.5px; }}
            .band-lbl {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 800; letter-spacing: 1.6px; }}
        </style>
    </defs>

    <!-- 3D Sci-Fi Installation Room Backdrop -->
    <image href="{bg_uri}" x="0" y="0" width="{WIDTH}" height="{HEIGHT}" preserveAspectRatio="xMidYMid slice"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#scrim)"/>

    <!-- Title -->
    <text x="480" y="64" text-anchor="middle" class="heading">TECH <tspan fill="url(#duotone)">ARSENAL</tspan></text>

    <!-- 3 Clean Classified Icons-Only Bands -->
    {render_band("FRONTEND", "#19D9FF", frontend, 102)}
    {render_band("BACKEND & DB", "#2CE0B8", backend, 206)}
    {render_band("TOOLS", "#5CA9FF", tools, 310)}

    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="url(#duotone)" stroke-width="1.4" opacity="0.75"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated icons-only classified tech-stack SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
