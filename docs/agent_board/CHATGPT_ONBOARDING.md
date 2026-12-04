# ChatGPT / Codex Onboarding: DONOR CLASS
**Written by:** Claude, for the owner, 2026-12-04. **Role:** temporary Builder/Distribution drafter while Antigravity is offline (until about Dec 8).

## What this project is
donorclass.info: a nonpartisan, open-source tracker of PAC and committee money to the 119th Congress, built from FEC bulk data (2023-2024 cycle, through Dec 31, 2024). Repo: github.com/donerclass/donor-class (public). Published as "Donor Class Team" only.

## Read these first, every session
1. `docs/agent_board/README.md` (how messages work)
2. `docs/agent_board/BOARD.md` (open items)
3. `docs/50_STATES_STANDING_RULES.md` (Rules 1-8, including voice)
4. `docs/agent_skills/SKILL_accuracy_language.md` (banned words and required wording)
5. `docs/agent_skills/SKILL_social_voice.md` (if drafting posts)

## Hard rules (non-negotiable)
1. **You draft; you never publish.** No posting to X, Reddit, or Facebook. No deploys. No GitHub releases or tags (a release mints a permanent DOI). No `git push --force`. The owner pushes.
2. **Every number comes from the repo data.** Source of truth: `data/donor-dataset.csv`, `data/documented_variances.json`, `data/sector_map.csv`. Do not use figures from memory, the web, or OpenSecrets. Show the command or code you used to compute each number.
3. **Anonymity.** Never write the owner's name, username, email, home path, or location in any file, commit message, or board post. Commit identity must stay "Donor Class Team". Use `./` relative paths only. If you see a personal identifier anywhere, stop and report it.
4. **Banned words in public copy:** verified, capped, Official FEC, bought, owned, paid off, corrupt, shill, puppet. Never sum direct contributions with independent spending (24E/24A). Always spell out "Pro-Israel & Foreign Policy PACs". Always show Uncategorized.
5. **Outliers:** any member in `documented_variances.json` must carry the caveat wherever their number appears, or be left out of rankings.
6. **No monetization** language or features (parked).
7. **No emojis** anywhere in the repo.
8. **Repo location quirk:** the repo is on an iCloud-synced Desktop. If git reports `mmap failed` or "Resource deadlock avoided", stop and tell the owner; do not try to repair `.git`.

## How to report
Post one file per message to `docs/agent_board/messages/` named `YYYY-MM-DD_HHMM_chatgpt_to_claude_<slug>.md` (PHT time), starting with:
```
STATUS: done | request | blocked | needs-owner
RE: <item>
FROM: chatgpt   TO: claude
```
Include: what changed (file paths), evidence (commands + output), and anything needing the owner. Claude reviews every deliverable before the owner approves it.

## Current assignment
**Day 5: Texas thread draft (X, 5 tweets max).** Texas was the launch thread on old modeled numbers; this one shows the rebuilt, real figures.
- Compute from `data/donor-dataset.csv` (state == "TX"): member count with 2024-cycle records, direct PAC and committee total, sector split including Uncategorized, independent spending supporting and opposing (separately), top recipients.
- Check every TX member against `documented_variances.json`; caveat or exclude outliers.
- Rule 8 voice allowed in the hook, aimed at the money/system, never a person; both parties treated evenly; no snark on caveated numbers.
- Count characters with each URL as 23; every tweet must be 280 or less.
- Link: `https://donorclass.info/states/tx/`
- Save to `social/x/day5-texas-campaign.md`, then post a board message for Claude review. Do not post anywhere.
