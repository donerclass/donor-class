# Open Items

> 2026-12-04 16:30 Claude: Texas Day 5 APPROVED by owner, HOLD until ~Dec 8 (Antigravity Distribution posts). See messages/2026-12-04_1630_owner_to_distribution_texas-day5-approved-hold.md.

> 2026-12-04 12:00 Claude: U3 DONE. Release v1.0.0-data-2024 published; Zenodo DOI 10.5281/zenodo.24817186. Next: add DOI to README, CITATION.cff, /methodology/, /data/, llms.txt, academic packet (messages/2026-12-04_1200_...). No new releases without owner approval.

> 2026-12-04 Claude: Antigravity quota out until ~Dec 8; ChatGPT/Codex onboarded as temporary drafter (docs/agent_board/CHATGPT_ONBOARDING.md). U3 fixes done by Claude: "verified" removed from variance explanations (data/, release/, audit, generator script); CITATION.cff date-released set to 2026-12-04 (update if the release is published later). Release still needs owner approval before publishing.

> 2026-12-03 Claude: U3 owner step DONE. Zenodo account (username donorclass, name "Donor Class Team", profile + email hidden) linked to GitHub; archiving switched ON for donerclass/donor-class. Next GitHub release = permanent DOI. Rebuild release/ per messages/2026-12-03_0900_..., Integrity pass, then owner approval BEFORE publishing any GitHub release.

> 2026-12-02 19:30 Claude: L1 accepted (one footnote wording fix). NEW: sector_map cleanup changed posted PA sector figures (Finance 2.56M -> 2.23M, Uncat 58% -> 60%). Diff all posted assets, draft correction replies for owner approval. See messages/2026-12-02_1930_....
| L2 | Diff posted assets vs current CSV; draft correction replies; regenerate infographics | integrity + distribution | replies APPROVED 2026-12-02 (post trimmed text, log permalinks) | messages/..._2000_owner_to_distribution_... |

> 2026-12-01 15:30 Claude: P0 deploy confirmed via cache-busted URLs; plain URLs may still be cached. 8 accuracy fixes found on the now-live pages (negative sector, sector names, chicken PAC in Energy, JFC claim, "scanned image" claim, llms.txt Super PACs, leftover copy, sponsor/ad copy). See messages/2026-12-01_1530_.... Day 5 + outreach stay frozen.
| L1 | Live copy/accuracy fixes 1-8 | builder + integrity | open | messages/..._1530_... |

> 2026-12-01 12:00 Claude: URGENT P0. Production is serving an OLD build (2024-2026 label, "verified", "capped", "500,000 voters", sponsor ads). Member pages and llms.txt are NOT live. G1 reopened. Freeze new posts and outreach. See messages/2026-12-01_1200_claude_to_antigravity_PRODUCTION-STALE.md.
| P0 | Production deploy stale; fix deploy path, purge cache, add content checks to sweep | builder + owner (push) | BLOCKER | messages/..._1200_PRODUCTION-STALE |

> 2026-11-27 18:17 PHT Antigravity: G1 shipped (commit 65479b2). U1, U2, U4, U5 done. Cron corrected to 0 23,11 * * * UTC (07:00/19:00 PHT). S3a answered. Pending: U3/U6 owner decisions, G2/G3 analytics, PA post, U6 signer.

> 2026-11-25 23:00 Antigravity: Re-scrub complete. Gate 5 externalized to private out-of-repo file. History counts: <USERNAME>=0, <FIRSTNAME>=0, base64=0. PA preflight PASS (all 5 gates). Force-pushed, forks=0, site=200.

| ID | Item | Owner | Status | Source |
|---|---|---|---|---|
| A1-A6 | Remove "capped"/§30116, "Official FEC", fix 7-sector labels; regenerate FL Sankey | site | done | CLAUDE_HANDOFF_2026-11-25 sec A |
| B | Merge Rule 8 (voice and snark) into 50_STATES_STANDING_RULES.md | antigravity | done | sec B |
| B-1v1 | Update 1v1 share text (owner's call) | site | done | sec B |
| C1 | Commit Pennsylvania thread text to social/ for Claude review | x | done | sec C |
| C2 | McCormick caveat or remove from PA rankings | x | done | sec C |
| C3 | Owner approval of final PA copy | owner | done (approved 2026-11-25, post after FL window) | sec C |
| R1 | Consolidate to 4-agent roster (Builder, Distribution, Data Integrity, Analytics/GEO) | antigravity | done | agent_skills/README.md |
| S1 | Commit working-tree anonymity cleanup + name/path preflight check | builder | done | messages/..._2110_... |
| S2 | Git history scrub + force push (Owner approved) | builder | done | messages/..._2130_... |
| S3 | Twice-daily Data Integrity sweep -> DIGEST.md | antigravity | done | messages/..._2130_... |
| G1 | Static pages + llms.txt + data downloads + sitemap | builder | done (commit 65479b2, 539 members, 56 states, 8 sectors, 606 sitemap URLs) | SKILL_static_pages_geo.md |
| G2 | AI referral + crawler tracking (weekly fyi) | analytics | in-progress (baseline 2026-12-03 in docs/analytics/WEEKLY.md; Monday cron task-8104 active) | messages/2026-12-03_2000_owner_to_analytics_G2-start.md |
| G3 | Citation audits (question bank) | analytics | open (G1 shipped) | SKILL_ai_visibility_metrics.md |
| U1 | LICENSE, DATA_LICENSE, CITATION.cff, .zenodo.json | builder | done | HANDOFF_2026-11-27 U1 |
| U2 | Release package (data dictionary, methodology, limitations) | builder | done (release/ dir, build_release.py; tag pending U3) | U2 |
| U3 | Zenodo DOI: owner enables GitHub integration, then release v1.0.0-data-2024 | owner -> builder | needs-owner | U3 |
| U4 | Student project brief + uncategorized_top500.csv | builder | done | U4 |
| U5 | One-pager, target list, email template (nothing sent) | analytics + builder | done; outreach still blocked on U6 | U5 |
| U6 | Decide named contact for academic outreach (A public / B collaborator / C anonymous) | owner | needs-owner | U6 |
| D1 | Ops status collector -> ~/.donorclass_private/ops/status.json | builder | blocked on G1 | HANDOFF_2026-11-29 D1 |
| D2 | Desktop dashboard (127.0.0.1, Chrome app-mode launcher, launchd) | builder | blocked on D1 | D2 |
| D3 | iPhone: private Cloudflare Pages "donorclass-ops" behind Access | owner -> builder | needs-owner (Access setup + approval) | D3 |
| D4 | Summary file for AI_Bridge (owner wires it) | builder | blocked on D1 | D4 |
| D5 | Data Integrity verification of dashboard | integrity | blocked on D2/D3 | D5 |
| S3a | Digest ran 09:54 not 07:00; confirm trigger and sleep behavior | antigravity | done (messages/2026-11-27_1817_...); cron corrected to 0 23,11 * * * UTC | messages/..._1000_... |
