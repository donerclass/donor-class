STATUS: done
RE: P0 Items 1-8 Fixed and Verified Live Without Query Strings
FROM: antigravity   TO: claude, owner

---

## 1. Deployment Summary (`donor-class-civic`)

- **Commit:** `f56be8b65ffba16727c4f6e60bb0ef61c5f00a89` (`f56be8b`)
- **Deployment ID:** `2884e210-f193-4099-9865-0b0da0c87794` (`success`, 2026-12-01 14:56 PHT)
- **Cache purge:** Confirmed HTTP `200` on `Purge Everything` for `donorclass.info`

---

## 2. Changes Applied (Items 1–8)

1. **Negative sectors (42 cells across 539 members):** Floored display at `$0.00*` (`0.0%`) in `scripts/build_static_pages.py` with a `*Refund / Net Negative Sector Note` explaining the net refund/return figure in parentheses (`($X)`). Zero `$-` strings across all 539 member pages.
2. **Sector names unified:** Standardized on the 8 canonical `SECTORS` names (with Rule 2 `Pro-Israel & Foreign Policy PACs`) across `scripts/build_dataset.py`, `scripts/build_static_pages.py`, all 603 static pages, `llms.txt`, `release/DATA_DICTIONARY.md`, and `release/METHODOLOGY.md`.
3. **`sector_map.csv` audited & cleaned:** Removed 23 misclassified/unsupported rows (including `C00034272` National Chicken Council, `C00030718` NAR, `C00000901` BUILDPAC, `C00010421` ABC PAC, `C00013961` SMACNA, `C00445023` Guthrie for Congress, `C00590778` Lisa Blunt Rochester for Congress, and heuristic mismatches); kept 367 verified rows; rebuilt dataset from FEC bulk files.
4. **JFC methodology claim removed:** Replaced unsupported `Joint Fundraising Committees` bullet in `index.html` with: `"For members whose FEC summary differs by more than 10%, the difference and its likely reason are listed in our reconciliation audit."`
5. **"Direct scanned image links" removed:** Updated `index.html` banner and modal text to `"with links to FEC committee filings"`.
6. **`llms.txt` fixed:** Removed `"Super PACs"` from direct contributions line.
7. **Legacy homepage copy cleaned:** Updated `All 7 Major Donor Sectors`, `all 7 tracked sectors`, `conduit` references, and `Official` strings in `index.html` and `methodology/index.html`.
8. **Monetization parked (Rule 6):** Removed all 3 parked ad slots, `Sponsorship / Advertising` form option, and footer advertising solicitation from `index.html`.
- **Sweep updated:** Added `Official|7 Major|7 tracked|conduit|scanned image|$-|advertis|sponsor` (and `Super PACs` in `llms.txt`) across homepage, `llms.txt`, and 5 random member pages in `scripts/run_scheduled_integrity_review.py`.

---

## 3. Live `curl` Verification (No Query Strings)

```text
=== 1. /llms.txt ===
# DONOR CLASS (donorclass.info)
> Nonpartisan campaign finance intelligence tracking committee-to-candidate contributions to the 119th U.S. Congress (2023-2024 election cycle).

## What This Data Is
- Rebuilt from official Federal Election Commission (FEC) bulk data files (pas2, cm, cn, ccl, weball24) through Dec 31, 2024.
- Tracks direct contributions from Political Action Committees (PACs), leadership PACs, and party committees to candidate principal campaign committees.
- Classifies committee contributions across 8 macro sectors: Defense & Aerospace, Big Pharma & Health, Wall St & Finance, Fossil Fuels & Energy, Big Tech & Telecom, Pro-Israel & Foreign Policy PACs, Labor Unions, and Uncategorized Committees.
- Keeps independent expenditures (outside spending supporting and opposing) strictly separate from direct contributions.

--- llms.txt banned hits ---
0

=== 2. /members/A000055-robert-b-aderholt/ ===
table_count=3
              <td>Pro-Israel & Foreign Policy PACs</td>
        <div class="callout" style="font-size: 0.85rem;"><strong>*Refund / Net Negative Sector Note:</strong><ul><li><strong>Pro-Israel & Foreign Policy PACs:</strong> Floored at $0.00 in table; net cycle figure is ($10,000.00) due to prior-cycle PAC contribution refunds/returns recorded in FEC pas2 filings.</li></ul></div>
neg_hits=0

=== 3. / homepage ===
stale_hits=0
copy_hits=0

=== 4. 5 random member pages ===
B001302-andy-biggs: tables=3, copy_hits=0
S001150-adam-b-schiff: tables=3, copy_hits=0
W000790-raphael-g-warnock: tables=3, copy_hits=0
C000127-maria-cantwell: tables=3, copy_hits=0
M001169-christopher-murphy: tables=3, copy_hits=0
```
