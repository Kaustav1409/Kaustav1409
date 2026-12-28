"""
Generate minimal editorial About / Developer Profile SVG.

Distinct composition: open borderless editorial typography (no heavy card box).

Output:
    assets/about.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "about.svg"

WIDTH = 960
HEIGHT = 136


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="About Kaustav Ghosh"
>
    <defs>
        <linearGradient id="rule" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#2AB8A8" stop-opacity="0.75"/>
            <stop offset="45%" stop-color="#3B6D8C" stop-opacity="0.45"/>
            <stop offset="100%" stop-color="#030710" stop-opacity="0"/>
        </linearGradient>
        <style>
            .num {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #2AB8A8; letter-spacing: 2px; }}
            .lead {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 22px; font-weight: 600; fill: #F1F5F9; letter-spacing: -0.2px; }}
            .body {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 14.5px; fill: #94A3B8; }}
            .meta-lbl {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 9.5px; fill: #64748B; letter-spacing: 1.5px; }}
            .meta-val {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 13.5px; font-weight: 600; fill: #CBD5E1; }}
        </style>
    </defs>

    <!-- Open editorial layout: subtle bottom rule only -->
    <text x="12" y="26" class="num">01  —  PROFILE</text>
    <text x="12" y="64" class="lead">Turning ideas into calm, reliable software.</text>
    <text x="12" y="94" class="body">Computer Science student focused on Java, Spring Boot, React, Node.js, and PostgreSQL —</text>
    <text x="12" y="114" class="body">currently building Kheyal and exploring AI workflows alongside cybersecurity fundamentals.</text>

    <line x1="690" y1="22" x2="690" y2="112" stroke="#1B3B54" stroke-width="1"/>
    <text x="720" y="34" class="meta-lbl">DEGREE</text>
    <text x="720" y="54" class="meta-val">B.Tech · CSE</text>
    <text x="720" y="84" class="meta-lbl">INTERESTS</text>
    <text x="720" y="104" class="meta-val">Backend · AI · Security</text>

    <line x1="12" y1="133" x2="{WIDTH - 12}" y2="133" stroke="url(#rule)" stroke-width="1.2"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated editorial about SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
