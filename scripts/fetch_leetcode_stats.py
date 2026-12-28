"""
Fetch real LeetCode profile statistics for kaustav1409 (or LEETCODE_USERNAME)
via LeetCode's public GraphQL endpoint and generate a premium analytics SVG.

Zero external dependencies required (uses Python stdlib urllib when `requests`
is not installed). Never fabricates statistics or fake zero values.

Outputs:
    data/leetcode_stats.json (last known real snapshot)
    assets/leetcode.svg
"""

from __future__ import annotations

import json
import math
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "leetcode_stats.json"
SVG_FILE = ROOT / "assets" / "leetcode.svg"

DEFAULT_USERNAME = "kaustav1409"
USERNAME = os.getenv("LEETCODE_USERNAME", DEFAULT_USERNAME).strip() or DEFAULT_USERNAME
GRAPHQL_URL = "https://leetcode.com/graphql"

WIDTH = 960

QUERY = """
query getUserProfile($username: String!) {
  allQuestionsCount {
    difficulty
    count
  }
  matchedUser(username: $username) {
    username
    profile {
      ranking
    }
    submitStatsGlobal {
      acSubmissionNum {
        difficulty
        count
      }
    }
  }
  userContestRanking(username: $username) {
    rating
    globalRanking
  }
}
"""


def escape_xml(value: object) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def post_json(url: str, payload: dict, headers: dict[str, str], timeout: int = 25) -> dict:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_leetcode(username: str) -> dict:
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (compatible; Kaustav1409-Profile/2.0)",
        "Referer": f"https://leetcode.com/u/{username}/",
    }
    payload = {"query": QUERY, "variables": {"username": username}}

    last_err: Exception | None = None
    for attempt in range(1, 4):
        try:
            body = post_json(GRAPHQL_URL, payload, headers, timeout=25)
            if "errors" in body or not (body.get("data") or {}).get("matchedUser"):
                raise RuntimeError(f"LeetCode user '{username}' not found or GraphQL error.")
            return body["data"]
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code == 429:
                wait = min(30, 5 * attempt)
                print(f"LeetCode rate limit (429). Retrying in {wait}s...")
                time.sleep(wait)
                continue
        except Exception as exc:
            last_err = exc
        if attempt < 3:
            time.sleep(3 * attempt)
    raise RuntimeError(f"Failed to fetch LeetCode stats after 3 attempts: {last_err}")


def validate_graphql_data(raw: dict) -> bool:
    if not isinstance(raw, dict):
        return False
    matched = raw.get("matchedUser")
    if not isinstance(matched, dict):
        return False
    ac_list = (matched.get("submitStatsGlobal") or {}).get("acSubmissionNum")
    if not isinstance(ac_list, list) or not ac_list:
        return False
    return isinstance(raw.get("allQuestionsCount"), list) and len(raw["allQuestionsCount"]) > 0


def parse_stats(username: str, raw: dict) -> dict:
    if not validate_graphql_data(raw):
        raise RuntimeError("LeetCode GraphQL response failed schema validation.")
    totals = {item["difficulty"]: int(item["count"]) for item in raw.get("allQuestionsCount", [])}
    solved = {
        item["difficulty"]: int(item["count"])
        for item in raw["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]
    }
    contest = raw.get("userContestRanking") or {}
    return {
        "username": username,
        "profile_url": f"https://leetcode.com/u/{username}/",
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "total_solved": solved.get("All", 0),
        "total_questions": totals.get("All", 0),
        "easy": solved.get("Easy", 0),
        "easy_total": max(1, totals.get("Easy", 1)),
        "medium": solved.get("Medium", 0),
        "medium_total": max(1, totals.get("Medium", 1)),
        "hard": solved.get("Hard", 0),
        "hard_total": max(1, totals.get("Hard", 1)),
        "ranking": (raw["matchedUser"].get("profile") or {}).get("ranking"),
        "contest_rating": round(contest["rating"]) if contest.get("rating") is not None else None,
    }


def render_pending(username: str) -> str:
    height = 112
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{height}"
    viewBox="0 0 {WIDTH} {height}"
    role="img"
    aria-label="LeetCode analytics for {escape_xml(username)} awaiting live sync"
>
    <defs>
        <linearGradient id="lcBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="60%" stop-color="#081224"/>
            <stop offset="100%" stop-color="#110E2D"/>
        </linearGradient>
        <linearGradient id="topLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.9"/>
            <stop offset="55%" stop-color="#8B5CF6" stop-opacity="0.8"/>
            <stop offset="100%" stop-color="#00E7A4" stop-opacity="0.35"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #48D7FF; letter-spacing: 1.4px; }}
            .pill {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #FFBD2E; letter-spacing: 0.8px; }}
            .msg {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 16px; font-weight: 600; fill: #DCEBFF; }}
            .sub {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 13.5px; fill: #8CA9C7; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="18" fill="url(#lcBg)" stroke="#1D3B5E" stroke-width="1.4"/>
    <line x1="28" y1="2" x2="{WIDTH - 28}" y2="2" stroke="url(#topLine)" stroke-width="2.5"/>

    <text x="34" y="38" class="eyebrow">LEETCODE ANALYTICS · @{escape_xml(username)}</text>
    <rect x="{WIDTH - 178}" y="20" width="144" height="26" rx="6" fill="#0B1C31" stroke="#FFBD2E" stroke-width="1" stroke-opacity="0.65"/>
    <text x="{WIDTH - 106}" y="37" text-anchor="middle" class="pill">SYNC PENDING</text>
    <text x="34" y="70" class="msg">Real solved-question analytics populate automatically on the next GitHub Actions run.</text>
    <text x="34" y="92" class="sub">leetcode.com/u/{escape_xml(username)}  ·  Total, Easy / Medium / Hard &amp; global ranking  ·  Zero fabricated values</text>
</svg>
'''


def render_dashboard(data: dict, stale: bool = False) -> str:
    height = 224
    total_solved = int(data["total_solved"])
    total_q = max(1, int(data.get("total_questions") or 1))
    easy, easy_t = int(data["easy"]), max(1, int(data["easy_total"]))
    med, med_t = int(data["medium"]), max(1, int(data["medium_total"]))
    hard, hard_t = int(data["hard"]), max(1, int(data["hard_total"]))

    ring_r = 52
    ring_cx, ring_cy = 104, 130
    circumference = 2 * math.pi * ring_r
    solved_ratio = min(1.0, total_solved / total_q)
    dash_offset = circumference * (1 - max(0.015, solved_ratio))

    bar_w = 500
    easy_w = max(6, round(bar_w * min(1.0, easy / easy_t))) if easy > 0 else 0
    med_w = max(6, round(bar_w * min(1.0, med / med_t))) if med > 0 else 0
    hard_w = max(6, round(bar_w * min(1.0, hard / hard_t))) if hard > 0 else 0

    rank_text = f"#{int(data['ranking']):,}" if data.get("ranking") else "Unranked"
    rating_text = f"{data['contest_rating']}" if data.get("contest_rating") is not None else "Unrated"
    status_label = "STALE CACHE" if stale else "LIVE SYNCED"
    status_color = "#FFBD2E" if stale else "#00E7A4"
    updated = (data.get("fetched_at") or "")[:16].replace("T", " ")

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{height}"
    viewBox="0 0 {WIDTH} {height}"
    role="img"
    aria-label="LeetCode analytics for {escape_xml(data['username'])}: {total_solved} questions solved"
>
    <defs>
        <linearGradient id="lcBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#04070D"/>
            <stop offset="58%" stop-color="#07111F"/>
            <stop offset="100%" stop-color="#0B1A2B"/>
        </linearGradient>
        <linearGradient id="topLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.72"/>
            <stop offset="55%" stop-color="#2DD4BF" stop-opacity="0.62"/>
            <stop offset="100%" stop-color="#818CF8" stop-opacity="0.2"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #48D7FF; letter-spacing: 1.4px; }}
            .pill {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 0.8px; }}
            .ring-num {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 32px; font-weight: 800; fill: #E6F2FF; }}
            .ring-sub {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 10px; fill: #8CA9C7; letter-spacing: 0.8px; }}
            .meta-lbl {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #7E9AB8; letter-spacing: 0.8px; }}
            .meta-val {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 16px; font-weight: 700; fill: #E6F2FF; }}
            .diff-lbl {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 14px; font-weight: 700; fill: #DCEBFF; }}
            .diff-val {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 13px; font-weight: 700; fill: #E6F2FF; }}
            .footer {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #7E9AB8; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="18" fill="url(#lcBg)" stroke="#1D3B5E" stroke-width="1.4"/>
    <line x1="28" y1="2" x2="{WIDTH - 28}" y2="2" stroke="url(#topLine)" stroke-width="2.5"/>

    <!-- Header -->
    <text x="34" y="38" class="eyebrow">LEETCODE ANALYTICS · @{escape_xml(data['username'])}</text>
    <rect x="{WIDTH - 170}" y="20" width="136" height="24" rx="6" fill="#0B1C31" stroke="{status_color}" stroke-width="1" stroke-opacity="0.7"/>
    <text x="{WIDTH - 102}" y="36" text-anchor="middle" class="pill" fill="{status_color}">{status_label}</text>
    <line x1="34" y1="54" x2="{WIDTH - 34}" y2="54" stroke="#1A3556" stroke-width="1"/>

    <!-- Total Solved Ring (animated SMIL sweep) -->
    <circle cx="{ring_cx}" cy="{ring_cy}" r="{ring_r}" fill="none" stroke="#0E1D31" stroke-width="10"/>
    <circle
        cx="{ring_cx}" cy="{ring_cy}" r="{ring_r}"
        fill="none" stroke="#48D7FF" stroke-width="10" stroke-linecap="round"
        stroke-dasharray="{circumference:.1f}"
        stroke-dashoffset="{dash_offset:.1f}"
        transform="rotate(-90 {ring_cx} {ring_cy})"
    >
        <animate
            attributeName="stroke-dashoffset"
            from="{circumference:.1f}"
            to="{dash_offset:.1f}"
            dur="1.4s"
            fill="freeze"
        />
    </circle>
    <text x="{ring_cx}" y="{ring_cy + 8}" text-anchor="middle" class="ring-num">{total_solved}</text>
    <text x="{ring_cx}" y="{ring_cy + 26}" text-anchor="middle" class="ring-sub">SOLVED</text>

    <!-- Secondary Key Metrics -->
    <text x="190" y="96" class="meta-lbl">AVAILABLE</text>
    <text x="190" y="118" class="meta-val">{total_q:,}</text>
    <text x="190" y="146" class="meta-lbl">GLOBAL RANK</text>
    <text x="190" y="168" class="meta-val">{escape_xml(rank_text)}</text>
    <text x="294" y="146" class="meta-lbl">RATING</text>
    <text x="294" y="168" class="meta-val">{escape_xml(rating_text)}</text>

    <line x1="382" y1="74" x2="382" y2="180" stroke="#1A3556" stroke-width="1" stroke-dasharray="4 4"/>

    <!-- Easy / Medium / Hard Bars -->
    <text x="414" y="88" class="diff-lbl">Easy</text>
    <text x="914" y="88" text-anchor="end" class="diff-val">{easy} / {easy_t}</text>
    <rect x="414" y="96" width="{bar_w}" height="10" rx="5" fill="#0E1D31"/>
    <rect x="414" y="96" width="{easy_w}" height="10" rx="5" fill="#00E7A4"/>

    <text x="414" y="128" class="diff-lbl">Medium</text>
    <text x="914" y="128" text-anchor="end" class="diff-val">{med} / {med_t}</text>
    <rect x="414" y="136" width="{bar_w}" height="10" rx="5" fill="#0E1D31"/>
    <rect x="414" y="136" width="{med_w}" height="10" rx="5" fill="#48D7FF"/>

    <text x="414" y="168" class="diff-lbl">Hard</text>
    <text x="914" y="168" text-anchor="end" class="diff-val">{hard} / {hard_t}</text>
    <rect x="414" y="176" width="{bar_w}" height="10" rx="5" fill="#0E1D31"/>
    <rect x="414" y="176" width="{hard_w}" height="10" rx="5" fill="#168BFF"/>

    <!-- Footer -->
    <text x="34" y="206" class="footer">UPDATED {escape_xml(updated)} UTC  ·  SOURCE: leetcode.com/graphql  ·  leetcode.com/u/{escape_xml(data['username'])}</text>
</svg>
'''


def main() -> None:
    SVG_FILE.parent.mkdir(parents=True, exist_ok=True)
    cached: dict | None = None
    if DATA_FILE.exists():
        try:
            cached = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except Exception:
            cached = None

    try:
        raw = fetch_leetcode(USERNAME)
        stats = parse_stats(USERNAME, raw)
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        DATA_FILE.write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
        SVG_FILE.write_text(render_dashboard(stats, stale=False), encoding="utf-8")
        print(f"Updated LeetCode stats for {USERNAME}: {stats['total_solved']} solved")
    except Exception as exc:
        if cached:
            SVG_FILE.write_text(render_dashboard(cached, stale=True), encoding="utf-8")
            print(f"Warning: {exc}. Rendered cached snapshot with STALE CACHE indicator.")
        else:
            SVG_FILE.write_text(render_pending(USERNAME), encoding="utf-8")
            print(f"Warning: {exc}. No snapshot available; rendered honest SYNC PENDING card.")


if __name__ == "__main__":
    main()
