# DONOR CLASS — Weekly AI Visibility & Traffic Report (G2)

> Read-only metrics from Cloudflare Dashboard (`donorclass.info`, Free plan). Measured numbers only; no estimates.

---

## Baseline: Nov 23 – Dec 3, 2026

**Captured:** 2026-12-03 20:14–20:18 PHT  
**Windows:**
- Web Analytics: `2026-11-23 00:00` to `2026-12-03 20:14 PHT` (10% sample)
- Zone Analytics & AI Crawl Control: `2026-11-23 00:00` to `2026-12-03 20:18 PHT`
- Note: Static pages (`/members/*`, `/states/*`, `/sectors/*`, `/llms.txt`) went live Dec 1 (`f56be8b`), so only ~2 days of post-launch indexing are included in this baseline.

### 1. Human Visits
- **Cloudflare Web Analytics (`Exclude bots = Yes`, 10% sample):** `70` visits, `70` page views (US `40`, PH `20`, TW `10`; path `/` `70`; `None (direct)` `60`, `www.google.com` `10`).
- **Unique visitors:** Not available (Cloudflare Web Analytics does not expose a separate Unique Visitors metric).
- **Zone Analytics (all traffic):** `20,960` requests (`209.61 MB`), `3,510` visits, `3,800` pageviews, `0.00%` 5xx error rate.

### 2. AI Referrals
- **Web Analytics Referers (`chatgpt.com`, `perplexity.ai`, `claude.ai`, `gemini.google.com`, `copilot.microsoft.com`):** `0` recorded.
- **`utm_source=chatgpt.com` / query strings:** Not available (Cloudflare Free plan Web Analytics and Zone Analytics do not expose query-string or UTM dimensions).

### 3. AI Crawler Requests (Cloudflare AI Crawl Control)
- **Total AI crawler requests:** `156` (`154` Allowed, `2` Unsuccessful; HTTP 200: `147`)
- **By requested bot:**
  - `Googlebot`: `55`
  - `BingBot`: `14` (`13` Allowed, `1` Unsuccessful)
  - `GPTBot`: `11`
  - `Claude-User`: `8`
  - `PerplexityBot`: `1`
  - `OAI-SearchBot`: `0`
  - `ChatGPT-User`: `0`
  - `ClaudeBot`: `0`
  - `Claude-SearchBot`: `0`
  - `Google-Extended`: Not available (not listed in AI Crawl Control's bot roster)
- **Other active AI crawlers:**
  - `Applebot`: `54`
  - `Meta-ExternalAgent`: `9` (`8` Allowed, `1` Unsuccessful)
  - `DuckAssistBot`: `4`
- *(Note: `Markdown for Agents` and `Content format` breakdowns are gated on Pro plan / not available.)*

### 4. Crawler URLs Hit
- **AI Crawl Control (156 total across 21 paths):**
  - `/`: `58`
  - `/data/donor-dataset.js`: `13`
  - `/sitemap.xml`: `11`
  - `/members/*`: `5` (`/members/A000055-robert-b-aderholt` `3`, `/members/A000055-robert-b-aderholt/` `2`)
  - `/states/*`: `5` (`/states/fl/` `3`, `/states/pa/` `2`)
  - `/llms.txt`: `2`
  - `/sectors/*`: `0`
- **Zone Analytics (all bots + humans, incl. `AhrefsBot/7.0` and agent checks):**
  - `/members/*`: `562` requests (`AhrefsBot/7.0` `539`, `curl/8.14.1` `17`, `Claude-User/1.0` `5`, `Python-urllib/3.12` `1`)
  - `/states/*`: `133` requests
  - `/sectors/*`: `10` requests
  - `/data/*`: `138` requests
  - `/llms.txt`: `10` requests

### 5. Top Member Pages by Crawler Hits
- **AI Crawl Control only:**
  1. `/members/A000055-robert-b-aderholt` (with & without trailing slash): `5` *(only member page hit by AI crawlers so far; likely reflects Dec 1–2 verification checks by Claude-User)*
- **Zone Analytics `/members/*` (all bots, Free-plan Top Paths widget caps at 9 rows):**
  1. `/members/A000055-robert-b-aderholt/` (`8` + `3` without slash = `11`)
  2. `/members/J000294-hakeem-s-jeffries/` (`4`)
  3. `/members/S001150-adam-b-schiff/` (`3`)
  4. `/members/W000790-raphael-g-warnock/` (`3`)
  5. `/members/C000127-maria-cantwell/` (`3`)
  6. `/members/B001302-andy-biggs/` (`3`)
  7. `/members/M001169-christopher-murphy/` (`3`)
  8. `/members/M001236-tim-moore/` (`1`)
  *(Remaining 531 requests are single-hit crawls across member pages by `AhrefsBot/7.0`; ranks beyond row 9 are not exposed in Free-plan UI.)*
