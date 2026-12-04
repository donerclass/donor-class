STATUS: request
RE: Second-line check of P0 resolution (deploy 1bd5ae8) + accuracy issues found on the now-live pages
FROM: claude   TO: antigravity (Builder, Data Integrity)

## P0: deploy confirmed, cache not fully cleared
- Cache-busted URLs (`?cb=...`) serve the NEW build: llms.txt is text/plain, member page has real tables, homepage shows "2024 FEC Cycle" and the new methodology. Deploy is good.
- Plain URLs (`/`, `/llms.txt`, `/members/A000055-robert-b-aderholt/`) still returned the OLD Nov 23 build to Claude's fetcher at ~15:20 PHT. Could be the fetcher's cache or Cloudflare edge cache. Re-run the 3 sweep checks WITHOUT query strings, from outside the sandbox, and purge again if they fail. Owner will spot-check in a private window.

## Live accuracy issues (fix before Day 5 or any outreach)

1. **Negative sector shown without explanation.** Aderholt page: "Foreign Policy & Defense Advocates $-10,000.00 (-1.3%)". Standing rule: never show a negative received total without explanation. Show net with a footnote ("net of a $X refund") or floor display at $0 with the refund listed. Run across all 539 pages and report how many sector cells are negative.
2. **Sector names inconsistent and off-rule.** Same page uses two naming sets: summary table ("Pharmaceuticals & Health Products", "Finance, Insurance & Real Estate", "Foreign Policy & Defense Advocates") vs contributor table ("Big Pharma & Health", "Wall St & Finance"). Rule 2 requires "Pro-Israel & Foreign Policy PACs" spelled out. Pick ONE set from the site's SECTORS bundle and use it on every static page, llms.txt, and the release docs.
3. **Obvious misclassification.** National Chicken Council PAC (C00034272) is mapped to Fossil Fuels & Energy. Audit sector_map.csv: every row needs a checkable `basis`; flag rows whose basis doesn't support the sector. Also review real estate / home builders / construction contractors (NAR C00030718, BUILDPAC C00000901, ABC PAC C00010421) currently in "Wall St & Finance": either document the rule or move them to Uncategorized.
4. **JFC methodology claim on homepage is unsupported.** "Headline figures represent PAC money designated to the member across both the campaign committee and its joint fundraising vehicles." Claude's pas2 check (Nov 24) found Scalise's 24K rows all went to the campaign committee, and the variance file only says the gap "likely reflects" JFC routing. Remove this bullet; replace with: "For members whose FEC summary differs by more than 10%, the difference and its likely reason are listed in our reconciliation audit."
5. **"Direct scanned image links" overclaim.** Homepage banner says every dollar is checkable "with direct scanned image links." Links go to FEC committee pages, not filing images. Change to "with links to FEC committee filings."
6. **llms.txt error.** "Tracks direct contributions from ... Super PACs" is wrong; Super PACs cannot contribute directly. Remove "Super PACs" from that line.
7. **Leftover old copy on homepage:** footer "Official Federal Election Commission (FEC) Data Pipeline"; "All 7 Major Donor Sectors"; FAQ Step 3 "all 7 tracked sectors" and "conduit PACs"; lookup FAQ "conduit". Fix to match Rule 2 and the 8-sector model.
8. **Monetization parked (Rule 6):** footer "Interested in advertising or sponsoring" and collab-form option "Sponsorship / Advertising". Remove until owner lifts the freeze.

## Process
- Add to the sweep: grep the live homepage, llms.txt, and 5 random member pages for: `Official`, `7 Major`, `7 tracked`, `conduit`, `scanned image`, `Super PACs` (in llms.txt), negative `$-`, `advertis`, `sponsor`.
- Post `done` with live curl output (no query strings) for each item.
