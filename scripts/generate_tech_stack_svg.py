"""
Generate the CommitGrid-inspired Glassmorphism Technical Arsenal SVG.

Exact three categories with verified technologies from actual projects:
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

CATEGORIES: list[tuple[str, str, list[tuple[str, str, str]]]] = [
    (
        "FRONTEND",
        "#22D3EE",
        [
            ("HTML5", "H5", "#E34F26"),
            ("CSS3", "C3", "#2563EB"),
            ("JavaScript", "JS", "#F7DF1E"),
            ("React", "Re", "#22D3EE"),
            ("Chart.js", "Ch", "#FF6384"),
        ],
    ),
    (
        "BACKEND & DATABASES",
        "#8B5CF6",
        [
            ("Java 17", "J17", "#60A5FA"),
            ("Spring Boot", "SB", "#00E7A4"),
            ("Spring Sec.", "SS", "#00E7A4"),
            ("Node.js", "Nd", "#00E7A4"),
            ("Express", "Ex", "#A5B4FC"),
            ("JPA / Hib.", "JPA", "#8B5CF6"),
            ("REST APIs", "API", "#22D3EE"),
            ("MySQL", "SQL", "#38BDF8"),
            ("MongoDB", "MG", "#00E7A4"),
            ("SQLite", "SL", "#8B5CF6"),
            ("H2 DB", "H2", "#60A5FA"),
        ],
    ),
    (
        "OTHER TOOLS & TECHNOLOGIES",
        "#00E7A4",
        [
            ("Git", "Gt", "#F05032"),
            ("GitHub", "GH", "#E6F2FF"),
            ("VS Code", "VS", "#2563EB"),
            ("IntelliJ", "IJ", "#8B5CF6"),
            ("JWT Auth", "JWT", "#00E7A4"),
            ("Resend API", "RS", "#22D3EE"),
        ],
    ),
]


def escape_xml(value: str) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def render_category(
    title: str,
    accent: str,
    items: list[tuple[str, str, str]],
    start_y: int,
) -> tuple[str, int]:
    cols = 4
    pad_x = 34
    gap_x = 14
    gap_y = 12
    card_w = (WIDTH - pad_x * 2 - gap_x * (cols - 1)) / cols
    card_h = 48

    nodes: list[str] = [
        f'''
    <rect x="{pad_x}" y="{start_y + 3}" width="4" height="15" rx="2" fill="{accent}"/>
    <text x="{pad_x + 14}" y="{start_y + 15}" class="cat-title">{escape_xml(title)}</text>'''
    ]

    grid_y = start_y + 28
    for idx, (label, abbr, color) in enumerate(items):
        col = idx % cols
        row = idx // cols
        x = pad_x + col * (card_w + gap_x)
        y = grid_y + row * (card_h + gap_y)

        nodes.append(
            f'''
    <rect x="{x:.1f}" y="{y:.1f}" width="{card_w:.1f}" height="{card_h}" rx="10" fill="#0B152A" fill-opacity="0.9" stroke="#1E3054" stroke-width="1.1"/>
    <rect x="{x + 11:.1f}" y="{y + 9:.1f}" width="32" height="30" rx="7" fill="#050B18" stroke="{color}" stroke-width="1.3" stroke-opacity="0.85"/>
    <text x="{x + 27:.1f}" y="{y + 29:.1f}" text-anchor="middle" class="abbr" fill="{color}">{escape_xml(abbr)}</text>
    <text x="{x + 54:.1f}" y="{y + 29:.1f}" class="skill">{escape_xml(label)}</text>'''
        )

    rows = (len(items) + cols - 1) // cols
    next_y = grid_y + rows * card_h + (rows - 1) * gap_y + 24
    return "\n".join(nodes), next_y


def generate_svg() -> str:
    sections: list[str] = []
    y = 30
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
    aria-label="Technical Arsenal: Frontend, Backend and Databases, Other Tools and Technologies"
>
    <defs>
        <linearGradient id="stackBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#030712"/>
            <stop offset="55%" stop-color="#071124"/>
            <stop offset="100%" stop-color="#110E2D"/>
        </linearGradient>
        <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.55"/>
            <stop offset="50%" stop-color="#8B5CF6" stop-opacity="0.45"/>
            <stop offset="100%" stop-color="#00E7A4" stop-opacity="0.25"/>
        </linearGradient>
        <linearGradient id="glassEdge" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
            <stop offset="40%" stop-color="#FFFFFF" stop-opacity="0.16"/>
            <stop offset="75%" stop-color="#22D3EE" stop-opacity="0.26"/>
            <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
        </linearGradient>
        <style>
            .cat-title {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12.5px; font-weight: 700; fill: #F0F7FF; letter-spacing: 1.4px; }}
            .skill {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 14.5px; font-weight: 600; fill: #DCEBFF; }}
            .abbr {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 700; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="20" fill="url(#stackBg)" stroke="url(#borderGrad)" stroke-width="1.4"/>
    <rect x="8" y="8" width="{WIDTH - 16}" height="{height - 16}" rx="16" fill="#FFFFFF" fill-opacity="0.022" stroke="#FFFFFF" stroke-opacity="0.045"/>
    <line x1="36" y1="2" x2="{WIDTH - 36}" y2="2" stroke="url(#glassEdge)" stroke-width="2"/>
    {"".join(sections)}
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated glassmorphism tech stack SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
