"""
Fetch real public GitHub profile stats, repositories, and recent events.

Uses GitHub REST API v3. Optional GITHUB_TOKEN env var raises rate limits.
Never fabricates data; keeps existing JSON on transient failures.

Output:
    data/github_stats.json
"""

from __future__ import annotations

import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests


USERNAME = os.getenv("GITHUB_USERNAME", "Kaustav1409")
TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
API_BASE = "https://api.github.com"
OUTPUT_FILE = Path(__file__).resolve().parent.parent / "data" / "github_stats.json"
MAX_RETRIES = 3


def build_headers() -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Kaustav1409-Profile-Updater",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    return headers


def api_get(url: str, params: dict | None = None) -> dict | list:
    headers = build_headers()
    last_error: Exception | None = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            resp = requests.get(url, headers=headers, params=params, timeout=30)
            if resp.status_code in (403, 429):
                remaining = resp.headers.get("X-RateLimit-Remaining")
                if remaining == "0":
                    raise RuntimeError("GitHub API rate limit exhausted.")
                wait = min(30, 5 * attempt)
                print(f"HTTP {resp.status_code}. Waiting {wait}s...")
                time.sleep(wait)
                continue
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException as exc:
            last_error = exc
            if attempt < MAX_RETRIES:
                time.sleep(3 * attempt)
    raise RuntimeError(f"GitHub API request failed for {url}: {last_error}")


def summarize_event(event: dict) -> dict | None:
    etype = event.get("type", "")
    repo = (event.get("repo") or {}).get("name", "")
    created = event.get("created_at", "")
    payload = event.get("payload") or {}

    if etype == "PushEvent":
        commits = payload.get("commits") or []
        msg = commits[0].get("message", "").splitlines()[0] if commits else ""
        count = len(commits) or payload.get("size", 1)
        summary = f"Pushed {count} commit(s) to {repo}"
        if msg:
            summary = f"{summary}: {msg[:44]}"
        return {"type": "PUSH", "repo": repo, "summary": summary, "created_at": created}

    if etype == "PullRequestEvent":
        action = payload.get("action", "updated").capitalize()
        title = (payload.get("pull_request") or {}).get("title", "")
        summary = f"{action} PR in {repo}" + (f": {title[:36]}" if title else "")
        return {"type": "PR", "repo": repo, "summary": summary, "created_at": created}

    if etype == "IssuesEvent":
        action = payload.get("action", "updated").capitalize()
        title = (payload.get("issue") or {}).get("title", "")
        summary = f"{action} issue in {repo}" + (f": {title[:36]}" if title else "")
        return {"type": "ISSUE", "repo": repo, "summary": summary, "created_at": created}

    if etype == "ReleaseEvent":
        tag = (payload.get("release") or {}).get("tag_name", "")
        return {
            "type": "RELEASE",
            "repo": repo,
            "summary": f"Released {tag} in {repo}".strip(),
            "created_at": created,
        }

    if etype == "CreateEvent":
        ref_type = payload.get("ref_type", "repo")
        ref = payload.get("ref") or ""
        return {
            "type": "CREATE",
            "repo": repo,
            "summary": f"Created {ref_type} {ref} in {repo}".strip(),
            "created_at": created,
        }

    if etype == "WatchEvent":
        return {"type": "STAR", "repo": repo, "summary": f"Starred {repo}", "created_at": created}

    return None


def main() -> None:
    print(f"Fetching GitHub stats for @{USERNAME}...")
    try:
        user = api_get(f"{API_BASE}/users/{USERNAME}")
        repos: list[dict] = []
        page = 1
        while True:
            batch = api_get(
                f"{API_BASE}/users/{USERNAME}/repos",
                params={"per_page": 100, "page": page, "sort": "updated", "type": "owner"},
            )
            if not batch:
                break
            repos.extend(batch)
            if len(batch) < 100:
                break
            page += 1
        events_raw = api_get(
            f"{API_BASE}/users/{USERNAME}/events/public",
            params={"per_page": 30},
        )

        total_stars = sum(int(r.get("stargazers_count", 0)) for r in repos if not r.get("fork"))
        total_forks = sum(int(r.get("forks_count", 0)) for r in repos if not r.get("fork"))

        # Aggregate real byte-level language usage across non-fork owned repos.
        languages: dict[str, int] = {}
        for r in repos:
            if r.get("fork"):
                continue
            lang_url = r.get("languages_url")
            if not lang_url:
                continue
            try:
                lang_map = api_get(lang_url)
                if isinstance(lang_map, dict):
                    for lang_name, byte_count in lang_map.items():
                        languages[lang_name] = languages.get(lang_name, 0) + int(byte_count)
            except Exception as lang_exc:
                print(f"Warning: could not fetch languages for {r.get('name')}: {lang_exc}")

        recent_repos = [
            {
                "name": r.get("name"),
                "url": r.get("html_url"),
                "language": r.get("language"),
                "stars": int(r.get("stargazers_count", 0)),
                "updated_at": r.get("pushed_at") or r.get("updated_at"),
                "description": (r.get("description") or "")[:90],
            }
            for r in repos[:5]
        ]

        recent_events: list[dict] = []
        pr_count = 0
        issue_count = 0
        for ev in events_raw:
            etype = ev.get("type")
            if etype == "PullRequestEvent":
                pr_count += 1
            elif etype == "IssuesEvent":
                issue_count += 1
            item = summarize_event(ev)
            if item and len(recent_events) < 6:
                recent_events.append(item)

        output = {
            "username": USERNAME,
            "fetched_at": datetime.now(timezone.utc).isoformat(),
            "stats": {
                "public_repos": int(user.get("public_repos", 0)),
                "followers": int(user.get("followers", 0)),
                "following": int(user.get("following", 0)),
                "total_stars": total_stars,
                "total_forks": total_forks,
                "recent_prs": pr_count,
                "recent_issues": issue_count,
            },
            "languages": dict(sorted(languages.items(), key=lambda kv: kv[1], reverse=True)),
            "recent_repos": recent_repos,
            "recent_events": recent_events,
        }

        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_FILE.write_text(
            json.dumps(output, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        print(f"Saved GitHub stats to: {OUTPUT_FILE}")
    except Exception as exc:
        if OUTPUT_FILE.exists():
            print(f"Warning: {exc}. Keeping existing {OUTPUT_FILE} intact.")
            return
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
