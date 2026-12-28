"""
Generate cohesive Aurora Obsidian rectangular badges for Socials and Tech Stack.

Theme: Aurora Obsidian
  - Canvas / left icon slot: #17161D (deep obsidian slate)
  - Border: #2B2836
  - Primary signature accent: #F08A5D (molten copper)
  - Secondary accent: #4FD1C5 (glacier teal)
  - Tertiary accent: #A78BFA (orchid slate)
  - Crisp text: #F6F3EE (warm ivory)

Outputs:
    assets/badges/social-*.svg
    assets/badges/tech-*.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "badges"

# Unified Aurora Obsidian badge dimensions
HEIGHT = 32
RADIUS = 6
ICON_SLOT_W = 34
FONT_SIZE = 11.5

BG_LEFT = "#17161D"
BORDER = "#322E3F"
TEXT_LIGHT = "#F6F3EE"


def escape_xml(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def estimate_text_width(label: str) -> int:
    # Generous width estimation so GitHub fallback fonts never clip labels.
    return max(56, int(len(label) * 7.8 + 26))


def build_badge_svg(
    label: str,
    accent: str,
    icon_markup: str,
    icon_color: str | None = None,
    right_bg: str = "#221F2C",
) -> str:
    text_w = estimate_text_width(label)
    total_w = ICON_SLOT_W + text_w
    safe_label = escape_xml(label.upper())
    fill_color = icon_color or accent

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="{HEIGHT}" '
        f'viewBox="0 0 {total_w} {HEIGHT}" role="img" aria-label="{escape_xml(label)}">\n'
        f'  <title>{escape_xml(label)}</title>\n'
        f'  <clipPath id="r"><rect width="{total_w}" height="{HEIGHT}" rx="{RADIUS}"/></clipPath>\n'
        f'  <g clip-path="url(#r)">\n'
        f'    <rect width="{ICON_SLOT_W}" height="{HEIGHT}" fill="{BG_LEFT}"/>\n'
        f'    <rect x="{ICON_SLOT_W}" width="{text_w}" height="{HEIGHT}" fill="{right_bg}"/>\n'
        f'    <rect x="{ICON_SLOT_W}" y="0" width="2" height="{HEIGHT}" fill="{accent}" opacity="0.85"/>\n'
        f'    <rect x="{ICON_SLOT_W}" y="{HEIGHT - 2}" width="{text_w}" height="2" fill="{accent}"/>\n'
        f'    <g transform="translate(8, 7) scale(0.75)" fill="{fill_color}">{icon_markup}</g>\n'
        f'    <text x="{ICON_SLOT_W + text_w / 2:.1f}" y="20.2" text-anchor="middle" '
        f'font-family="Segoe UI, Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif" '
        f'font-size="{FONT_SIZE}" font-weight="700" letter-spacing="0.9" fill="{TEXT_LIGHT}">{safe_label}</text>\n'
        f'  </g>\n'
        f'  <rect x="0.6" y="0.6" width="{total_w - 1.2:.1f}" height="{HEIGHT - 1.2:.1f}" '
        f'rx="{RADIUS}" fill="none" stroke="{BORDER}" stroke-width="1.2"/>\n'
        f'</svg>\n'
    )


SOCIAL_BADGES: list[tuple[str, str, str, str, str]] = [
    (
        "social-github.svg",
        "GitHub",
        "#4FD1C5",
        "#1E292B",
        '<path d="M12 2.2a9.8 9.8 0 0 0-3.1 19.1c.5.1.7-.2.7-.5v-1.8c-2.7.6-3.3-1.2-3.3-1.2-.4-1.1-1.1-1.4-1.1-1.4-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.2-4.5-1.1-4.5-4.9 0-1.1.4-2 1-2.7-.1-.2-.4-1.2.1-2.6 0 0 .8-.3 2.7 1a9.4 9.4 0 0 1 5 0c1.9-1.3 2.7-1 2.7-1 .5 1.4.2 2.4.1 2.6.6.7 1 1.6 1 2.7 0 3.8-2.3 4.7-4.5 4.9.4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A9.8 9.8 0 0 0 12 2.2z"/>',
    ),
    (
        "social-linkedin.svg",
        "LinkedIn",
        "#60A5FA",
        "#1A2233",
        '<path d="M5.2 3.5a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM3.5 9h3.4v11H3.5V9zm5.6 0h3.2v1.6h.1c.4-.8 1.6-1.9 3.4-1.9 3.6 0 4.3 2.3 4.3 5.4V20h-3.4v-5.2c0-1.2 0-2.9-1.8-2.9s-2 1.4-2 2.8V20H9.1V9z"/>',
    ),
    (
        "social-leetcode.svg",
        "LeetCode",
        "#F08A5D",
        "#291E1C",
        '<path d="M13.5 3.2L6.8 9.9a4.7 4.7 0 0 0 0 6.6l1.7 1.7a4.7 4.7 0 0 0 6.6 0l2.1-2.1" fill="none" stroke="#F08A5D" stroke-width="2.1" stroke-linecap="round"/><path d="M10.5 13.2h8.2" fill="none" stroke="#F6F3EE" stroke-width="2.1" stroke-linecap="round"/>',
    ),
    (
        "social-instagram.svg",
        "Instagram",
        "#E07A9B",
        "#291B24",
        '<rect x="3.2" y="3.2" width="17.6" height="17.6" rx="5" fill="none" stroke="#E07A9B" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="#E07A9B" stroke-width="2"/><circle cx="17.2" cy="6.8" r="1.3" fill="#E07A9B"/>',
    ),
]


TECH_BADGES: list[tuple[str, str, str, str, str]] = [
    # Frontend
    (
        "tech-html5.svg",
        "HTML5",
        "#F08A5D",
        "#261C1A",
        '<path d="M3 2l1.6 18L12 22l7.4-2L21 2H3zm14.3 5.5H8.8l.2 2.4h8.1l-.6 6.8L12 18l-4.5-1.3-.3-3.4h2.2l.2 1.7 2.4.7 2.4-.7.3-2.9H7.1L6.5 5.3h11l-.2 2.2z"/>',
    ),
    (
        "tech-css3.svg",
        "CSS3",
        "#56B6E6",
        "#1A222B",
        '<path d="M3 2l1.6 18L12 22l7.4-2L21 2H3zm14.1 5.5H7.2l.2 2.2h9.5l-.2 2.2H9.6l.2 2.2h6.7l-.4 3.5L12 18.8l-4.1-1.2-.3-2.9h2.2l.1 1.4 2.1.6 2.1-.6.2-2H7.6L6.9 5.3h10.4l-.2 2.2z"/>',
    ),
    (
        "tech-javascript.svg",
        "JavaScript",
        "#F2C94C",
        "#262218",
        '<rect x="3" y="3" width="18" height="18" rx="3" fill="#F2C94C"/><path fill="#17161D" d="M12.2 17.5c0 1.3-.8 2-2.2 2-1.1 0-1.9-.5-2.3-1.4l1.3-.8c.2.4.5.7 1 .7.5 0 .8-.2.8-.9V11h1.4v6.5zm6.6-.4c0 1.5-1.1 2.4-2.8 2.4-1.4 0-2.4-.6-2.9-1.6l1.3-.8c.3.5.7.9 1.5.9.7 0 1.2-.3 1.2-.8 0-.6-.5-.8-1.4-1.2l-.5-.2c-1.3-.5-2.1-1.2-2.1-2.6 0-1.4 1.1-2.3 2.6-2.3 1.1 0 1.9.4 2.4 1.3l-1.3.8c-.3-.4-.6-.6-1.1-.6-.5 0-.9.3-.9.7 0 .5.4.7 1.2 1.1l.5.2c1.5.6 2.3 1.3 2.3 2.7z"/>',
    ),
    (
        "tech-typescript.svg",
        "TypeScript",
        "#60A5FA",
        "#1A2233",
        '<rect x="3" y="3" width="18" height="18" rx="3" fill="#3B82F6"/><text x="12" y="16.5" text-anchor="middle" font-family="sans-serif" font-size="9.5" font-weight="800" fill="#FFFFFF">TS</text>',
    ),
    (
        "tech-react.svg",
        "React",
        "#4FD1C5",
        "#192629",
        '<circle cx="12" cy="12" r="2.1" fill="#4FD1C5"/><g fill="none" stroke="#4FD1C5" stroke-width="1.5"><ellipse cx="12" cy="12" rx="9.5" ry="3.8"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(120 12 12)"/></g>',
    ),
    (
        "tech-nextjs.svg",
        "Next.js",
        "#D6D3E0",
        "#201E29",
        '<circle cx="12" cy="12" r="9.2" fill="none" stroke="#F6F3EE" stroke-width="1.6"/><path fill="none" stroke="#F6F3EE" stroke-width="1.7" stroke-linecap="round" d="M8.5 16V8l7.8 10.2M15.5 8v5"/>',
    ),
    (
        "tech-vite.svg",
        "Vite",
        "#A78BFA",
        "#221D30",
        '<path fill="#A78BFA" d="M21 4.2L12.5 20a.6.6 0 0 1-1 0L3 4.2a.6.6 0 0 1 .6-.9l8.4 1.5 8.4-1.5a.6.6 0 0 1 .6.9z"/><path fill="#F2C94C" d="M14.7 2.5L9.4 12.2h3.1l-1 6 5.6-8.4h-3.2l.8-7.3z"/>',
    ),
    # Backend & Databases
    (
        "tech-java.svg",
        "Java",
        "#F08A5D",
        "#261C1A",
        '<path d="M9 17.5c2 .6 5.5.4 6.8-.4M8 14.5c2.2.8 6.8.7 8.4-.2M7 19.5c2.8 1.2 8.2 1 10.5-.4" fill="none" stroke="#4FD1C5" stroke-width="1.7" stroke-linecap="round"/><path d="M12.5 4c1 1.6-.6 2.4-.2 4 .3 1.3 1.5 1.8 1 3.5M10 6.5c.6 1-.3 1.7 0 2.7" fill="none" stroke="#F08A5D" stroke-width="1.6" stroke-linecap="round"/>',
    ),
    (
        "tech-spring-boot.svg",
        "Spring Boot",
        "#4FD1C5",
        "#192626",
        '<path fill="#4FD1C5" d="M19.8 4.4c-1.1 2-2.6 2.7-4.7 2.9-3.4.3-6.6 2-8.2 5-.9 1.7-1.1 3.6-.6 5.4l1.3-1.3c-.3-1.1-.2-2.2.4-3.3 1.2-2.3 3.8-3.6 6.5-3.9l-6.1 6.1a5.4 5.4 0 0 0 6.9.7c3.2-2 4.9-6.6 4.5-11.6z"/>',
    ),
    (
        "tech-nodejs.svg",
        "Node.js",
        "#6EE7B7",
        "#192622",
        '<path fill="none" stroke="#6EE7B7" stroke-width="1.8" stroke-linejoin="round" d="M12 2.5l8 4.6v9.8L12 21.5l-8-4.6V7.1z"/><text x="12" y="15" text-anchor="middle" font-family="monospace" font-size="7.5" font-weight="800" fill="#6EE7B7">JS</text>',
    ),
    (
        "tech-express.svg",
        "Express",
        "#B8B3C4",
        "#201E29",
        '<text x="12" y="16" text-anchor="middle" font-family="monospace" font-size="11.5" font-weight="800" fill="#F6F3EE">ex</text>',
    ),
    (
        "tech-postgresql.svg",
        "PostgreSQL",
        "#A78BFA",
        "#211D30",
        '<ellipse cx="12" cy="11.5" rx="6.5" ry="6" fill="none" stroke="#A78BFA" stroke-width="1.8"/><circle cx="10" cy="10.2" r="1.1" fill="#A78BFA"/><circle cx="14" cy="10.2" r="1.1" fill="#A78BFA"/><path d="M12 13v5.5c0 1 .9 1.6 1.8 1.2" fill="none" stroke="#A78BFA" stroke-width="1.7" stroke-linecap="round"/>',
    ),
    (
        "tech-mysql.svg",
        "MySQL",
        "#56B6E6",
        "#1A222B",
        '<ellipse cx="12" cy="7" rx="7" ry="2.6" fill="none" stroke="#56B6E6" stroke-width="1.6"/><path d="M5 7v10c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V7M5 12c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6" fill="none" stroke="#56B6E6" stroke-width="1.6"/>',
    ),
    (
        "tech-mongodb.svg",
        "MongoDB",
        "#4FD1C5",
        "#192626",
        '<path d="M12.2 2.4c-.3 1-1.3 2.1-2.5 3.4C7.9 7.8 6.5 10.3 6.5 13c0 3.7 2.2 6.5 5 7.6v1.4h1v-1.4c2.8-1.1 5-3.9 5-7.6 0-2.7-1.4-5.2-3.2-7.2-1.2-1.3-2.1-2.4-2.1-3.4z"/>',
    ),
    (
        "tech-sqlite.svg",
        "SQLite",
        "#7DD3FC",
        "#19232C",
        '<rect x="4" y="4" width="16" height="16" rx="3" fill="none" stroke="#7DD3FC" stroke-width="1.7"/><path d="M8 9h8M8 12.5h5M8 16h7" stroke="#7DD3FC" stroke-width="1.7" stroke-linecap="round"/>',
    ),
    # Other Tools
    (
        "tech-git.svg",
        "Git",
        "#F08A5D",
        "#261C1A",
        '<path fill="none" stroke="#F08A5D" stroke-width="1.8" stroke-linecap="round" d="M6 6v12M18 8v3c0 2-2 3-4 3H6"/><circle cx="6" cy="5.5" r="2.1"/><circle cx="6" cy="18.5" r="2.1"/><circle cx="18" cy="7.5" r="2.1"/>',
    ),
    (
        "tech-github.svg",
        "GitHub",
        "#D6D3E0",
        "#201E29",
        '<path d="M12 2.2a9.8 9.8 0 0 0-3.1 19.1c.5.1.7-.2.7-.5v-1.8c-2.7.6-3.3-1.2-3.3-1.2-.4-1.1-1.1-1.4-1.1-1.4-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.2-4.5-1.1-4.5-4.9 0-1.1.4-2 1-2.7-.1-.2-.4-1.2.1-2.6 0 0 .8-.3 2.7 1a9.4 9.4 0 0 1 5 0c1.9-1.3 2.7-1 2.7-1 .5 1.4.2 2.4.1 2.6.6.7 1 1.6 1 2.7 0 3.8-2.3 4.7-4.5 4.9.4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A9.8 9.8 0 0 0 12 2.2z"/>',
    ),
    (
        "tech-rest-apis.svg",
        "REST APIs",
        "#4FD1C5",
        "#192629",
        '<path fill="none" stroke="#4FD1C5" stroke-width="1.8" stroke-linecap="round" d="M8 7L4 12l4 5M16 7l4 5-4 5M13.5 6l-3 12"/>',
    ),
    (
        "tech-jwt.svg",
        "JWT",
        "#FFB07C",
        "#261E19",
        '<path fill="none" stroke="#FFB07C" stroke-width="1.9" stroke-linecap="round" d="M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9"/>',
    ),
    (
        "tech-vs-code.svg",
        "VS Code",
        "#60A5FA",
        "#1A2233",
        '<path d="M17.6 3.2L20.5 4.6v14.8l-2.9 1.4-7.9-7.2-4.2 3.2-1.9-.9V8.1l1.9-.9 4.2 3.2 7.9-7.2zm0 3.6L11.8 12l5.8 5.2V6.8z"/>',
    ),
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for filename, label, accent, right_bg, icon in SOCIAL_BADGES + TECH_BADGES:
        svg = build_badge_svg(label, accent, icon, right_bg=right_bg)
        (OUT_DIR / filename).write_text(svg, encoding="utf-8")
    print(f"Generated {len(SOCIAL_BADGES) + len(TECH_BADGES)} Aurora Obsidian badges in {OUT_DIR}")


if __name__ == "__main__":
    main()
