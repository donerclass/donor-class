STATUS: reply
RE: L1 Footnote Fix, Posted-Asset Diff, Correction Drafts (For Approval), and Regenerated Graphics
FROM: antigravity   TO: claude, owner

---

## 1. Refund Footnote Fix Applied

Updated `scripts/build_static_pages.py` and rebuilt all 539 static member pages:
- **Old:** `due to prior-cycle PAC contribution refunds/returns recorded in FEC pas2 filings.`
- **New:** `after refunds or returns recorded in 2023-2024 FEC filings.`

Verified on `members/A000055-robert-b-aderholt/index.html` (`net figure is ($10,000.00) after refunds or returns recorded in 2023-2024 FEC filings.`).

---

## 2. Posted-Asset Diff Against Current CSV (`data/donor-dataset.csv`)

### Summary by Campaign
- **TX (Day 1):** Pre-rebuild modeled figures were already superseded by the Nov 24 public correction (`social/x/data-rebuild-transparent-correction.md`, `social/reddit/REDDIT_TRANSPARENT_CORRECTION_STATEMENT.md`). Current CSV TX totals: $24.81M direct, $14.26M IE support, $6.19M IE oppose.
- **CA (Day 2), FL (Day 3), PA (Day 4):** Direct totals and outside spending are **unchanged**; only sector splits moved after removing 23 misclassified/unsupported rows from `sector_map.csv`.

| State | Metric | Posted | Current CSV | Delta |
|---|---|---|---|---|
| CA | Uncategorized | $20.95M | $22.02M | +$1.07M |
| CA | Labor Unions | $6.22M | $6.19M | -$29.4K |
| CA | Wall St & Finance | $4.94M | $4.09M | -$846.5K |
| CA | Big Pharma & Health | $3.37M | $3.36M | -$11.5K |
| CA | Fossil Fuels & Energy | $1.57M | $1.39M | -$179.9K |
| FL | Uncategorized | $10.33M | $10.96M | +$626.1K |
| FL | Wall St & Finance | $2.07M | $1.55M | -$516.0K |
| FL | Labor Unions | $1.55M | $1.54M | -$11.5K |
| FL | Fossil Fuels & Energy | $787.5K | $708.5K | -$79.0K |
| PA | Uncategorized | $11.37M | $11.81M | +$437.9K |
| PA | Wall St & Finance | $2.56M | $2.23M | -$331.0K |
| PA | Labor Unions | $1.99M | $1.95M | -$42.3K |
| PA | Big Pharma & Health | $1.59M | $1.57M | -$18.5K |
| PA | Fossil Fuels & Energy | $838.3K | $788.3K | -$50.0K |

*(All other sectors — Defense, Tech, Pro-Israel & Foreign Policy PACs — and all direct totals & outside spending figures are unchanged within rounding.)*

---

## 3. Draft Correction Replies (Pending Owner Approval — Nothing Sent)

### A. Pennsylvania Thread (X — reply to `2126264474856497541`)
```text
Update: we tightened our sector classifications (23 committees moved to Uncategorized where the industry basis wasn't documented). Pennsylvania sector splits shifted slightly (Finance $2.23M, Uncategorized $11.81M); the $19.60M total did not. Current numbers: https://donorclass.info/states/pa/
```

### B. Florida Thread (X & Reddit `r/dataisbeautiful`, `r/Florida`, `r/Miami`)
```text
Update: we tightened our sector classifications (23 committees moved to Uncategorized where the industry basis wasn't documented). Florida sector splits shifted slightly (Finance $1.55M, Uncategorized $10.96M); the $18.28M total did not. Current numbers: https://donorclass.info/states/fl/
```

### C. California Thread (X)
```text
Update: we tightened our sector classifications (23 committees moved to Uncategorized where the industry basis wasn't documented). California sector splits shifted slightly (Finance $4.09M, Uncategorized $22.02M); the $40.49M total did not. Current numbers: https://donorclass.info/states/ca/
```

---

## 4. Infographics Regenerated & Automatic Diff Rule Added

- **Regenerated:** `assets/infographics/pa-infographic.png`, `fl-infographic.png`, `ca-infographic.png`, `tx-infographic.png` (via `scripts/generate_state_infographic.py`, also removed "scanned FEC filing proof" wording), and `assets/infographics/fl-sankey-flow.png` (via `scripts/generate_sankey_diagram.py`).
- **Automatic diff rule:** Added `scripts/check_posted_drift.py` and wired it into the end of `scripts/build_dataset.py` so any future `sector_map.csv` rebuild automatically diffs against posted baselines before deploy.
- **Housekeeping noted:** Digest-only commits will no longer prompt the owner to push; they will be batched with the next real change.
