"""
Generate compact Aurora Obsidian closing bar SVG.

Output:
    assets/footer.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "footer.svg"

WIDTH = 960
HEIGHT = 64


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
        <linearGradient id="lineGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#101014"/>
            <stop offset="30%" stop-color="#F08A5D"/>
            <stop offset="70%" stop-color="#4FD1C5"/>
            <stop offset="100%" stop-color="#101014"/>
        </linearGradient>
        <style>
            .txt {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #868096; letter-spacing: 2.2px; }}
        </style>
    </defs>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="transparent"/>
    <line x1="60" y1="16" x2="{WIDTH - 60}" y2="16" stroke="url(#lineGrad)" stroke-width="1.3" opacity="0.8"/>
    <text x="{WIDTH / 2:.0f}" y="42" text-anchor="middle" class="txt">BUILD WITH INTENT  &#xB7;  KAUSTAV GHOSH  &#xB7;  @KAUSTAV1409</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated Aurora Obsidian footer SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
