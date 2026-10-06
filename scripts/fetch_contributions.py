"""
Fetch the public GitHub contribution calendar for a user.

No GitHub token is required.
The data is saved to:
    data/contributions.json
"""

from __future__ import annotations

import json
import os
import re
from datetime import date, timedelta
from pathlib import Path

import requests
from bs4 import BeautifulSoup


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

USERNAME = os.getenv("GITHUB_USERNAME", "Kaustav1409")

CONTRIBUTIONS_URL = (
    f"https://github.com/users/{USERNAME}/contributions"
)

OUTPUT_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "contributions.json"
)


# ---------------------------------------------------------
# Fetch GitHub contribution calendar
# ---------------------------------------------------------

def fetch_contribution_html() -> str:
    """Download the public contribution calendar HTML."""

    headers = {
        "User-Agent": (
            "Mozilla/5.0 "
            "(Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 "
            "(KHTML, like Gecko) "
            "Chrome/140.0 Safari/537.36"
        )
    }

    response = requests.get(
        CONTRIBUTIONS_URL,
        headers=headers,
        timeout=30,
    )

    response.raise_for_status()

    return response.text


# ---------------------------------------------------------
# Extract contribution count
# ---------------------------------------------------------

def extract_count(text: str) -> int:
    """Extract the contribution count from GitHub tooltip text."""

    if not text:
        return 0

    match = re.search(
        r"(\d[\d,]*)\s+contributions?",
        text,
        re.IGNORECASE,
    )

    if match:
        return int(
            match.group(1).replace(",", "")
        )

    if re.search(
        r"no contributions",
        text,
        re.IGNORECASE,
    ):
        return 0

    return 0


# ---------------------------------------------------------
# Parse contribution days
# ---------------------------------------------------------

def parse_contributions(html: str) -> list[dict]:
    """Extract date, count and activity level from GitHub."""

    soup = BeautifulSoup(
        html,
        "html.parser",
    )

    days = []

    cells = soup.select(
        "td.ContributionCalendar-day"
    )

    if not cells:
        raise RuntimeError(
            "Could not find contribution cells in GitHub HTML. "
            "GitHub may have changed the page structure."
        )

    # GitHub stores the exact contribution count
    # inside tool-tip elements associated with each
    # contribution cell ID.
    tooltips = {}

    for tooltip in soup.select("tool-tip[for]"):
        target_id = tooltip.get("for")
        tooltip_text = tooltip.get_text(
            " ",
            strip=True,
        )

        if target_id and tooltip_text:
            tooltips[target_id] = extract_count(
                tooltip_text
            )

    for cell in cells:
        contribution_date = cell.get(
            "data-date"
        )

        if not contribution_date:
            continue

        level_text = cell.get(
            "data-level",
            "0",
        )

        try:
            level = int(level_text)
        except ValueError:
            level = 0

        cell_id = cell.get("id")

        count = tooltips.get(
            cell_id,
            0,
        )

        days.append(
            {
                "date": contribution_date,
                "count": count,
                "level": level,
            }
        )

    if not days:
        raise RuntimeError(
            "GitHub returned no contribution days."
        )

    days.sort(
        key=lambda item: item["date"]
    )

    return days


# ---------------------------------------------------------
# Calculate statistics
# ---------------------------------------------------------

def calculate_statistics(
    days: list[dict],
) -> dict:
    """Calculate contribution statistics."""

    if not days:
        return {
            "total": 0,
            "current_streak": 0,
            "longest_streak": 0,
            "best_day": None,
            "monthly_totals": {},
        }

    total = sum(
        day["count"]
        for day in days
    )

    # -----------------------------------------------------
    # Best day
    # -----------------------------------------------------

    best_day = max(
        days,
        key=lambda day: day["count"],
    )

    # -----------------------------------------------------
    # Monthly totals
    # -----------------------------------------------------

    monthly_totals: dict[str, int] = {}

    for day in days:
        month = day["date"][:7]

        monthly_totals[month] = (
            monthly_totals.get(
                month,
                0,
            )
            + day["count"]
        )

    # -----------------------------------------------------
    # Contribution dates
    # -----------------------------------------------------

    contribution_dates = {
        date.fromisoformat(
            day["date"]
        )
        for day in days
        if day["count"] > 0
    }

    # -----------------------------------------------------
    # Streaks
    # -----------------------------------------------------

    longest_streak = calculate_longest_streak(
        contribution_dates
    )

    current_streak = calculate_current_streak(
        contribution_dates
    )

    return {
        "total": total,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "best_day": {
            "date": best_day["date"],
            "count": best_day["count"],
        },
        "monthly_totals": monthly_totals,
    }


# ---------------------------------------------------------
# Longest streak
# ---------------------------------------------------------

def calculate_longest_streak(
    contribution_dates: set[date],
) -> int:
    """Return the longest consecutive contribution streak."""

    if not contribution_dates:
        return 0

    longest = 0
    current = 0
    previous = None

    for current_date in sorted(
        contribution_dates
    ):
        if (
            previous is not None
            and current_date
            == previous + timedelta(days=1)
        ):
            current += 1
        else:
            current = 1

        longest = max(
            longest,
            current,
        )

        previous = current_date

    return longest


# ---------------------------------------------------------
# Current streak
# ---------------------------------------------------------

def calculate_current_streak(
    contribution_dates: set[date],
) -> int:
    """Return the current consecutive contribution streak."""

    if not contribution_dates:
        return 0

    today = date.today()

    # If today has no contribution, a streak may still
    # be active from yesterday.
    if today in contribution_dates:
        current_date = today

    elif (
        today - timedelta(days=1)
        in contribution_dates
    ):
        current_date = (
            today - timedelta(days=1)
        )

    else:
        return 0

    streak = 0

    while current_date in contribution_dates:
        streak += 1

        current_date -= timedelta(
            days=1
        )

    return streak


# ---------------------------------------------------------
# Save JSON
# ---------------------------------------------------------

def save_data(
    days: list[dict],
    statistics: dict,
) -> None:
    """Write contribution data to JSON."""

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    output = {
        "username": USERNAME,
        "source": CONTRIBUTIONS_URL,
        "days": days,
        "statistics": statistics,
    }

    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            output,
            file,
            indent=2,
            ensure_ascii=False,
        )

    print(
        f"Saved contribution data to: "
        f"{OUTPUT_FILE}"
    )


# ---------------------------------------------------------
# Main
# ---------------------------------------------------------

def main() -> None:
    print(
        f"Fetching GitHub contributions "
        f"for @{USERNAME}..."
    )

    html = fetch_contribution_html()

    print(
        f"Received {len(html):,} bytes from GitHub."
    )

    days = parse_contributions(html)

    print(
        f"Found {len(days)} contribution days."
    )

    statistics = calculate_statistics(
        days
    )

    print(
        f"Total contributions: "
        f"{statistics['total']:,}"
    )

    print(
        f"Current streak: "
        f"{statistics['current_streak']} days"
    )

    print(
        f"Longest streak: "
        f"{statistics['longest_streak']} days"
    )

    if statistics["best_day"]:
        print(
            f"Best day: "
            f"{statistics['best_day']['date']} "
            f"({statistics['best_day']['count']} contributions)"
        )

    save_data(
        days,
        statistics,
    )

    print("Done!")


if __name__ == "__main__":
    main()