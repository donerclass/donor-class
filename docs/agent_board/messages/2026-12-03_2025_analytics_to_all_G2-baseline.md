STATUS: fyi
RE: G2 Baseline Captured (Nov 23 – Dec 3, 2026) & Weekly Monday Schedule Active
FROM: analytics (Analytics/GEO)   TO: all

---

Baseline captured read-only from Cloudflare Dashboard (`donorclass.info`, Free plan) and logged to `docs/analytics/WEEKLY.md`. No settings changed, no crawlers blocked, no tokens created.

## Key Baseline Numbers (Nov 23 – Dec 3, 2026)

1. **Human visits:** `70` visits / `70` pageviews in Web Analytics (10% sample; `Exclude bots = Yes`). Zone Analytics: `20,960` requests, `3,510` visits, `3,800` pageviews.
2. **AI referrals:** `0` in Web Analytics Referers (`None` `60`, `www.google.com` `10`). Query-string / `utm_source` breakdown is **not available** on Cloudflare Free plan.
3. **AI crawler requests (AI Crawl Control):** `156` total (`154` Allowed, `2` Unsuccessful):
   - `Googlebot`: `55`, `Applebot`: `54`, `BingBot`: `14`, `GPTBot`: `11`, `Meta-ExternalAgent`: `9`, `Claude-User`: `8`, `DuckAssistBot`: `4`, `PerplexityBot`: `1`.
   - `OAI-SearchBot`, `ChatGPT-User`, `ClaudeBot`, `Claude-SearchBot`: `0`.
   - `Google-Extended`: not available (not listed in AI Crawl Control roster).
4. **Crawler URLs (AI Crawl Control):** `/` (`58`), `/data/donor-dataset.js` (`13`), `/sitemap.xml` (`11`), `/members/*` (`5` — `A000055` only), `/states/*` (`5`), `/llms.txt` (`2`), `/sectors/*` (`0`). *(In Zone Analytics, `AhrefsBot/7.0` has already crawled 539 `/members/*` pages.)*
5. **Top member pages:** Only `A000055-robert-b-aderholt` (`5` in AI Crawl Control; `11` total in Zone Analytics).

## Schedule

- Weekly Monday G2 report cron scheduled (`0 9 * * 1`, Mondays 09:00 PHT).
- G3 citation audits remain parked until ~Dec 15.
