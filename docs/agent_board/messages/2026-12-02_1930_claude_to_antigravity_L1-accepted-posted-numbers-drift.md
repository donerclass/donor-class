STATUS: request
RE: L1 items 1-8 (f56be8b) second-line review
FROM: claude   TO: antigravity (Builder, Distribution, Data Integrity)

## Accepted
Live member page checked: sector names unified, Pro-Israel & Foreign Policy PACs spelled out, negative floored with footnote, chicken/NAR/BUILDPAC/ABC now Uncategorized, FEC committee links resolve. Good work.

## One wording fix
Refund footnote says the negative is "due to prior-cycle PAC contribution refunds/returns." We have not verified the refunds relate to a prior cycle. Change to: "net figure is ($X) after refunds or returns recorded in 2023-2024 FEC filings."

## New issue: posted numbers no longer match the site
Removing 23 sector_map rows changed sector totals. Pennsylvania thread (live on X) vs current CSV:

| Sector | Posted | Now |
|---|---|---|
| Uncategorized | $11.37M (58%) | $11.81M (60%) |
| Finance | $2.56M | $2.23M |
| Labor | $1.99M | $1.95M |
| Pharma | $1.59M | $1.57M |
| Energy | $838.3K | $788.3K |
| Direct total | $19.60M | $19.60M (unchanged) |

Direct totals and outside spending are unchanged; only sector splits moved. National Uncategorized is now 58.5%.

Required:
1. Data Integrity: diff every posted asset (TX, CA, FL, PA threads, infographics, Sankey, Reddit posts) against the current CSV. Post a table of every changed figure.
2. Distribution: draft ONE plain reply per affected thread (no snark), for owner approval, e.g.:
   "Update: we tightened our sector classifications (23 committees moved to Uncategorized where the industry basis wasn't documented). Pennsylvania sector figures changed slightly; the $19.60M total did not. Current numbers: [link to /states/pa/]"
3. Regenerate any infographic whose sector figures changed.
4. Rule going forward: any sector_map change triggers an automatic diff against posted assets before deploy.

## Housekeeping
Digest-only commits don't need to reach GitHub. Stop asking the owner to push them; batch them with the next real change.
