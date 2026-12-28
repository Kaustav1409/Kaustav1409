"""
Generate CYBER DECK V2 — Technology Arsenal SVG with REAL vector brand icons.

All icons are crisp inline SVG marks (100% local, zero broken external links,
uniform 24x24 viewBox scaled cleanly on the midnight slate canvas).

Categories (exact):
    - Frontend
    - Backend & Databases
    - Other Tools & Technologies

Output:
    assets/tech-stack.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "tech-stack.svg"

WIDTH = 960

# Simple, authentic 24x24 brand silhouettes / marks
ICONS: dict[str, tuple[str, str]] = {
    "HTML5": (
        "#E34F26",
        '<path d="M3 2l1.6 18L12 22l7.4-2L21 2H3zm14.3 5.5H8.8l.2 2.4h8.1l-.6 6.8L12 18l-4.5-1.3-.3-3.4h2.2l.2 1.7 2.4.7 2.4-.7.3-2.9H7.1L6.5 5.3h11l-.2 2.2z"/>',
    ),
    "CSS3": (
        "#38BDF8",
        '<path d="M3 2l1.6 18L12 22l7.4-2L21 2H3zm14.1 5.5H7.2l.2 2.2h9.5l-.2 2.2H9.6l.2 2.2h6.7l-.4 3.5L12 18.8l-4.1-1.2-.3-2.9h2.2l.1 1.4 2.1.6 2.1-.6.2-2H7.6L6.9 5.3h10.4l-.2 2.2z"/>',
    ),
    "JavaScript": (
        "#FACC15",
        '<rect x="3" y="3" width="18" height="18" rx="3" fill="#FACC15"/><path fill="#0F172A" d="M12.2 17.5c0 1.3-.8 2-2.2 2-1.1 0-1.9-.5-2.3-1.4l1.3-.8c.2.4.5.7 1 .7.5 0 .8-.2.8-.9V11h1.4v6.5zm6.6-.4c0 1.5-1.1 2.4-2.8 2.4-1.4 0-2.4-.6-2.9-1.6l1.3-.8c.3.5.7.9 1.5.9.7 0 1.2-.3 1.2-.8 0-.6-.5-.8-1.4-1.2l-.5-.2c-1.3-.5-2.1-1.2-2.1-2.6 0-1.4 1.1-2.3 2.6-2.3 1.1 0 1.9.4 2.4 1.3l-1.3.8c-.3-.4-.6-.6-1.1-.6-.5 0-.9.3-.9.7 0 .5.4.7 1.2 1.1l.5.2c1.5.6 2.3 1.3 2.3 2.7z"/>',
    ),
    "React": (
        "#38BDF8",
        '<circle cx="12" cy="12" r="2.1" fill="#38BDF8"/><g fill="none" stroke="#38BDF8" stroke-width="1.3"><ellipse cx="12" cy="12" rx="9.5" ry="3.8"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(120 12 12)"/></g>',
    ),
    "Vite": (
        "#818CF8",
        '<path fill="#818CF8" d="M21 4.2L12.5 20a.6.6 0 0 1-1 0L3 4.2a.6.6 0 0 1 .6-.9l8.4 1.5 8.4-1.5a.6.6 0 0 1 .6.9z"/><path fill="#FACC15" d="M14.7 2.5L9.4 12.2h3.1l-1 6 5.6-8.4h-3.2l.8-7.3z"/>',
    ),
    "Java": (
        "#60A5FA",
        '<path d="M9 17.5c2 .6 5.5.4 6.8-.4M8 14.5c2.2.8 6.8.7 8.4-.2M7 19.5c2.8 1.2 8.2 1 10.5-.4" fill="none" stroke="#60A5FA" stroke-width="1.6" stroke-linecap="round"/><path d="M12.5 4c1 1.6-.6 2.4-.2 4 .3 1.3 1.5 1.8 1 3.5M10 6.5c.6 1-.3 1.7 0 2.7" fill="none" stroke="#FB923C" stroke-width="1.5" stroke-linecap="round"/>',
    ),
    "Spring Boot": (
        "#2DD4BF",
        '<path d="M19.8 4.4c-1.1 2-2.6 2.7-4.7 2.9-3.4.3-6.6 2-8.2 5-.9 1.7-1.1 3.6-.6 5.4l1.3-1.3c-.3-1.1-.2-2.2.4-3.3 1.2-2.3 3.8-3.6 6.5-3.9l-6.1 6.1a5.4 5.4 0 0 0 6.9.7c3.2-2 4.9-6.6 4.5-11.6z"/>',
    ),
    "Node.js": (
        "#4ADE80",
        '<path fill="none" stroke="#4ADE80" stroke-width="1.7" stroke-linejoin="round" d="M12 2.5l8 4.6v9.8L12 21.5l-8-4.6V7.1z"/><text x="12" y="15" text-anchor="middle" font-family="monospace" font-size="7.5" font-weight="800" fill="#4ADE80">JS</text>',
    ),
    "Express": (
        "#E2E8F0",
        '<text x="12" y="16" text-anchor="middle" font-family="monospace" font-size="11.5" font-weight="700" fill="#E2E8F0">ex</text>',
    ),
    "MySQL": (
        "#38BDF8",
        '<ellipse cx="12" cy="7" rx="7" ry="2.6" fill="none" stroke="#38BDF8" stroke-width="1.5"/><path d="M5 7v10c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V7M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6" fill="none" stroke="#38BDF8" stroke-width="1.5"/>',
    ),
    "MongoDB": (
        "#2DD4BF",
        '<path d="M12.2 2.4c-.3 1-1.3 2.1-2.5 3.4C7.9 7.8 6.5 10.3 6.5 13c0 3.7 2.2 6.5 5 7.6v1.4h1v-1.4c2.8-1.1 5-3.9 5-7.6 0-2.7-1.4-5.2-3.2-7.2-1.2-1.3-2.1-2.4-2.1-3.4z"/>',
    ),
    "SQLite": (
        "#7DD3FC",
        '<rect x="4" y="4" width="16" height="16" rx="3" fill="none" stroke="#7DD3FC" stroke-width="1.5"/><path d="M8 9h8M8 12.5h5M8 16h7" stroke="#7DD3FC" stroke-width="1.5" stroke-linecap="round"/>',
    ),
    "PostgreSQL": (
        "#818CF8",
        '<ellipse cx="12" cy="11.5" rx="6.5" ry="6" fill="none" stroke="#818CF8" stroke-width="1.6"/><circle cx="10" cy="10.2" r="1" fill="#818CF8"/><circle cx="14" cy="10.2" r="1" fill="#818CF8"/><path d="M12 13v5.5c0 1 .9 1.6 1.8 1.2" fill="none" stroke="#818CF8" stroke-width="1.5" stroke-linecap="round"/>',
    ),
    "Git": (
        "#F97316",
        '<path fill="none" stroke="#F97316" stroke-width="1.7" stroke-linecap="round" d="M6 6v12M18 8v3c0 2-2 3-4 3H6"/><circle cx="6" cy="5.5" r="2"/><circle cx="6" cy="18.5" r="2"/><circle cx="18" cy="7.5" r="2"/>',
    ),
    "GitHub": (
        "#F1F5F9",
        '<path d="M12 2.2a9.8 9.8 0 0 0-3.1 19.1c.5.1.7-.2.7-.5v-1.8c-2.7.6-3.3-1.2-3.3-1.2-.4-1.1-1.1-1.4-1.1-1.4-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.2-4.5-1.1-4.5-4.9 0-1.1.4-2 1-2.7-.1-.2-.4-1.2.1-2.6 0 0 .8-.3 2.7 1a9.4 9.4 0 0 1 5 0c1.9-1.3 2.7-1 2.7-1 .5 1.4.2 2.4.1 2.6.6.7 1 1.6 1 2.7 0 3.8-2.3 4.7-4.5 4.9.4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A9.8 9.8 0 0 0 12 2.2z"/>',
    ),
    "REST APIs": (
        "#38BDF8",
        '<path fill="none" stroke="#38BDF8" stroke-width="1.6" stroke-linecap="round" d="M8 7L4 12l4 5M16 7l4 5-4 5M13.5 6l-3 12"/>',
    ),
    "JWT": (
        "#2DD4BF",
        '<path fill="none" stroke="#2DD4BF" stroke-width="1.8" stroke-linecap="round" d="M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9"/>',
    ),
    "VS Code": (
        "#38BDF8",
        '<path d="M17.6 3.2L20.5 4.6v14.8l-2.9 1.4-7.9-7.2-4.2 3.2-1.9-.9V8.1l1.9-.9 4.2 3.2 7.9-7.2zm0 3.6L11.8 12l5.8 5.2V6.8z"/>',
    ),
    "TypeScript": (
        "#38BDF8",
        '<rect x="3" y="3" width="18" height="18" rx="3" fill="#2563EB"/><text x="12" y="16.5" text-anchor="middle" font-family="sans-serif" font-size="9.5" font-weight="800" fill="#F8FAFC">TS</text>',
    ),
    "Next.js": (
        "#F1F5F9",
        '<circle cx="12" cy="12" r="9.2" fill="none" stroke="#F1F5F9" stroke-width="1.4"/><path fill="none" stroke="#F1F5F9" stroke-width="1.6" stroke-linecap="round" d="M8.5 16V8l7.8 10.2M15.5 8v5"/>',
    ),
}

CATEGORIES: list[tuple[str, str, list[str]]] = [
    ("FRONTEND", "#38BDF8", ["HTML5", "CSS3", "JavaScript", "React", "Vite"]),
    ("BACKEND & DATABASES", "#2DD4BF", ["Java", "Spring Boot", "Node.js", "Express", "MySQL", "MongoDB", "SQLite", "PostgreSQL"]),
    ("OTHER TOOLS & TECHNOLOGIES", "#818CF8", ["Git", "GitHub", "REST APIs", "JWT", "VS Code", "TypeScript", "Next.js"]),
]


def render_category(title: str, accent: str, items: list[str], start_y: int) -> tuple[str, int]:
    cols = 5
    pad_x = 40
    gap_x = 12
    gap_y = 12
    card_w = (WIDTH - pad_x * 2 - gap_x * (cols - 1)) / cols
    card_h = 50

    safe_title = title.replace("&", "&amp;")
    nodes: list[str] = [
        f'''
    <rect x="{pad_x}" y="{start_y + 3}" width="3.5" height="14" rx="1.75" fill="{accent}"/>
    <text x="{pad_x + 12}" y="{start_y + 14}" class="cat">{safe_title}</text>'''
    ]

    grid_y = start_y + 28
    for idx, name in enumerate(items):
        col = idx % cols
        row = idx // cols
        x = pad_x + col * (card_w + gap_x)
        y = grid_y + row * (card_h + gap_y)
        color, path_markup = ICONS[name]
        safe_name = name.replace("&", "&amp;")

        nodes.append(
            f'''
    <rect x="{x:.1f}" y="{y:.1f}" width="{card_w:.1f}" height="{card_h}" rx="10" fill="#0A1525" stroke="#1C3350" stroke-width="1"/>
    <g transform="translate({x + 12:.1f}, {y + 13:.1f}) scale(1.0)" fill="{color}">
        {path_markup}
    </g>
    <text x="{x + 44:.1f}" y="{y + 30:.1f}" class="skill">{safe_name}</text>'''
        )

    rows = (len(items) + cols - 1) // cols
    next_y = grid_y + rows * card_h + (rows - 1) * gap_y + 26
    return "\n".join(nodes), next_y


def generate_svg() -> str:
    sections: list[str] = []
    y = 74
    for title, accent, items in CATEGORIES:
        markup, y = render_category(title, accent, items, y)
        sections.append(markup)

    height = y + 8

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{height}"
    viewBox="0 0 {WIDTH} {height}"
    role="img"
    aria-label="Technology Arsenal — Frontend, Backend and Databases, Other Tools and Technologies"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#04070D"/>
            <stop offset="60%" stop-color="#07111F"/>
            <stop offset="100%" stop-color="#0B1A2B"/>
        </linearGradient>
        <linearGradient id="edge" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.5"/>
            <stop offset="50%" stop-color="#2DD4BF" stop-opacity="0.5"/>
            <stop offset="100%" stop-color="#818CF8" stop-opacity="0.2"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #38BDF8; letter-spacing: 1.8px; }}
            .heading {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 20px; font-weight: 700; fill: #F8FAFC; }}
            .cat {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11.5px; font-weight: 700; fill: #CBD5E1; letter-spacing: 1.3px; }}
            .skill {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 13.5px; font-weight: 600; fill: #E2E8F0; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="20" fill="url(#bg)" stroke="#1E3A5F" stroke-width="1.2"/>
    <line x1="40" y1="2" x2="{WIDTH - 40}" y2="2" stroke="url(#edge)" stroke-width="1.8"/>

    <text x="40" y="38" class="eyebrow">02 / TECHNOLOGY ARSENAL</text>
    <text x="{WIDTH - 40}" y="38" text-anchor="end" class="cat" fill="#64748B">VERIFIED STACK</text>
    <line x1="40" y1="54" x2="{WIDTH - 40}" y2="54" stroke="#1E3A5F" stroke-width="1" opacity="0.8"/>

    {"".join(sections)}
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated V2 Technology Arsenal SVG with real vector icons: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
