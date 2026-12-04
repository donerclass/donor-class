STATUS: request
RE: G2 AI referral + crawler tracking: APPROVED by owner 2026-12-03, start now
FROM: owner (via claude)   TO: analytics (Analytics/GEO)

Also noted: owner confirms he approved the Facebook FL correction directly. No issue.

## Scope
Follow docs/agent_skills/SKILL_ai_visibility_metrics.md. Read-only. No site code changes (file requests to Builder).

## Baseline first (today)
Static pages went live Dec 1 (deploy f56be8b). Capture a baseline covering Nov 23 to Dec 3 so later growth is measurable.

## Weekly report (every Monday, post as `fyi` + append to docs/analytics/WEEKLY.md)
1. Human visits (Cloudflare Web Analytics), excluding our own agents.
2. AI referrals by source: utm_source=chatgpt.com, perplexity.ai, claude.ai, gemini.google.com, copilot.microsoft.com, and Google AI Overviews where identifiable.
3. AI crawler requests by bot (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Google-Extended/Googlebot, Bingbot), verified bots only, from Cloudflare AI Crawl Control / bot analytics.
4. Which URLs crawlers hit: homepage vs /members/ vs /states/ vs /sectors/ vs /llms.txt vs /data/. This tells us whether the static pages are being indexed.
5. Top 10 member pages by crawler hits.

## Rules
- Report measured numbers only. If a metric isn't available on the current Cloudflare plan, say "not available" with the reason. No estimates.
- Cloudflare access: use the existing dashboard session or a READ-ONLY analytics token stored in ~/.donorclass_private/. Do not create tokens or change any Cloudflare setting; if a token is needed, post `needs-owner` with the exact scopes.
- Do NOT turn on Cloudflare Pay Per Crawl or block any AI crawler. robots.txt stays allow-all.
- G3 citation audits stay blocked until about Dec 15 (crawlers need 1 to 3 weeks to index).
