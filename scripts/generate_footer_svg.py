"""
Generate seamless cinematic closing frame SVG.

Output:
    assets/footer.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "footer.svg"

WIDTH = 960
HEIGHT = 112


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
            <stop offset="0%" stop-color="#06111F"/>
            <stop offset="100%" stop-color="#0B1B2D"/>
        </linearGradient>
        <radialGradient id="glow" cx="50%" cy="100%" r="55%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.16"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>
        <style>
            .title {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 20px; font-weight: 800; fill: #EAF2F7; letter-spacing: 6px; }}
            .sub {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; fill: #9AAEBB; letter-spacing: 2px; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#glow)"/>
    <text x="{WIDTH / 2:.0f}" y="52" text-anchor="middle" class="title">BUILD WITH INTENT.</text>
    <text x="{WIDTH / 2:.0f}" y="78" text-anchor="middle" class="sub">KAUSTAV GHOSH  ·  @KAUSTAV1409</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated seamless cinematic footer SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
