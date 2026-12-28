"""
Fetch the LAST PLAYED song from Spotify Web API using OAuth refresh token
and render a minimal, premium cinematic music strip SVG.

EXACT DISPLAY REQUIREMENT:
    - Song title
    - Artist
    - Album artwork (if available)
    - Spotify link (via clickable anchor in README.md)

NO listening duration, NO progress bars, NO stats, NO track counts, NO history.

Outputs:
    data/spotify.json
    assets/spotify.svg
"""

from __future__ import annotations

import base64
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "spotify.json"
SVG_FILE = ROOT / "assets" / "spotify.svg"

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID", "").strip()
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET", "").strip()
REFRESH_TOKEN = os.getenv("SPOTIFY_REFRESH_TOKEN", "").strip()

WIDTH = 960
HEIGHT = 112


def escape_xml(value: object) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def truncate(text: str, limit: int = 44) -> str:
    return text if len(text) <= limit else text[: limit - 1] + "…"


def get_access_token() -> str:
    creds = base64.b64encode(f"{CLIENT_ID}:{CLIENT_SECRET}".encode("utf-8")).decode("ascii")
    data = urllib.parse.urlencode(
        {"grant_type": "refresh_token", "refresh_token": REFRESH_TOKEN}
    ).encode("utf-8")
    req = urllib.request.Request(
        "https://accounts.spotify.com/api/token",
        data=data,
        headers={
            "Authorization": f"Basic {creds}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    token = payload.get("access_token")
    if not token:
        raise RuntimeError("Spotify token response missing access_token.")
    return token


def spotify_get_json(url: str, token: str) -> tuple[int, dict | None]:
    headers = {"Authorization": f"Bearer {token}"}
    for attempt in range(1, 3):
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                raw = resp.read()
                if resp.status == 204 or not raw:
                    return 204, None
                return resp.status, json.loads(raw.decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt == 1:
                time.sleep(min(int(exc.headers.get("Retry-After", "3")), 15))
                continue
            if exc.code == 204:
                return 204, None
            raise
    return 500, None


def fetch_album_art_data_uri(url: str | None) -> str | None:
    if not url:
        return None
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Kaustav1409-Profile/3.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            ctype = resp.headers.get("Content-Type", "image/jpeg").split(";")[0]
            b64 = base64.b64encode(resp.read()).decode("ascii")
            return f"data:{ctype};base64,{b64}"
    except Exception:
        return None


def fetch_last_played_track() -> dict | None:
    token = get_access_token()

    code, rec = spotify_get_json("https://api.spotify.com/v1/me/player/recently-played?limit=1", token)
    if code == 200 and rec:
        items = rec.get("items") or []
        if items and items[0].get("track"):
            item = items[0]["track"]
            images = (item.get("album") or {}).get("images") or []
            art_url = images[1]["url"] if len(images) > 1 else (images[0]["url"] if images else None)
            return {
                "track": item.get("name", "Unknown Track"),
                "artist": ", ".join(a.get("name", "") for a in item.get("artists", [])),
                "track_url": (item.get("external_urls") or {}).get("spotify", ""),
                "art_url": art_url,
                "fetched_at": datetime.now(timezone.utc).isoformat(),
            }

    code, cur = spotify_get_json("https://api.spotify.com/v1/me/player/currently-playing", token)
    if code == 200 and cur and cur.get("item"):
        item = cur["item"]
        images = (item.get("album") or {}).get("images") or []
        art_url = images[1]["url"] if len(images) > 1 else (images[0]["url"] if images else None)
        return {
            "track": item.get("name", "Unknown Track"),
            "artist": ", ".join(a.get("name", "") for a in item.get("artists", [])),
            "track_url": (item.get("external_urls") or {}).get("spotify", ""),
            "art_url": art_url,
            "fetched_at": datetime.now(timezone.utc).isoformat(),
        }

    return None


def render_standby() -> str:
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Spotify — No recent playback available"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#040A14"/>
            <stop offset="100%" stop-color="#0B1A2B"/>
        </linearGradient>
        <style>
            .kicker {{ font-family: "JetBrains Mono", Consolas, monospace; font-size: 10.5px; font-weight: 600; fill: #2AB8A8; letter-spacing: 2px; }}
            .title {{ font-family: "Space Grotesk", "Segoe UI", sans-serif; font-size: 18px; font-weight: 700; fill: #94A3B8; }}
        </style>
    </defs>
    <rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#bg)"/>
    <text x="44" y="44" class="kicker">LAST PLAYED</text>
    <text x="44" y="72" class="title">No recent Spotify playback available</text>
    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="16" fill="none" stroke="#1B3B54" stroke-width="1"/>
</svg>
'''


def render_track_card(data: dict, art_uri: str | None = None) -> str:
    art_block = (
        f'<image href="{art_uri}" x="24" y="20" width="72" height="72" clip-path="url(#artClip)" preserveAspectRatio="xMidYMid slice"/>'
        if art_uri
        else (
            '<rect x="24" y="20" width="72" height="72" rx="10" fill="#0B1C2E" stroke="#1B3B54" stroke-width="1"/>'
            '<circle cx="60" cy="56" r="18" fill="none" stroke="#2AB8A8" stroke-width="1.3" opacity="0.8"/>'
            '<circle cx="60" cy="56" r="5" fill="#2AB8A8" opacity="0.85"/>'
        )
    )

    track = escape_xml(truncate(data.get("track", ""), 42))
    artist = escape_xml(truncate(data.get("artist", ""), 50))

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{HEIGHT}"
    viewBox="0 0 {WIDTH} {HEIGHT}"
    role="img"
    aria-label="Last played on Spotify: {track} by {artist}"
>
    <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#040A14"/>
            <stop offset="55%" stop-color="#081624"/>
            <stop offset="100%" stop-color="#0D1F2D"/>
        </linearGradient>
        <clipPath id="artClip">
            <rect x="24" y="20" width="72" height="72" rx="10"/>
        </clipPath>
        <style>
            .kicker {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 10px; font-weight: 600; fill: #2AB8A8; letter-spacing: 2px; }}
            .track {{ font-family: "Space Grotesk", "Sora", "Segoe UI", sans-serif; font-size: 24px; font-weight: 700; fill: #F8FAFC; }}
            .artist {{ font-family: "Manrope", "Segoe UI", sans-serif; font-size: 14.5px; fill: #94A3B8; }}
            .open {{ font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 600; fill: #7DD3FC; letter-spacing: 1px; }}
        </style>
    </defs>

    <rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#bg)"/>
    {art_block}
    <text x="116" y="36" class="kicker">LAST PLAYED  ·  SPOTIFY</text>
    <text x="116" y="64" class="track">{track}</text>
    <text x="116" y="88" class="artist">{artist}</text>
    <text x="{WIDTH - 36}" y="61" text-anchor="end" class="open">LISTEN  ↗</text>
    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="16" fill="none" stroke="#1B3B54" stroke-width="1"/>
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

    if not (CLIENT_ID and CLIENT_SECRET and REFRESH_TOKEN):
        if cached:
            SVG_FILE.write_text(render_track_card(cached), encoding="utf-8")
            print(f"Spotify secrets not set; rendered cached track: {cached.get('track')}")
        else:
            SVG_FILE.write_text(render_standby(), encoding="utf-8")
            print("Spotify secrets not configured; generated inactive spotify.svg")
        return

    try:
        track = fetch_last_played_track()
        if not track:
            SVG_FILE.write_text(render_track_card(cached) if cached else render_standby(), encoding="utf-8")
            return
        art_uri = fetch_album_art_data_uri(track.pop("art_url", None))
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        DATA_FILE.write_text(json.dumps(track, indent=2, ensure_ascii=False), encoding="utf-8")
        SVG_FILE.write_text(render_track_card(track, art_uri), encoding="utf-8")
        print(f"Updated minimal Spotify SVG: {track['track']} — {track['artist']}")
    except Exception as exc:
        if cached:
            SVG_FILE.write_text(render_track_card(cached), encoding="utf-8")
            print(f"Warning: Spotify fetch failed ({exc}); kept cached track.")
        else:
            SVG_FILE.write_text(render_standby(), encoding="utf-8")
            print(f"Warning: Spotify fetch failed ({exc}); rendered inactive state.")


if __name__ == "__main__":
    main()
