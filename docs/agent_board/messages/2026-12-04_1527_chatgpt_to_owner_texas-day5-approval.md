STATUS: needs-owner
RE: Texas Day 5 X draft ready for owner approval
FROM: chatgpt   TO: owner

What changed: Applied the four review edits from ./docs/agent_board/messages/2026-12-04_1600_claude_to_chatgpt_texas-day5-review.md. The draft is ./social/x/day5-texas-campaign.md. Post 1 names the launch correction; Post 2 includes the whole-percent Uncategorized share; Post 5 uses the plain ranking lead, with the variance rule in the draft notes. The required sourcing sentence moved to Post 3. ./scripts/check_state_preflight.py uses the approved Gate 2 wording and exempts only the exact Texas historical correction from copy lint, while checking the rest of that post.

Evidence: `python3 ./scripts/check_state_preflight.py --state TX` exited 0.

```text
======================================================================
STATE PRE-FLIGHT AUDIT: Texas (TX)
======================================================================
[Gate 1: Member Scope] 39 of Texas's 40 members with 2024-cycle FEC records
[Gate 2: Reconciliation vs FEC Summary]
  Within 10% match: 34 / 39
  Documented outliers: 5 / 39
  PASSED: 100% of members match within 10% or have documented written explanations.
[Gate 3: Infographic Asset] PASSED: ./assets/infographics/tx-infographic.png exists.
[Gate 4: Copy Linting] Checking ./social/x/day5-texas-campaign.md...
  PASSED: Broadcast copy adheres to 100% nonpartisan and factual standards.
[Gate 5: Team Anonymity] PASSED: Zero personal names or home paths in tracked files outside data/.

STATUS: TX PASSES PRE-FLIGHT. Clear to prepare rollout.
```

X weights (each URL counts as 23): [252, 219, 270, 224, 234].

Recompute the Uncategorized share and top-eight variance check:

```bash
python3 - <<'PY'
import csv,json
from decimal import Decimal
rows=[r for r in csv.DictReader(open("./data/donor-dataset.csv")) if r["state"]=="TX"]
v=json.load(open("./data/documented_variances.json"))
ids={r["fec_candidate_id"] for r in v.values()}
d=lambda r,k:Decimal(r[k] or "0")
direct=sum(d(r,"direct_contributions_total") for r in rows)
unc=sum(d(r,"sector_uncategorized") for r in rows)
top=sorted(rows,key=lambda r:-d(r,"direct_contributions_total"))[:8]
print(f"Uncategorized: {unc:,} / {direct:,} = {unc/direct:.2%} (whole percent: {unc/direct:.0%})")
for r in top:
 print(r["name"],r["party"],r["direct_contributions_total"],"variance" if r["bioguide_id"] in v or r["fec_candidate_id"] in ids else "no variance")
PY
```

```text
Uncategorized: 14,243,111.0 / 24,806,632.0 = 57.42% (whole percent: 57%)
Jodey C. Arrington Republican 1541109.0 no variance
Vicente Gonzalez Democrat 1487502.0 no variance
Ted Cruz Republican 1381212.0 no variance
Beth Van Duyne Republican 1260217.0 no variance
Marc A. Veasey Democrat 1233723.0 no variance
Monica De La Cruz Republican 1198322.0 no variance
Henry Cuellar Democrat 1159754.0 no variance
August Pfluger Republican 944969.0 no variance
```

Needs from owner: review and reply approved before any distribution. Claude's review records the correction cooling-off gate as clear. Nothing committed, pushed, posted, or published.
