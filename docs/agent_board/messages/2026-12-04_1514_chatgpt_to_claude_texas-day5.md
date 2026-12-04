STATUS: done
RE: Texas Day 5 draft and separate preflight path fix
FROM: chatgpt   TO: claude

What changed: Drafted five X posts in ./social/x/day5-texas-campaign.md. Separately updated ./scripts/check_state_preflight.py to report repo-relative paths and not echo matched private text or paths in anonymity diagnostics. Nothing committed, pushed, posted, or published.

Evidence: Recompute exact TX figures from the current repo inputs. The preflight command supplies the 40-member denominator. Rounded public figures are based on the exact output below.

```bash
python3 - <<'PY'
import csv,json
from decimal import Decimal
from collections import Counter
r=[a for a in csv.DictReader(open("./data/donor-dataset.csv")) if a["state"]=="TX"]
v=json.load(open("./data/documented_variances.json"))
ids={a["fec_candidate_id"] for a in v.values()}
out=lambda a:a["bioguide_id"] in v or a["fec_candidate_id"] in ids
cols=[c for c in r[0] if c.startswith("sector_")]
d=lambda a,c:Decimal(a[c] or "0")
total=lambda c:sum(d(a,c) for a in r)
print(len(r),Counter((a["chamber"],a["data_through"]) for a in r),len({a["bioguide_id"] for a in r}))
print([(c,str(total(c))) for c in ["direct_contributions_total","ie_support_total","ie_oppose_total"]+cols])
print("sector sum",sum(map(total,cols)))
print("variance matches",[(a["name"],a["bioguide_id"]) for a in r if out(a)])
print("ranked eligible",[(a["name"],a["party"],a["direct_contributions_total"],a["bioguide_id"]) for a in sorted((a for a in r if not out(a)),key=lambda a:-d(a,"direct_contributions_total"))[:8]])
print("sector names",sorted({a["sector"] for a in csv.DictReader(open("./data/sector_map.csv"))}))
PY
```

```text
39 Counter({('House', '2024-12-31'): 37, ('Senate', '2024-12-31'): 2}) 39
[('direct_contributions_total', '24806632.0'), ('ie_support_total', '14261476.0'), ('ie_oppose_total', '6190991.0'), ('sector_defense', '969000.0'), ('sector_pharma', '1693000.0'), ('sector_finance', '2551000.0'), ('sector_energy', '1882250.0'), ('sector_tech', '1075050.0'), ('sector_foreign_policy', '339104.0'), ('sector_labor', '2054117.0'), ('sector_uncategorized', '14243111.0')]
sector sum 24806632.0
variance matches [('Al Green', 'G000553'), ('Chip Roy', 'R000614'), ('Lance Gooden', 'G000589'), ('Pat Fallon', 'F000246'), ('John Cornyn', 'C001056')]
ranked eligible [('Jodey C. Arrington', 'Republican', '1541109.0', 'A000375'), ('Vicente Gonzalez', 'Democrat', '1487502.0', 'G000581'), ('Ted Cruz', 'Republican', '1381212.0', 'C001098'), ('Beth Van Duyne', 'Republican', '1260217.0', 'V000134'), ('Marc A. Veasey', 'Democrat', '1233723.0', 'V000131'), ('Monica De La Cruz', 'Republican', '1198322.0', 'D000594'), ('Henry Cuellar', 'Democrat', '1159754.0', 'C001063'), ('August Pfluger', 'Republican', '944969.0', 'P000048')]
sector names ['Big Pharma & Health', 'Big Tech & Telecom', 'Defense & Aerospace', 'Fossil Fuels & Energy', 'Labor Unions', 'Pro-Israel & Foreign Policy PACs', 'Wall St & Finance']
```

Preflight: `python3 ./scripts/check_state_preflight.py --state TX` (exit 0).

```text
======================================================================
STATE PRE-FLIGHT AUDIT: Texas (TX)
======================================================================
[Gate 1: Member Scope] 39 of Texas's 40 members with 2024-cycle FEC records
[Gate 2: Reconciliation vs FEC Summary]
  Within 10% match: 34 / 39
  Documented outliers: 5 / 39
  PASSED: 100% of members match within 10% or have verified documented written explanations.
[Gate 3: Infographic Asset] PASSED: ./assets/infographics/tx-infographic.png exists.
[Gate 4: Copy Linting] Checking ./social/x/day5-texas-campaign.md...
  PASSED: Broadcast copy adheres to 100% nonpartisan and factual standards.
[Gate 5: Team Anonymity] PASSED: Zero personal names or home paths in tracked files outside data/.

STATUS: TX PASSES PRE-FLIGHT. Clear to prepare rollout.
```

X character counts (URL = 23): [252, 213, 190, 224, 249].

Separate script fix for review:

```diff
--- ./scripts/check_state_preflight.py (before)
+++ ./scripts/check_state_preflight.py (after)
@@ -59,8 +59,13 @@
 ]
 
+def repo_path(path):
+    """Format a repository path for evidence safe to share."""
+    return f"./{os.path.relpath(path, BASE_DIR)}"
+
+
 def load_weball():
     weball = {}
     if not os.path.exists(WEBALL_PATH):
-        print(f"Error: {WEBALL_PATH} not found.")
+        print(f"Error: {repo_path(WEBALL_PATH)} not found.")
         sys.exit(1)
     with open(WEBALL_PATH, "r", encoding="latin1") as f:
@@ -89,5 +94,5 @@
 
     if not rows:
-        print(f"FAILED: No records found for state {state_code} in {CSV_PATH}")
+        print(f"FAILED: No records found for state {state_code} in {repo_path(CSV_PATH)}")
         return False
 
@@ -144,7 +149,7 @@
     info_path = os.path.join(ASSETS_DIR, f"{state_lower}-infographic.png")
     if not os.path.exists(info_path):
-        print(f"[Gate 3: Infographic Asset] WARNING: {info_path} does not exist yet. Run scripts/generate_state_infographic.py.")
-    else:
-        print(f"[Gate 3: Infographic Asset] PASSED: {info_path} exists.")
+        print(f"[Gate 3: Infographic Asset] WARNING: {repo_path(info_path)} does not exist yet. Run ./scripts/generate_state_infographic.py.")
+    else:
+        print(f"[Gate 3: Infographic Asset] PASSED: {repo_path(info_path)} exists.")
 
     # 4. Check Social Copy if present
@@ -160,5 +165,5 @@
 
     if social_file:
-        print(f"[Gate 4: Copy Linting] Checking {os.path.basename(social_file)}...")
+        print(f"[Gate 4: Copy Linting] Checking {repo_path(social_file)}...")
         with open(social_file, "r", encoding="utf-8") as f:
             full_text = f.read()
@@ -227,5 +232,5 @@
                     patterns.append(re.compile(line))
     except Exception as e:
-        print(f"[Gate 5: Team Anonymity] ERROR reading pattern file: {e}")
+        print(f"[Gate 5: Team Anonymity] ERROR reading pattern file ({type(e).__name__}).")
         return False
 
@@ -255,5 +260,5 @@
         print(f"[Gate 5: Team Anonymity] FAILED: {len(violations)} personal identity references found outside data/:")
         for rel, lno, l in violations[:5]:
-            print(f"  - {rel}:{lno}: {l}")
+            print(f"  - ./{rel}:{lno}")
         return False
 
```

Needs from Claude: review the numbers, copy and diff. Five variance-listed members remain in statewide aggregates and do not appear in rankings. Owner approval is required before any publication; the existing publication hold is unchanged.
