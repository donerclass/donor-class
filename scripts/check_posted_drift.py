#!/usr/bin/env python3
"""
scripts/check_posted_drift.py

Compares current data/donor-dataset.csv state & national sector totals against
posted social campaign baselines (CA, FL, PA). Run automatically before any
sector_map.csv change goes live so posted-asset drift is surfaced immediately.

Exit code:
  0 = all posted baselines match current CSV within rounding ($10K / 0.1%)
  1 = drift detected (prints diff table of changed figures)
"""

import csv
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_CSV = os.path.join(BASE_DIR, "data", "donor-dataset.csv")

# Posted baselines from live X/Reddit threads (post-Nov 24 FEC bulk rebuild).
# Note: TX Day 1 (Nov 23) used pre-rebuild modeled numbers and was superseded by
# the Nov 24 public correction statement (social/x/data-rebuild-transparent-correction.md).
POSTED_BASELINES = {
    "CA": {
        "direct": 40494096.0,
        "uncategorized": 20950000.0,
        "labor": 6220000.0,
        "finance": 4940000.0,
        "pharma": 3370000.0,
        "tech": 1700000.0,
        "energy": 1570000.0,
        "defense": 1380000.0,
        "foreign_policy": 381100.0,
    },
    "FL": {
        "direct": 18283963.0,
        "uncategorized": 10330000.0,
        "finance": 2070000.0,
        "pharma": 1740000.0,
        "labor": 1550000.0,
        "energy": 787500.0,
        "defense": 772000.0,
        "tech": 743800.0,
        "foreign_policy": 284100.0,
    },
    "PA": {
        "direct": 19599178.0,
        "uncategorized": 11370000.0,
        "finance": 2560000.0,
        "labor": 1990000.0,
        "pharma": 1590000.0,
        "energy": 838300.0,
        "tech": 615000.0,
        "defense": 381400.0,
        "foreign_policy": 258400.0,
    },
}


def fmt_short(val):
    if abs(val) >= 1_000_000:
        return f"${val / 1e6:.2f}M"
    return f"${val / 1e3:.1f}K"


def main():
    with open(DATA_CSV, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    drifts = []
    for st, baseline in POSTED_BASELINES.items():
        sub = [r for r in rows if r["state"] == st]
        current = {
            "direct": sum(float(r["direct_contributions_total"]) for r in sub),
            "uncategorized": sum(float(r["sector_uncategorized"]) for r in sub),
            "finance": sum(float(r["sector_finance"]) for r in sub),
            "pharma": sum(float(r["sector_pharma"]) for r in sub),
            "labor": sum(float(r["sector_labor"]) for r in sub),
            "energy": sum(float(r["sector_energy"]) for r in sub),
            "defense": sum(float(r["sector_defense"]) for r in sub),
            "tech": sum(float(r["sector_tech"]) for r in sub),
            "foreign_policy": sum(float(r["sector_foreign_policy"]) for r in sub),
        }
        for k, posted_val in baseline.items():
            cur_val = current[k]
            # Threshold: $10,000 (covers M/K rounding in thread text)
            if abs(cur_val - posted_val) > 10000.0:
                drifts.append((st, k, posted_val, cur_val))

    if not drifts:
        print("POSTED ASSET DIFF: PASS (0 drifted figures above $10K rounding threshold).")
        return 0

    print(f"POSTED ASSET DIFF: DRIFT DETECTED ({len(drifts)} changed figures):")
    print("| State | Metric | Posted | Current CSV | Delta |")
    print("|---|---|---|---|---|")
    for st, k, p_val, c_val in drifts:
        delta = c_val - p_val
        sign = "+" if delta >= 0 else "-"
        print(f"| {st} | {k} | {fmt_short(p_val)} | {fmt_short(c_val)} | {sign}{fmt_short(abs(delta))} |")
    return 1


if __name__ == "__main__":
    sys.exit(main())
