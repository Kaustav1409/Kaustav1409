# Setup & Automation Guide — Kaustav1409 Profile

This repository powers a GitHub-compatible, cybersecurity-themed developer profile with **zero fabricated metrics**. Everything is generated locally or via scheduled GitHub Actions workflows.

---

## 1. Add Your Real Portrait Photo (Hero HUD)

To display your real photograph inside the animated cybersecurity scanner ring in `assets/hero.svg`:

1. Save a square-ish portrait photo as one of:
   - `assets/portrait.png` (recommended)
   - `assets/portrait.jpg`
   - `assets/portrait.jpeg`
   - `assets/portrait.webp`
2. Run:
   ```bash
   python scripts/generate_hero_svg.py
   ```
3. The script automatically base64-embeds your photo inside a clipped circular frame in `assets/hero.svg` (preserving your real facial identity, fully self-contained on GitHub).

---

## 2. Configure Automated Telemetry & Secrets

Open your GitHub repository → **Settings → Secrets and variables → Actions**.

### LeetCode Integration (Pre-configured)
- Default username is set to `kaustav1409` in `.github/workflows/update-profile.yml`.
- To override it later, add a **Repository Variable** (or Secret) named `LEETCODE_USERNAME`.
- The `Update Profile Telemetry` workflow fetches real Easy / Medium / Hard counts, ranking, and contest rating from `https://leetcode.com/graphql`.

### Spotify Integration (OAuth Setup — Step by Step)
> **Security rule:** Never commit Spotify tokens, client secrets, or `.env` files to git, `README.md`, or SVGs.

1. Open [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard) and create an app.
2. Under **Redirect URIs**, add `http://127.0.0.1:8888/callback` and save.
3. Copy your **Client ID** and **Client Secret**.
4. In a local PowerShell terminal, run the included helper (zero external dependencies):
   ```powershell
   $env:SPOTIFY_CLIENT_ID = "your_client_id"
   $env:SPOTIFY_CLIENT_SECRET = "your_client_secret"
   python scripts/spotify_auth_helper.py
   ```
5. Approve the requested read-only scopes:
   - `user-read-currently-playing`
   - `user-read-recently-played`
6. Paste the redirected callback URL back into the prompt to receive your `SPOTIFY_REFRESH_TOKEN`.
7. Add these three **Repository Secrets** in GitHub (**Settings → Secrets and variables → Actions**):
   - `SPOTIFY_CLIENT_ID`
   - `SPOTIFY_CLIENT_SECRET`
   - `SPOTIFY_REFRESH_TOKEN`
8. Run the **Update Spotify Terminal** workflow manually once (`Actions → Update Spotify Terminal → Run workflow`) to verify live playback rendering.

If credentials are not yet configured, `assets/spotify.svg` stays in an honest **STANDBY** state. If a later API call fails, the last valid snapshot is preserved with a **STALE CACHE** indicator.

---

## 3. Update Cadence & API Limitations

| Component | Source | Update Frequency | Notes |
| --- | --- | --- | --- |
| `assets/contributions.svg` | `github.com/users/Kaustav1409/contributions` | Every 6h (`update-profile.yml`) | Public HTML calendar; preserves last valid JSON if fetch fails. |
| `assets/activity.svg` | `api.github.com` | Every 6h (`update-profile.yml`) | Uses GitHub Actions' built-in `GITHUB_TOKEN` for reliable rate limits. |
| `assets/leetcode.svg` | `leetcode.com/graphql` | Every 6h (`update-profile.yml`) | Only active when `LEETCODE_USERNAME` is configured. |
| `assets/spotify.svg` | Spotify Web API | Every 30m (`update-spotify.yml`) | GitHub Actions cron has slight scheduling jitter (typically ±5–15 min). GitHub's camo image proxy also caches README images briefly. |

Because GitHub aggressively caches README images and Actions cron jobs are not real-time webhooks, zero-second updates are not guaranteed.

---

## 4. Local Generation Commands

Install Python dependencies:
```bash
pip install -r scripts/requirements.txt
```

Regenerate all SVG assets (no network needed for visual generators):
```bash
python scripts/generate_hero_svg.py
python scripts/generate_footer_svg.py
python scripts/generate_contributions_svg.py
python scripts/generate_cravio_card.py
python scripts/generate_hirenest_card.py
python scripts/generate_mindvault_card.py
python scripts/generate_activity_svg.py
python scripts/fetch_leetcode_stats.py
python scripts/fetch_spotify.py
```

Fetch fresh remote GitHub data (requires internet access):
```bash
python scripts/fetch_contributions.py
python scripts/fetch_github_stats.py
```

---

## 5. Security Checklist

- [x] No API keys, OAuth tokens, refresh tokens, or client secrets stored in code, SVGs, or `README.md`.
- [x] GitHub Actions uses `permissions: contents: write` only.
- [x] Missing integrations show honest **standby / config required** states with zero fabricated data.
- [x] Transient fetch failures keep previous valid JSON intact rather than overwriting with zeros.
