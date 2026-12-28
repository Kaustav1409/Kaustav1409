"""
Generate CYBER DECK V2 — Editorial Developer Dossier SVG.

Output:
    assets/about.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "about.svg"

WIDTH = 960
HEIGHT = 224


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Developer Dossier — About Kaustav Ghosh"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#04070D"/>
            <stop offset="60%" stop-color="#07111F"/>
            <stop offset="100%" stop-color="#0B1A2B"/>
        </linearGradient>
        <linearGradient id="edge" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.55"/>
            <stop offset="55%" stop-color="#2DD4BF" stop-opacity="0.4"/>
            <stop offset="100%" stop-color="#818CF8" stop-opacity="0"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #38BDF8; letter-spacing: 1.8px; }}
            .heading {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 24px; font-weight: 700; fill: #F8FAFC; letter-spacing: -0.3px; }}
            .body {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 14.5px; fill: #CBD5E1; }}
            .lbl {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #64748B; letter-spacing: 1.4px; }}
            .val {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 14px; font-weight: 600; fill: #E2E8F0; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="20" fill="url(#bg)" stroke="#1E3A5F" stroke-width="1.2"/>
    <line x1="40" y1="2" x2="{WIDTH - 40}" y2="2" stroke="url(#edge)" stroke-width="1.8"/>

    <!-- Left Editorial Column -->
    <text x="44" y="42" class="eyebrow">01 / DEVELOPER DOSSIER</text>
    <text x="44" y="78" class="heading">Focused on systems that hold up.</text>
    <text x="44" y="112" class="body">I’m a Computer Science &amp; Engineering student building full-stack</text>
    <text x="44" y="136" class="body">products across Java, Spring Boot, React, Node.js, and PostgreSQL.</text>
    <text x="44" y="160" class="body">Alongside product engineering, I actively explore AI-assisted</text>
    <text x="44" y="184" class="body">workflows and cybersecurity fundamentals for safer architectures.</text>

    <!-- Asymmetric Divider -->
    <line x1="598" y1="36" x2="598" y2="188" stroke="#1E3A5F" stroke-width="1"/>

    <!-- Right Structured Specs -->
    <text x="632" y="52" class="lbl">EDUCATION</text>
    <text x="632" y="74" class="val">B.Tech · Computer Science &amp; Eng.</text>

    <text x="632" y="108" class="lbl">CORE STRENGTH</text>
    <text x="632" y="130" class="val">Backend APIs &amp; Full-Stack Apps</text>

    <text x="632" y="164" class="lbl">EXPLORING</text>
    <text x="632" y="186" class="val">AI Workflows · App Security</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated V2 Developer Dossier SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
