"""
Generate editorial Developer Introduction SVG — ENGINEERING WITH INTENT
with concise Engineering Principles row.

Output:
    assets/about.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "about.svg"

WIDTH = 960
HEIGHT = 174


def generate_svg() -> str:
    principles = [
        ("Reliable architecture", 52),
        ("Maintainable code", 290),
        ("Thoughtful UX", 524),
        ("Practical problem-solving", 712),
    ]
    principles_markup = "\n    ".join(
        f'<circle cx="{x + 3}" cy="144" r="2.2" fill="#70DDF4" opacity="0.75"/>'
        f'<text x="{x + 14}" y="148" class="prin">{label}</text>'
        for label, x in principles
    )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Engineering with Intent — About Kaustav Ghosh"
>
    <defs>
        <linearGradient id="rule" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#70DDF4" stop-opacity="0.68"/>
            <stop offset="50%" stop-color="#3D777D" stop-opacity="0.38"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #70DDF4; letter-spacing: 2.2px; }}
            .lead {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 22px; font-weight: 700; fill: #EAF2F7; }}
            .sub {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 14px; fill: #9AAEBB; }}
            .tag {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; fill: #CBD5E1; letter-spacing: 0.6px; }}
            .prin {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 12.5px; font-weight: 600; fill: #CBD5E1; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" fill="#06111F"/>
    <text x="52" y="34" class="eyebrow">ENGINEERING WITH INTENT</text>
    <text x="52" y="68" class="lead">Building reliable full-stack products through thoughtful architecture.</text>
    <text x="52" y="96" class="sub">Practical engineering, continuous learning, and growing curiosity in AI and application security.</text>

    <line x1="686" y1="24" x2="686" y2="106" stroke="#294656" stroke-width="1"/>
    <text x="716" y="40" class="tag">·  B.Tech CSE</text>
    <text x="716" y="61" class="tag">·  Java &amp; Backend Systems</text>
    <text x="716" y="82" class="tag">·  Full-Stack Product Dev</text>
    <text x="716" y="103" class="tag">·  AI &amp; App Security</text>

    <!-- Minimal Engineering Principles Strip -->
    <line x1="52" y1="124" x2="{WIDTH - 52}" y2="124" stroke="#294656" stroke-width="0.7" opacity="0.55"/>
    {principles_markup}

    <line x1="52" y1="{HEIGHT - 1}" x2="{WIDTH - 52}" y2="{HEIGHT - 1}" stroke="url(#rule)" stroke-width="1"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated Engineering With Intent + Principles SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
