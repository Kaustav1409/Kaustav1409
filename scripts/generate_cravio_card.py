from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

OUTPUT_FILE = ROOT / "assets" / "projects" / "cravio.svg"


WIDTH = 720
HEIGHT = 430


def generate_svg() -> str:

    return f'''<svg
xmlns="http://www.w3.org/2000/svg"
width="{WIDTH}"
height="{HEIGHT}"
viewBox="0 0 {WIDTH} {HEIGHT}"
role="img"
aria-label="Cravio project card"
>

<defs>

    <!-- =================================================
         CRAVIO NIGHT BACKGROUND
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
            stop-color="#100b1c"
        />

        <stop
            offset="45%"
            stop-color="#171024"
        />

        <stop
            offset="100%"
            stop-color="#28120d"
        />

    </linearGradient>


    <!-- Purple glow -->

    <radialGradient
        id="purpleGlow"
    >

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


    <!-- Orange glow -->

    <radialGradient
        id="orangeGlow"
    >

        <stop
            offset="0%"
            stop-color="#ff8a3d"
            stop-opacity="0.25"
        />

        <stop
            offset="100%"
            stop-color="#ff8a3d"
            stop-opacity="0"
        />

    </radialGradient>


    <!-- Card border -->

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
            stop-color="#ff8a3d"
            stop-opacity="0.35"
        />

        <stop
            offset="100%"
            stop-color="#a855f7"
            stop-opacity="0.15"
        />

    </linearGradient>


    <!-- Glass overlay -->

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


    <!-- Glow -->

    <filter
        id="glow"
        x="-100%"
        y="-100%"
        width="300%"
        height="300%"
    >

        <feGaussianBlur
            stdDeviation="5"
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

            fill: #d7d0df;
        }}


        .brand {{
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 13px;

            font-style: italic;

            fill: #ffb47a;
        }}


        .stack {{
            font-family:
                "Cascadia Code",
                "SFMono-Regular",
                Consolas,
                monospace;

            font-size: 12px;

            fill: #f2e9f7;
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
     AMBIENT LIGHT
     ===================================================== -->

<circle
    cx="110"
    cy="60"
    r="180"
    fill="url(#purpleGlow)"
/>

<circle
    cx="650"
    cy="360"
    r="190"
    fill="url(#orangeGlow)"
/>


<!-- =====================================================
     HOSTEL WINDOW / NIGHT SCENE
     ===================================================== -->

<g opacity="0.38">

    <!-- Building -->

    <rect
        x="470"
        y="45"
        width="205"
        height="220"
        rx="8"
        fill="#09070f"
        stroke="#3b2852"
    />


    <!-- Windows -->

    <g fill="#ff9f5a">

        <rect
            x="490"
            y="70"
            width="28"
            height="35"
            rx="4"
            opacity="0.55"
        />

        <rect
            x="535"
            y="70"
            width="28"
            height="35"
            rx="4"
            opacity="0.22"
        />

        <rect
            x="580"
            y="70"
            width="28"
            height="35"
            rx="4"
            opacity="0.7"
        />

        <rect
            x="625"
            y="70"
            width="28"
            height="35"
            rx="4"
            opacity="0.28"
        />


        <rect
            x="490"
            y="125"
            width="28"
            height="35"
            rx="4"
            opacity="0.2"
        />

        <rect
            x="535"
            y="125"
            width="28"
            height="35"
            rx="4"
            opacity="0.65"
        />

        <rect
            x="580"
            y="125"
            width="28"
            height="35"
            rx="4"
            opacity="0.3"
        />

        <rect
            x="625"
            y="125"
            width="28"
            height="35"
            rx="4"
            opacity="0.75"
        />

    </g>

</g>


<!-- =====================================================
     FLOATING FOOD / DRINK VISUALS
     ===================================================== -->

<!-- Snack packet -->

<g
    transform="translate(530 225)"
    opacity="0.8"
    filter="url(#glow)"
>

    <rect
        x="0"
        y="0"
        width="55"
        height="72"
        rx="8"
        fill="#8b5cf6"
        stroke="#c084fc"
        stroke-width="2"
    />

    <path
        d="M8 12
           Q27 5 47 12
           L44 60
           Q27 68 11 60 Z"
        fill="#6d28d9"
    />

    <circle
        cx="27"
        cy="36"
        r="12"
        fill="#ff9f5a"
        opacity="0.9"
    />

    <text
        x="27"
        y="40"
        text-anchor="middle"
        font-size="8"
        font-family="sans-serif"
        font-weight="bold"
        fill="#ffffff"
    >
        C
    </text>

</g>


<!-- Drink -->

<g
    transform="translate(610 235)"
    opacity="0.75"
    filter="url(#glow)"
>

    <path
        d="M5 5
           L55 5
           L48 70
           Q30 78 12 70 Z"
        fill="#ff8a3d"
        stroke="#ffb47a"
        stroke-width="2"
    />

    <rect
        x="19"
        y="20"
        width="23"
        height="22"
        rx="4"
        fill="#32150d"
    />

    <path
        d="M30 5 L30 -18"
        stroke="#ffffff"
        stroke-width="3"
        opacity="0.6"
    />

</g>


<!-- =====================================================
     CONTENT OVERLAY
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
     EYEBROW
     ===================================================== -->

<text
    x="52"
    y="62"
    class="eyebrow"
>
PROJECT / 01
</text>


<!-- =====================================================
     TITLE
     ===================================================== -->

<text
    x="52"
    y="105"
    class="title"
>
CRAVIO
</text>


<!-- Accent line -->

<rect
    x="52"
    y="120"
    width="72"
    height="3"
    rx="2"
    fill="#ff8a3d"
    filter="url(#glow)"
>


    <animate
        attributeName="width"
        values="72;105;72"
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
Hostel-focused snack marketplace
</text>

<text
    x="52"
    y="185"
    class="description"
>
built around late-night student needs.
</text>


<!-- =====================================================
     BRAND LINE
     ===================================================== -->

<text
    x="52"
    y="220"
    class="brand"
>
“No More ‘Bhai, Kuch Khane Ko Hai?’”
</text>


<!-- =====================================================
     DIVIDER
     ===================================================== -->

<line
    x1="52"
    y1="242"
    x2="405"
    y2="242"
    stroke="#ffffff"
    stroke-opacity="0.1"
/>


<!-- =====================================================
     TECH STACK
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
React  ·  Node.js  ·  MongoDB
</text>


<!-- =====================================================
     PRODUCT FOCUS
     ===================================================== -->

<text
    x="52"
    y="328"
    class="eyebrow"
>
PRODUCT
</text>


<text
    x="52"
    y="351"
    class="stack"
>
Marketplace  ·  Delivery  ·  Student Community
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
    fill-opacity="0.35"
    stroke="#a855f7"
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
     SMALL STATUS
     ===================================================== -->

<circle
    cx="678"
    cy="385"
    r="4"
    fill="#ff8a3d"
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
NIGHT MODE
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
        f"Generated Cravio card: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()