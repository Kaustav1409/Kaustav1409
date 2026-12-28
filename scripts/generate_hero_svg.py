"""
Generate CYBER DECK V2 — Cinematic Editorial Developer Hero SVG.

Aesthetic: deep midnight blue, cinematic steel blue, muted teal, silver/icy-white
display typography, restrained electric cyan & subtle ultraviolet lighting.

Automatically embeds assets/portrait.{png,jpg,jpeg,webp} if present, preserving
the user's real facial identity.

Output:
    assets/hero.svg
"""

from __future__ import annotations

import base64
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
OUTPUT_FILE = ASSETS_DIR / "hero.svg"

WIDTH = 960
HEIGHT = 360

PORTRAIT_CANDIDATES = [
    ("portrait.png", "image/png"),
    ("portrait.jpg", "image/jpeg"),
    ("portrait.jpeg", "image/jpeg"),
    ("portrait.webp", "image/webp"),
]


def load_portrait_data_uri() -> str | None:
    for filename, mime_type in PORTRAIT_CANDIDATES:
        candidate = ASSETS_DIR / filename
        if candidate.is_file():
            raw = candidate.read_bytes()
            encoded = base64.b64encode(raw).decode("ascii")
            return f"data:{mime_type};base64,{encoded}"
    return None


def build_portrait_markup(cx: int, cy: int, radius: int) -> str:
    data_uri = load_portrait_data_uri()
    x = cx - radius
    y = cy - radius
    size = radius * 2

    if data_uri:
        return f'''
    <g clip-path="url(#portraitClip)">
        <rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#050B14"/>
        <image
            href="{data_uri}"
            x="{x}"
            y="{y}"
            width="{size}"
            height="{size}"
            preserveAspectRatio="xMidYMid slice"
        />
        <rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#0EA5E9" opacity="0.06"/>
    </g>
    '''

    return f'''
    <g clip-path="url(#portraitClip)">
        <rect x="{x}" y="{y}" width="{size}" height="{size}" fill="url(#monogramBg)"/>
        <circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="#38BDF8" stroke-width="0.9" opacity="0.22"/>
        <circle cx="{cx}" cy="{cy}" r="36" fill="none" stroke="#2DD4BF" stroke-width="0.9" opacity="0.24"/>
        <text x="{cx}" y="{cy + 14}" text-anchor="middle" class="monogram">KG</text>
    </g>
    '''


def generate_svg() -> str:
    cx, cy, r = 790, 178, 70
    portrait_markup = build_portrait_markup(cx, cy, r)

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Full-Stack Developer"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#04070D"/>
            <stop offset="48%" stop-color="#07111F"/>
            <stop offset="100%" stop-color="#0D1C30"/>
        </linearGradient>

        <radialGradient id="steelLight" cx="72%" cy="38%" r="55%">
            <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.16"/>
            <stop offset="55%" stop-color="#1E3A5F" stop-opacity="0.08"/>
            <stop offset="100%" stop-color="#04070D" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="tealGlow" cx="18%" cy="85%" r="48%">
            <stop offset="0%" stop-color="#2DD4BF" stop-opacity="0.11"/>
            <stop offset="100%" stop-color="#04070D" stop-opacity="0"/>
        </radialGradient>

        <linearGradient id="topHairline" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/>
            <stop offset="32%" stop-color="#38BDF8" stop-opacity="0.72"/>
            <stop offset="68%" stop-color="#2DD4BF" stop-opacity="0.62"/>
            <stop offset="100%" stop-color="#818CF8" stop-opacity="0"/>
        </linearGradient>

        <linearGradient id="nameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#F8FAFC"/>
            <stop offset="72%" stop-color="#E2E8F0"/>
            <stop offset="100%" stop-color="#94A3B8"/>
        </linearGradient>

        <radialGradient id="monogramBg" cx="50%" cy="35%" r="70%">
            <stop offset="0%" stop-color="#142942"/>
            <stop offset="100%" stop-color="#060D18"/>
        </radialGradient>

        <!-- Subtle atmospheric grid -->
        <pattern id="dotGrid" width="28" height="28" patternUnits="userSpaceOnUse">
            <circle cx="1" cy="1" r="0.8" fill="#64748B" opacity="0.22"/>
        </pattern>

        <clipPath id="portraitClip">
            <circle cx="{cx}" cy="{cy}" r="{r}"/>
        </clipPath>

        <style>
            .meta {{
                font-family: "JetBrains Mono", "IBM Plex Mono", "Cascadia Code", Consolas, monospace;
                font-size: 11px;
                font-weight: 600;
                fill: #94A3B8;
                letter-spacing: 2px;
            }}
            .live {{
                font-family: "JetBrains Mono", "IBM Plex Mono", "Cascadia Code", Consolas, monospace;
                font-size: 11px;
                font-weight: 600;
                fill: #2DD4BF;
                letter-spacing: 1.5px;
            }}
            .name {{
                font-family: "Space Grotesk", "Sora", "Outfit", "Segoe UI", -apple-system, sans-serif;
                font-size: 58px;
                font-weight: 800;
                fill: url(#nameGrad);
                letter-spacing: -1px;
            }}
            .subtitle {{
                font-family: "Manrope", "Outfit", "Segoe UI", -apple-system, sans-serif;
                font-size: 19px;
                font-weight: 500;
                fill: #CBD5E1;
                letter-spacing: 0.2px;
            }}
            .role-line {{
                font-family: "JetBrains Mono", "IBM Plex Mono", "Cascadia Code", Consolas, monospace;
                font-size: 12.5px;
                font-weight: 500;
                fill: #38BDF8;
                letter-spacing: 1.2px;
            }}
            .quote {{
                font-family: "Manrope", "Segoe UI", -apple-system, sans-serif;
                font-size: 14.5px;
                font-style: italic;
                fill: #94A3B8;
            }}
            .chip {{
                font-family: "JetBrains Mono", "IBM Plex Mono", "Cascadia Code", Consolas, monospace;
                font-size: 11px;
                font-weight: 600;
                fill: #E2E8F0;
                letter-spacing: 0.8px;
            }}
            .monogram {{
                font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif;
                font-size: 42px;
                font-weight: 800;
                fill: #E2E8F0;
                letter-spacing: 2px;
            }}
            .hud-cap {{
                font-family: "JetBrains Mono", "IBM Plex Mono", "Cascadia Code", Consolas, monospace;
                font-size: 10px;
                fill: #64748B;
                letter-spacing: 1.8px;
            }}
        </style>
    </defs>

    <!-- Atmospheric Background -->
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="22" fill="url(#bg)" stroke="#1E3A5F" stroke-width="1.2"/>
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="22" fill="url(#steelLight)"/>
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="22" fill="url(#tealGlow)"/>
    <rect x="16" y="16" width="{WIDTH - 32}" height="{HEIGHT - 32}" rx="16" fill="url(#dotGrid)"/>
    <line x1="48" y1="2" x2="{WIDTH - 48}" y2="2" stroke="url(#topHairline)" stroke-width="1.8"/>

    <!-- Top Editorial Micro-Bar -->
    <text x="56" y="48" class="meta">KAUSTAV1409  /  DEVELOPER PORTFOLIO</text>
    <circle cx="808" cy="44" r="3.5" fill="#2DD4BF">
        <animate attributeName="opacity" values="0.35;1;0.35" dur="3.2s" repeatCount="indefinite"/>
    </circle>
    <text x="820" y="48" class="live">SYSTEM READY</text>
    <line x1="56" y1="68" x2="{WIDTH - 56}" y2="68" stroke="#1E3A5F" stroke-width="1" opacity="0.7"/>

    <!-- Main Focal Typography -->
    <text x="56" y="148" class="name">KAUSTAV GHOSH</text>
    <text x="56" y="186" class="subtitle">Full-Stack Developer &amp; Computer Science Student</text>
    <text x="56" y="216" class="role-line">JAVA  ·  REACT  ·  BACKEND SYSTEMS  ·  AI / CYBERSECURITY</text>
    <text x="56" y="252" class="quote">“Engineering clean software where reliability meets thoughtful design.”</text>

    <!-- Restrained Editorial Metadata Chips -->
    <rect x="56" y="276" width="136" height="32" rx="8" fill="#0B1A2B" stroke="#1E3A5F" stroke-width="1"/>
    <text x="124" y="296" text-anchor="middle" class="chip">B.TECH CSE</text>

    <rect x="204" y="276" width="174" height="32" rx="8" fill="#0B1A2B" stroke="#1E3A5F" stroke-width="1"/>
    <text x="291" y="296" text-anchor="middle" class="chip">BUILDING KHEYAL</text>

    <rect x="390" y="276" width="166" height="32" rx="8" fill="#0B1A2B" stroke="#2DD4BF" stroke-width="1" stroke-opacity="0.45"/>
    <text x="473" y="296" text-anchor="middle" class="chip" fill="#2DD4BF">OPEN TO COLLAB</text>

    <!-- Subtle Vertical Divider -->
    <line x1="658" y1="96" x2="658" y2="306" stroke="#1E3A5F" stroke-width="1" stroke-dasharray="3 6" opacity="0.65"/>

    <!-- Right Editorial Portrait Frame -->
    <circle cx="{cx}" cy="{cy}" r="{r + 22}" fill="none" stroke="#1E3A5F" stroke-width="1" stroke-dasharray="2 8" opacity="0.8"/>
    <circle cx="{cx}" cy="{cy}" r="{r + 11}" fill="none" stroke="#38BDF8" stroke-width="1.1" stroke-dasharray="34 22" opacity="0.55">
        <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="36s" repeatCount="indefinite"/>
    </circle>
    <circle cx="{cx}" cy="{cy}" r="{r + 1.5}" fill="none" stroke="#94A3B8" stroke-width="1.4" opacity="0.65"/>
    {portrait_markup}
    <text x="{cx}" y="{cy + r + 42}" text-anchor="middle" class="hud-cap">DEVELOPER IDENTITY</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    mode = "real portrait embedded" if load_portrait_data_uri() else "KG monogram"
    print(f"Generated V2 cinematic hero ({mode}): {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
