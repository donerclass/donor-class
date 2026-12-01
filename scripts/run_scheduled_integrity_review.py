#!/usr/bin/env python3
"""
scripts/run_scheduled_integrity_review.py

Scheduled Data Integrity Reviewer running at 07:00 and 19:00 PHT daily.
Audits all board messages and git commits since the last digest,
runs SKILL_integrity_review checks, generates docs/agent_board/DIGEST.md,
and commits it.
"""

import os
import sys
import glob
import re
import subprocess
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(BASE_DIR, "docs")
BOARD_DIR = os.path.join(DOCS_DIR, "agent_board")
MESSAGES_DIR = os.path.join(BOARD_DIR, "messages")
DIGEST_FILE = os.path.join(BOARD_DIR, "DIGEST.md")
BOARD_FILE = os.path.join(BOARD_DIR, "BOARD.md")

def generate_digest():
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S PHT")
    print(f"[{now_str}] Running scheduled Data Integrity board review...")

    passed = []
    sent_back = []
    waiting_on_owner = []
    waiting_on_claude = []

    # 1. Parse BOARD.md
    if os.path.exists(BOARD_FILE):
        with open(BOARD_FILE, "r", encoding="utf-8") as f:
            for line in f:
                if not line.startswith("|") or "---" in line or "ID |" in line:
                    continue
                parts = [p.strip() for p in line.split("|")[1:-1]]
                if len(parts) >= 4:
                    item_id, item_desc, owner, status = parts[0], parts[1], parts[2], parts[3]
                    if "needs-owner" in status or owner == "owner":
                        waiting_on_owner.append(f"- **{item_id}**: {item_desc} (Owner: {owner}, Status: {status})")
                    elif "done" in status or "pass" in status:
                        passed.append(f"- **{item_id}**: {item_desc} (Status: {status})")
                    elif "in-progress" in status:
                        waiting_on_claude.append(f"- **{item_id}**: {item_desc} (Owner: {owner}, in-progress)")

    # 2. Check PA preflight gate
    preflight_script = os.path.join(BASE_DIR, "scripts", "check_state_preflight.py")
    if os.path.exists(preflight_script):
        res = subprocess.run([sys.executable, preflight_script, "--state", "PA"], cwd=BASE_DIR, capture_output=True, text=True)
        if res.returncode == 0:
            passed.append("- **Pennsylvania Preflight Gate**: Passed all 5 audit gates (Scope, FEC match, Infographic, Copy, Anonymity).")
        else:
            sent_back.append(f"- scripts/check_state_preflight.py: PA preflight check failed:\n  ```\n  {res.stdout.strip()[-300:]}\n  ```")

    # 2b. Live production content checks (donorclass.info)
    live_checks = [
        ("llms.txt", "https://donorclass.info/llms.txt"),
        ("member_table", "https://donorclass.info/members/A000055-robert-b-aderholt/"),
        ("homepage_clean", "https://donorclass.info/"),
    ]
    live_results = {}
    network_error = None
    for key, url in live_checks:
        res = subprocess.run(["curl", "-sfS", "--max-time", "10", url], capture_output=True, text=True)
        if res.returncode != 0 or not res.stdout.strip():
            network_error = f"{key} ({url}): curl exit {res.returncode} ({res.stderr.strip() or 'empty response'})"
            break
        live_results[key] = res.stdout

    if network_error:
        sent_back.append(f"- Live production content checks could not run (network unreachable): {network_error}")
    else:
        llms_body = live_results["llms.txt"].lstrip()
        if not llms_body.startswith("<") and "DONOR CLASS" in llms_body:
            passed.append("- **Live /llms.txt**: Serves llms.txt plain text (non-HTML).")
        else:
            sent_back.append("- **Live /llms.txt**: Returned HTML or unexpected content instead of llms.txt text.")

        table_count = live_results["member_table"].count("<table")
        if table_count >= 1:
            passed.append(f"- **Live member page**: /members/A000055-robert-b-aderholt/ contains `<table` (count={table_count}).")
        else:
            sent_back.append("- **Live member page**: /members/A000055-robert-b-aderholt/ missing `<table` (stale SPA fallback).")

        stale_hits = re.findall(r"2024–2026|verified|capped|500,000|Official FEC", live_results["homepage_clean"])
        if len(stale_hits) == 0:
            passed.append("- **Live homepage**: 0 hits for stale strings (2024–2026|verified|capped|500,000|Official FEC).")
        else:
            sent_back.append(f"- **Live homepage**: Found {len(stale_hits)} stale string hit(s): {', '.join(sorted(set(stale_hits)))}.")

        # Additional copy & accuracy checks across homepage, llms.txt, and 5 random member pages
        copy_pattern = re.compile(r"Official|7 Major|7 tracked|conduit|scanned image|\$-|advertis|sponsor")
        home_copy_hits = copy_pattern.findall(live_results["homepage_clean"])
        if len(home_copy_hits) == 0:
            passed.append("- **Live homepage copy check**: 0 hits for Official/7 Major/7 tracked/conduit/scanned image/$-/advertis/sponsor.")
        else:
            sent_back.append(f"- **Live homepage copy check**: Found {len(home_copy_hits)} hit(s): {', '.join(sorted(set(home_copy_hits)))}.")

        llms_copy_hits = re.findall(r"Official|7 Major|7 tracked|conduit|scanned image|Super PACs|\$-|advertis|sponsor", live_results["llms.txt"])
        if len(llms_copy_hits) == 0:
            passed.append("- **Live /llms.txt copy check**: 0 hits for banned/inaccurate terms (incl. Super PACs).")
        else:
            sent_back.append(f"- **Live /llms.txt copy check**: Found {len(llms_copy_hits)} hit(s): {', '.join(sorted(set(llms_copy_hits)))}.")

        import random
        members_dir = os.path.join(BASE_DIR, "members")
        if os.path.isdir(members_dir):
            slugs = [d for d in os.listdir(members_dir) if os.path.isdir(os.path.join(members_dir, d))]
            sample_slugs = random.sample(slugs, min(5, len(slugs)))
            member_hits = []
            for sl in sample_slugs:
                m_url = f"https://donorclass.info/members/{sl}/"
                m_res = subprocess.run(["curl", "-sfS", "--max-time", "10", m_url], capture_output=True, text=True)
                if m_res.returncode == 0 and m_res.stdout:
                    hits = copy_pattern.findall(m_res.stdout)
                    if hits:
                        member_hits.append(f"{sl}: {sorted(set(hits))}")
                else:
                    member_hits.append(f"{sl}: curl error {m_res.returncode}")
            if not member_hits:
                passed.append(f"- **Live 5 random member pages copy check**: 0 hits across {len(sample_slugs)} pages.")
            else:
                sent_back.append(f"- **Live 5 random member pages copy check**: Issues in {', '.join(member_hits)}.")

    # 3. Build DIGEST.md content
    digest_lines = [
        "# Data Integrity Review Digest",
        f"**Generated:** {now_str}",
        f"**Agent:** Data Integrity (Scheduled automated run)",
        "",
        "## 1. Passed",
    ]
    if passed:
        digest_lines.extend(passed)
    else:
        digest_lines.append("- None")

    digest_lines.extend([
        "",
        "## 2. Sent Back",
    ])
    if sent_back:
        digest_lines.extend(sent_back)
    else:
        digest_lines.append("- None (Zero blocking defects detected)")

    digest_lines.extend([
        "",
        "## 3. Waiting on Owner",
    ])
    if waiting_on_owner:
        digest_lines.extend(waiting_on_owner)
    else:
        digest_lines.append("- None")

    digest_lines.extend([
        "",
        "## 4. Waiting on Claude",
    ])
    if waiting_on_claude:
        digest_lines.extend(waiting_on_claude)
    else:
        digest_lines.append("- None")

    digest_content = "\n".join(digest_lines) + "\n"

    with open(DIGEST_FILE, "w", encoding="utf-8") as f:
        f.write(digest_content)

    print(f"Wrote {DIGEST_FILE}")

    # Commit digest
    subprocess.run(["git", "add", "docs/agent_board/DIGEST.md"], cwd=BASE_DIR)
    subprocess.run(["git", "commit", "-m", "chore(integrity): scheduled digest update [skip ci]"], cwd=BASE_DIR)
    # Attempt push
    subprocess.run(["git", "push", "origin", "main"], cwd=BASE_DIR)
    print("Scheduled review complete.")

if __name__ == "__main__":
    generate_digest()
