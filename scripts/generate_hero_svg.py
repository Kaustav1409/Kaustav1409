from __future__ import annotations

from pathlib import Path


# =========================================================
# PATHS
# =========================================================

ROOT = Path(__file__).resolve().parent.parent

OUTPUT_FILE = ROOT / "assets" / "hero.svg"


# =========================================================
# SVG CONFIG
# =========================================================

WIDTH = 1100
HEIGHT = 420

BG = "#070b10"
PANEL = "#0b1118"

TEXT = "#f0f6fc"
MUTED = "#8b949e"

GREEN = "#39ff88"
GREEN_DARK = "#00a878"

BORDER = "#1b332b"


# =========================================================
# SVG
# =========================================================

def generate_svg() -> str:

    return f'''<svg
xmlns="http://www.w3.org/2000/svg"
width="{WIDTH}"
height="{HEIGHT}"
viewBox="0 0 {WIDTH} {HEIGHT}"
role="img"
aria-label="Kaustav Ghosh developer profile"
>

<defs>

    <!-- Background -->

    <linearGradient
        id="bg"
        x1="0%"
        y1="0%"
        x2="100%"
        y2="100%"
    >

        <stop
            offset="0%"
            stop-color="#05080d"
        />

        <stop
            offset="55%"
            stop-color="#0a1017"
        />

        <stop
            offset="100%"
            stop-color="#071710"
        />

    </linearGradient>


    <!-- Neon -->

    <linearGradient
        id="neon"
        x1="0%"
        y1="0%"
        x2="100%"
        y2="0%"
    >

        <stop
            offset="0%"
            stop-color="#00a878"
        />

        <stop
            offset="50%"
            stop-color="#39ff88"
        />

        <stop
            offset="100%"
            stop-color="#9affc7"
        />

    </linearGradient>


    <!-- Glow -->

    <filter
        id="glow"
        x="-100%"
        y="-100%"
        width="300%"
        height="300%"
    >

        <feGaussianBlur
            stdDeviation="4"
            result="blur"
        />

        <feMerge>

            <feMergeNode
                in="blur"
            />

            <feMergeNode
                in="SourceGraphic"
            />

        </feMerge>

    </filter>


    <!-- Strong glow -->

    <filter
        id="strongGlow"
        x="-100%"
        y="-100%"
        width="300%"
        height="300%"
    >

        <feGaussianBlur
            stdDeviation="8"
            result="blur"
        />

        <feMerge>

            <feMergeNode
                in="blur"
            />

            <feMergeNode
                in="SourceGraphic"
            />

        </feMerge>

    </filter>


    <!-- Typography -->

    <style>

        .name {{
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 48px;

            font-weight: 800;

            fill: #f0f6fc;
        }}


        .role {{
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 19px;

            font-weight: 600;

            fill: #39ff88;

            letter-spacing: 2px;
        }}


        .terminal {{
            font-family:
                "Cascadia Code",
                "SFMono-Regular",
                Consolas,
                monospace;

            font-size: 16px;

            fill: #8b949e;
        }}


        .terminal-green {{
            font-family:
                "Cascadia Code",
                "SFMono-Regular",
                Consolas,
                monospace;

            font-size: 16px;

            fill: #39ff88;
        }}


        .small {{
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 13px;

            fill: #6e7681;
        }}


        .status {{
            font-family:
                "Cascadia Code",
                "SFMono-Regular",
                Consolas,
                monospace;

            font-size: 13px;

            font-weight: 600;

            fill: #39ff88;
        }}

    </style>

</defs>


<!-- =====================================================
     MAIN CARD
     ===================================================== -->

<rect
    x="1"
    y="1"
    width="{WIDTH - 2}"
    height="{HEIGHT - 2}"
    rx="24"
    fill="url(#bg)"
    stroke="{BORDER}"
    stroke-width="2"
/>


<!-- =====================================================
     AMBIENT GLOW
     ===================================================== -->

<circle
    cx="930"
    cy="80"
    r="90"
    fill="#39ff88"
    opacity="0.035"
    filter="url(#strongGlow)"
/>

<circle
    cx="140"
    cy="350"
    r="100"
    fill="#00a878"
    opacity="0.025"
    filter="url(#strongGlow)"
/>


<!-- =====================================================
     TOP TERMINAL BAR
     ===================================================== -->

<rect
    x="30"
    y="25"
    width="{WIDTH - 60}"
    height="42"
    rx="10"
    fill="#0d141c"
    stroke="#17221f"
/>


<!-- Window buttons -->

<circle
    cx="50"
    cy="46"
    r="5"
    fill="#39ff88"
    opacity="0.9"
/>

<circle
    cx="68"
    cy="46"
    r="5"
    fill="#39ff88"
    opacity="0.35"
/>

<circle
    cx="86"
    cy="46"
    r="5"
    fill="#39ff88"
    opacity="0.18"
/>


<text
    x="110"
    y="51"
    class="small"
>
kaustav@github ~
</text>


<!-- System status -->

<circle
    cx="{WIDTH - 180}"
    cy="46"
    r="4"
    fill="#39ff88"
    filter="url(#glow)"
>

    <animate
        attributeName="opacity"
        values="0.3;1;0.3"
        dur="2s"
        repeatCount="indefinite"
    />

</circle>


<text
    x="{WIDTH - 165}"
    y="51"
    class="status"
>
SYSTEM ONLINE
</text>


<!-- =====================================================
     MAIN CONTENT
     ===================================================== -->

<text
    x="55"
    y="135"
    class="terminal"
>
&gt; whoami
</text>


<text
    x="55"
    y="185"
    class="name"
>
KAUSTAV GHOSH
</text>


<text
    x="57"
    y="220"
    class="role"
>
FULL-STACK DEVELOPER  •  JAVA  •  AI
</text>


<!-- =====================================================
     TERMINAL DESCRIPTION
     ===================================================== -->

<text
    x="55"
    y="270"
    class="terminal"
>
&gt; ./build_something_great.sh
</text>

<text
    x="55"
    y="302"
    class="terminal-green"
>
&gt; Turning ideas into real products<tspan fill="#39ff88">▌
    <animate
        attributeName="opacity"
        values="1;0;1"
        dur="0.9s"
        repeatCount="indefinite"
    />
</tspan>
</text>

<!-- =====================================================
     TECH TAGS
     ===================================================== -->

<rect
    x="55"
    y="335"
    width="92"
    height="32"
    rx="8"
    fill="#0d1915"
    stroke="#214c39"
/>

<text
    x="101"
    y="356"
    text-anchor="middle"
    class="status"
>
JAVA
</text>


<rect
    x="158"
    y="335"
    width="125"
    height="32"
    rx="8"
    fill="#0d1915"
    stroke="#214c39"
/>

<text
    x="220"
    y="356"
    text-anchor="middle"
    class="status"
>
SPRING BOOT
</text>


<rect
    x="294"
    y="335"
    width="82"
    height="32"
    rx="8"
    fill="#0d1915"
    stroke="#214c39"
/>

<text
    x="335"
    y="356"
    text-anchor="middle"
    class="status"
>
REACT
</text>


<rect
    x="387"
    y="335"
    width="68"
    height="32"
    rx="8"
    fill="#0d1915"
    stroke="#214c39"
/>

<text
    x="421"
    y="356"
    text-anchor="middle"
    class="status"
>
AI
</text>


<!-- =====================================================
     RIGHT SIDE CODE DECORATION
     ===================================================== -->

<text
    x="720"
    y="135"
    class="terminal"
    opacity="0.5"
>
01
</text>

<text
    x="750"
    y="135"
    class="terminal-green"
>
const
</text>

<text
    x="810"
    y="135"
    class="terminal"
>
developer
</text>


<text
    x="720"
    y="170"
    class="terminal"
    opacity="0.5"
>
02
</text>

<text
    x="750"
    y="170"
    class="terminal-green"
>
while
</text>

<text
    x="810"
    y="170"
    class="terminal"
>
(learning)
</text>


<text
    x="720"
    y="205"
    class="terminal"
    opacity="0.5"
>
03
</text>

<text
    x="750"
    y="205"
    class="terminal-green"
>
build
</text>

<text
    x="810"
    y="205"
    class="terminal"
>
();
</text>


<text
    x="720"
    y="240"
    class="terminal"
    opacity="0.5"
>
04
</text>

<text
    x="750"
    y="240"
    class="terminal-green"
>
ship
</text>

<text
    x="810"
    y="240"
    class="terminal"
>
();
</text>


<text
    x="720"
    y="275"
    class="terminal"
    opacity="0.5"
>
05
</text>

<text
    x="750"
    y="275"
    class="terminal-green"
>
repeat
</text>

<text
    x="810"
    y="275"
    class="terminal"
>
();
</text>


<!-- =====================================================
     DECORATIVE GRAPH
     ===================================================== -->

<path
    d="M700 325
       L730 305
       L760 320
       L790 290
       L820 310
       L850 270
       L880 285
       L910 245
       L940 260"
    fill="none"
    stroke="url(#neon)"
    stroke-width="2"
    opacity="0.7"
    filter="url(#glow)"
>

    <animate
        attributeName="stroke-dashoffset"
        from="200"
        to="0"
        dur="3s"
        repeatCount="indefinite"
    />

</path>


<!-- =====================================================
     FOOTER
     ===================================================== -->

<text
    x="{WIDTH - 55}"
    y="370"
    text-anchor="end"
    class="small"
>
Code • Create • Elevate
</text>


</svg>
'''


# =========================================================
# SAVE
# =========================================================

def main() -> None:

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    svg = generate_svg()

    OUTPUT_FILE.write_text(
        svg,
        encoding="utf-8",
    )

    print(
        f"Generated hero: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()