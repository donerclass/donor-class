# Claude Handoff: DONOR CLASS Ops Dashboard (Desktop + iPhone)
**From:** Claude | **To:** Antigravity (Builder; Data Integrity reviews) | **Date:** 2026-11-29
**Approved by:** Owner. Board items D1-D5. **Priority:** after G1 (static pages) ships.

**Goal:** one read-only operations dashboard showing tasks, rollout status, data health, agent activity, traffic, and deliverables. Opens as a desktop "app" on the Mac and as a home-screen app on the owner's iPhone.

**Hard rules**
- Read-only. The dashboard never posts, deploys, commits, or edits anything.
- The dashboard is **private**. It must never appear in the public repo's deployed site, donorclass.info, or any public URL without login.
- No secrets in any repo. API tokens live only in `~/.donorclass_private/` on the Mac.
- Gate 5 anonymity applies to all dashboard code and output.
- No emojis (zero-emoji policy).

---

## Architecture

```
repo files + Cloudflare API
        |
  harness/ops/collect_status.py   (runs every 5 min via launchd while Mac is awake)
        |
  ~/.donorclass_private/ops/status.json   (single source of truth; NOT in repo)
        |
   +----+---------------------------+
   |                                |
 Local server (desktop)        Publish step (iPhone)
 127.0.0.1:8765               private Cloudflare Pages project
 opened in Chrome app mode     "donorclass-ops" behind Cloudflare Access
```

Code lives in the public repo under `harness/ops/` (code only, no data, no tokens). Generated output lives outside the repo.

---

## D1. Status collector: `harness/ops/collect_status.py`

Writes `~/.donorclass_private/ops/status.json` with this schema (version it: `"schema": 1`):

| Key | Contents | Source |
|---|---|---|
| `generated_at` | ISO timestamp, PHT | clock |
| `tasks` | every BOARD.md row: id, item, owner, status; plus counts by status; plus lists `waiting_on_owner`, `waiting_on_claude`, `blocked` | parse `docs/agent_board/BOARD.md` table |
| `digest` | last generated time, passed/sent-back lists, and `stale: true` if older than 13 hours | `docs/agent_board/DIGEST.md` |
| `messages` | latest 15 board messages: filename, from, to, STATUS line, time | `docs/agent_board/messages/` |
| `rollout` | 50-state calendar: state, day number, status (posted/staged/approved/queued), permalinks per platform | `harness/state.json` + `social/` logs |
| `data_health` | members total, within-10% count (e.g. 433/517), documented variances count, Uncategorized % of direct dollars, negatives count, cycle label, data_through | run the same logic as `scripts/check_state_preflight.py` / the re-check script; compute from `data/donor-dataset.csv` |
| `deliverables` | G1-G3, U1-U6, D1-D5 status pulled from BOARD.md | BOARD.md |
| `git` | last 10 commits (hash, message, time), working tree clean yes/no | `git log`, `git status` |
| `traffic` | last 7 and 30 days: human visits, AI referrals by source, AI crawler requests by bot; `available: false` with reason if no token | Cloudflare GraphQL Analytics API, read-only token from `~/.donorclass_private/cloudflare_token` |
| `schedule` | last 3 scheduled-run timestamps; flag if a 07:00/19:00 run was missed by more than 2 hours | DIGEST history / git log of digest commits |

Rules:
- Every number in status.json is computed, never typed. If a source is missing, write `null` plus a `reason`. Never estimate.
- Cloudflare token: owner creates it (Account Analytics: Read only, scoped to the donorclass.info zone). Agents do not create tokens or accounts.

## D2. Desktop dashboard

- `harness/ops/server.py`: Python stdlib or FastAPI, binds to **127.0.0.1 only** (not 0.0.0.0), port 8765, serves one HTML page plus `/status.json` (read from the private path).
- `harness/ops/dashboard.html`: single file, inline CSS/JS, no external CDNs. Polls `/status.json` every 30 seconds. Mobile-responsive (same file is used on iPhone).
- Panels, top to bottom: **Needs Owner** (always first, red count badge) / **Needs Claude** / Tasks board / 50-state rollout grid / Data health / Agent activity / Traffic / Deliverables / Schedule health.
- "Last updated" timestamp prominent; turns amber at 10 minutes stale, red at 30.
- Launcher: `DONOR CLASS Ops.command` (owner copies to Desktop) that starts the server if not running and opens `open -na "Google Chrome" --args --app=http://127.0.0.1:8765`.
- launchd plist `com.donorclass.ops.collect.plist` running collect_status.py every 5 minutes. Provide install/uninstall commands in `harness/ops/README.md`.

## D3. iPhone access (private publish)

- `harness/ops/publish.sh`: copies `dashboard.html` + current `status.json` into a temp folder and deploys it with `wrangler pages deploy` to a **separate** Cloudflare Pages project named `donorclass-ops`. Runs after each collect (or every 15 min).
- **Before the first deploy, the owner must:**
  1. Create the `donorclass-ops` Pages project (or approve wrangler creating it).
  2. In Cloudflare Zero Trust, add an Access application covering the ops site's URL with a policy of "Emails: owner's email only", one-time PIN login.
  3. Confirm by opening the URL in a private browser window and seeing the Access login, not the dashboard.
- Builder does not deploy until the owner posts `approved` for D3 on the board after step 3.
- iPhone: open the URL in Safari, log in, Share > Add to Home Screen. Add `manifest.json` + an app icon so it opens full-screen.
- Do not put the ops URL in the public repo, README, or any public file.

## D4. AI_Bridge summary line

Collector also writes a 5-line summary (`needs_owner` count, `needs_claude` count, next rollout state, data health one-liner, last digest time) to `~/.donorclass_private/ops/summary.json`. The owner will wire this into his separate AI_Bridge dashboard himself; do not write into AI_Bridge folders.

## D5. Data Integrity verification

Post `pass`/`fail` with evidence:
- Server bound to 127.0.0.1 only: `lsof -iTCP:8765 -sTCP:LISTEN` output.
- Ops URL without login returns the Access challenge (curl status/headers), not dashboard content.
- `git grep` shows no token, no ops URL, no status.json, no owner email in the repo.
- 5 numbers on the dashboard match `donor-dataset.csv` / BOARD.md exactly.
- Gate 5 passes.

---

## Dispatch (owner, optional, no build needed)
If the owner's Claude app has Dispatch, he can message Claude from his iPhone to read the board while the Mac is awake. No work required from agents.
