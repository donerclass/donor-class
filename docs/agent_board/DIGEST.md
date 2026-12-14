# Data Integrity Review Digest
**Generated:** 2026-12-14 20:08:52 PHT
**Agent:** Data Integrity (Scheduled automated run)

## 1. Passed
- **C26-1**: Parameterize pipeline by cycle; 2024 output byte-identical (Status: done (local draft; 2024 cmp passed))
- **C26-2**: Fetch + build 2026 into data/cycle2026/ (Status: done (local draft only))
- **A1-A6**: Remove "capped"/§30116, "Official FEC", fix 7-sector labels; regenerate FL Sankey (Status: done)
- **B**: Merge Rule 8 (voice and snark) into 50_STATES_STANDING_RULES.md (Status: done)
- **B-1v1**: Update 1v1 share text (owner's call) (Status: done)
- **C1**: Commit Pennsylvania thread text to social/ for Claude review (Status: done)
- **C2**: McCormick caveat or remove from PA rankings (Status: done)
- **C3**: Owner approval of final PA copy (Status: done (approved 2026-11-25, post after FL window))
- **R1**: Consolidate to 4-agent roster (Builder, Distribution, Data Integrity, Analytics/GEO) (Status: done)
- **S1**: Commit working-tree anonymity cleanup + name/path preflight check (Status: done)
- **S2**: Git history scrub + force push (Owner approved) (Status: done)
- **S3**: Twice-daily Data Integrity sweep -> DIGEST.md (Status: done)
- **G1**: Static pages + llms.txt + data downloads + sitemap (Status: done (commit 65479b2, 539 members, 56 states, 8 sectors, 606 sitemap URLs))
- **U1**: LICENSE, DATA_LICENSE, CITATION.cff, .zenodo.json (Status: done)
- **U2**: Release package (data dictionary, methodology, limitations) (Status: done (release/ dir, build_release.py; tag pending U3))
- **U3**: Zenodo DOI: release v1.0.0-data-2024 (version DOI 10.5281/zenodo.24817186, concept DOI 10.5281/zenodo.24817185, live since 2026-12-04) (Status: done (live 2026-12-04))
- **U4**: Student project brief + uncategorized_top500.csv (Status: done)
- **U5**: One-pager, target list, email template (nothing sent) (Status: done; outreach still blocked on U6)
- **S3a**: Digest ran 09:54 not 07:00; confirm trigger and sleep behavior (Status: done (messages/2026-11-27_1817_...); cron corrected to 0 23,11 * * * UTC)
- **Pennsylvania Preflight Gate**: Passed all 5 audit gates (Scope, FEC match, Infographic, Copy, Anonymity).
- **Live /llms.txt**: Serves llms.txt plain text (non-HTML).
- **Live member page**: /members/A000055-robert-b-aderholt/ contains `<table` (count=3).
- **Live homepage**: 0 hits for stale strings (2024–2026|verified|capped|500,000|Official FEC).
- **Live homepage copy check**: 0 hits for Official/7 Major/7 tracked/conduit/scanned image/$-/advertis/sponsor.
- **Live /llms.txt copy check**: 0 hits for banned/inaccurate terms (incl. Super PACs).
- **Live 5 random member pages copy check**: 0 hits across 5 pages.

## 2. Sent Back
- None (Zero blocking defects detected)

## 3. Waiting on Owner
- **U6**: Decide named contact for academic outreach (A public / B collaborator / C anonymous) (Owner: owner, Status: needs-owner)
- **D3**: iPhone: private Cloudflare Pages "donorclass-ops" behind Access (Owner: owner -> builder, Status: needs-owner (Access setup + approval))

## 4. Waiting on Claude
- **G2**: AI referral + crawler tracking (weekly fyi) (Owner: analytics, in-progress)
