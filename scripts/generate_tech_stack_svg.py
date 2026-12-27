"""
Generate a 100% local, zero-broken-image Tech Stack Matrix SVG.

Replaces fragile external shields.io badges (whose icon slugs like
visualstudiocode / css3 / openai can break or be removed) with a crisp,
uniform, GitHub-safe SVG panel containing the exact three categories:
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
        ],
    ),
    (
        "BACKEND & DATABASES",
        "#8B5CF6",
        [
            ("Java", "Ja", "#60A5FA"),
            ("Spring Boot", "SB", "#00E7A4"),
            ("Node.js", "Nd", "#00E7A4"),
            ("Express", "Ex", "#A5B4FC"),
            ("REST APIs", "API", "#22D3EE"),
            ("MySQL", "SQL", "#38BDF8"),
            ("MongoDB", "MG", "#00E7A4"),
            ("SQLite", "SL", "#8B5CF6"),
        ],
    ),
    (
        "OTHER TOOLS & TECHNOLOGIES",
        "#00E7A4",
        [
            ("Git", "Gt", "#F05032"),
            ("GitHub", "GH", "#E6F2FF"),
            ("VS Code", "VS", "#2563EB"),
            ("IntelliJ IDEA", "IJ", "#8B5CF6"),
            ("JWT Auth", "JWT", "#00E7A4"),
            ("AI Applications", "AI", "#22D3EE"),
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
    gap_x = 16
    gap_y = 14
    card_w = (WIDTH - pad_x * 2 - gap_x * (cols - 1)) / cols
    card_h = 52

    nodes: list[str] = []
    # Category heading bar
    nodes.append(
        f'''
    <rect x="{pad_x}" y="{start_y + 3}" width="4" height="16" rx="2" fill="{accent}"/>
    <text x="{pad_x + 14}" y="{start_y + 16}" class="cat-title">{escape_xml(title)}</text>'''
    )

    grid_y = start_y + 32
    for idx, (label, abbr, color) in enumerate(items):
        col = idx % cols
        row = idx // cols
        x = pad_x + col * (card_w + gap_x)
        y = grid_y + row * (card_h + gap_y)

        # High-contrast monogram badge
        nodes.append(
            f'''
    <rect x="{x:.1f}" y="{y:.1f}" width="{card_w:.1f}" height="{card_h}" rx="10" fill="#0B1C31" stroke="#1C3A5E" stroke-width="1.2"/>
    <rect x="{x + 12:.1f}" y="{y + 11:.1f}" width="32" height="30" rx="7" fill="#061220" stroke="{color}" stroke-width="1.4" stroke-opacity="0.85"/>
    <text x="{x + 28:.1f}" y="{y + 31:.1f}" text-anchor="middle" class="abbr" fill="{color}">{escape_xml(abbr)}</text>
    <text x="{x + 56:.1f}" y="{y + 31:.1f}" class="skill">{escape_xml(label)}</text>'''
        )

    rows = (len(items) + cols - 1) // cols
    next_y = grid_y + rows * card_h + (rows - 1) * gap_y + 28
    return "\n".join(nodes), next_y


def generate_svg() -> str:
    sections: list[str] = []
    y = 32
    for title, accent, items in CATEGORIES:
        markup, y = render_category(title, accent, items, y)
        sections.append(markup)

    height = y + 6

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{height}"
    viewBox="0 0 {WIDTH} {height}"
    role="img"
    aria-label="Tech stack matrix: Frontend, Backend and Databases, Other Tools and Technologies"
>
    <defs>
        <linearGradient id="stackBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="55%" stop-color="#081224"/>
            <stop offset="100%" stop-color="#0E1030"/>
        </linearGradient>
        <linearGradient id="topLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.85"/>
            <stop offset="55%" stop-color="#8B5CF6" stop-opacity="0.85"/>
            <stop offset="100%" stop-color="#00E7A4" stop-opacity="0.4"/>
        </linearGradient>
        <style>
            .cat-title {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 13px;
                font-weight: 700;
                fill: #F0F7FF;
                letter-spacing: 1.4px;
            }}
            .skill {{
                font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Inter", sans-serif;
                font-size: 15px;
                font-weight: 600;
                fill: #DCEBFF;
            }}
            .abbr {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 11px;
                font-weight: 700;
            }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="18" fill="url(#stackBg)" stroke="#1E2F54" stroke-width="1.4"/>
    <line x1="28" y1="2" x2="{WIDTH - 28}" y2="2" stroke="url(#topLine)" stroke-width="2.5"/>
    {"".join(sections)}
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated local tech stack matrix: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
