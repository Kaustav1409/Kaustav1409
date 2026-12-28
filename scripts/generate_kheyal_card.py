"""
Generate CYBER DECK 3.0 Kheyal Flagship Showcase SVG — compositing the real
3D floating hexagonal pedestal render (assets/renders/kheyal_stage.jpg) with
a gently hovering holographic Kheyal product artifact inside the spotlight beam.

Extensible data-driven PROJECTS tuple supports up to 3 future verified projects.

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
    accent: str
    secondary: str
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
        accent="#E7A18F",
        secondary="#70DDF4",
        status_note="Flutter mobile client · in development",
    ),
)


def load_stage_uri() -> str:
    if not RENDER_FILE.is_file():
        raise FileNotFoundError(f"Missing 3D render: {RENDER_FILE}")
    encoded = base64.b64encode(RENDER_FILE.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def render_project_svg(project: ProjectSpec, bg_uri: str) -> str:
    highlights_markup = "\n    ".join(
        f'<text x="54" y="{256 + i * 26}" class="feat">—  {line}</text>'
        for i, line in enumerate(project.highlights)
    )
    status_markup = (
        f'<circle cx="60" cy="442" r="3" fill="#F59E0B"/>'
        f'<text x="72" y="446" class="status">{project.status_note}</text>'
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
        <linearGradient id="leftScrim" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#06111F" stop-opacity="0.96"/>
            <stop offset="56%" stop-color="#06111F" stop-opacity="0.72"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0"/>
        </linearGradient>

        <linearGradient id="holoGlass" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#142C42" stop-opacity="0.72"/>
            <stop offset="100%" stop-color="#07121E" stop-opacity="0.86"/>
        </linearGradient>

        <linearGradient id="titleMetal" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFFFFF"/>
            <stop offset="100%" stop-color="#C8DAE6"/>
        </linearGradient>

        <linearGradient id="edgeFade" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#06111F" stop-opacity="0.7"/>
            <stop offset="18%" stop-color="#06111F" stop-opacity="0"/>
            <stop offset="84%" stop-color="#06111F" stop-opacity="0"/>
            <stop offset="100%" stop-color="#06111F" stop-opacity="0.92"/>
        </linearGradient>

        <style>
            .idx {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: {project.accent}; letter-spacing: 2.2px; }}
            .title {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 68px; font-weight: 800; fill: url(#titleMetal); letter-spacing: 1px; }}
            .tagline {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 18px; font-weight: 700; fill: {project.accent}; }}
            .desc {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 14px; fill: #B8CDD9; }}
            .feat {{ font-family: "Manrope", "Inter", "Segoe UI", sans-serif; font-size: 13.5px; fill: #E6F0F6; }}
            .stack {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; fill: {project.secondary}; letter-spacing: 0.8px; }}
            .cta {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 11.5px; font-weight: 700; fill: #06111F; letter-spacing: 1px; }}
            .status {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 10.5px; fill: #9AAEBB; }}
            .holo-k {{ font-family: "IBM Plex Mono", Consolas, monospace; font-size: 9px; fill: {project.secondary}; letter-spacing: 1.5px; }}
            .holo-t {{ font-family: "Syne", "Space Grotesk", "Segoe UI", sans-serif; font-size: 28px; font-weight: 800; fill: #EAF2F7; letter-spacing: 1px; }}
            .holo-s {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 11px; fill: #B8CDD9; }}
        </style>
    </defs>

    <!-- Real 3D Product Studio Stage -->
    <image href="{bg_uri}" x="0" y="0" width="{WIDTH}" height="{HEIGHT}" preserveAspectRatio="xMidYMid slice"/>
    <rect width="580" height="{HEIGHT}" fill="url(#leftScrim)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#edgeFade)"/>

    <!-- Left Flagship Editorial Copy -->
    <text x="54" y="64" class="idx">{project.index_label}</text>
    <text x="50" y="138" class="title">{project.title}</text>
    <text x="54" y="172" class="tagline">{project.tagline}</text>
    <text x="54" y="206" class="desc">{project.description}</text>

    {highlights_markup}

    <text x="54" y="374" class="stack">{project.stack}</text>
    <rect x="54" y="392" width="218" height="34" rx="7" fill="{project.accent}"/>
    <text x="163" y="413" text-anchor="middle" class="cta">{project.repo_label}</text>
    {status_markup}

    <!-- Hovering Holographic Product Artifact inside the Spotlight Beam above the Hexagonal Pedestal -->
    <g transform="translate(566, 128)">
        <g>
            <animateTransform attributeName="transform" type="translate" values="0,0;0,-12;0,0" dur="5.8s" repeatCount="indefinite"/>
            <!-- Back holographic reflection layer -->
            <g transform="translate(18, -14) rotate(3)">
                <rect width="234" height="172" rx="14" fill="#0B1E2E" stroke="{project.secondary}" stroke-width="0.7" opacity="0.38"/>
            </g>
            <!-- Primary dark-glass holographic artifact -->
            <g transform="rotate(-2)">
                <rect width="238" height="176" rx="14" fill="url(#holoGlass)" stroke="{project.secondary}" stroke-width="1.2" stroke-opacity="0.78"/>
                <line x1="20" y1="22" x2="218" y2="22" stroke="{project.accent}" stroke-width="0.9" opacity="0.55"/>
                <text x="22" y="46" class="holo-k">HOLOGRAPHIC ARTIFACT // 01</text>
                <text x="22" y="92" class="holo-t">KHEYAL</text>
                <text x="22" y="114" class="holo-s">Plan Smart. Move Forward.</text>
                <rect x="22" y="134" width="148" height="3.5" rx="2" fill="{project.accent}" opacity="0.9"/>
                <rect x="22" y="146" width="106" height="3.5" rx="2" fill="{project.secondary}" opacity="0.78"/>
            </g>
        </g>
    </g>

    <line x1="0" y1="{HEIGHT - 1}" x2="{WIDTH}" y2="{HEIGHT - 1}" stroke="#294656" stroke-width="0.8" opacity="0.65"/>
</svg>
'''


def main() -> None:
    bg_uri = load_stage_uri()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for project in PROJECTS:
        out_path = OUTPUT_DIR / f"{project.slug}.svg"
        out_path.write_text(render_project_svg(project, bg_uri), encoding="utf-8")
        print(f"Generated 3D Kheyal showcase SVG: {out_path} ({out_path.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
