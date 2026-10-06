from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "assets" / "projects" / "hirenest.svg"

WIDTH = 720
HEIGHT = 430


def generate_svg() -> str:

    return f'''<svg
xmlns="http://www.w3.org/2000/svg"
width="{WIDTH}"
height="{HEIGHT}"
viewBox="0 0 {WIDTH} {HEIGHT}"
role="img"
aria-label="HireNest project card"
>

<defs>

    <!-- =================================================
         HIRENEST BACKGROUND
         ================================================= -->

    <linearGradient
        id="background"
        x1="0%"
        y1="0%"
        x2="100%"
        y2="100%"
    >
        <stop offset="0%" stop-color="#07101f"/>
        <stop offset="48%" stop-color="#0b1428"/>
        <stop offset="100%" stop-color="#071c27"/>
    </linearGradient>


    <!-- Blue ambient glow -->

    <radialGradient id="blueGlow">

        <stop
            offset="0%"
            stop-color="#22d3ee"
            stop-opacity="0.25"
        />

        <stop
            offset="100%"
            stop-color="#22d3ee"
            stop-opacity="0"
        />

    </radialGradient>


    <!-- Indigo ambient glow -->

    <radialGradient id="indigoGlow">

        <stop
            offset="0%"
            stop-color="#6366f1"
            stop-opacity="0.24"
        />

        <stop
            offset="100%"
            stop-color="#6366f1"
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
            stop-color="#6366f1"
            stop-opacity="0.75"
        />

        <stop
            offset="50%"
            stop-color="#22d3ee"
            stop-opacity="0.5"
        />

        <stop
            offset="100%"
            stop-color="#6366f1"
            stop-opacity="0.18"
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
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
        </feMerge>

    </filter>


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
            fill: #67e8f9;
            letter-spacing: 2px;
        }}


        .description {{
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 16px;
            fill: #d4dce8;
        }}


        .brand {{
            font-family:
                -apple-system,
                BlinkMacSystemFont,
                "Segoe UI",
                sans-serif;

            font-size: 13px;
            font-style: italic;
            fill: #93c5fd;
        }}


        .stack {{
            font-family:
                "Cascadia Code",
                "SFMono-Regular",
                Consolas,
                monospace;

            font-size: 12px;
            fill: #e0f2fe;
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
    cx="105"
    cy="75"
    r="190"
    fill="url(#indigoGlow)"
/>

<circle
    cx="635"
    cy="330"
    r="190"
    fill="url(#blueGlow)"
/>


<!-- =====================================================
     NETWORK BACKGROUND
     ===================================================== -->

<g
    opacity="0.32"
    stroke="#22d3ee"
    stroke-width="1"
>

    <line x1="485" y1="80" x2="555" y2="125"/>
    <line x1="555" y1="125" x2="640" y2="92"/>
    <line x1="555" y1="125" x2="600" y2="190"/>
    <line x1="600" y1="190" x2="665" y2="160"/>
    <line x1="600" y1="190" x2="535" y2="225"/>
    <line x1="535" y1="225" x2="625" y2="255"/>
    <line x1="625" y1="255" x2="680" y2="215"/>

</g>


<!-- Network nodes -->

<g fill="#22d3ee" filter="url(#glow)">

    <circle cx="485" cy="80" r="4">
        <animate
            attributeName="opacity"
            values="0.25;1;0.25"
            dur="2.3s"
            repeatCount="indefinite"
        />
    </circle>

    <circle cx="555" cy="125" r="6">
        <animate
            attributeName="opacity"
            values="0.35;1;0.35"
            dur="2.8s"
            repeatCount="indefinite"
        />
    </circle>

    <circle cx="640" cy="92" r="4"/>

    <circle cx="600" cy="190" r="7">
        <animate
            attributeName="r"
            values="5;8;5"
            dur="2s"
            repeatCount="indefinite"
        />
    </circle>

    <circle cx="665" cy="160" r="4"/>

    <circle cx="535" cy="225" r="5"/>

    <circle cx="625" cy="255" r="5"/>

    <circle cx="680" cy="215" r="4"/>

</g>


<!-- =====================================================
     PROFILE / MATCH VISUAL
     ===================================================== -->

<g opacity="0.8">

    <!-- Candidate -->

    <rect
        x="475"
        y="278"
        width="92"
        height="68"
        rx="10"
        fill="#0c1728"
        stroke="#334d70"
    />

    <circle
        cx="495"
        cy="300"
        r="9"
        fill="#6366f1"
    />

    <rect
        x="512"
        y="293"
        width="38"
        height="5"
        rx="2"
        fill="#64748b"
    />

    <rect
        x="512"
        y="304"
        width="27"
        height="4"
        rx="2"
        fill="#334155"
    />

    <rect
        x="490"
        y="322"
        width="58"
        height="5"
        rx="2"
        fill="#1e3a5f"
    />


    <!-- Match score -->

    <circle
        cx="610"
        cy="312"
        r="31"
        fill="#071827"
        stroke="#22d3ee"
        stroke-width="2"
        filter="url(#glow)"
    />

    <text
        x="610"
        y="309"
        text-anchor="middle"
        font-family="sans-serif"
        font-size="16"
        font-weight="700"
        fill="#67e8f9"
    >
        92%
    </text>

    <text
        x="610"
        y="325"
        text-anchor="middle"
        font-family="sans-serif"
        font-size="8"
        fill="#64748b"
    >
        MATCH
    </text>


    <!-- Recruiter -->

    <rect
        x="650"
        y="278"
        width="42"
        height="68"
        rx="10"
        fill="#0c1728"
        stroke="#334d70"
    />

    <circle
        cx="671"
        cy="300"
        r="9"
        fill="#22d3ee"
    />

    <rect
        x="661"
        y="322"
        width="20"
        height="5"
        rx="2"
        fill="#1e3a5f"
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
PROJECT / 02
</text>


<text
    x="52"
    y="105"
    class="title"
>
HIRENEST
</text>


<!-- Accent -->

<rect
    x="52"
    y="120"
    width="92"
    height="3"
    rx="2"
    fill="#22d3ee"
    filter="url(#glow)"
>

    <animate
        attributeName="width"
        values="92;125;92"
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
Intelligent recruitment platform
</text>

<text
    x="52"
    y="185"
    class="description"
>
connecting talent with opportunity.
</text>


<!-- Brand line -->

<text
    x="52"
    y="220"
    class="brand"
>
“Match skills. Discover opportunity.”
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
Java  ·  Spring Boot  ·  MySQL
</text>


<!-- =====================================================
     FEATURES
     ===================================================== -->

<text
    x="52"
    y="328"
    class="eyebrow"
>
FEATURES
</text>

<text
    x="52"
    y="351"
    class="stack"
>
JWT  ·  Matching  ·  Assessments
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
    fill="#2563eb"
    fill-opacity="0.35"
    stroke="#22d3ee"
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
    fill="#22d3ee"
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
MATCHING ENGINE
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
        f"Generated HireNest card: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()