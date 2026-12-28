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
            <stop offset="0%" stop-color="#050C24"/>
            <stop offset="100%" stop-color="#0C2254"/>
        </linearGradient>
        <radialGradient id="cobaltGlow" cx="50%" cy="100%" r="55%">
            <stop offset="0%" stop-color="#2CE0B8" stop-opacity="0.30"/>
            <stop offset="55%" stop-color="#1D6BFF" stop-opacity="0.20"/>
            <stop offset="100%" stop-color="#050C24" stop-opacity="0"/>
        </radialGradient>
        <style>
            .title {{ font-family: "Syne", "Arial Black", "Space Grotesk", "Segoe UI", sans-serif; font-size: 26px; font-weight: 900; fill: #FFFFFF; letter-spacing: 6px; }}
            .sub {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 800; fill: #2CE0B8; letter-spacing: 2.4px; }}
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
