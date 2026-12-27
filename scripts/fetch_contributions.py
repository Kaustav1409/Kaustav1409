"""
Fetch the public GitHub contribution calendar for a user.

No GitHub token is required. Includes retry logic, rate-limit handling,
and safe fallback (keeps existing data/contributions.json if fetch fails).

Output:
    data/contributions.json
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup


USERNAME = os.getenv("GITHUB_USERNAME", "Kaustav1409")
CONTRIBUTIONS_URL = f"https://github.com/users/{USERNAME}/contributions"
OUTPUT_FILE = Path(__file__).resolve().parent.parent / "data" / "contributions.json"
MAX_RETRIES = 3


def fetch_contribution_html() -> str:
    """Download the public contribution calendar HTML with retries."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/140.0 Safari/537.36"
        )
    }

    last_error: Exception | None = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(CONTRIBUTIONS_URL, headers=headers, timeout=30)
            if response.status_code == 429:
                wait = min(60, 5 * attempt)
                print(f"Rate limited (429). Waiting {wait}s before retry {attempt}/{MAX_RETRIES}...")
                time.sleep(wait)
                continue
            response.raise_for_status()
            return response.text
        except requests.RequestException as exc:
            last_error = exc
            if attempt < MAX_RETRIES:
                wait = 3 * attempt
                print(f"Attempt {attempt} failed ({exc}). Retrying in {wait}s...")
                time.sleep(wait)

    raise RuntimeError(f"Failed to fetch contributions after {MAX_RETRIES} attempts: {last_error}")


def extract_count(text: str) -> int:
    if not text:
        return 0
    match = re.search(r"(\d[\d,]*)\s+contributions?", text, re.IGNORECASE)
    if match:
        return int(match.group(1).replace(",", ""))
    if re.search(r"no contributions", text, re.IGNORECASE):
        return 0
    return 0


def parse_contributions(html: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    cells = soup.select("td.ContributionCalendar-day")
    if not cells:
        raise RuntimeError(
            "Could not find contribution cells in GitHub HTML. "
            "GitHub may have changed the page structure."
        )

    tooltips: dict[str, int] = {}
    for tooltip in soup.select("tool-tip[for]"):
        target_id = tooltip.get("for")
        tooltip_text = tooltip.get_text(" ", strip=True)
        if target_id and tooltip_text:
            tooltips[target_id] = extract_count(tooltip_text)

    days: list[dict] = []
    for cell in cells:
        contribution_date = cell.get("data-date")
        if not contribution_date:
            continue
        try:
            level = int(cell.get("data-level", "0"))
        except ValueError:
            level = 0
        count = tooltips.get(cell.get("id"), 0)
        days.append({"date": contribution_date, "count": count, "level": level})

    if not days:
        raise RuntimeError("GitHub returned no contribution days.")

    days.sort(key=lambda item: item["date"])
    return days


def calculate_longest_streak(contribution_dates: set[date]) -> int:
    if not contribution_dates:
        return 0
    longest = 0
    current = 0
    previous: date | None = None
    for d in sorted(contribution_dates):
        if previous is not None and d == previous + timedelta(days=1):
            current += 1
        else:
            current = 1
        longest = max(longest, current)
        previous = d
    return longest


def calculate_current_streak(contribution_dates: set[date]) -> int:
    if not contribution_dates:
        return 0
    today = date.today()
    if today in contribution_dates:
        d = today
    elif (today - timedelta(days=1)) in contribution_dates:
        d = today - timedelta(days=1)
    else:
        return 0

    streak = 0
    while d in contribution_dates:
        streak += 1
        d -= timedelta(days=1)
    return streak


def calculate_statistics(days: list[dict]) -> dict:
    if not days:
        return {
            "total": 0,
            "current_streak": 0,
            "longest_streak": 0,
            "best_day": None,
            "monthly_totals": {},
        }

    total = sum(day["count"] for day in days)
    best_day = max(days, key=lambda day: day["count"])
    monthly_totals: dict[str, int] = {}
    for day in days:
        month = day["date"][:7]
        monthly_totals[month] = monthly_totals.get(month, 0) + day["count"]

    contribution_dates = {
        date.fromisoformat(day["date"]) for day in days if day["count"] > 0
    }

    return {
        "total": total,
        "current_streak": calculate_current_streak(contribution_dates),
        "longest_streak": calculate_longest_streak(contribution_dates),
        "best_day": {"date": best_day["date"], "count": best_day["count"]},
        "monthly_totals": monthly_totals,
    }


def save_data(days: list[dict], statistics: dict) -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    output = {
        "username": USERNAME,
        "source": CONTRIBUTIONS_URL,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "days": days,
        "statistics": statistics,
    }
    OUTPUT_FILE.write_text(
        json.dumps(output, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Saved contribution data to: {OUTPUT_FILE}")


def main() -> None:
    print(f"Fetching GitHub contributions for @{USERNAME}...")
    try:
        html = fetch_contribution_html()
        days = parse_contributions(html)
        statistics = calculate_statistics(days)
        save_data(days, statistics)
        print(
            f"Total: {statistics['total']:,} | "
            f"Current streak: {statistics['current_streak']}d | "
            f"Longest streak: {statistics['longest_streak']}d"
        )
    except Exception as exc:
        if OUTPUT_FILE.exists():
            print(f"Warning: {exc}. Keeping existing {OUTPUT_FILE} intact.")
            return
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
