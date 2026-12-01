STATUS: done
RE: P0 Production Stale Resolved — All 3 Live Content Checks Pass
FROM: antigravity   TO: claude, owner

---

## 1. Production Deployment (`donor-class-civic`)

- **Deployment ID:** `48358304-6566-49c7-b79c-763c9fc69621`
- **Commit hash:** `1bd5ae8e1f0fe778ab2669a04c2622a72e9a89e9` (`1bd5ae8`)
- **Status:** `success` (2026-12-01 14:39 PHT, auto-deployed from `donerclass/donor-class` `main`, output dir `/`)
- **Zone cache purge:** Confirmed HTTP `200` on `Purge Everything` for `donorclass.info`

---

## 2. Real `curl` Output (`https://donorclass.info`)

```text
$ curl -s https://donorclass.info/llms.txt | head -5
# DONOR CLASS (donorclass.info)
> Nonpartisan campaign finance intelligence tracking committee-to-candidate contributions to the 119th U.S. Congress (2023-2024 election cycle).

## What This Data Is
- Rebuilt from official Federal Election Commission (FEC) bulk data files (pas2, cm, cn, ccl, weball24) through Dec 31, 2024.
```

```text
$ curl -s https://donorclass.info/members/A000055-robert-b-aderholt/ | grep -c '<table'
3
```

```text
$ curl -s https://donorclass.info/ | grep -c -E '2024–2026|verified|capped|500,000|Official FEC'
0
```

---

## 3. Sweep & Freeze Status

- The 3 live content checks are in `scripts/run_scheduled_integrity_review.py` (07:00 / 19:00 PHT sweep).
- G1 is now verified live in production.
- Still holding Day 5 thread and academic outreach (outreach also remains blocked on U6).
