"""
Generate the CYBER DECK Hero SVG for Kaustav Ghosh.

Palette:
- Midnight black / deep navy: #040812 -> #081224 -> #0E1030
- Electric cyan: #22D3EE / #48D7FF
- Ultraviolet purple: #8B5CF6
- Laser blue: #2563EB
- Restrained neon green: #00E7A4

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
HEIGHT = 348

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
        <rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#050B18"/>
        <image
            href="{data_uri}"
            x="{x}"
            y="{y}"
            width="{size}"
            height="{size}"
            preserveAspectRatio="xMidYMid slice"
        />
        <rect x="{x}" y="{y - 24}" width="{size}" height="22" fill="url(#scanSweep)" opacity="0.52">
            <animate attributeName="y" values="{y - 24};{y + size + 4};{y - 24}" dur="4.8s" repeatCount="indefinite"/>
        </rect>
    </g>
    '''

    return f'''
    <g clip-path="url(#portraitClip)">
        <rect x="{x}" y="{y}" width="{size}" height="{size}" fill="url(#portraitFallback)"/>
        <circle cx="{cx}" cy="{cy}" r="50" fill="none" stroke="#8B5CF6" stroke-width="1" opacity="0.28"/>
        <circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="#22D3EE" stroke-width="1.1" opacity="0.32"/>
        <line x1="{x}" y1="{cy}" x2="{x + size}" y2="{cy}" stroke="#22D3EE" stroke-width="0.9" opacity="0.16"/>
        <line x1="{cx}" y1="{y}" x2="{cx}" y2="{y + size}" stroke="#8B5CF6" stroke-width="0.9" opacity="0.16"/>
        <text x="{cx}" y="{cy + 14}" text-anchor="middle" class="monogram">KG</text>
        <rect x="{x}" y="{y - 24}" width="{size}" height="22" fill="url(#scanSweep)" opacity="0.48">
            <animate attributeName="y" values="{y - 24};{y + size + 4};{y - 24}" dur="4.8s" repeatCount="indefinite"/>
        </rect>
    </g>
    '''


def generate_svg() -> str:
    cx = 795
    cy = 180
    r = 68

    portrait_markup = build_portrait_markup(cx, cy, r)

    pills = [
        ("Java", 54, 72, "#22D3EE"),
        ("Spring Boot", 136, 118, "#00E7A4"),
        ("React", 264, 80, "#22D3EE"),
        ("Node.js", 354, 92, "#8B5CF6"),
        ("AI Apps", 456, 92, "#8B5CF6"),
        ("Security", 558, 98, "#2563EB"),
    ]
    pills_markup = "\n".join(
        f'''
    <rect x="{x}" y="220" width="{w}" height="32" rx="8" fill="#0A1529" stroke="{accent}" stroke-width="1.1" stroke-opacity="0.58"/>
    <text x="{x + w / 2:.1f}" y="241" text-anchor="middle" class="pill">{label}</text>'''
        for label, x, w, accent in pills
    )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kaustav Ghosh — Cyber Deck Developer Command Center"
>
    <defs>
        <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="52%" stop-color="#081224"/>
            <stop offset="100%" stop-color="#110E2D"/>
        </linearGradient>

        <!-- Holographic Cyan -> Ultraviolet -> Laser Blue Border Sweep -->
        <linearGradient id="holoBorder" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.35"/>
            <stop offset="48%" stop-color="#8B5CF6" stop-opacity="0.88"/>
            <stop offset="100%" stop-color="#22D3EE" stop-opacity="0.35"/>
            <animate attributeName="x1" values="-60%;100%;-60%" dur="11s" repeatCount="indefinite"/>
            <animate attributeName="x2" values="40%;200%;40%" dur="11s" repeatCount="indefinite"/>
        </linearGradient>

        <radialGradient id="cyanOrb">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.18"/>
            <stop offset="100%" stop-color="#22D3EE" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="violetOrb">
            <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.22"/>
            <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="portraitFallback" cx="50%" cy="40%" r="65%">
            <stop offset="0%" stop-color="#172042"/>
            <stop offset="100%" stop-color="#050B18"/>
        </radialGradient>

        <linearGradient id="scanSweep" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0"/>
            <stop offset="50%" stop-color="#22D3EE" stop-opacity="0.45"/>
            <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0"/>
        </linearGradient>

        <pattern id="cyberGrid" width="32" height="32" patternUnits="userSpaceOnUse">
            <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#22D3EE" stroke-width="0.55" opacity="0.065"/>
        </pattern>

        <clipPath id="portraitClip">
            <circle cx="{cx}" cy="{cy}" r="{r}"/>
        </clipPath>

        <clipPath id="typingClip">
            <rect x="68" y="274" height="28" width="0">
                <animate
                    attributeName="width"
                    dur="7.5s"
                    repeatCount="indefinite"
                    values="0;505;505;0"
                    keyTimes="0;0.52;0.90;1"
                />
            </rect>
        </clipPath>

        <style>
            .term-bar {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 12px;
                fill: #8CA9C7;
            }}
            .status {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 11.5px;
                font-weight: 700;
                fill: #00E7A4;
                letter-spacing: 0.9px;
            }}
            .eyebrow {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 12.5px;
                font-weight: 700;
                fill: #22D3EE;
                letter-spacing: 1.6px;
            }}
            .name {{
                font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Inter", sans-serif;
                font-size: 46px;
                font-weight: 800;
                fill: #F0F7FF;
                letter-spacing: 1px;
            }}
            .tagline {{
                font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Inter", sans-serif;
                font-size: 18px;
                font-weight: 500;
                fill: #B4C8E8;
            }}
            .pill {{
                font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
                font-size: 13.5px;
                font-weight: 600;
                fill: #E6F2FF;
            }}
            .typing {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 13.5px;
                font-weight: 600;
                fill: #00E7A4;
            }}
            .monogram {{
                font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
                font-size: 40px;
                font-weight: 800;
                fill: #22D3EE;
                letter-spacing: 3px;
            }}
            .hud-sub {{
                font-family: "Cascadia Code", "SFMono-Regular", Consolas, monospace;
                font-size: 11.5px;
                fill: #98A9C9;
                letter-spacing: 0.9px;
            }}
        </style>
    </defs>

    <!-- Outer Shell -->
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="20" fill="url(#bgGrad)" stroke="url(#holoBorder)" stroke-width="1.6"/>
    <rect x="2" y="2" width="{WIDTH - 4}" height="{HEIGHT - 4}" rx="19" fill="url(#cyberGrid)"/>

    <!-- Atmospheric Lighting Orbs -->
    <circle cx="210" cy="145" r="210" fill="url(#cyanOrb)"/>
    <circle cx="805" cy="185" r="220" fill="url(#violetOrb)"/>

    <!-- Holographic Corner Brackets -->
    <path d="M 18 38 L 18 18 L 38 18" fill="none" stroke="#22D3EE" stroke-width="1.8" opacity="0.7"/>
    <path d="M {WIDTH - 38} 18 L {WIDTH - 18} 18 L {WIDTH - 18} 38" fill="none" stroke="#8B5CF6" stroke-width="1.8" opacity="0.7"/>
    <path d="M 18 {HEIGHT - 38} L 18 {HEIGHT - 18} L 38 {HEIGHT - 18}" fill="none" stroke="#8B5CF6" stroke-width="1.8" opacity="0.7"/>
    <path d="M {WIDTH - 38} {HEIGHT - 18} L {WIDTH - 18} {HEIGHT - 18} L {WIDTH - 18} {HEIGHT - 38}" fill="none" stroke="#22D3EE" stroke-width="1.8" opacity="0.7"/>

    <!-- Terminal Window Header -->
    <rect x="34" y="22" width="{WIDTH - 68}" height="38" rx="10" fill="#070E1E" stroke="#1E2F54" stroke-width="1.1"/>
    <circle cx="56" cy="41" r="5" fill="#FF5F56" opacity="0.88"/>
    <circle cx="74" cy="41" r="5" fill="#FFBD2E" opacity="0.88"/>
    <circle cx="92" cy="41" r="5" fill="#00E7A4" opacity="0.88"/>
    <text x="114" y="45" class="term-bar">kaustav@cyber-deck:~$ ./boot_profile.sh --env=public</text>
    <circle cx="{WIDTH - 184}" cy="41" r="4" fill="#00E7A4">
        <animate attributeName="opacity" values="0.4;1;0.4" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="{WIDTH - 172}" y="45" class="status">DECK ONLINE</text>

    <!-- Left Column: Identity -->
    <text x="54" y="96" class="eyebrow">DEVELOPER COMMAND CENTER  ·  @Kaustav1409</text>
    <text x="54" y="148" class="name">KAUSTAV GHOSH</text>
    <text x="54" y="179" class="tagline">Full-Stack Developer  ·  Java &amp; Spring Boot  ·  AI  ·  Cybersecurity</text>
    <text x="54" y="203" class="hud-sub">B.Tech Computer Science &amp; Engineering</text>

    <!-- Focus Pills -->
    {pills_markup}

    <!-- Initialization Terminal Strip -->
    <rect x="54" y="272" width="602" height="40" rx="8" fill="#060D1B" stroke="#22365E" stroke-width="1.2"/>
    <text x="68" y="297" class="typing" clip-path="url(#typingClip)">&gt; Initializing Cyber Deck... Welcome, explorer.</text>
    <rect x="518" y="284" width="8" height="16" rx="1" fill="#22D3EE" opacity="0">
        <animate attributeName="opacity" values="0;0;1;0;1;0;1;0" keyTimes="0;0.52;0.54;0.64;0.74;0.84;0.92;1" dur="7.5s" repeatCount="indefinite"/>
    </rect>

    <!-- Right Column: Holographic Portrait HUD -->
    <circle cx="{cx}" cy="{cy}" r="{r + 18}" fill="none" stroke="#8B5CF6" stroke-width="1.2" stroke-dasharray="16 10" opacity="0.6">
        <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="28s" repeatCount="indefinite"/>
    </circle>
    <circle cx="{cx}" cy="{cy}" r="{r + 9}" fill="none" stroke="#22D3EE" stroke-width="1.3" stroke-dasharray="28 14" opacity="0.7">
        <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="20s" repeatCount="indefinite"/>
    </circle>
    <circle cx="{cx}" cy="{cy}" r="{r + 2}" fill="none" stroke="#22D3EE" stroke-width="1.8" opacity="0.88"/>
    {portrait_markup}
    <text x="{cx}" y="{cy + r + 38}" text-anchor="middle" class="hud-sub">ID // KAUSTAV GHOSH</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    mode = "real portrait embedded" if load_portrait_data_uri() else "KG monogram"
    print(f"Generated Cyber Deck hero ({mode}): {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
