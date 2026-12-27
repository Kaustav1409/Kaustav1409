"""
Generate the CYBER DECK About Me terminal card SVG.

Presents genuine identity, focus, programming interests, and goals without
inventing qualifications, achievements, or cybersecurity experience.

Output:
    assets/about.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "about.svg"

WIDTH = 960
HEIGHT = 212


def generate_svg() -> str:
    rows = [
        ("IDENTITY", "Kaustav Ghosh  ·  B.Tech Computer Science &amp; Engineering", "#22D3EE"),
        ("FOCUS", "Full-Stack Development  ·  Java &amp; Spring Boot  ·  React &amp; Node.js", "#8B5CF6"),
        ("EXPLORING", "AI-powered applications  ·  Cybersecurity fundamentals  ·  Secure APIs", "#00E7A4"),
        ("MISSION", "Turn practical ideas into clean, reliable, and well-engineered software.", "#2563EB"),
    ]

    row_markup = []
    for idx, (label, text, accent) in enumerate(rows):
        y = 84 + idx * 32
        row_markup.append(
            f'''
    <rect x="34" y="{y - 14}" width="116" height="22" rx="5" fill="#0B152A" stroke="{accent}" stroke-width="1" stroke-opacity="0.72"/>
    <text x="92" y="{y + 1}" text-anchor="middle" class="tag" fill="{accent}">{label}</text>
    <text x="168" y="{y + 2}" class="body">{text}</text>'''
        )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="About Kaustav Ghosh — Developer dossier"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="60%" stop-color="#081224"/>
            <stop offset="100%" stop-color="#0E1030"/>
        </linearGradient>
        <linearGradient id="topLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.85"/>
            <stop offset="55%" stop-color="#8B5CF6" stop-opacity="0.75"/>
            <stop offset="100%" stop-color="#2563EB" stop-opacity="0.25"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #22D3EE; letter-spacing: 1.5px; }}
            .meta {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #8CA9C7; letter-spacing: 0.8px; }}
            .tag {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 700; letter-spacing: 0.9px; }}
            .body {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 15.5px; font-weight: 500; fill: #E6F2FF; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="18" fill="url(#bg)" stroke="#1E2F54" stroke-width="1.4"/>
    <line x1="28" y1="2" x2="{WIDTH - 28}" y2="2" stroke="url(#topLine)" stroke-width="2.5"/>

    <text x="34" y="38" class="eyebrow">OPERATOR DOSSIER // PROFILE</text>
    <text x="{WIDTH - 34}" y="38" text-anchor="end" class="meta">READ-ONLY BRIEF</text>
    <line x1="34" y1="52" x2="{WIDTH - 34}" y2="52" stroke="#1E2F54" stroke-width="1"/>

    {"".join(row_markup)}
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated Cyber Deck about card: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
