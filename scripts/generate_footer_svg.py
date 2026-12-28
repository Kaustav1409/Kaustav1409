"""
Generate cinematic closing horizon footer SVG.

Output:
    assets/footer.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "footer.svg"

WIDTH = 960
HEIGHT = 104


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Closing"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#030710"/>
            <stop offset="50%" stop-color="#07131E"/>
            <stop offset="100%" stop-color="#0D202F"/>
        </linearGradient>
        <radialGradient id="glow" cx="50%" cy="100%" r="55%">
            <stop offset="0%" stop-color="#2AB8A8" stop-opacity="0.18"/>
            <stop offset="100%" stop-color="#030710" stop-opacity="0"/>
        </radialGradient>
        <linearGradient id="horizon" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#3B6D8C" stop-opacity="0"/>
            <stop offset="50%" stop-color="#7DD3FC" stop-opacity="0.72"/>
            <stop offset="100%" stop-color="#3B6D8C" stop-opacity="0"/>
        </linearGradient>
        <style>
            .title {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 18px; font-weight: 700; fill: #F1F5F9; letter-spacing: 6px; }}
            .sub {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10.5px; fill: #94A3B8; letter-spacing: 1.8px; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#bg)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#glow)"/>
    <line x1="60" y1="1.5" x2="{WIDTH - 60}" y2="1.5" stroke="url(#horizon)" stroke-width="1.4"/>
    <text x="{WIDTH / 2:.0f}" y="48" text-anchor="middle" class="title">BUILD WITH INTENT</text>
    <text x="{WIDTH / 2:.0f}" y="72" text-anchor="middle" class="sub">KAUSTAV GHOSH  ·  @KAUSTAV1409</text>
    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="16" fill="none" stroke="#1B3B54" stroke-width="1"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated cinematic footer SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
