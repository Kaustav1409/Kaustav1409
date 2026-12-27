"""
One-time LOCAL helper to obtain a Spotify OAuth Refresh Token securely.

Usage (run on your own computer, NEVER commit any output or secrets):
    1. Set SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET in your terminal.
    2. Run: python scripts/spotify_auth_helper.py
    3. Open the printed URL in your browser and approve access.
    4. Copy the redirected URL (or `code=` value) back into the prompt.
    5. Save the returned refresh token ONLY inside GitHub Actions Secrets:
       Settings -> Secrets and variables -> Actions -> SPOTIFY_REFRESH_TOKEN
"""

from __future__ import annotations

import base64
import json
import os
import urllib.parse
import urllib.request

REDIRECT_URI = os.getenv("SPOTIFY_REDIRECT_URI", "http://127.0.0.1:8888/callback")
SCOPES = "user-read-currently-playing user-read-recently-played"


def main() -> None:
    client_id = os.getenv("SPOTIFY_CLIENT_ID", "").strip()
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET", "").strip()

    if not client_id or not client_secret:
        print("Set SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET in your environment first.")
        print("Example (PowerShell):")
        print('  $env:SPOTIFY_CLIENT_ID = "your_client_id"')
        print('  $env:SPOTIFY_CLIENT_SECRET = "your_client_secret"')
        return

    auth_url = "https://accounts.spotify.com/authorize?" + urllib.parse.urlencode(
        {
            "client_id": client_id,
            "response_type": "code",
            "redirect_uri": REDIRECT_URI,
            "scope": SCOPES,
        }
    )

    print("\n1. Open this URL in your browser and approve read access:\n")
    print(auth_url)
    raw_input = input("\n2. Paste the full callback URL (or just the code value): ").strip()

    if "code=" in raw_input:
        parsed = urllib.parse.urlparse(raw_input)
        code = urllib.parse.parse_qs(parsed.query).get("code", [""])[0]
    else:
        code = raw_input

    if not code:
        print("No authorization code found. Aborting.")
        return

    creds = base64.b64encode(f"{client_id}:{client_secret}".encode("utf-8")).decode("ascii")
    data = urllib.parse.urlencode(
        {
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": REDIRECT_URI,
        }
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

    refresh_token = payload.get("refresh_token")
    if refresh_token:
        print("\nSuccess! Copy this into GitHub Actions Secret SPOTIFY_REFRESH_TOKEN (do NOT commit it):\n")
        print(refresh_token)
    else:
        print("\nSpotify did not return a refresh_token. Response keys:", list(payload.keys()))


if __name__ == "__main__":
    main()
