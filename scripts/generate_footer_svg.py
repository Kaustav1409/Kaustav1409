"""
Generate the CYBER DECK footer banner SVG.

Output:
    assets/footer.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "footer.svg"

WIDTH = 960
HEIGHT = 88


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Cyber Deck closing banner"
>
    <defs>
        <linearGradient id="footerBg" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="50%" stop-color="#0C132B"/>
            <stop offset="100%" stop-color="#040812"/>
        </linearGradient>

        <linearGradient id="accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0"/>
            <stop offset="35%" stop-color="#22D3EE" stop-opacity="0.85"/>
            <stop offset="65%" stop-color="#8B5CF6" stop-opacity="0.85"/>
            <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0"/>
        </linearGradient>

        <style>
            .tagline {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 16px;
                font-weight: 700;
                fill: #F0F7FF;
                letter-spacing: 5px;
            }}
            .sub {{
                font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
                font-size: 13px;
                fill: #98A9C9;
                letter-spacing: 0.8px;
            }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="16" fill="url(#footerBg)" stroke="#1E2F54" stroke-width="1.3"/>
    <line x1="60" y1="2" x2="{WIDTH - 60}" y2="2" stroke="url(#accentLine)" stroke-width="2.4"/>

    <text x="{WIDTH / 2:.0f}" y="42" text-anchor="middle" class="tagline">BUILD · SECURE · ELEVATE</text>
    <text x="{WIDTH / 2:.0f}" y="66" text-anchor="middle" class="sub">Kaustav Ghosh  ·  @Kaustav1409  ·  Cyber Deck Profile</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated Cyber Deck footer: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
