"""
Generate the centerpiece editorial showcase SVG for Kheyal (ONLY featured project).

All capabilities and technologies are verified directly from:
    https://github.com/Kaustav1409/Kheyal

Mobile client (Flutter / Dart) is honestly labeled "IN DEVELOPMENT" because
only the Phase A web/API MVP is marked verified in the repository README.

Output:
    assets/projects/kheyal.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "kheyal.svg"

WIDTH = 960
HEIGHT = 420


def generate_svg() -> str:
    stack_pills = [
        ("Next.js 14", 44, 96, "#F1F5F9"),
        ("React 18", 148, 84, "#38BDF8"),
        ("TypeScript", 240, 96, "#60A5FA"),
        ("Node / Express", 344, 122, "#4ADE80"),
        ("PostgreSQL 18", 474, 122, "#818CF8"),
        ("Vitest", 44, 72, "#2DD4BF"),
        ("Supertest", 124, 92, "#94A3B8"),
        ("chrono-node", 224, 108, "#E7A18F"),
        ("Web Push", 340, 92, "#2DD4BF"),
        ("Flutter · WIP", 440, 114, "#F59E0B"),
    ]

    pills_markup = []
    for idx, (label, x, w, color) in enumerate(stack_pills):
        y = 304 if idx < 5 else 342
        pills_markup.append(
            f'''
    <rect x="{x}" y="{y}" width="{w}" height="28" rx="7" fill="#0B1626" stroke="{color}" stroke-width="0.9" stroke-opacity="0.52"/>
    <text x="{x + w / 2:.1f}" y="{y + 18}" text-anchor="middle" class="pill" fill="{color}">{label}</text>'''
        )

    features = [
        ("Natural language capture &amp; preview card", 44, 212),
        ("Slack-based “Do This Next” ranking", 44, 238),
        ("48h / 24h / 6h Web Push reminders", 44, 264),
        ("63 Vitest + Supertest tests (Phase A MVP)", 320, 212),
        ("HttpOnly crypto-hashed DB sessions", 320, 238),
        ("Quiet hours &amp; editable start-by buffer", 320, 264),
    ]
    feat_markup = "\n".join(
        f'''
    <circle cx="{x + 4}" cy="{y - 4}" r="2.6" fill="#E7A18F"/>
    <text x="{x + 15}" y="{y}" class="feat">{text}</text>'''
        for text, x, y in features
    )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kheyal — Featured Project Showcase"
>
    <defs>
        <!-- Distinct warm-paper-meets-midnight editorial backdrop -->
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#0A0B12"/>
            <stop offset="55%" stop-color="#111626"/>
            <stop offset="100%" stop-color="#1B1829"/>
        </linearGradient>

        <radialGradient id="peachAmbient" cx="22%" cy="30%" r="48%">
            <stop offset="0%" stop-color="#E7A18F" stop-opacity="0.16"/>
            <stop offset="100%" stop-color="#0A0B12" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="lavenderAmbient" cx="84%" cy="68%" r="46%">
            <stop offset="0%" stop-color="#8B80A8" stop-opacity="0.22"/>
            <stop offset="100%" stop-color="#0A0B12" stop-opacity="0"/>
        </radialGradient>

        <linearGradient id="topAccent" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#E7A18F" stop-opacity="0.85"/>
            <stop offset="55%" stop-color="#8B80A8" stop-opacity="0.8"/>
            <stop offset="100%" stop-color="#2DD4BF" stop-opacity="0.25"/>
        </linearGradient>

        <style>
            .eyebrow {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #E7A18F; letter-spacing: 1.8px; }}
            .status {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 700; fill: #2DD4BF; letter-spacing: 1px; }}
            .title {{ font-family: "Space Grotesk", "Sora", "Outfit", "Segoe UI", sans-serif; font-size: 56px; font-weight: 800; fill: #F8F5EF; letter-spacing: 1.5px; }}
            .tagline {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 18px; font-weight: 700; fill: #E7A18F; }}
            .subtag {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 14.5px; fill: #CBD5E1; }}
            .feat {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 13px; fill: #E2E8F0; font-weight: 500; }}
            .pill {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 600; }}
            .arch-hdr {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #94A3B8; letter-spacing: 1.4px; }}
            .arch-lbl {{ font-family: "Space Grotesk", "Segoe UI", sans-serif; font-size: 13px; font-weight: 700; fill: #F8F5EF; }}
            .arch-sub {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10px; fill: #94A3B8; }}
            .cta {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #0A0B12; letter-spacing: 0.9px; }}
        </style>
    </defs>

    <!-- Shell -->
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="22" fill="url(#bg)" stroke="#332E47" stroke-width="1.4"/>
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="22" fill="url(#peachAmbient)"/>
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="22" fill="url(#lavenderAmbient)"/>
    <line x1="42" y1="2" x2="{WIDTH - 42}" y2="2" stroke="url(#topAccent)" stroke-width="2.2"/>

    <!-- Top Strip -->
    <text x="44" y="42" class="eyebrow">03 / FEATURED PROJECT  ·  FLAGSHIP WORKSPACE</text>
    <rect x="760" y="24" width="156" height="24" rx="6" fill="#0E1C28" stroke="#2DD4BF" stroke-width="1" stroke-opacity="0.6"/>
    <text x="838" y="40" text-anchor="middle" class="status">PHASE A MVP · VERIFIED</text>
    <line x1="44" y1="58" x2="{WIDTH - 44}" y2="58" stroke="#2C2A40" stroke-width="1"/>

    <!-- Left Editorial Showcase -->
    <text x="44" y="120" class="title">KHEYAL</text>
    <text x="44" y="150" class="tagline">“Socho. Plan karo. Kar dikhao.”</text>
    <text x="44" y="176" class="subtag">Plan Smart. Move Forward.  ·  Student workspace for notes, tasks &amp; deadlines.</text>

    <!-- Verified Feature Highlights -->
    {feat_markup}

    <!-- Stack Pills -->
    {"".join(pills_markup)}

    <!-- CTA -->
    <text x="44" y="398" class="arch-sub">GITHUB.COM/KAUSTAV1409/KHEYAL  ·  MOBILE CLIENT (FLUTTER/DART) IN DEVELOPMENT</text>

    <!-- Right Architecture Diagram Panel -->
    <rect x="626" y="78" width="290" height="314" rx="16" fill="#0C0E18" fill-opacity="0.88" stroke="#312E4A" stroke-width="1.2"/>
    <text x="771" y="104" text-anchor="middle" class="arch-hdr">SYSTEM ARCHITECTURE</text>

    <!-- Client Node -->
    <rect x="652" y="122" width="238" height="48" rx="10" fill="#171B2E" stroke="#38BDF8" stroke-width="1.2"/>
    <text x="771" y="143" text-anchor="middle" class="arch-lbl">Next.js 14 + React 18 PWA</text>
    <text x="771" y="159" text-anchor="middle" class="arch-sub">App Router · Same-origin API proxy</text>

    <line x1="771" y1="170" x2="771" y2="188" stroke="#8B80A8" stroke-width="1.4" stroke-dasharray="3 3"/>

    <!-- API Node -->
    <rect x="652" y="188" width="238" height="48" rx="10" fill="#171B2E" stroke="#E7A18F" stroke-width="1.2"/>
    <text x="771" y="209" text-anchor="middle" class="arch-lbl">Express API + Zod + NLP</text>
    <text x="771" y="225" text-anchor="middle" class="arch-sub">chrono-node · HttpOnly Sessions</text>

    <line x1="715" y1="236" x2="715" y2="254" stroke="#818CF8" stroke-width="1.4" stroke-dasharray="3 3"/>
    <line x1="827" y1="236" x2="827" y2="254" stroke="#2DD4BF" stroke-width="1.4" stroke-dasharray="3 3"/>

    <!-- DB & Worker Nodes -->
    <rect x="652" y="254" width="114" height="52" rx="10" fill="#171B2E" stroke="#818CF8" stroke-width="1.2"/>
    <text x="709" y="276" text-anchor="middle" class="arch-lbl">PostgreSQL 18</text>
    <text x="709" y="292" text-anchor="middle" class="arch-sub">Migrations 001–005</text>

    <rect x="776" y="254" width="114" height="52" rx="10" fill="#171B2E" stroke="#2DD4BF" stroke-width="1.2"/>
    <text x="833" y="276" text-anchor="middle" class="arch-lbl">Push Worker</text>
    <text x="833" y="292" text-anchor="middle" class="arch-sub">node-cron · VAPID</text>

    <!-- Primary CTA Button -->
    <rect x="652" y="328" width="238" height="40" rx="10" fill="#E7A18F"/>
    <text x="771" y="352" text-anchor="middle" class="cta">EXPLORE KHEYAL REPO →</text>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated V2 Kheyal centerpiece showcase: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
