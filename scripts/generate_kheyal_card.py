"""
Data-driven flagship project artwork generator (extensible for up to 4 projects).

Currently renders ONLY Kheyal (verified from https://github.com/Kaustav1409/Kheyal).
To add future projects later, append verified entries to PROJECTS without
redesigning README or introducing empty placeholder slots.

Output:
    assets/projects/kheyal.svg
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT / "assets" / "projects"

WIDTH = 960
HEIGHT = 384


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
    accent: str
    secondary: str
    status_note: str | None = None


# Only verified public projects are listed here. Up to 3 future entries can be
# appended cleanly when their repository URLs are provided and inspected.
PROJECTS: tuple[ProjectSpec, ...] = (
    ProjectSpec(
        slug="kheyal",
        index_label="COLLECTION 01 / FLAGSHIP",
        title="KHEYAL",
        tagline="“Socho. Plan karo. Kar dikhao.”",
        description="A calm, intelligent student workspace for turning deadlines into actionable priorities.",
        highlights=(
            "Natural-language task capture",
            "Priority-driven task surfacing",
            "Smart deadline planning",
            "Reliable full-stack architecture",
        ),
        stack="NEXT.JS 14  ·  REACT 18  ·  TYPESCRIPT  ·  EXPRESS  ·  POSTGRESQL 18",
        repo_label="EXPLORE PROJECT  ↗",
        accent="#E7A18F",
        secondary="#70DDF4",
        status_note="Flutter mobile client · in development",
    ),
)


def render_project_svg(project: ProjectSpec) -> str:
    highlights_markup = "\n    ".join(
        f'<text x="52" y="{214 + i * 23}" class="feat">—  {line}</text>'
        for i, line in enumerate(project.highlights)
    )
    status_chip = (
        f'<g transform="translate(626, 306)">'
        f'<circle cx="6" cy="10" r="3" fill="#F59E0B"/>'
        f'<text x="18" y="14" class="status">{project.status_note}</text>'
        f'</g>'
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
        <radialGradient id="albumLight" cx="72%" cy="46%" r="52%">
            <stop offset="0%" stop-color="{project.accent}" stop-opacity="0.22"/>
            <stop offset="44%" stop-color="#3D777D" stop-opacity="0.14"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="stageGlow" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stop-color="{project.secondary}" stop-opacity="0.34"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </radialGradient>
        <linearGradient id="albumCover" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#191624"/>
            <stop offset="52%" stop-color="#0E1D2E"/>
            <stop offset="100%" stop-color="#07121E"/>
        </linearGradient>
        <linearGradient id="titleMetal" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="100%" stop-color="#BFD1DC"/>
        </linearGradient>
        <style>
            .idx {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: {project.accent}; letter-spacing: 2.2px; }}
            .title {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 66px; font-weight: 800; fill: url(#titleMetal); letter-spacing: 0.5px; }}
            .tagline {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 17px; font-weight: 700; fill: {project.accent}; }}
            .desc {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 13.5px; fill: #9AAEBB; }}
            .feat {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 13px; fill: #DCE6EE; }}
            .stack {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.2px; fill: {project.secondary}; letter-spacing: 0.8px; }}
            .cta {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #06111F; letter-spacing: 1px; }}
            .status {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10px; fill: #9AAEBB; letter-spacing: 0.6px; }}
            .art-k {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 9px; fill: {project.secondary}; letter-spacing: 1.6px; }}
            .art-m {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 32px; font-weight: 800; fill: #EAF2F7; letter-spacing: 1px; }}
            .art-s {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 11.5px; fill: #9AAEBB; }}
        </style>
    </defs>

    <!-- Seamless Canvas & Atmospheric Spotlight -->
    <rect width="{WIDTH}" height="{HEIGHT}" fill="#06111F"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#albumLight)"/>

    <!-- Left Editorial Story -->
    <text x="52" y="42" class="idx">{project.index_label}</text>
    <text x="48" y="114" class="title">{project.title}</text>
    <text x="52" y="144" class="tagline">{project.tagline}</text>
    <text x="52" y="172" class="desc">{project.description}</text>

    {highlights_markup}

    <text x="52" y="320" class="stack">{project.stack}</text>
    <rect x="52" y="336" width="212" height="30" rx="6" fill="{project.accent}"/>
    <text x="158" y="355" text-anchor="middle" class="cta">{project.repo_label}</text>

    <!-- Right: Collector's-Edition Floating Project Album Artifact -->
    <ellipse cx="732" cy="316" rx="164" ry="20" fill="url(#stageGlow)"/>
    <ellipse cx="732" cy="316" rx="112" ry="10" fill="none" stroke="{project.secondary}" stroke-width="0.8" opacity="0.4"/>

    <!-- Subtle orbiting light trail behind album -->
    <g>
        <animateTransform attributeName="transform" type="rotate" from="0 732 178" to="360 732 178" dur="42s" repeatCount="indefinite"/>
        <ellipse cx="732" cy="178" rx="158" ry="52" fill="none" stroke="{project.accent}" stroke-width="0.7" stroke-dasharray="14 26" opacity="0.35" transform="rotate(-22 732 178)"/>
    </g>

    <!-- Back Artifact Sheet (offset depth) -->
    <g transform="translate(624, 58)">
        <g>
            <animateTransform attributeName="transform" type="translate" values="0,0;0,-6;0,0" dur="8s" repeatCount="indefinite"/>
            <g transform="rotate(6)">
                <rect width="232" height="220" rx="16" fill="#0B1624" stroke="#294656" stroke-width="1" opacity="0.72"/>
            </g>
        </g>
    </g>

    <!-- Front Hero Album Cover Artifact -->
    <g transform="translate(592, 62)">
        <g>
            <animateTransform attributeName="transform" type="translate" values="0,0;0,-10;0,0" dur="6s" begin="0.6s" repeatCount="indefinite"/>
            <g transform="rotate(-3)">
                <rect x="10" y="14" width="256" height="226" rx="18" fill="#02060B" opacity="0.62"/>
                <rect width="256" height="226" rx="18" fill="url(#albumCover)" stroke="{project.accent}" stroke-width="1.2" stroke-opacity="0.68"/>
                <line x1="22" y1="22" x2="234" y2="22" stroke="{project.secondary}" stroke-width="0.8" opacity="0.32"/>
                <text x="24" y="48" class="art-k">PRODUCT ARTIFACT // 01</text>
                <text x="24" y="114" class="art-m">KHEYAL</text>
                <text x="24" y="140" class="art-s">Plan Smart. Move Forward.</text>
                <!-- Abstract sculptural focus bars (minimalist, not a noisy UI clone) -->
                <rect x="24" y="166" width="168" height="4" rx="2" fill="{project.accent}" opacity="0.85"/>
                <rect x="24" y="180" width="128" height="4" rx="2" fill="{project.secondary}" opacity="0.75"/>
                <rect x="24" y="194" width="84" height="4" rx="2" fill="#3D777D" opacity="0.65"/>
            </g>
        </g>
    </g>

    {status_chip}

    <!-- Seamless Bottom Hairline -->
    <line x1="48" y1="{HEIGHT - 1}" x2="{WIDTH - 48}" y2="{HEIGHT - 1}" stroke="#294656" stroke-width="0.8" opacity="0.6"/>
</svg>
'''


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for project in PROJECTS:
        out_path = OUTPUT_DIR / f"{project.slug}.svg"
        out_path.write_text(render_project_svg(project), encoding="utf-8")
        print(f"Generated collectible project artwork: {out_path}")


if __name__ == "__main__":
    main()
