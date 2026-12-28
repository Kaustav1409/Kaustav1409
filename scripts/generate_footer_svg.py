"""
Generate CYBER DECK V2 — Minimal Cinematic Footer SVG.

Output:
    assets/footer.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "footer.svg"

WIDTH = 960
HEIGHT = 86


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Crafted with intent"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#04070D"/>
            <stop offset="50%" stop-color="#091525"/>
            <stop offset="100%" stop-color="#04070D"/>
        </linearGradient>
        <linearGradient id="line" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/>
            <stop offset="50%" stop-color="#2DD4BF" stop-opacity="0.65"/>
            <stop offset="100%" stop-color="#818CF8" stop-opacity="0"/>
        </linearGradient>
        <style>
            .title {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 16px; font-weight: 700; fill: #E2E8F0; letter-spacing: 5px; }}
            .sub {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #64748B; letter-spacing: 1.4px; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="16" fill="url(#bg)" stroke="#1E3A5F" stroke-width="1.1"/>
    <line x1="80" y1="2" x2="{WIDTH - 80}" y2="2" stroke="url(#line)" stroke-width="1.6"/>
    <text x="{WIDTH / 2:.0f}" y="42" text-anchor="middle" class="title">PLAN · BUILD · SECURE</text>
    <text x="{WIDTH / 2:.0f}" y="64" text-anchor="middle" class="sub">KAUSTAV GHOSH  /  @KAUSTAV1409</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated V2 footer: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
