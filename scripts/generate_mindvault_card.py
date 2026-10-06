from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "mindvault.svg"

WIDTH = 720
HEIGHT = 430


def generate_svg() -> str:

    return f'''<svg
xmlns="http://www.w3.org/2000/svg"
width="{WIDTH}"
height="{HEIGHT}"
viewBox="0 0 {WIDTH} {HEIGHT}"
role="img"
aria-label="MindVault AI project card"
>

<defs>

    <!-- =================================================
         MINDVAULT BACKGROUND
         ================================================= -->

    <linearGradient
        id="background"
        x1="0%"
        y1="0%"
        x2="100%"
        y2="100%"
    >

        <stop
            offset="0%"
            stop-color="#0b0718"
        />

        <stop
            offset="48%"
            stop-color="#120b24"
        />

        <stop
            offset="100%"
            stop-color="#071c1b"
        />

    </linearGradient>


    <!-- Violet glow -->

    <radialGradient id="violetGlow">

        <stop
            offset="0%"
            stop-color="#a855f7"
            stop-opacity="0.28"
        />

        <stop
            offset="100%"
            stop-color="#a855f7"
            stop-opacity="0"
        />

    </radialGradient>


    <!-- Green AI glow -->

    <radialGradient id="greenGlow">

        <stop
            offset="0%"
            stop-color="#39ff88"
            stop-opacity="0.22"
        />

        <stop
            offset="100%"
            stop-color="#39ff88"
            stop-opacity="0"
        />

    </radialGradient>


    <!-- Border -->

    <linearGradient
        id="border"
        x1="0%"
        y1="0%"
        x2="100%"
        y2="100%"
    >

        <stop
            offset="0%"
            stop-color="#a855f7"
            stop-opacity="0.7"
        />

        <stop
            offset="50%"
            stop-color="#39ff88"
            stop-opacity="0.45"
        />

        <stop
            offset="100%"
            stop-color="#a855f7"
            stop-opacity="0.15"
        />

    </linearGradient>


    <!-- Glass -->

    <linearGradient
        id="glass"
        x1="0%"
        y1="0%"
        x2="100%"
        y2="100%"
    >

        <stop
            offset="0%"
            stop-color="#ffffff"
            stop-opacity="0.07"
        />

        <stop
            offset="100%"
            stop-color="#ffffff"
            stop-opacity="0.015"
        />

    </linearGradient>


    <!-- Neon glow -->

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

            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>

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

            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>

        </feMerge>

    </filter>


    <!-- Typography -->

    <style>

        .title {{
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 30px;
            font-weight: 800;
            fill: #ffffff;
        }}


        .eyebrow {{
            font-family:
                "Cascadia Code",
                "SFMono-Regular",
                Consolas,
                monospace;

            font-size: 12px;
            fill: #c084fc;
            letter-spacing: 2px;
        }}


        .description {{
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 16px;
            fill: #ddd5e8;
        }}


        .brand {{
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 13px;
            font-style: italic;
            fill: #8affc1;
        }}


        .stack {{
            font-family:
                "Cascadia Code",
                "SFMono-Regular",
                Consolas,
                monospace;

            font-size: 12px;
            fill: #e7e2ee;
        }}


        .cta {{
            font-family:
                "Cascadia Code",
                "SFMono-Regular",
                Consolas,
                monospace;

            font-size: 12px;
            font-weight: 700;
            fill: #ffffff;
            letter-spacing: 1px;
        }}

    </style>

</defs>


<!-- =====================================================
     CARD
     ===================================================== -->

<rect
    x="2"
    y="2"
    width="{WIDTH - 4}"
    height="{HEIGHT - 4}"
    rx="24"
    fill="url(#background)"
    stroke="url(#border)"
    stroke-width="2"
/>


<!-- =====================================================
     AMBIENT GLOWS
     ===================================================== -->

<circle
    cx="110"
    cy="65"
    r="190"
    fill="url(#violetGlow)"
/>

<circle
    cx="640"
    cy="330"
    r="190"
    fill="url(#greenGlow)"
/>


<!-- =====================================================
     KNOWLEDGE GRAPH
     ===================================================== -->

<g
    opacity="0.42"
    stroke="#8b5cf6"
    stroke-width="1.2"
>

    <line x1="475" y1="92" x2="545" y2="135"/>
    <line x1="545" y1="135" x2="625" y2="92"/>
    <line x1="545" y1="135" x2="595" y2="195"/>
    <line x1="625" y1="92" x2="665" y2="155"/>
    <line x1="595" y1="195" x2="665" y2="155"/>
    <line x1="595" y1="195" x2="530" y2="240"/>
    <line x1="530" y1="240" x2="620" y2="270"/>
    <line x1="620" y1="270" x2="680" y2="225"/>
    <line x1="665" y1="155" x2="680" y2="225"/>

</g>


<!-- Secondary green connections -->

<g
    opacity="0.25"
    stroke="#39ff88"
    stroke-width="1"
>

    <line x1="475" y1="92" x2="530" y2="240"/>
    <line x1="625" y1="92" x2="620" y2="270"/>

</g>


<!-- =====================================================
     KNOWLEDGE NODES
     ===================================================== -->

<g filter="url(#glow)">

    <circle
        cx="475"
        cy="92"
        r="4"
        fill="#a855f7"
    />

    <circle
        cx="545"
        cy="135"
        r="6"
        fill="#c084fc"
    >
        <animate
            attributeName="r"
            values="5;8;5"
            dur="2.4s"
            repeatCount="indefinite"
        />
    </circle>

    <circle
        cx="625"
        cy="92"
        r="4"
        fill="#39ff88"
    />

    <circle
        cx="595"
        cy="195"
        r="7"
        fill="#39ff88"
    >
        <animate
            attributeName="opacity"
            values="0.35;1;0.35"
            dur="2s"
            repeatCount="indefinite"
        />
    </circle>

    <circle
        cx="665"
        cy="155"
        r="5"
        fill="#a855f7"
    />

    <circle
        cx="530"
        cy="240"
        r="5"
        fill="#c084fc"
    />

    <circle
        cx="620"
        cy="270"
        r="5"
        fill="#39ff88"
    />

    <circle
        cx="680"
        cy="225"
        r="4"
        fill="#a855f7"
    />

</g>


<!-- =====================================================
     CENTRAL AI CORE
     ===================================================== -->

<circle
    cx="595"
    cy="195"
    r="27"
    fill="#100b24"
    stroke="#39ff88"
    stroke-width="2"
    filter="url(#strongGlow)"
>

    <animate
        attributeName="r"
        values="25;29;25"
        dur="2.8s"
        repeatCount="indefinite"
    />

</circle>


<circle
    cx="595"
    cy="195"
    r="10"
    fill="#39ff88"
    opacity="0.8"
    filter="url(#glow)"
>

    <animate
        attributeName="opacity"
        values="0.35;1;0.35"
        dur="1.6s"
        repeatCount="indefinite"
    />

</circle>


<text
    x="595"
    y="199"
    text-anchor="middle"
    font-family="sans-serif"
    font-size="8"
    font-weight="700"
    fill="#07120d"
>
AI
</text>


<!-- =====================================================
     FLOATING KNOWLEDGE CARDS
     ===================================================== -->

<g opacity="0.75">

    <rect
        x="465"
        y="285"
        width="82"
        height="45"
        rx="8"
        fill="#0d0b1c"
        stroke="#39245c"
    />

    <text
        x="478"
        y="304"
        font-family="monospace"
        font-size="8"
        fill="#c084fc"
    >
        NOTE
    </text>

    <rect
        x="478"
        y="312"
        width="48"
        height="4"
        rx="2"
        fill="#34254d"
    />

    <rect
        x="478"
        y="320"
        width="34"
        height="4"
        rx="2"
        fill="#241a37"
    />


    <rect
        x="565"
        y="300"
        width="105"
        height="45"
        rx="8"
        fill="#0a1514"
        stroke="#214c39"
    />

    <text
        x="578"
        y="319"
        font-family="monospace"
        font-size="8"
        fill="#39ff88"
    >
        INSIGHT
    </text>

    <rect
        x="578"
        y="327"
        width="67"
        height="4"
        rx="2"
        fill="#17382b"
    />

</g>


<!-- =====================================================
     CONTENT GLASS PANEL
     ===================================================== -->

<rect
    x="24"
    y="24"
    width="430"
    height="382"
    rx="20"
    fill="url(#glass)"
    stroke="#ffffff"
    stroke-opacity="0.06"
/>


<!-- =====================================================
     HEADER
     ===================================================== -->

<text
    x="52"
    y="62"
    class="eyebrow"
>
PROJECT / 03
</text>


<text
    x="52"
    y="105"
    class="title"
>
MINDVAULT AI
</text>


<!-- Accent -->

<rect
    x="52"
    y="120"
    width="125"
    height="3"
    rx="2"
    fill="#39ff88"
    filter="url(#glow)"
>

    <animate
        attributeName="width"
        values="125;155;125"
        dur="3s"
        repeatCount="indefinite"
    />

</rect>


<!-- =====================================================
     DESCRIPTION
     ===================================================== -->

<text
    x="52"
    y="160"
    class="description"
>
AI-powered knowledge and note
</text>

<text
    x="52"
    y="185"
    class="description"
>
management platform.
</text>


<!-- Brand line -->

<text
    x="52"
    y="220"
    class="brand"
>
“Capture. Connect. Understand.”
</text>


<!-- Divider -->

<line
    x1="52"
    y1="242"
    x2="405"
    y2="242"
    stroke="#ffffff"
    stroke-opacity="0.1"
/>


<!-- =====================================================
     STACK
     ===================================================== -->

<text
    x="52"
    y="270"
    class="eyebrow"
>
STACK
</text>

<text
    x="52"
    y="294"
    class="stack"
>
Node.js  ·  Express  ·  SQLite
</text>


<!-- =====================================================
     FEATURES
     ===================================================== -->

<text
    x="52"
    y="328"
    class="eyebrow"
>
FOCUS
</text>

<text
    x="52"
    y="351"
    class="stack"
>
AI  ·  Knowledge  ·  Notes
</text>


<!-- =====================================================
     CTA
     ===================================================== -->

<rect
    x="52"
    y="370"
    width="160"
    height="26"
    rx="7"
    fill="#7c3aed"
    fill-opacity="0.32"
    stroke="#39ff88"
    stroke-opacity="0.7"
/>


<text
    x="132"
    y="388"
    text-anchor="middle"
    class="cta"
>
VIEW PROJECT  →
</text>


<!-- =====================================================
     STATUS
     ===================================================== -->

<circle
    cx="678"
    cy="385"
    r="4"
    fill="#39ff88"
    filter="url(#glow)"
>

    <animate
        attributeName="opacity"
        values="0.3;1;0.3"
        dur="1.8s"
        repeatCount="indefinite"
    />

</circle>


<text
    x="665"
    y="390"
    text-anchor="end"
    class="eyebrow"
>
KNOWLEDGE CORE
</text>


</svg>
'''


def main() -> None:

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    OUTPUT_FILE.write_text(
        generate_svg(),
        encoding="utf-8",
    )

    print(
        f"Generated MindVault card: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()