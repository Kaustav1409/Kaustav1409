"""
Generate CYBER DECK 4.0 high-energy cobalt closing frame SVG.

Output:
    assets/footer.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "footer.svg"

WIDTH = 960
HEIGHT = 116


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Build with intent — Kaustav Ghosh"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#050914"/>
            <stop offset="100%" stop-color="#0A1D3D"/>
        </linearGradient>
        <radialGradient id="cobaltGlow" cx="50%" cy="100%" r="55%">
            <stop offset="0%" stop-color="#19D9FF" stop-opacity="0.28"/>
            <stop offset="55%" stop-color="#124BE5" stop-opacity="0.16"/>
            <stop offset="100%" stop-color="#050914" stop-opacity="0"/>
        </radialGradient>
        <style>
            .title {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 22px; font-weight: 800; fill: #EAF5FF; letter-spacing: 6px; }}
            .sub {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 10.5px; fill: #8FEAFF; letter-spacing: 2.2px; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#cobaltGlow)"/>
    <text x="{WIDTH / 2:.0f}" y="52" text-anchor="middle" class="title">BUILD WITH INTENT.</text>
    <text x="{WIDTH / 2:.0f}" y="80" text-anchor="middle" class="sub">KAUSTAV GHOSH  ·  @KAUSTAV1409</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated CYBER DECK 4.0 footer SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
