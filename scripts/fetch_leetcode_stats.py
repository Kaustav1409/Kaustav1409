"""
Fetch real LeetCode profile statistics for kaustav1409 and render an
ULTRA-MINIMAL card showing ONLY:

    Questions Solved / Total Questions Available   (e.g. 35 / 4,156)

No breakdown, no rank, no rating, no percentages, no charts, no progress bars.

Outputs:
    data/leetcode_stats.json
    assets/leetcode.svg
"""

from __future__ import annotations

import json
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
HEIGHT = 104

QUERY = """
query getUserProfile($username: String!) {
  allQuestionsCount {
    difficulty
    count
  }
  matchedUser(username: $username) {
    username
    submitStatsGlobal {
      acSubmissionNum {
        difficulty
        count
      }
    }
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


def fetch_leetcode(username: str) -> dict:
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (compatible; Kaustav1409-Profile/3.0)",
        "Referer": f"https://leetcode.com/u/{username}/",
    }
    body = json.dumps({"query": QUERY, "variables": {"username": username}}).encode("utf-8")
    last_err: Exception | None = None
    for attempt in range(1, 4):
        try:
            req = urllib.request.Request(GRAPHQL_URL, data=body, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=25) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            data = payload.get("data") or {}
            if payload.get("errors") or not data.get("matchedUser"):
                raise RuntimeError(f"LeetCode user '{username}' unavailable.")
            return data
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code == 429:
                time.sleep(min(30, 5 * attempt))
                continue
        except Exception as exc:
            last_err = exc
        if attempt < 3:
            time.sleep(3 * attempt)
    raise RuntimeError(f"Failed to fetch LeetCode stats: {last_err}")


def parse_stats(username: str, raw: dict) -> dict:
    totals = {item["difficulty"]: int(item["count"]) for item in raw.get("allQuestionsCount", [])}
    solved = {
        item["difficulty"]: int(item["count"])
        for item in raw["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]
    }
    return {
        "username": username,
        "profile_url": f"https://leetcode.com/u/{username}/",
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "total_solved": solved.get("All", 0),
        "total_questions": totals.get("All", 0),
    }


def render_card(data: dict | None, stale: bool = False) -> str:
    if not data:
        display_text = "— / —"
    else:
        solved = int(data.get("total_solved", 0))
        total_q = int(data.get("total_questions", 0))
        display_text = f"{solved:,} / {total_q:,}" if total_q else f"{solved:,}"

    aria = f"LeetCode problems solved: {display_text}"
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="{escape_xml(aria)}"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#040A14"/>
            <stop offset="50%" stop-color="#081523"/>
            <stop offset="100%" stop-color="#0C1829"/>
        </linearGradient>
        <style>
            .kicker {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #7DD3FC; letter-spacing: 2px; }}
            .sub {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 13.5px; fill: #94A3B8; }}
            .metric {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 40px; font-weight: 800; fill: #F8FAFC; letter-spacing: -0.5px; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#bg)"/>
    <text x="44" y="44" class="kicker">LEETCODE</text>
    <text x="44" y="70" class="sub">Questions Solved / Total Questions Available</text>
    <text x="{WIDTH - 44}" y="66" text-anchor="end" class="metric">{escape_xml(display_text)}</text>
    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="16" fill="none" stroke="#1B3B54" stroke-width="1"/>
</svg>
'''


# Compatibility aliases
def render_pending(username: str = DEFAULT_USERNAME) -> str:
    return render_card(None, stale=False)


def render_dashboard(data: dict, stale: bool = False) -> str:
    return render_card(data, stale=stale)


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
        SVG_FILE.write_text(render_card(stats, stale=False), encoding="utf-8")
        print(f"Updated minimal LeetCode SVG: {stats['total_solved']:,} / {stats['total_questions']:,}")
    except Exception as exc:
        if cached:
            SVG_FILE.write_text(render_card(cached, stale=True), encoding="utf-8")
            print(f"Warning: {exc}. Rendered cached LeetCode snapshot.")
        else:
            SVG_FILE.write_text(render_card(None), encoding="utf-8")
            print(f"Warning: {exc}. No snapshot available.")


if __name__ == "__main__":
    main()
