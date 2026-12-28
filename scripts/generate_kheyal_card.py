"""
Generate a futuristic, premium Aurora Obsidian product showcase card for Kheyal.

All details verified directly from https://github.com/Kaustav1409/Kheyal:
  - Tagline: "Socho. Plan karo. Kar dikhao."
  - Supporting line: "Plan Smart. Move Forward."
  - Stack: Next.js 14, React 18, TypeScript, Express, PostgreSQL 18
  - Verified Phase A MVP features:
      * chrono-node day-first NLP task capture + parsed preview
      * Slack-based "Do This Next" ranking
      * 48h / 24h / 6h Web Push reminders
      * 63 Vitest + Supertest tests across 6 suites
  - Flutter mobile client honestly labeled "in development".

Output:
    assets/projects/kheyal.svg
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "kheyal.svg"

WIDTH = 960
HEIGHT = 304


def generate_svg() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Kheyal — Socho. Plan karo. Kar dikhao. Student workspace showcase"
>
    <defs>
        <clipPath id="outerClip">
            <rect x="0.8" y="0.8" width="{WIDTH - 1.6}" height="{HEIGHT - 1.6}" rx="16"/>
        </clipPath>

        <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#14131B"/>
            <stop offset="48%" stop-color="#0F0F14"/>
            <stop offset="100%" stop-color="#11191D"/>
        </linearGradient>

        <linearGradient id="specLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#F08A5D" stop-opacity="0"/>
            <stop offset="22%" stop-color="#F08A5D" stop-opacity="0.95"/>
            <stop offset="56%" stop-color="#4FD1C5" stop-opacity="0.95"/>
            <stop offset="100%" stop-color="#4FD1C5" stop-opacity="0"/>
        </linearGradient>

        <radialGradient id="stageTeal" cx="76%" cy="46%" r="36%">
            <stop offset="0%" stop-color="#4FD1C5" stop-opacity="0.22"/>
            <stop offset="55%" stop-color="#4FD1C5" stop-opacity="0.06"/>
            <stop offset="100%" stop-color="#0F0F14" stop-opacity="0"/>
        </radialGradient>

        <radialGradient id="stageCopper" cx="88%" cy="84%" r="30%">
            <stop offset="0%" stop-color="#F08A5D" stop-opacity="0.20"/>
            <stop offset="100%" stop-color="#0F0F14" stop-opacity="0"/>
        </radialGradient>

        <linearGradient id="titleGrad" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="100%" stop-color="#D6D2E0"/>
        </linearGradient>

        <linearGradient id="ctaGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#F08A5D"/>
            <stop offset="100%" stop-color="#FFB07C"/>
        </linearGradient>

        <linearGradient id="winBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#1E1C28" stop-opacity="0.96"/>
            <stop offset="100%" stop-color="#121218" stop-opacity="0.98"/>
        </linearGradient>

        <linearGradient id="winBorder" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#4FD1C5" stop-opacity="0.65"/>
            <stop offset="45%" stop-color="#342F44" stop-opacity="0.8"/>
            <stop offset="100%" stop-color="#F08A5D" stop-opacity="0.55"/>
        </linearGradient>

        <linearGradient id="barGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#F08A5D"/>
            <stop offset="55%" stop-color="#FFB07C"/>
            <stop offset="100%" stop-color="#4FD1C5"/>
        </linearGradient>

        <linearGradient id="sheenGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
            <stop offset="50%" stop-color="#4FD1C5" stop-opacity="0.09"/>
            <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
        </linearGradient>

        <pattern id="microGrid" width="28" height="28" patternUnits="userSpaceOnUse">
            <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#FFFFFF" stroke-width="0.4" stroke-opacity="0.035"/>
        </pattern>

        <style>
            .eyebrow {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 10px; font-weight: 700; fill: #4FD1C5; letter-spacing: 1.8px; }}
            .title {{ font-family: "Segoe UI", Inter, "Helvetica Neue", Arial, sans-serif; font-size: 46px; font-weight: 800; fill: url(#titleGrad); letter-spacing: -0.6px; }}
            .tagline {{ font-family: Georgia, "Times New Roman", serif; font-size: 15.5px; font-style: italic; font-weight: 700; fill: #FFB07C; letter-spacing: 0.2px; }}
            .desc {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 13.5px; fill: #B8B3C4; }}
            .chip {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 9.8px; font-weight: 700; fill: #D6D3E0; letter-spacing: 0.3px; }}
            .cta {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 11.5px; font-weight: 800; fill: #121118; letter-spacing: 0.9px; }}
            .status {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 10px; font-weight: 600; fill: #9D97AC; }}

            .ui-brand {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 11px; font-weight: 800; fill: #F6F3EE; letter-spacing: 1.8px; }}
            .ui-sub {{ font-family: Georgia, serif; font-size: 10px; font-style: italic; fill: #4FD1C5; }}
            .ui-kicker {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 8.5px; font-weight: 700; fill: #868096; letter-spacing: 1.4px; }}
            .ui-input {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 11px; font-weight: 600; fill: #F6F3EE; }}
            .ui-chip {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 8.5px; font-weight: 700; fill: #FFB07C; }}
            .ui-chip-teal {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 8.5px; font-weight: 700; fill: #4FD1C5; }}
            .ui-task {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 11px; font-weight: 700; fill: #F6F3EE; }}
            .ui-task-dim {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 10.5px; font-weight: 500; fill: #9D97AC; }}
            .ui-badge {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 8.5px; font-weight: 700; fill: #F6F3EE; letter-spacing: 0.7px; }}
            .ui-time {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 8.5px; font-weight: 700; fill: #D6D3E0; }}
        </style>
    </defs>

    <g clip-path="url(#outerClip)">
        <!-- Deep obsidian background + subtle architectural grid + atmospheric lighting -->
        <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bgGrad)"/>
        <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#microGrid)"/>
        <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#stageTeal)">
            <animate attributeName="opacity" values="0.72;1;0.72" dur="5.2s" repeatCount="indefinite"/>
        </rect>
        <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#stageCopper)">
            <animate attributeName="opacity" values="1;0.68;1" dur="6.4s" repeatCount="indefinite"/>
        </rect>

        <!-- Diagonal light beam behind product stage -->
        <polygon points="520,0 820,0 660,{HEIGHT} 400,{HEIGHT}" fill="#4FD1C5" opacity="0.028"/>

        <!-- Always-on subtle sweeping specular sheen -->
        <rect x="-260" y="0" width="220" height="{HEIGHT}" fill="url(#sheenGrad)" transform="skewX(-20)">
            <animate attributeName="x" from="-260" to="{WIDTH + 260}" dur="7s" repeatCount="indefinite"/>
        </rect>

        <!-- Specular top accent edge -->
        <rect x="0" y="0.8" width="{WIDTH}" height="2.4" fill="url(#specLine)"/>

        <!-- Crisp HUD corner brackets -->
        <g stroke="#4FD1C5" stroke-width="1.4" fill="none" opacity="0.55">
            <path d="M 16 28 L 16 16 L 28 16"/>
            <path d="M {WIDTH - 16} 28 L {WIDTH - 16} 16 L {WIDTH - 28} 16"/>
            <path d="M 16 {HEIGHT - 28} L 16 {HEIGHT - 16} L 28 {HEIGHT - 16}"/>
            <path d="M {WIDTH - 16} {HEIGHT - 28} L {WIDTH - 16} {HEIGHT - 16} L {WIDTH - 28} {HEIGHT - 16}"/>
        </g>

        <!-- LEFT: Editorial Project Identity -->
        <g transform="translate(42, 0)">
            <!-- Eyebrow pill -->
            <rect x="0" y="34" width="174" height="22" rx="11" fill="#172427" stroke="#4FD1C5" stroke-opacity="0.45" stroke-width="1"/>
            <circle cx="14" cy="45" r="3.5" fill="#4FD1C5">
                <animate attributeName="opacity" values="1;0.4;1" dur="2.6s" repeatCount="indefinite"/>
            </circle>
            <text x="26" y="48.5" class="eyebrow">FLAGSHIP  &#xB7;  01</text>

            <text x="0" y="106" class="title">Kheyal</text>
            <text x="2" y="133" class="tagline">&#x201C;Socho. Plan karo. Kar dikhao.&#x201D;</text>

            <text x="0" y="164" class="desc">A calm, intelligent student workspace that turns</text>
            <text x="0" y="184" class="desc">scattered deadlines into prioritized, timely action.</text>

            <!-- Stack chips -->
            <g transform="translate(0, 204)">
                <rect x="0" y="0" width="76" height="22" rx="5" fill="#1B1924" stroke="#342F44" stroke-width="1"/>
                <text x="38" y="14.5" text-anchor="middle" class="chip">Next.js 14</text>

                <rect x="83" y="0" width="66" height="22" rx="5" fill="#1B1924" stroke="#342F44" stroke-width="1"/>
                <text x="116" y="14.5" text-anchor="middle" class="chip">React 18</text>

                <rect x="156" y="0" width="78" height="22" rx="5" fill="#1B1924" stroke="#342F44" stroke-width="1"/>
                <text x="195" y="14.5" text-anchor="middle" class="chip">TypeScript</text>

                <rect x="241" y="0" width="62" height="22" rx="5" fill="#1B1924" stroke="#342F44" stroke-width="1"/>
                <text x="272" y="14.5" text-anchor="middle" class="chip">Express</text>

                <rect x="310" y="0" width="96" height="22" rx="5" fill="#1B1924" stroke="#342F44" stroke-width="1"/>
                <text x="358" y="14.5" text-anchor="middle" class="chip">PostgreSQL 18</text>
            </g>

            <!-- CTA + honest status -->
            <rect x="0" y="246" width="168" height="34" rx="8" fill="url(#ctaGrad)"/>
            <text x="84" y="267" text-anchor="middle" class="cta">VIEW REPOSITORY  &#x2197;</text>

            <circle cx="190" cy="263" r="3.6" fill="#F08A5D"/>
            <text x="200" y="266.5" class="status">Flutter mobile client &#xB7; in development</text>
        </g>

        <!-- RIGHT: Futuristic Floating Product UI Stage -->
        <g transform="translate(500, 26)">
            <!-- Ambient perspective glow disc under window -->
            <ellipse cx="215" cy="242" rx="185" ry="18" fill="#000000" opacity="0.55">
                <animate attributeName="rx" values="185;170;185" dur="5.2s" repeatCount="indefinite"/>
            </ellipse>
            <ellipse cx="215" cy="244" rx="150" ry="8" fill="#4FD1C5" opacity="0.16">
                <animate attributeName="opacity" values="0.14;0.28;0.14" dur="5.2s" repeatCount="indefinite"/>
            </ellipse>

            <!-- Floating animated app stack -->
            <g>
                <animateTransform attributeName="transform" type="translate" values="0 0; 0 -5; 0 0" dur="5.2s" repeatCount="indefinite"/>

            <!-- Back depth glass layer (layered elevation effect) -->
            <rect x="24" y="14" width="396" height="222" rx="14" fill="#13161E" stroke="#2D3840" stroke-width="1" opacity="0.65"/>

            <!-- Main floating app window -->
            <rect x="6" y="4" width="398" height="228" rx="14" fill="url(#winBg)" stroke="url(#winBorder)" stroke-width="1.3"/>

            <!-- Top chrome bar -->
            <rect x="6" y="4" width="398" height="32" rx="14" fill="#181722" opacity="0.9"/>
            <rect x="6" y="24" width="398" height="12" fill="#181722"/>
            <line x1="6" y1="36" x2="404" y2="36" stroke="#2D2A3C" stroke-width="1"/>
            <circle cx="24" cy="20" r="3.5" fill="#F08A5D" opacity="0.9"/>
            <circle cx="37" cy="20" r="3.5" fill="#FFB07C" opacity="0.7"/>
            <circle cx="50" cy="20" r="3.5" fill="#4FD1C5" opacity="0.85"/>
            <text x="68" y="23.5" class="ui-brand">KHEYAL</text>
            <text x="386" y="23.5" text-anchor="end" class="ui-sub">Plan Smart. Move Forward.</text>

            <!-- 1. Smart NLP Capture Module -->
            <g transform="translate(22, 48)">
                <text x="0" y="10" class="ui-kicker">NATURAL-LANGUAGE CAPTURE</text>
                <rect x="0" y="17" width="366" height="44" rx="8" fill="#101016" stroke="#312E40" stroke-width="1"/>
                <circle cx="15" cy="33" r="3" fill="#4FD1C5">
                    <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/>
                </circle>
                <text x="26" y="36" class="ui-input">OS Lab report due 22 Jan 6pm</text>
                <rect x="193" y="26" width="1.6" height="12" rx="0.8" fill="#4FD1C5">
                    <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
                </rect>
                <!-- Parsed metadata pills -->
                <rect x="26" y="43" width="90" height="13" rx="4" fill="#2A1E1B"/>
                <text x="71" y="52.5" text-anchor="middle" class="ui-chip">22 JAN  &#xB7;  18:00</text>
                <rect x="122" y="43" width="76" height="13" rx="4" fill="#16282A"/>
                <text x="160" y="52.5" text-anchor="middle" class="ui-chip-teal">AUTO-PARSED</text>
                <rect x="330" y="25" width="26" height="26" rx="6" fill="url(#ctaGrad)"/>
                <text x="343" y="42" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="800" fill="#121118">&#x2192;</text>
            </g>

            <!-- 2. "Do This Next" Priority Stack -->
            <g transform="translate(22, 118)">
                <text x="0" y="10" class="ui-kicker">DO THIS NEXT  &#xB7;  SLACK RANKING</text>
                <!-- Top priority active item -->
                <rect x="0" y="17" width="366" height="32" rx="7" fill="#182226" stroke="#4FD1C5" stroke-opacity="0.55" stroke-width="1"/>
                <rect x="0" y="23" width="3" height="20" rx="1.5" fill="#4FD1C5"/>
                <text x="14" y="36" class="ui-task">01   OS Lab Report</text>
                <rect x="298" y="25" width="56" height="16" rx="8" fill="#132C2D"/>
                <text x="326" y="35.5" text-anchor="middle" class="ui-chip-teal">TOP PICK</text>

                <!-- Secondary queued item -->
                <rect x="0" y="55" width="366" height="26" rx="6" fill="#14131B" stroke="#282536" stroke-width="1"/>
                <text x="14" y="71.5" class="ui-task-dim">02   DBMS Normalization Quiz</text>
                <text x="352" y="71.5" text-anchor="end" class="ui-kicker">NEXT</text>
            </g>

            <!-- 3. Web Push Reminder Timeline -->
            <g transform="translate(22, 206)">
                <line x1="6" y1="8" x2="210" y2="8" stroke="url(#barGrad)" stroke-width="2" stroke-linecap="round"/>
                <circle cx="6" cy="8" r="4" fill="#F08A5D"/>
                <circle cx="108" cy="8" r="4" fill="#FFB07C"/>
                <circle cx="210" cy="8" r="4" fill="#4FD1C5"/>
                <!-- Traveling reminder signal dot -->
                <circle cx="6" cy="8" r="5" fill="#FFFFFF" opacity="0.9">
                    <animate attributeName="cx" values="6;108;210;210" keyTimes="0;0.45;0.9;1" dur="3.8s" repeatCount="indefinite"/>
                    <animate attributeName="opacity" values="0;0.95;0.95;0" keyTimes="0;0.1;0.85;1" dur="3.8s" repeatCount="indefinite"/>
                    <animate attributeName="r" values="3.5;5;4;2" keyTimes="0;0.45;0.9;1" dur="3.8s" repeatCount="indefinite"/>
                </circle>
                <text x="20" y="11.5" class="ui-time">48h</text>
                <text x="122" y="11.5" class="ui-time">24h</text>
                <text x="224" y="11.5" class="ui-time">6h  PUSH</text>
            </g>

            <!-- Floating foreground verified pill -->
            <g transform="translate(284, 214)">
                <rect x="0" y="0" width="134" height="28" rx="14" fill="#171622" stroke="#F08A5D" stroke-opacity="0.7" stroke-width="1.2"/>
                <circle cx="16" cy="14" r="4" fill="#4FD1C5">
                    <animate attributeName="r" values="3.5;4.8;3.5" dur="2.4s" repeatCount="indefinite"/>
                    <animate attributeName="opacity" values="1;0.55;1" dur="2.4s" repeatCount="indefinite"/>
                </circle>
                <text x="27" y="17" class="ui-badge">63 TESTS PASSING</text>
            </g>
            </g>
        </g>
    </g>

    <!-- Crisp outer luminous frame -->
    <rect x="0.8" y="0.8" width="{WIDTH - 1.6}" height="{HEIGHT - 1.6}" rx="16" fill="none" stroke="#312E40" stroke-width="1.4"/>
</svg>
'''


def main() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(generate_svg(), encoding="utf-8")
    print(f"Generated futuristic Aurora Obsidian Kheyal showcase SVG: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
