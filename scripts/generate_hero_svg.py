"""
Generate sleek, compact Aurora Obsidian header banner SVG.

Output:
    assets/hero.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "hero.svg"

WIDTH = 960
HEIGHT = 156


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Computer Science Student and Full-Stack Developer"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#14131A"/>
            <stop offset="55%" stop-color="#101014"/>
            <stop offset="100%" stop-color="#12181B"/>
        </linearGradient>
        <linearGradient id="copperTeal" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#F08A5D"/>
            <stop offset="52%" stop-color="#FFB07C"/>
            <stop offset="100%" stop-color="#4FD1C5"/>
        </linearGradient>
        <radialGradient id="emberGlow" cx="12%" cy="18%" r="48%">
            <stop offset="0%" stop-color="#F08A5D" stop-opacity="0.18"/>
            <stop offset="100%" stop-color="#101014" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="tealGlow" cx="90%" cy="85%" r="45%">
            <stop offset="0%" stop-color="#4FD1C5" stop-opacity="0.16"/>
            <stop offset="100%" stop-color="#101014" stop-opacity="0"/>
        </radialGradient>
        <style>
            .eyebrow {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #4FD1C5; letter-spacing: 2.6px; }}
            .name {{ font-family: "Segoe UI", Inter, "Helvetica Neue", Arial, sans-serif; font-size: 40px; font-weight: 800; fill: #F6F3EE; letter-spacing: 0.6px; }}
            .role {{ font-family: "Segoe UI", Inter, "Helvetica Neue", Arial, sans-serif; font-size: 15.5px; font-weight: 500; fill: #B8B3C4; }}
            .chip {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #FFB07C; letter-spacing: 0.8px; }}
        </style>
    </defs>

    <rect x="0.8" y="0.8" width="{WIDTH - 1.6}" height="{HEIGHT - 1.6}" rx="12" fill="url(#bg)" stroke="#2B2836" stroke-width="1.4"/>
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="12" fill="url(#emberGlow)"/>
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="12" fill="url(#tealGlow)"/>

    <!-- Top signature accent rule -->
    <rect x="34" y="0.8" width="168" height="3" rx="1.5" fill="url(#copperTeal)"/>

    <!-- Subtle architectural geometric detail on right -->
    <g opacity="0.22" fill="none" stroke-width="1.2">
        <circle cx="854" cy="78" r="52" stroke="#4FD1C5"/>
        <circle cx="854" cy="78" r="34" stroke="#F08A5D"/>
        <circle cx="854" cy="78" r="14" stroke="#F6F3EE"/>
        <line x1="786" y1="78" x2="922" y2="78" stroke="#4FD1C5"/>
        <line x1="854" y1="14" x2="854" y2="142" stroke="#F08A5D"/>
    </g>

    <text x="36" y="42" class="eyebrow">KAUSTAV1409</text>
    <text x="36" y="88" class="name">Kaustav Ghosh</text>
    <text x="36" y="118" class="role">B.Tech CSE  &#xB7;  Full-Stack Developer  &#xB7;  AI &amp; Application Security Explorer</text>
    <text x="36" y="140" class="chip">JAVA  &#xB7;  SPRING BOOT  &#xB7;  REACT  &#xB7;  POSTGRESQL</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated Aurora Obsidian hero SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
