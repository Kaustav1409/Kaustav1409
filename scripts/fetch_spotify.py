"""
Fetch currently playing or recently played track from Spotify Web API
and render a premium cyber-ops music terminal SVG.

Zero external dependencies required (uses Python stdlib urllib).
Credentials MUST be supplied via environment variables / GitHub Actions Secrets:
    SPOTIFY_CLIENT_ID
    SPOTIFY_CLIENT_SECRET
    SPOTIFY_REFRESH_TOKEN

NEVER commit tokens, client secrets, or .env files to git.

Outputs:
    data/spotify.json (non-sensitive track metadata only)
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


def escape_xml(value: object) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def truncate(text: str, limit: int = 38) -> str:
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
                retry_after = int(exc.headers.get("Retry-After", "3"))
                time.sleep(min(retry_after, 15))
                continue
            if exc.code == 204:
                return 204, None
            raise
    return 500, None


def fetch_album_art_data_uri(url: str | None) -> str | None:
    if not url:
        return None
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Kaustav1409-Profile/2.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            content_type = resp.headers.get("Content-Type", "image/jpeg").split(";")[0]
            encoded = base64.b64encode(resp.read()).decode("ascii")
            return f"data:{content_type};base64,{encoded}"
    except Exception:
        return None


def extract_track_metadata(item: dict, status: str, is_playing: bool) -> dict:
    images = (item.get("album") or {}).get("images") or []
    art_url = images[1]["url"] if len(images) > 1 else (images[0]["url"] if images else None)
    return {
        "status": status,
        "is_playing": is_playing,
        "track": item.get("name", "Unknown Track"),
        "artist": ", ".join(a.get("name", "") for a in item.get("artists", [])),
        "album": (item.get("album") or {}).get("name", ""),
        "track_url": (item.get("external_urls") or {}).get("spotify", ""),
        "art_url": art_url,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
    }


def fetch_spotify_track() -> dict | None:
    token = get_access_token()

    code, cur = spotify_get_json("https://api.spotify.com/v1/me/player/currently-playing", token)
    if code == 200 and cur and cur.get("item"):
        is_playing = bool(cur.get("is_playing"))
        return extract_track_metadata(cur["item"], "NOW PLAYING" if is_playing else "PAUSED", is_playing)

    code, rec = spotify_get_json("https://api.spotify.com/v1/me/player/recently-played?limit=1", token)
    if code == 200 and rec:
        items = rec.get("items") or []
        if items and items[0].get("track"):
            return extract_track_metadata(items[0]["track"], "RECENTLY PLAYED", False)

    return None


def render_standby() -> str:
    height = 112
    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{height}"
    viewBox="0 0 {WIDTH} {height}"
    role="img"
    aria-label="Spotify listening module in standby — OAuth not yet connected"
>
    <defs>
        <linearGradient id="spBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="60%" stop-color="#081224"/>
            <stop offset="100%" stop-color="#110E2D"/>
        </linearGradient>
        <linearGradient id="topLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#00E7A4" stop-opacity="0.88"/>
            <stop offset="55%" stop-color="#8B5CF6" stop-opacity="0.72"/>
            <stop offset="100%" stop-color="#22D3EE" stop-opacity="0.25"/>
        </linearGradient>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #00E7A4; letter-spacing: 1.4px; }}
            .pill {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 700; fill: #8CA9C7; letter-spacing: 0.8px; }}
            .msg {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 16px; font-weight: 600; fill: #DCEBFF; }}
            .sub {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 13.5px; fill: #8CA9C7; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="18" fill="url(#spBg)" stroke="#1D3B5E" stroke-width="1.4"/>
    <line x1="28" y1="2" x2="{WIDTH - 28}" y2="2" stroke="url(#topLine)" stroke-width="2.5"/>

    <text x="34" y="38" class="eyebrow">SPOTIFY LISTENING TERMINAL</text>
    <rect x="{WIDTH - 166}" y="20" width="132" height="26" rx="6" fill="#0B1C31" stroke="#4B6480" stroke-width="1"/>
    <text x="{WIDTH - 100}" y="37" text-anchor="middle" class="pill">STANDBY</text>
    <text x="34" y="70" class="msg">Connect Spotify OAuth secrets to show live or recently played tracks.</text>
    <text x="34" y="92" class="sub">See SETUP.md for step-by-step authorization  ·  Zero fabricated playback data</text>
</svg>
'''


def render_track_card(data: dict, art_uri: str | None = None, stale: bool = False) -> str:
    height = 200
    is_playing = bool(data.get("is_playing")) and not stale
    status = "STALE CACHE" if stale else data.get("status", "RECENTLY PLAYED")
    status_color = "#FFBD2E" if stale else ("#00E7A4" if is_playing else "#48D7FF")
    updated = (data.get("fetched_at") or "")[:16].replace("T", " ")

    art_block = (
        f'<image href="{art_uri}" x="34" y="64" width="108" height="108" clip-path="url(#artClip)" preserveAspectRatio="xMidYMid slice"/>'
        if art_uri
        else '<rect x="34" y="64" width="108" height="108" rx="12" fill="#0D223D" stroke="#1F456F"/><text x="88" y="123" text-anchor="middle" class="eyebrow">AUDIO</text>'
    )

    eq_bars = []
    for idx in range(10):
        bx = 782 + idx * 13
        if is_playing:
            heights = ["8;30;14;38;8", "20;8;34;12;20", "14;38;8;26;14"][idx % 3]
            eq_bars.append(
                f'<rect x="{bx}" y="120" width="7" height="22" rx="3" fill="{status_color}">'
                f'<animate attributeName="height" values="{heights}" dur="{1.0 + idx * 0.09:.2f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y" values="148;116;134;108;148" dur="{1.0 + idx * 0.09:.2f}s" repeatCount="indefinite"/>'
                f"</rect>"
            )
        else:
            heights = ["6;18;9;14;6", "12;6;20;10;12", "8;16;6;14;8"][idx % 3]
            eq_bars.append(
                f'<rect x="{bx}" y="128" width="7" height="16" rx="3" fill="#48D7FF" opacity="0.5">'
                f'<animate attributeName="height" values="{heights}" dur="{2.2 + idx * 0.14:.2f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y" values="144;132;140;136;144" dur="{2.2 + idx * 0.14:.2f}s" repeatCount="indefinite"/>'
                f"</rect>"
            )

    return f'''<svg
    xmlns="http://www.w3.org/2000/svg"
    width="{WIDTH}"
    height="{height}"
    viewBox="0 0 {WIDTH} {height}"
    role="img"
    aria-label="Spotify {escape_xml(status)}: {escape_xml(data.get('track', ''))}"
>
    <defs>
        <linearGradient id="spBg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#040812"/>
            <stop offset="58%" stop-color="#081224"/>
            <stop offset="100%" stop-color="#110E2D"/>
        </linearGradient>
        <linearGradient id="topLine" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#00E7A4" stop-opacity="0.9"/>
            <stop offset="55%" stop-color="#8B5CF6" stop-opacity="0.75"/>
            <stop offset="100%" stop-color="#22D3EE" stop-opacity="0.3"/>
        </linearGradient>
        <clipPath id="artClip">
            <rect x="34" y="64" width="108" height="108" rx="12"/>
        </clipPath>
        <style>
            .eyebrow {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 12px; font-weight: 700; fill: #00E7A4; letter-spacing: 1.4px; }}
            .pill {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 0.8px; }}
            .track {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 26px; font-weight: 800; fill: #E6F2FF; }}
            .artist {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 17px; fill: #48D7FF; }}
            .album {{ font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif; font-size: 14px; fill: #9EC0E0; }}
            .footer {{ font-family: "Cascadia Code", Consolas, monospace; font-size: 11px; fill: #7E9AB8; }}
        </style>
    </defs>

    <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="18" fill="url(#spBg)" stroke="#1D3B5E" stroke-width="1.4"/>
    <line x1="28" y1="2" x2="{WIDTH - 28}" y2="2" stroke="url(#topLine)" stroke-width="2.5"/>

    <text x="34" y="38" class="eyebrow">SPOTIFY LISTENING TERMINAL</text>
    <rect x="{WIDTH - 196}" y="20" width="162" height="24" rx="6" fill="#0B1C31" stroke="{status_color}" stroke-width="1" stroke-opacity="0.7"/>
    <text x="{WIDTH - 115}" y="36" text-anchor="middle" class="pill" fill="{status_color}">{escape_xml(status)}</text>
    <line x1="34" y1="52" x2="{WIDTH - 34}" y2="52" stroke="#1A3556" stroke-width="1"/>

    {art_block}
    <rect x="34" y="64" width="108" height="108" rx="12" fill="none" stroke="#1F456F" stroke-width="1.2"/>

    <text x="168" y="96" class="track">{escape_xml(truncate(data.get("track", ""), 32))}</text>
    <text x="168" y="126" class="artist">{escape_xml(truncate(data.get("artist", ""), 40))}</text>
    <text x="168" y="154" class="album">{escape_xml(truncate(data.get("album", ""), 44))}</text>
    {"".join(eq_bars)}

    <text x="34" y="190" class="footer">UPDATED {escape_xml(updated)} UTC  ·  SOURCE: Spotify Web API</text>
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
            SVG_FILE.write_text(render_track_card(cached, stale=True), encoding="utf-8")
            print("Spotify secrets not configured; rendered cached snapshot.")
        else:
            SVG_FILE.write_text(render_standby(), encoding="utf-8")
            print("Spotify secrets not configured; generated standby spotify.svg")
        return

    try:
        track = fetch_spotify_track()
        if not track:
            if cached:
                SVG_FILE.write_text(render_track_card(cached, stale=True), encoding="utf-8")
            else:
                SVG_FILE.write_text(render_standby(), encoding="utf-8")
            print("No Spotify playback data available.")
            return
        art_uri = fetch_album_art_data_uri(track.pop("art_url", None))
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        DATA_FILE.write_text(json.dumps(track, indent=2, ensure_ascii=False), encoding="utf-8")
        SVG_FILE.write_text(render_track_card(track, art_uri, stale=False), encoding="utf-8")
        print(f"Updated Spotify SVG: {track['status']} — {track['track']}")
    except Exception as exc:
        if cached:
            SVG_FILE.write_text(render_track_card(cached, stale=True), encoding="utf-8")
            print(f"Warning: Spotify update failed ({exc}). Kept cached snapshot.")
        else:
            SVG_FILE.write_text(render_standby(), encoding="utf-8")
            print(f"Warning: Spotify update failed ({exc}). Rendered standby card.")


if __name__ == "__main__":
    main()
