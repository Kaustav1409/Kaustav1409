"""
Generate the 3 classic, Aurora Obsidian GitHub Stats cards from real data/*.json:

  1. assets/activity.svg   (495x195) — GitHub Stats card (Stars, Contributions, PRs, Issues, Public Repos + ring)
  2. assets/streak.svg     (495x195) — Contribution Streak card (Total, Current with molten-copper ring + flame, Longest)
  3. assets/languages.svg  (495x156) — Most Used Languages card (segmented bar + dot legend)

Strictly uses real fetched data from data/github_stats.json and data/contributions.json.
Never fabricates metrics, streaks, or language percentages.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
STATS_FILE = ROOT / "data" / "github_stats.json"
CONTRIB_FILE = ROOT / "data" / "contributions.json"
ASSETS_DIR = ROOT / "assets"

BG = "#14131A"
BG_ALT = "#101014"
BORDER = "#2B2836"
DIVIDER = "#2B2836"
TITLE = "#F6F3EE"
LABEL = "#D6D3E0"
VALUE = "#F6F3EE"
MUTED = "#868096"
COPPER = "#F08A5D"
COPPER_LIGHT = "#FFB07C"
TEAL = "#4FD1C5"
ORCHID = "#A78BFA"

LANG_COLORS: dict[str, str] = {
    "TypeScript": "#3B82F6",
    "JavaScript": "#F2C94C",
    "Java": "#F08A5D",
    "Python": "#4FD1C5",
    "Dart": "#38BDF8",
    "HTML": "#E05D44",
    "CSS": "#A78BFA",
    "SCSS": "#EC4899",
    "Shell": "#6EE7B7",
    "PowerShell": "#6366F1",
    "Batchfile": "#94A3B8",
    "PLpgSQL": "#818CF8",
    "SQL": "#FFB07C",
    "C": "#64748B",
    "C++": "#F472B6",
    "C#": "#22C55E",
    "Kotlin": "#C084FC",
    "Swift": "#FB923C",
    "Go": "#2DD4BF",
    "Rust": "#D97706",
    "PHP": "#8B5CF6",
    "Ruby": "#EF4444",
    "Vue": "#34D399",
    "Svelte": "#F97316",
    "Dockerfile": "#0EA5E9",
    "Makefile": "#A3E635",
    "CMake": "#22D3EE",
    "Objective-C": "#60A5FA",
    "Jupyter Notebook": "#F59E0B",
    "Other": "#868096",
}
FALLBACK_COLORS = [
    "#4FD1C5", "#F08A5D", "#A78BFA", "#3B82F6", "#F2C94C", "#EC4899",
    "#34D399", "#FB923C", "#22D3EE", "#C084FC", "#A3E635", "#F472B6",
]


def escape_xml(value: object) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def fmt_short_date(iso_date: str) -> str:
    try:
        dt = datetime.strptime(iso_date[:10], "%Y-%m-%d")
        return dt.strftime("%b ") + str(dt.day)
    except Exception:
        return iso_date


def fmt_full_date(iso_date: str) -> str:
    try:
        dt = datetime.strptime(iso_date[:10], "%Y-%m-%d")
        return dt.strftime("%b ") + str(dt.day) + f", {dt.year}"
    except Exception:
        return iso_date


def compute_streak_ranges(days: list[dict]) -> tuple[str, str, str]:
    """Compute real date ranges for total, current streak, and longest streak from daily data."""
    if not days:
        return "—", "—", "—"

    total_range = f"{fmt_full_date(days[0]['date'])} - Present"

    # Longest streak range
    best_len = 0
    best_start = ""
    best_end = ""
    run_len = 0
    run_start = ""
    for d in days:
        if int(d.get("count", 0)) > 0:
            if run_len == 0:
                run_start = d["date"]
            run_len += 1
            if run_len > best_len:
                best_len = run_len
                best_start = run_start
                best_end = d["date"]
        else:
            run_len = 0

    longest_range = (
        f"{fmt_short_date(best_start)} - {fmt_short_date(best_end)}"
        if best_len > 1
        else (fmt_short_date(best_start) if best_start else "—")
    )

    # Current streak range (walking backwards from the latest day; skip today if count==0)
    idx = len(days) - 1
    if idx >= 0 and int(days[idx].get("count", 0)) == 0:
        idx -= 1
    cur_end = ""
    cur_start = ""
    cur_len = 0
    while idx >= 0 and int(days[idx].get("count", 0)) > 0:
        if cur_len == 0:
            cur_end = days[idx]["date"]
        cur_start = days[idx]["date"]
        cur_len += 1
        idx -= 1

    current_range = (
        f"{fmt_short_date(cur_start)} - {fmt_short_date(cur_end)}"
        if cur_len > 1
        else (fmt_short_date(cur_start) if cur_start else "—")
    )

    return total_range, current_range, longest_range


def render_github_stats(stats_data: dict, contrib_data: dict) -> str:
    w, h = 495, 195
    st = stats_data.get("stats") or {}
    cst = contrib_data.get("statistics") or {}

    stars = int(st.get("total_stars", 0))
    total_contrib = int(cst.get("total", 0))
    recent_prs = int(st.get("recent_prs", 0))
    recent_issues = int(st.get("recent_issues", 0))
    public_repos = int(st.get("public_repos", 0))

    rows = [
        ("Total Stars Earned:", f"{stars:,}"),
        ("Contributions (1y):", f"{total_contrib:,}"),
        ("Recent PRs:", f"{recent_prs:,}"),
        ("Recent Issues:", f"{recent_issues:,}"),
        ("Public Repositories:", f"{public_repos:,}"),
    ]

    rows_svg = []
    for i, (lbl, val) in enumerate(rows):
        y = 70 + i * 25
        rows_svg.append(
            f'<text x="26" y="{y}" class="lbl">{escape_xml(lbl)}</text>'
            f'<text x="270" y="{y}" text-anchor="end" class="val">{escape_xml(val)}</text>'
        )

    # Ring progress derived cleanly from contribution volume vs 500 goal (visual indicator only, no fake letter grade).
    r = 38
    circ = 2 * 3.14159 * r
    pct = min(1.0, total_contrib / 500.0) if total_contrib > 0 else 0.0
    dash = circ * pct

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{w}"
    height="{h}"
    viewBox="0 0 {w} {h}"
    role="img"
    aria-label="Kaustav Ghosh GitHub Stats"
>
    <defs>
        <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#17161D"/>
            <stop offset="100%" stop-color="{BG_ALT}"/>
        </linearGradient>
        <linearGradient id="ringGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="{COPPER}"/>
            <stop offset="100%" stop-color="{TEAL}"/>
        </linearGradient>
        <style>
            .title {{ font-family: "Segoe UI", Inter, "Helvetica Neue", Arial, sans-serif; font-size: 17px; font-weight: 700; fill: {COPPER_LIGHT}; }}
            .lbl {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 13.5px; font-weight: 600; fill: {LABEL}; }}
            .val {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 13.5px; font-weight: 700; fill: {VALUE}; }}
            .ring-num {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 20px; font-weight: 800; fill: {TITLE}; }}
            .ring-sub {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 8.5px; font-weight: 700; fill: {MUTED}; letter-spacing: 1px; }}
        </style>
    </defs>

    <rect x="0.8" y="0.8" width="{w - 1.6}" height="{h - 1.6}" rx="10" fill="url(#cardBg)" stroke="{BORDER}" stroke-width="1.4"/>
    <rect x="26" y="0.8" width="90" height="2.6" rx="1.3" fill="{TEAL}"/>

    <text x="26" y="38" class="title">Kaustav Ghosh&#x2019;s GitHub Stats</text>
    {"".join(rows_svg)}

    <!-- Clean circular contribution progress ring -->
    <g transform="translate(388, 108)">
        <circle cx="0" cy="0" r="{r}" fill="none" stroke="#262332" stroke-width="7"/>
        <circle cx="0" cy="0" r="{r}" fill="none" stroke="url(#ringGrad)" stroke-width="7"
                stroke-linecap="round" stroke-dasharray="{dash:.1f} {circ:.1f}"
                transform="rotate(-90)"/>
        <text x="0" y="3" text-anchor="middle" class="ring-num">{total_contrib}</text>
        <text x="0" y="18" text-anchor="middle" class="ring-sub">1Y LOGS</text>
    </g>
</svg>
'''


def render_streak_card(contrib_data: dict) -> str:
    w, h = 495, 195
    cst = contrib_data.get("statistics") or {}
    days = contrib_data.get("days") or []

    total = int(cst.get("total", 0))
    current = int(cst.get("current_streak", 0))
    longest = int(cst.get("longest_streak", 0))
    total_range, current_range, longest_range = compute_streak_ranges(days)

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{w}"
    height="{h}"
    viewBox="0 0 {w} {h}"
    role="img"
    aria-label="Contribution Streak: {total} total, {current} current streak, {longest} longest streak"
>
    <defs>
        <linearGradient id="sBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#17161D"/>
            <stop offset="100%" stop-color="{BG_ALT}"/>
        </linearGradient>
        <linearGradient id="flameGrad" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="{COPPER_LIGHT}"/>
            <stop offset="100%" stop-color="{COPPER}"/>
        </linearGradient>
        <style>
            .num {{ font-family: "Segoe UI", Inter, "Helvetica Neue", Arial, sans-serif; font-size: 28px; font-weight: 800; fill: {TITLE}; }}
            .lbl {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 13px; font-weight: 600; fill: {LABEL}; }}
            .lbl-accent {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 13px; font-weight: 700; fill: {COPPER_LIGHT}; }}
            .dt {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 11px; fill: {MUTED}; }}
        </style>
    </defs>

    <rect x="0.8" y="0.8" width="{w - 1.6}" height="{h - 1.6}" rx="10" fill="url(#sBg)" stroke="{BORDER}" stroke-width="1.4"/>
    <rect x="200" y="0.8" width="95" height="2.6" rx="1.3" fill="{COPPER}"/>

    <!-- Vertical dividers -->
    <line x1="165" y1="30" x2="165" y2="165" stroke="{DIVIDER}" stroke-width="1.2"/>
    <line x1="330" y1="30" x2="330" y2="165" stroke="{DIVIDER}" stroke-width="1.2"/>

    <!-- Total Contributions -->
    <text x="82.5" y="88" text-anchor="middle" class="num">{total:,}</text>
    <text x="82.5" y="116" text-anchor="middle" class="lbl">Total Contributions</text>
    <text x="82.5" y="140" text-anchor="middle" class="dt">{escape_xml(total_range)}</text>

    <!-- Current Streak with glowing molten-copper ring + flame -->
    <g transform="translate(247.5, 76)">
        <circle cx="0" cy="0" r="39" fill="none" stroke="{COPPER}" stroke-width="5.2"
                stroke-dasharray="216 32" stroke-dashoffset="16" stroke-linecap="round"
                transform="rotate(-90)"/>
        <!-- Flame cutout backdrop -->
        <circle cx="0" cy="-38" r="11" fill="#15141C"/>
        <path d="M0 -48 C3.5 -43, 6.5 -39.5, 6.5 -35.5 C6.5 -31.8, 3.6 -29, 0 -29 C-3.6 -29, -6.5 -31.8, -6.5 -35.5 C-6.5 -38.8, -4.5 -41.5, -2.8 -43.5 C-2.5 -41.2, -1 -40.2, 0 -48 Z"
              fill="url(#flameGrad)"/>
        <text x="0" y="9" text-anchor="middle" class="num">{current:,}</text>
    </g>
    <text x="247.5" y="138" text-anchor="middle" class="lbl-accent">Current Streak</text>
    <text x="247.5" y="160" text-anchor="middle" class="dt">{escape_xml(current_range)}</text>

    <!-- Longest Streak -->
    <text x="412.5" y="88" text-anchor="middle" class="num">{longest:,}</text>
    <text x="412.5" y="116" text-anchor="middle" class="lbl">Longest Streak</text>
    <text x="412.5" y="140" text-anchor="middle" class="dt">{escape_xml(longest_range)}</text>
</svg>
'''


def compute_languages(stats_data: dict) -> tuple[list[tuple[str, float, str]], str]:
    """Return ([(lang, pct, color)], subtitle) across ALL owned repos with exact byte ratios."""
    byte_langs = stats_data.get("languages") or {}
    if isinstance(byte_langs, dict) and sum(int(v) for v in byte_langs.values()) > 0:
        total_bytes = sum(int(v) for v in byte_langs.values())
        sorted_items = sorted(byte_langs.items(), key=lambda kv: int(kv[1]), reverse=True)
        result: list[tuple[str, float, str]] = []
        used_colors: set[str] = set()
        for name, b in sorted_items:
            pct = (int(b) / total_bytes) * 100.0
            color = LANG_COLORS.get(name)
            if not color or color in used_colors:
                for cand in FALLBACK_COLORS:
                    if cand not in used_colors:
                        color = cand
                        break
                else:
                    color = FALLBACK_COLORS[len(result) % len(FALLBACK_COLORS)]
            used_colors.add(color)
            result.append((name, pct, color))
        n = len(result)
        return result, f"All {n} languages · auto-updated every 6h"

    # Honest fallback strictly from real recent_repos primary languages currently on disk
    counts: dict[str, int] = {}
    for repo in stats_data.get("recent_repos") or []:
        lang = repo.get("language")
        if lang:
            counts[lang] = counts.get(lang, 0) + 1
    total_repos = sum(counts.values())
    if total_repos == 0:
        return [], "No language data yet"
    sorted_items = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    result = []
    for idx, (name, cnt) in enumerate(sorted_items):
        pct = (cnt / total_repos) * 100.0
        color = LANG_COLORS.get(name, FALLBACK_COLORS[idx % len(FALLBACK_COLORS)])
        result.append((name, pct, color))
    return result, "Across recent repositories"


def render_languages_card(stats_data: dict) -> str:
    w = 960
    langs, subtitle = compute_languages(stats_data)

    # Dynamic height based on legend rows (3 columns per row, wide comfortable spacing)
    cols = 3
    rows = max(1, (len(langs) + cols - 1) // cols)
    h = 104 + rows * 28 + 18

    bar_x, bar_y, bar_w, bar_h = 34, 64, w - 68, 14
    segments = []
    cursor_x = float(bar_x)
    for name, pct, color in langs:
        seg_w = (pct / 100.0) * bar_w
        if seg_w <= 0:
            continue
        # Ensure tiny real languages stay subtly visible as a 1.5px hairline tick in the bar
        draw_w = max(seg_w, 1.5) if pct > 0 else 0
        segments.append(
            f'<rect x="{cursor_x:.2f}" y="{bar_y}" width="{draw_w + 0.4:.2f}" height="{bar_h}" fill="{color}">'
            f'<title>{escape_xml(name)}: {pct:.2f}%</title></rect>'
        )
        cursor_x += seg_w

    legend_items = []
    col_w = (w - 68) / cols
    for idx, (name, pct, color) in enumerate(langs):
        col = idx % cols
        row = idx // cols
        lx = 34 + col * col_w
        ly = 112 + row * 28
        pct_text = f"{pct:.2f}%" if pct >= 0.01 else "<0.01%"
        legend_items.append(
            f'<circle cx="{lx + 6:.1f}" cy="{ly - 4}" r="5" fill="{color}"/>'
            f'<text x="{lx + 20:.1f}" y="{ly}" class="leg">{escape_xml(name)}  '
            f'<tspan class="pct">{escape_xml(pct_text)}</tspan></text>'
        )

    sub_markup = (
        f'<text x="{w - 34}" y="40" text-anchor="end" class="sub">{escape_xml(subtitle)}</text>'
        if subtitle
        else ""
    )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{w}"
    height="{h}"
    viewBox="0 0 {w} {h}"
    role="img"
    aria-label="Most Used Languages"
>
    <defs>
        <linearGradient id="lBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#17161D"/>
            <stop offset="100%" stop-color="{BG_ALT}"/>
        </linearGradient>
        <clipPath id="barClip">
            <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7"/>
        </clipPath>
        <style>
            .title {{ font-family: "Segoe UI", Inter, "Helvetica Neue", Arial, sans-serif; font-size: 18px; font-weight: 700; fill: {TEAL}; }}
            .sub {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: {MUTED}; }}
            .leg {{ font-family: "Segoe UI", Inter, Arial, sans-serif; font-size: 13.5px; font-weight: 600; fill: {LABEL}; }}
            .pct {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 12px; font-weight: 600; fill: {MUTED}; }}
        </style>
    </defs>

    <rect x="0.8" y="0.8" width="{w - 1.6}" height="{h - 1.6}" rx="10" fill="url(#lBg)" stroke="{BORDER}" stroke-width="1.4"/>
    <rect x="34" y="0.8" width="120" height="2.8" rx="1.4" fill="{ORCHID}"/>

    <text x="34" y="40" class="title">Most Used Languages</text>
    {sub_markup}

    <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7" fill="#262332"/>
    <g clip-path="url(#barClip)">{"".join(segments)}</g>
    {"".join(legend_items)}
</svg>
'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    stats_data = json.loads(STATS_FILE.read_text(encoding="utf-8")) if STATS_FILE.exists() else {}
    contrib_data = json.loads(CONTRIB_FILE.read_text(encoding="utf-8")) if CONTRIB_FILE.exists() else {}

    (ASSETS_DIR / "activity.svg").write_text(render_github_stats(stats_data, contrib_data), encoding="utf-8")
    (ASSETS_DIR / "streak.svg").write_text(render_streak_card(contrib_data), encoding="utf-8")
    (ASSETS_DIR / "languages.svg").write_text(render_languages_card(stats_data), encoding="utf-8")
    print("Generated Aurora Obsidian stats cards: activity.svg, streak.svg, languages.svg")


if __name__ == "__main__":
    main()
