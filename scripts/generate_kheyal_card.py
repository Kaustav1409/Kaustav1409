"""
Generate high-visibility sapphire-cobalt & mint-teal 3D Kheyal Showcase SVG.

Features vibrant #1D6BFF -> #2CE0B8 duotone CTA button (matching user theme
reference), crisp pure-white bold multi-font hierarchy, and hovering holographic
product artifact above the real 3D hexagonal pedestal.

Output:
    assets/projects/kheyal.svg
"""

from __future__ import annotations

import base64
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
RENDER_FILE = ROOT / "assets" / "renders" / "kheyal_stage.jpg"
OUTPUT_DIR = ROOT / "assets" / "projects"

WIDTH = 960
HEIGHT = 480


@dataclass(frozen=True)
class ProjectSpec:
    slug: str
    index_label: str
    title: str
    tagline: str
    description: str
    highlights: tuple[str, ...]
    stack: str
    repo_label: str
    status_note: str | None = None


PROJECTS: tuple[ProjectSpec, ...] = (
    ProjectSpec(
        slug="kheyal",
        index_label="FLAGSHIP PROJECT  //  01",
        title="KHEYAL",
        tagline="“Socho. Plan karo. Kar dikhao.”",
        description="A calm, intelligent student workspace for turning deadlines into actionable priorities.",
        highlights=(
            "Natural-language task capture",
            "Priority-driven task surfacing",
            "Smart deadline planning",
            "Full-stack web &amp; PostgreSQL core",
        ),
        stack="NEXT.JS 14  ·  REACT 18  ·  TYPESCRIPT  ·  EXPRESS  ·  POSTGRESQL 18",
        repo_label="EXPLORE PROJECT  ↗",
        status_note="Flutter mobile client · in development",
    ),
)


def load_stage_uri() -> str:
    return f"data:image/jpeg;base64,{base64.b64encode(RENDER_FILE.read_bytes()).decode('ascii')}"


def render_project_svg(project: ProjectSpec, bg_uri: str) -> str:
    highlights_markup = "\n    ".join(
        f'<circle cx="74" cy="{272 + i * 26}" r="3.2" fill="#2CE0B8"/>'
        f'<text x="86" y="{277 + i * 26}" class="feat">{line}</text>'
        for i, line in enumerate(project.highlights)
    )
    status_markup = (
        f'<circle cx="74" cy="444" r="3.5" fill="#FF9F5A"/>'
        f'<text x="86" y="448" class="status">{project.status_note}</text>'
        if project.status_note
        else ""
    )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="{project.title} — {project.description}"
>
    <defs>
        <clipPath id="cardClip">
            <rect x="36" y="18" width="{WIDTH - 72}" height="{HEIGHT - 36}" rx="18"/>
        </clipPath>

        <linearGradient id="duotone" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#1D6BFF"/>
            <stop offset="100%" stop-color="#2CE0B8"/>
        </linearGradient>

        <linearGradient id="sapphireTint" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#124BE5" stop-opacity="0.24"/>
            <stop offset="100%" stop-color="#2CE0B8" stop-opacity="0.08"/>
        </linearGradient>

        <linearGradient id="leftScrim" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#050C24" stop-opacity="0.95"/>
            <stop offset="56%" stop-color="#050C24" stop-opacity="0.68"/>
            <stop offset="100%" stop-color="#050C24" stop-opacity="0"/>
        </linearGradient>

        <linearGradient id="holoGlass" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#133163" stop-opacity="0.82"/>
            <stop offset="100%" stop-color="#07122E" stop-opacity="0.92"/>
        </linearGradient>

        <style>
            .idx {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 800; fill: #2CE0B8; letter-spacing: 2.2px; }}
            .title {{ font-family: "Syne", "Arial Black", "Space Grotesk", "Segoe UI", sans-serif; font-size: 72px; font-weight: 900; fill: #FFFFFF; letter-spacing: 1.5px; }}
            .tagline {{ font-family: Georgia, "Times New Roman", serif; font-size: 20px; font-weight: 700; font-style: italic; fill: #5CA9FF; }}
            .desc {{ font-family: "Sora", "Outfit", "Segoe UI", sans-serif; font-size: 14.5px; font-weight: 600; fill: #DCEBFF; }}
            .feat {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 14px; font-weight: 700; fill: #FFFFFF; }}
            .stack {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 800; fill: #2CE0B8; letter-spacing: 0.9px; }}
            .cta {{ font-family: "Sora", "Space Grotesk", "Segoe UI", sans-serif; font-size: 12.5px; font-weight: 800; fill: #FFFFFF; letter-spacing: 1px; }}
            .status {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #C8DCF2; }}
            .holo-k {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 9.5px; font-weight: 800; fill: #2CE0B8; letter-spacing: 1.4px; }}
            .holo-t {{ font-family: "Syne", "Arial Black", "Segoe UI", sans-serif; font-size: 32px; font-weight: 900; fill: #FFFFFF; letter-spacing: 1px; }}
            .holo-s {{ font-family: Georgia, "Times New Roman", serif; font-size: 12.5px; font-weight: 700; font-style: italic; fill: #CBE2FF; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" fill="#050C24"/>
    <image href="{bg_uri}" x="36" y="18" width="{WIDTH - 72}" height="{HEIGHT - 36}" preserveAspectRatio="xMidYMid slice" clip-path="url(#cardClip)"/>
    <rect x="36" y="18" width="{WIDTH - 72}" height="{HEIGHT - 36}" rx="18" fill="url(#sapphireTint)"/>
    <rect x="36" y="18" width="560" height="{HEIGHT - 36}" rx="18" fill="url(#leftScrim)"/>
    <rect x="36" y="18" width="{WIDTH - 72}" height="{HEIGHT - 36}" rx="18" fill="none" stroke="url(#duotone)" stroke-width="1.6" stroke-opacity="0.82"/>

    <!-- Left High-Visibility Bold Editorial Copy (wrapped safely before x=500) -->
    <text x="68" y="62" class="idx">{project.index_label}</text>
    <text x="64" y="136" class="title">{project.title}</text>
    <text x="68" y="170" class="tagline">{project.tagline}</text>
    <text x="68" y="206" class="desc">A calm, intelligent student workspace for turning</text>
    <text x="68" y="228" class="desc">deadlines into actionable priorities.</text>

    {highlights_markup}

    <text x="68" y="382" class="stack">{project.stack}</text>
    <rect x="68" y="398" width="224" height="34" rx="6" fill="url(#duotone)"/>
    <text x="180" y="420" text-anchor="middle" class="cta">{project.repo_label}</text>
    {status_markup}

    <!-- Hovering Holographic Artifact inside the Spotlight Beam -->
    <g transform="translate(566, 128)">
        <g>
            <animateTransform attributeName="transform" type="translate" values="0,0;0,-12;0,0" dur="5.8s" repeatCount="indefinite"/>
            <g transform="translate(18, -14) rotate(3)">
                <rect width="234" height="172" rx="14" fill="#0B1E45" stroke="#2CE0B8" stroke-width="1" opacity="0.48"/>
            </g>
            <g transform="rotate(-2)">
                <rect width="238" height="176" rx="14" fill="url(#holoGlass)" stroke="#19D9FF" stroke-width="1.6"/>
                <line x1="20" y1="22" x2="218" y2="22" stroke="url(#duotone)" stroke-width="2"/>
                <text x="22" y="46" class="holo-k">HOLOGRAPHIC ARTIFACT // 01</text>
                <text x="22" y="96" class="holo-t">KHEYAL</text>
                <text x="22" y="120" class="holo-s">Plan Smart. Move Forward.</text>
                <rect x="22" y="138" width="152" height="5" rx="2.5" fill="url(#duotone)"/>
                <rect x="22" y="152" width="104" height="4" rx="2" fill="#FF9F5A" opacity="0.9"/>
            </g>
        </g>
    </g>

    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="url(#duotone)" stroke-width="1.4" opacity="0.75"/>
</svg>
'''


def main() -> None:
    bg_uri = load_stage_uri()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for project in PROJECTS:
        out_path = OUTPUT_DIR / f"{project.slug}.svg"
        out_path.write_text(render_project_svg(project, bg_uri), encoding="utf-8")
        print(f"Generated bold sapphire-mint Kheyal SVG: {out_path}")


if __name__ == "__main__":
    main()
