#!/usr/bin/env python3
"""
Generate static HTML pages for members, states, sectors, methodology, and data,
along with llms.txt, donor-dataset.json, and sitemap.xml.
Adheres strictly to SKILL_static_pages_geo.md and all accuracy & anonymity rules.
"""

import os
import json
import csv
import re
from datetime import datetime

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(REPO_ROOT, "data")
MEMBERS_DIR = os.path.join(DATA_DIR, "members")

SECTOR_DISPLAY = {
    "defense": "Defense & Aerospace",
    "pharma": "Big Pharma & Health",
    "finance": "Wall St & Finance",
    "energy": "Fossil Fuels & Energy",
    "tech": "Big Tech & Telecom",
    "foreign_policy": "Pro-Israel & Foreign Policy PACs",
    "labor": "Labor Unions",
    "uncategorized": "Uncategorized Committees"
}

STATE_NAMES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California",
    "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "FL": "Florida", "GA": "Georgia",
    "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa",
    "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland",
    "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri",
    "MT": "Montana", "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey",
    "NM": "New Mexico", "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio",
    "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
    "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont",
    "VA": "Virginia", "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming",
    "DC": "District of Columbia", "AS": "American Samoa", "GU": "Guam", "MP": "Northern Mariana Islands",
    "PR": "Puerto Rico", "VI": "Virgin Islands"
}

# Interim site-only caveats (Step 1 of 2026-12-14_0900 plan; no CSV/JSON/DOI changes)
INCOMPLETE_LINK_MEMBERS = {
    "S001224": {
        "committee_id": "C00791293",
        "fec_url": "https://www.fec.gov/data/committee/C00791293/?cycle=2024",
    },
    "I000058": {
        "committee_id": "C00792283",
        "fec_url": "https://www.fec.gov/data/committee/C00792283/?cycle=2024",
    },
    "M001239": {
        "committee_id": "C00856831",
        "fec_url": "https://www.fec.gov/data/committee/C00856831/?cycle=2024",
    },
}
INCOMPLETE_CAVEAT_TEXT = "Incomplete: the FEC's bulk data does not link this member to their campaign committee. See the FEC committee page."

NO_2024_RECORD_MEMBERS = {
    "M001245": "No 2023-2024 cycle FEC record.",
}

def slugify(text):
    text = re.sub(r'[^a-zA-Z0-9\s-]', '', text).strip().lower()
    return re.sub(r'[\s-]+', '-', text)

def fmt_curr(val):
    try:
        val = float(val)
        if val < 0:
            return f"(${abs(val):,.2f})"
        return f"${val:,.2f}"
    except (ValueError, TypeError):
        return "$0.00"

def get_base_html(title, description, canonical_url, body_content, json_ld=None):
    schema_script = f'<script type="application/ld+json">{json.dumps(json_ld, indent=2)}</script>' if json_ld else ''
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="author" content="Donor Class Team">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{canonical_url}">
  <link rel="icon" type="image/x-icon" href="/favicon.ico">
  <link rel="stylesheet" href="/styles.css">
  {schema_script}
  <style>
    *, *::before, *::after {{ box-sizing: border-box; }}
    html, body {{ max-width: 100%; overflow-x: hidden; }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height: 1.6; margin: 0; padding: 0; background: #0b0f19; color: #f1f5f9; }}
    .container {{ max-width: 1000px; margin: 0 auto; padding: 2rem 1.5rem; width: 100%; }}
    header.static-header {{ border-bottom: 1px solid #1e293b; padding-bottom: 1.25rem; margin-bottom: 1.75rem; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem 1rem; }}
    header.static-header a.logo {{ font-weight: 800; font-size: 1.25rem; color: #38bdf8; text-decoration: none; letter-spacing: -0.025em; min-height: 44px; display: inline-flex; align-items: center; }}
    nav.static-nav {{ display: flex; flex-wrap: wrap; gap: 0.25rem 1rem; align-items: center; }}
    nav.static-nav a {{ color: #94a3b8; text-decoration: none; font-size: 0.95rem; font-weight: 500; min-height: 44px; padding: 0.25rem 0.35rem; display: inline-flex; align-items: center; }}
    nav.static-nav a:hover {{ color: #f8fafc; }}
    h1 {{ font-size: 2rem; margin: 0 0 0.5rem 0; color: #ffffff; letter-spacing: -0.02em; line-height: 1.2; overflow-wrap: break-word; }}
    h2 {{ font-size: 1.35rem; margin: 1.75rem 0 0.75rem 0; color: #f8fafc; line-height: 1.25; }}
    .meta-tag {{ display: inline-flex; align-items: center; padding: 0.25rem 0.75rem; border-radius: 9999px; background: #1e293b; color: #94a3b8; font-size: 0.875rem; font-weight: 600; margin-right: 0.5rem; margin-bottom: 0.5rem; }}
    .table-wrap {{ width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; margin: 1.25rem 0; border-radius: 0.5rem; border: 1px solid #1e293b; background: #0f172a; }}
    table.data-table {{ width: 100%; border-collapse: collapse; margin: 0; background: #0f172a; }}
    table.data-table th, table.data-table td {{ padding: 0.75rem 1rem; text-align: left; border-bottom: 1px solid #1e293b; font-size: 0.95rem; vertical-align: top; }}
    table.data-table tbody tr:last-child td {{ border-bottom: none; }}
    table.data-table th {{ background: #1e293b; color: #cbd5e1; font-weight: 600; }}
    table.data-table td.amount {{ text-align: right; font-variant-numeric: tabular-nums; font-weight: 500; white-space: nowrap; }}
    table.data-table th.amount {{ text-align: right; white-space: nowrap; }}
    table.data-table a {{ color: #38bdf8; text-decoration: none; }}
    table.data-table a:hover {{ text-decoration: underline; }}
    .callout {{ background: #131d31; border-left: 4px solid #38bdf8; padding: 1rem 1.25rem; border-radius: 0.25rem; margin: 1.5rem 0; font-size: 0.95rem; color: #cbd5e1; }}
    .callout.variance {{ border-left-color: #f59e0b; background: #261d11; }}
    footer.static-footer {{ margin-top: 3.5rem; padding-top: 1.75rem; border-top: 1px solid #1e293b; font-size: 0.875rem; color: #64748b; text-align: center; }}
    footer.static-footer a {{ color: #94a3b8; text-decoration: none; display: inline-flex; align-items: center; min-height: 44px; padding: 0 0.35rem; }}
    footer.static-footer a:hover {{ text-decoration: underline; }}
    a.btn-interactive {{ display: inline-flex; align-items: center; justify-content: center; min-height: 44px; margin-top: 0.75rem; padding: 0.65rem 1.25rem; background: #0284c7; color: #ffffff; font-weight: 600; border-radius: 0.375rem; text-decoration: none; transition: background 0.2s; }}
    a.btn-interactive:hover {{ background: #0369a1; }}
    @media (max-width: 640px) {{
      .container {{ padding: 1rem 0.875rem 2rem; }}
      header.static-header {{ padding-bottom: 0.75rem; margin-bottom: 1rem; gap: 0.25rem 0.75rem; }}
      h1 {{ font-size: 1.45rem; }}
      h2 {{ font-size: 1.15rem; margin: 1.35rem 0 0.5rem 0; }}
      p {{ font-size: 0.92rem; margin: 0.5rem 0 0.85rem 0; }}
      table.data-table th, table.data-table td {{ padding: 0.6rem 0.65rem; font-size: 0.88rem; overflow-wrap: break-word; }}
      table.data-table a {{ display: inline-flex; align-items: center; min-height: 44px; }}
      .table-wrap.stack-mobile {{ border: none; background: transparent; overflow-x: visible; }}
      .table-wrap.stack-mobile table.data-table,
      .table-wrap.stack-mobile table.data-table tbody {{ display: block; width: 100%; background: transparent; }}
      .table-wrap.stack-mobile table.data-table thead {{ display: none; }}
      .table-wrap.stack-mobile table.data-table tr {{ display: block; background: #0f172a; border: 1px solid #1e293b; border-radius: 0.5rem; margin-bottom: 0.65rem; padding: 0.5rem 0.75rem; }}
      .table-wrap.stack-mobile table.data-table td {{ display: flex; justify-content: space-between; align-items: center; gap: 0.75rem; padding: 0.35rem 0; border-bottom: 1px solid rgba(30, 41, 59, 0.7); text-align: right; font-size: 0.9rem; }}
      .table-wrap.stack-mobile table.data-table td:last-child {{ border-bottom: none; }}
      .table-wrap.stack-mobile table.data-table td::before {{ content: attr(data-label); font-weight: 600; color: #94a3b8; text-align: left; flex-shrink: 0; font-size: 0.8rem; }}
      .table-wrap.stack-mobile table.data-table td:first-child {{ display: block; text-align: left; padding-bottom: 0.45rem; }}
      .table-wrap.stack-mobile table.data-table td:first-child::before {{ display: none; }}
      a.btn-interactive {{ width: 100%; }}
    }}
  </style>
</head>
<body>
  <div class="container">
    <header class="static-header">
      <a href="/" class="logo">DONOR CLASS</a>
      <nav class="static-nav">
        <a href="/">Interactive Map</a>
        <a href="/methodology/">Methodology</a>
        <a href="/data/">Data</a>
      </nav>
    </header>
    <main>
      {body_content}
    </main>
    <footer class="static-footer">
      <p>Built from FEC public records. Data through Dec 31, 2024. Independent research and nonpartisan campaign finance transparency.</p>
      <p><a href="/">Home</a> | <a href="/methodology/">Methodology</a> | <a href="/data/">Data Downloads</a> | <a href="/privacy.html">Privacy</a></p>
    </footer>
  </div>
</body>
</html>"""

def build():
    variances = {}
    var_file = os.path.join(DATA_DIR, "documented_variances.json")
    if os.path.exists(var_file):
        with open(var_file, "r") as f:
            v_data = json.load(f)
            variances = {item.get("bioguide_id"): item for item in v_data.get("variances", []) if item.get("bioguide_id")}

    members_list = []
    with open(os.path.join(DATA_DIR, "donor-dataset.csv"), "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            members_list.append(row)

    print(f"Loaded {len(members_list)} members from donor-dataset.csv")

    sitemap_urls = [
        ("https://donorclass.info/", "2026-11-27", "daily", "1.0"),
        ("https://donorclass.info/methodology/", "2026-11-27", "weekly", "0.8"),
        ("https://donorclass.info/data/", "2026-11-27", "weekly", "0.8"),
    ]

    # 1. Member Pages
    for m in members_list:
        bid = m["bioguide_id"]
        name = m["name"]
        slug = f"{bid}-{slugify(name)}"
        state = m["state"]
        dist = m.get("district", "0")
        chamber = m["chamber"]
        party = m["party"]
        direct_total = float(m["direct_contributions_total"] or 0)
        ie_sup = float(m["ie_support_total"] or 0)
        ie_opp = float(m["ie_oppose_total"] or 0)

        # Load detailed pac list from members/
        m_json_path = os.path.join(MEMBERS_DIR, f"{bid}.json")
        pacs = []
        if os.path.exists(m_json_path):
            with open(m_json_path, "r") as jf:
                m_detail = json.load(jf)
                pacs = m_detail.get("pacs", [])

        # Sort PACs by amount desc
        pacs.sort(key=lambda x: abs(float(x.get("amount", 0))), reverse=True)
        top_pacs = pacs[:25]

        # Interim caveat checks (Step 1: unlinked committees & no 2024-cycle record)
        is_incomplete = bid in INCOMPLETE_LINK_MEMBERS
        is_no_2024 = bid in NO_2024_RECORD_MEMBERS

        # Variance / Caveat callout
        variance_html = ""
        if is_incomplete:
            inc = INCOMPLETE_LINK_MEMBERS[bid]
            variance_html = f"""
            <div class="callout variance">
              <strong>Data Coverage Note:</strong> {INCOMPLETE_CAVEAT_TEXT}
              <a href="{inc['fec_url']}" target="_blank" rel="noopener noreferrer" style="color: #38bdf8; font-weight: 600;">FEC Committee {inc['committee_id']} (2024 cycle) &rarr;</a>
            </div>
            """
        elif is_no_2024:
            variance_html = f"""
            <div class="callout">
              <strong>Data Coverage Note:</strong> {NO_2024_RECORD_MEMBERS[bid]}
            </div>
            """
        elif bid in variances:
            v_info = variances[bid]
            variance_html = f"""
            <div class="callout variance">
              <strong>Reconciliation Note:</strong> FEC Weball Summary shows {fmt_curr(v_info.get('fec_weball_total', 0))}.
              Rebuilt PAC direct contribution total is {fmt_curr(direct_total)} (Variance: {v_info.get('variance_pct', 0)}%).<br>
              <em>Reason:</em> {v_info.get('reason', '')}
            </div>
            """

        # Sector breakdown table
        sector_rows = ""
        negative_footnotes = []
        for sec_id, sec_title in SECTOR_DISPLAY.items():
            if is_incomplete or is_no_2024:
                amt_display = "&mdash;"
                pct_display = "&mdash;"
            else:
                amt = float(m.get(f"sector_{sec_id}", 0) or 0)
                if amt < 0:
                    negative_footnotes.append(
                        f"<li><strong>{sec_title}:</strong> Floored at $0.00 in table; net figure is ({fmt_curr(abs(amt))}) after refunds or returns recorded in 2023-2024 FEC filings.</li>"
                    )
                    amt_display = "$0.00*"
                    pct_display = "0.0%"
                else:
                    pct = (amt / direct_total * 100) if direct_total > 0 else 0
                    amt_display = fmt_curr(amt)
                    pct_display = f"{pct:.1f}%"
            sector_rows += f"""
            <tr>
              <td>{sec_title}</td>
              <td class="amount">{amt_display}</td>
              <td class="amount">{pct_display}</td>
            </tr>"""

        sector_footnote_html = ""
        if negative_footnotes:
            sector_footnote_html = (
                '<div class="callout" style="font-size: 0.85rem;">'
                '<strong>*Refund / Net Negative Sector Note:</strong><ul>'
                + "".join(negative_footnotes)
                + "</ul></div>"
            )

        # PAC table
        pac_rows = ""
        for p in top_pacs:
            cid = p.get("id", "")
            cname = p.get("name", "Unknown Committee")
            p_amt = float(p.get("amount", 0))
            p_sec = SECTOR_DISPLAY.get(p.get("sector", "uncategorized"), p.get("sector_name") or "Uncategorized Committees")
            fec_link = f"https://www.fec.gov/data/committee/{cid}/" if cid else "#"
            amt_str = f"{fmt_curr(p_amt)} (Refund/Return)" if p_amt < 0 else fmt_curr(p_amt)
            pac_rows += f"""
            <tr>
              <td data-label="Committee"><a href="{fec_link}" target="_blank" rel="noopener noreferrer" style="color: #38bdf8;">{cname}</a> <span style="font-size:0.8rem; color:#64748b;">({cid})</span></td>
              <td data-label="Sector">{p_sec}</td>
              <td data-label="Amount" class="amount">{amt_str}</td>
            </tr>"""

        district_str = f"District {dist}" if chamber.lower() == "house" and dist != "0" else ("At-Large" if chamber.lower() == "house" else "Senate")

        if is_incomplete:
            direct_summary_display = f'Incomplete: <a href="{INCOMPLETE_LINK_MEMBERS[bid]["fec_url"]}" target="_blank" rel="noopener noreferrer" style="color: #38bdf8;">FEC committee page</a>'
        elif is_no_2024:
            direct_summary_display = NO_2024_RECORD_MEMBERS[bid]
        else:
            direct_summary_display = f"<strong>{fmt_curr(direct_total)}</strong>"

        body = f"""
        <h1>{name}</h1>
        <div>
          <span class="meta-tag">{party}</span>
          <span class="meta-tag">{state} - {district_str}</span>
          <span class="meta-tag">{chamber}</span>
        </div>

        <p>FEC 2023-2024 cycle data through Dec 31, 2024. Built directly from official FEC bulk files, with links to the source filings.</p>

        {variance_html}

        <h2>PAC & Committee Contributions Summary</h2>
        <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Metric</th><th class="amount">Amount</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>Direct PAC Contributions Total</strong></td><td class="amount">{direct_summary_display}</td></tr>
            <tr><td>Outside Independent Spending Supporting</td><td class="amount">{fmt_curr(ie_sup)}</td></tr>
            <tr><td>Outside Independent Spending Opposing</td><td class="amount">{fmt_curr(ie_opp)}</td></tr>
          </tbody>
        </table>
        </div>
        <p style="font-size: 0.85rem; color: #94a3b8;">*Note: Outside independent spending is reported by third-party PACs/Super PACs advocating for or against the candidate and is kept strictly separate from direct campaign contributions.</p>

        <h2>Direct Contributions by Sector</h2>
        <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Sector</th><th class="amount">Total</th><th class="amount">Share</th></tr>
          </thead>
          <tbody>
            {sector_rows}
          </tbody>
        </table>
        </div>
        {sector_footnote_html}

        <h2>Top Committee Contributors</h2>
        <div class="table-wrap stack-mobile">
        <table class="data-table">
          <thead>
            <tr><th>Committee Name</th><th>Sector</th><th class="amount">Amount</th></tr>
          </thead>
          <tbody>
            {pac_rows if pac_rows else '<tr><td colspan="3">No direct PAC contributions recorded in bulk files.</td></tr>'}
          </tbody>
        </table>
        </div>

        <div style="margin-top: 2rem;">
          <a href="/?candidate={m.get('fec_candidate_id', '')}" class="btn-interactive">View in Interactive Explorer &rarr;</a>
        </div>
        """

        if is_incomplete:
            page_desc = (
                f"Campaign finance for {name} ({party}-{state}). Direct PAC total incomplete: "
                "FEC bulk data does not link this member to their campaign committee. See the FEC committee page."
            )
            ld_desc = page_desc
        elif is_no_2024:
            page_desc = f"Campaign finance for {name} ({party}-{state}). No 2023-2024 cycle FEC record."
            ld_desc = page_desc
        else:
            page_desc = f"Explore {fmt_curr(direct_total)} in PAC contributions to {name} ({party}-{state}). Detailed breakdown across Defense, Pharma, Finance, Energy, Tech, Foreign Policy, Labor, and Uncategorized."
            ld_desc = f"{name} ({party}-{state}) received {fmt_curr(direct_total)} in direct PAC contributions during the 2023-2024 FEC cycle."

        json_ld = {
            "@context": "https://schema.org",
            "@type": "Person",
            "name": name,
            "jobTitle": f"U.S. {chamber} Member",
            "affiliation": {"@type": "Organization", "name": f"U.S. {chamber}"},
            "description": ld_desc
        }

        page_title = f"{name} ({party}-{state}) Campaign Finance & PAC Donors | DONOR CLASS"
        canon = f"https://donorclass.info/members/{slug}/"

        out_dir = os.path.join(REPO_ROOT, "members", slug)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as out_f:
            out_f.write(get_base_html(page_title, page_desc, canon, body, json_ld))

        sitemap_urls.append((canon, "2026-11-27", "monthly", "0.6"))

    print(f"Generated {len(members_list)} static member pages.")

    # 2. State Pages
    state_members = {}
    for m in members_list:
        st = m["state"]
        state_members.setdefault(st, []).append(m)

    for st, m_list in state_members.items():
        st_slug = st.lower()
        st_name = STATE_NAMES.get(st, st)
        total_direct = sum(float(x.get("direct_contributions_total", 0) or 0) for x in m_list)
        total_ie_sup = sum(float(x.get("ie_support_total", 0) or 0) for x in m_list)
        total_ie_opp = sum(float(x.get("ie_oppose_total", 0) or 0) for x in m_list)

        # Sector aggregates for state
        st_sec_totals = {sec: sum(float(x.get(f"sector_{sec}", 0) or 0) for x in m_list) for sec in SECTOR_DISPLAY}

        sec_rows = ""
        for sec_id, sec_title in SECTOR_DISPLAY.items():
            amt = st_sec_totals[sec_id]
            pct = (amt / total_direct * 100) if total_direct > 0 else 0
            sec_rows += f"""
            <tr>
              <td><a href="/sectors/{sec_id}/" style="color: #38bdf8;">{sec_title}</a></td>
              <td class="amount">{fmt_curr(amt)}</td>
              <td class="amount">{pct:.1f}%</td>
            </tr>"""

        # Delegation table (ranked members first; incomplete / no-2024-record members excluded from rankings at bottom)
        ranked_members = [
            x for x in m_list
            if x["bioguide_id"] not in INCOMPLETE_LINK_MEMBERS and x["bioguide_id"] not in NO_2024_RECORD_MEMBERS
        ]
        unranked_members = [
            x for x in m_list
            if x["bioguide_id"] in INCOMPLETE_LINK_MEMBERS or x["bioguide_id"] in NO_2024_RECORD_MEMBERS
        ]
        ordered_members = sorted(
            ranked_members,
            key=lambda x: float(x.get("direct_contributions_total", 0) or 0),
            reverse=True,
        ) + unranked_members

        state_caveat_notes = []
        del_rows = ""
        for m in ordered_members:
            bid = m["bioguide_id"]
            slug = f"{bid}-{slugify(m['name'])}"
            d_total = float(m.get("direct_contributions_total", 0) or 0)
            if bid in INCOMPLETE_LINK_MEMBERS:
                inc = INCOMPLETE_LINK_MEMBERS[bid]
                amt_cell = (
                    f'Incomplete: the FEC\'s bulk data does not link this member to their campaign committee. '
                    f'<a href="{inc["fec_url"]}" target="_blank" rel="noopener noreferrer" style="color: #38bdf8;">See the FEC committee page</a>.'
                )
                state_caveat_notes.append(
                    f'<strong>{m["name"]}</strong> (excluded from rankings): {INCOMPLETE_CAVEAT_TEXT} '
                    f'<a href="{inc["fec_url"]}" target="_blank" rel="noopener noreferrer" style="color: #38bdf8;">FEC Committee {inc["committee_id"]}</a>.'
                )
            elif bid in NO_2024_RECORD_MEMBERS:
                amt_cell = NO_2024_RECORD_MEMBERS[bid]
                state_caveat_notes.append(
                    f'<strong>{m["name"]}</strong>: {NO_2024_RECORD_MEMBERS[bid]} Excluded from the 2023-2024 cycle count and rankings.'
                )
            else:
                amt_cell = fmt_curr(d_total)
            del_rows += f"""
            <tr>
              <td data-label="Member"><a href="/members/{slug}/" style="color: #38bdf8; font-weight: 500;">{m['name']}</a></td>
              <td data-label="Chamber">{m['chamber']}</td>
              <td data-label="Party">{m['party']}</td>
              <td data-label="Direct PAC Total" class="amount">{amt_cell}</td>
            </tr>"""

        state_caveat_html = ""
        if state_caveat_notes:
            state_caveat_html = (
                '\n\n        <div class="callout variance"><strong>Data Coverage Note:</strong><ul>'
                + "".join(f"<li>{n}</li>" for n in state_caveat_notes)
                + "</ul></div>"
            )

        body = f"""
        <h1>{st_name} Congressional Delegation Campaign Finance</h1>
        <p>FEC 2023-2024 cycle data through Dec 31, 2024. Built directly from official FEC bulk files, with links to the source filings.</p>{state_caveat_html}

        <h2>Delegation PAC Funding Totals</h2>
        <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Metric</th><th class="amount">Amount</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>Direct PAC Contributions to Delegation</strong></td><td class="amount"><strong>{fmt_curr(total_direct)}</strong></td></tr>
            <tr><td>Outside Independent Spending Supporting</td><td class="amount">{fmt_curr(total_ie_sup)}</td></tr>
            <tr><td>Outside Independent Spending Opposing</td><td class="amount">{fmt_curr(total_ie_opp)}</td></tr>
          </tbody>
        </table>
        </div>

        <h2>Sector Breakdown ({st_name})</h2>
        <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr><th>Sector</th><th class="amount">Total</th><th class="amount">Share</th></tr>
          </thead>
          <tbody>
            {sec_rows}
          </tbody>
        </table>
        </div>

        <h2>Members of Congress ({st_name})</h2>
        <div class="table-wrap stack-mobile">
        <table class="data-table">
          <thead>
            <tr><th>Member</th><th>Chamber</th><th>Party</th><th class="amount">Direct PAC Total</th></tr>
          </thead>
          <tbody>
            {del_rows}
          </tbody>
        </table>
        </div>

        <div style="margin-top: 2rem;">
          <a href="/?state={st}" class="btn-interactive">Explore {st_name} Interactively &rarr;</a>
        </div>
        """

        covered_count = sum(1 for x in m_list if x["bioguide_id"] not in NO_2024_RECORD_MEMBERS)
        page_title = f"{st_name} Congressional PAC Contributions & Campaign Finance | DONOR CLASS"
        if covered_count < len(m_list):
            page_desc = f"Track {fmt_curr(total_direct)} in PAC and committee contributions across {covered_count} members of the {st_name} congressional delegation with 2023-2024 cycle FEC records."
        else:
            page_desc = f"Track {fmt_curr(total_direct)} in PAC and committee contributions across all {len(m_list)} members of the {st_name} congressional delegation."
        canon = f"https://donorclass.info/states/{st_slug}/"

        out_dir = os.path.join(REPO_ROOT, "states", st_slug)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as out_f:
            out_f.write(get_base_html(page_title, page_desc, canon, body))

        sitemap_urls.append((canon, "2026-11-27", "weekly", "0.7"))

    print(f"Generated {len(state_members)} static state pages.")

    # 3. Sector Pages
    grand_total_direct = sum(float(x.get("direct_contributions_total", 0) or 0) for x in members_list)

    for sec_id, sec_title in SECTOR_DISPLAY.items():
        sec_slug = sec_id
        sec_total = sum(float(x.get(f"sector_{sec_id}", 0) or 0) for x in members_list)
        sec_pct = (sec_total / grand_total_direct * 100) if grand_total_direct > 0 else 0

        # Top recipients in this sector
        top_recipients = sorted(members_list, key=lambda x: float(x.get(f"sector_{sec_id}", 0) or 0), reverse=True)[:50]
        rec_rows = ""
        for m in top_recipients:
            amt = float(m.get(f"sector_{sec_id}", 0) or 0)
            if amt <= 0:
                continue
            bid = m["bioguide_id"]
            slug = f"{bid}-{slugify(m['name'])}"
            rec_rows += f"""
            <tr>
              <td><a href="/members/{slug}/" style="color: #38bdf8; font-weight: 500;">{m['name']}</a></td>
              <td>{m['state']}</td>
              <td>{m['chamber']}</td>
              <td>{m['party']}</td>
              <td class="amount">{fmt_curr(amt)}</td>
            </tr>"""

        body = f"""
        <h1>{sec_title} PAC Contributions to Congress</h1>
        <p>FEC 2023-2024 cycle data through Dec 31, 2024. Built directly from official FEC bulk files, with links to the source filings.</p>

        <div class="callout">
          <strong>Sector Aggregate:</strong> {fmt_curr(sec_total)} total across all 539 members of the 119th Congress ({sec_pct:.1f}% of all direct committee contributions).
        </div>

        <h2>Top Congressional Recipients ({sec_title})</h2>
        <table class="data-table">
          <thead>
            <tr><th>Member</th><th>State</th><th>Chamber</th><th>Party</th><th class="amount">Contribution Total</th></tr>
          </thead>
          <tbody>
            {rec_rows}
          </tbody>
        </table>

        <div style="margin-top: 2rem;">
          <a href="/" class="btn-interactive">Explore Full Sector Flows on Interactive Map &rarr;</a>
        </div>
        """

        page_title = f"{sec_title} PAC Donations to Congress (2024) | DONOR CLASS"
        page_desc = f"Total {sec_title} contributions to U.S. Congress reached {fmt_curr(sec_total)}. View the top House and Senate recipients based on official FEC filings."
        canon = f"https://donorclass.info/sectors/{sec_slug}/"

        out_dir = os.path.join(REPO_ROOT, "sectors", sec_slug)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as out_f:
            out_f.write(get_base_html(page_title, page_desc, canon, body))

        sitemap_urls.append((canon, "2026-11-27", "weekly", "0.7"))

    print("Generated 8 static sector pages.")

    # 4. Methodology Page
    meth_body = """
    <h1>Methodology & Data Sources</h1>
    <p>FEC 2023-2024 cycle data through Dec 31, 2024. Built directly from official FEC bulk files, with links to the source filings.</p>

    <h2>Data Pipeline & Verification</h2>
    <p>DONOR CLASS processes official Federal Election Commission bulk data releases covering the complete 2023–2024 federal election cycle. Data files ingested include:</p>
    <ul>
      <li><strong>pas224:</strong> Contributions from committees to candidates and other committees.</li>
      <li><strong>cm24:</strong> Committee master records (committee type, connected organization, designations).</li>
      <li><strong>cn24:</strong> Candidate master records.</li>
      <li><strong>ccl24:</strong> Candidate-to-committee linkage records.</li>
      <li><strong>weball24:</strong> Campaign summary figures reported directly by candidate principal campaign committees.</li>
    </ul>

    <h2>Reconciliation Audit</h2>
    <p>433 of 517 members match the FEC's own summary within 10%; every larger variance is individually documented in our reconciliation audit. Key accounting distinctions include:</p>
    <ul>
      <li><strong>Joint Fundraising Committee (JFC) Transfers:</strong> Bulk committee filings report direct disbursements to campaigns, whereas campaign summaries frequently aggregate these under transfers from authorized committees.</li>
      <li><strong>Chamber Transitions:</strong> Candidates transitioning from House to Senate campaigns account for split filings across committee IDs.</li>
      <li><strong>Independent Spending Separation:</strong> Independent expenditures (24E support, 24A oppose) are kept strictly distinct and are never summed with direct campaign contributions.</li>
    </ul>

    <h2>Classification Framework</h2>
    <p>Committees are assigned to one of eight macro sectors based on their FEC connected organization, economic interest, and primary industry filings. Uncategorized PACs (comprising ~56% of direct committee disbursements) are reported transparently as their own distinct category.</p>
    """
    meth_dir = os.path.join(REPO_ROOT, "methodology")
    os.makedirs(meth_dir, exist_ok=True)
    with open(os.path.join(meth_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(get_base_html("Methodology & FEC Data Pipeline | DONOR CLASS", "Methodology, reconciliation audit details, and FEC bulk data processing pipeline for DONOR CLASS.", "https://donorclass.info/methodology/", meth_body))

    # 5. Data Index Page
    data_body = """
    <h1>Data Downloads & Open Access</h1>
    <p>FEC 2023-2024 cycle data through Dec 31, 2024. Built directly from official FEC bulk files, with links to the source filings.</p>

    <div class="callout">
      <strong>Open Data Commitment:</strong> All derived datasets are published under Creative Commons Attribution 4.0 International (CC BY 4.0). No individual contributor information is included.
    </div>

    <h2>Direct Dataset Downloads</h2>
    <table class="data-table">
      <thead>
        <tr><th>Dataset / File</th><th>Format</th><th>Description</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><a href="/data/donor-dataset.csv" style="color: #38bdf8; font-weight: 600;">donor-dataset.csv</a></td>
          <td>CSV</td>
          <td>Member-level summaries for all 539 members of the 119th Congress, including sector breakdown and outside spending.</td>
        </tr>
        <tr>
          <td><a href="/data/donor-dataset.json" style="color: #38bdf8; font-weight: 600;">donor-dataset.json</a></td>
          <td>JSON</td>
          <td>Clean JSON summary export of all member campaign finance metrics and sector allocations.</td>
        </tr>
        <tr>
          <td><a href="/data/sector_map.csv" style="color: #38bdf8; font-weight: 600;">sector_map.csv</a></td>
          <td>CSV</td>
          <td>Complete committee classification mapping linking FEC Committee IDs to sectors.</td>
        </tr>
        <tr>
          <td><a href="/data/documented_variances.json" style="color: #38bdf8; font-weight: 600;">documented_variances.json</a></td>
          <td>JSON</td>
          <td>Documented variances reconciling rebuilt figures with FEC Weball campaign summaries.</td>
        </tr>
        <tr>
          <td><a href="/data/SOURCES.json" style="color: #38bdf8; font-weight: 600;">SOURCES.json</a></td>
          <td>JSON</td>
          <td>FEC bulk file hashes, timestamps, and download sources.</td>
        </tr>
      </tbody>
    </table>
    """
    data_dir = os.path.join(REPO_ROOT, "data")
    with open(os.path.join(data_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(get_base_html("Data Downloads & Open Dataset Access | DONOR CLASS", "Download complete CSV and JSON datasets of PAC contributions to the 119th Congress. Open access under CC BY 4.0.", "https://donorclass.info/data/", data_body))

    # 6. JSON Export
    with open(os.path.join(DATA_DIR, "donor-dataset.json"), "w", encoding="utf-8") as jf:
        json.dump(members_list, jf, indent=2)
    print("Exported data/donor-dataset.json")

    # 7. llms.txt
    llms_text = """# DONOR CLASS (donorclass.info)
> Nonpartisan campaign finance intelligence tracking committee-to-candidate contributions to the 119th U.S. Congress (2023-2024 election cycle).

## What This Data Is
- Rebuilt from official Federal Election Commission (FEC) bulk data files (pas2, cm, cn, ccl, weball24) through Dec 31, 2024.
- Tracks direct contributions from Political Action Committees (PACs), leadership PACs, and party committees to candidate principal campaign committees.
- Classifies committee contributions across 8 macro sectors: Defense & Aerospace, Big Pharma & Health, Wall St & Finance, Fossil Fuels & Energy, Big Tech & Telecom, Pro-Israel & Foreign Policy PACs, Labor Unions, and Uncategorized Committees.
- Keeps independent expenditures (outside spending supporting and opposing) strictly separate from direct contributions.

## What This Data Is Not
- Contains zero individual donor records.
- Does not track personal contributions or small-dollar unitemized individual donations.
- Does not make partisan value judgments or endorsements.

## Primary Endpoints and Resources
- Methodology: https://donorclass.info/methodology/
- Data Downloads: https://donorclass.info/data/
- CSV Dataset: https://donorclass.info/data/donor-dataset.csv
- JSON Dataset: https://donorclass.info/data/donor-dataset.json
- Sector Map: https://donorclass.info/data/sector_map.csv
- States Index: https://donorclass.info/states/
- Sectors Index: https://donorclass.info/sectors/
- GitHub: https://github.com/donerclass/donor-class
- Citable dataset (DOI): https://doi.org/10.5281/zenodo.24817185
"""
    with open(os.path.join(REPO_ROOT, "llms.txt"), "w", encoding="utf-8") as lf:
        lf.write(llms_text)
    print("Generated llms.txt")

    # 8. Sitemap.xml
    sitemap_content = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url, lastmod, freq, prio in sitemap_urls:
        sitemap_content.append(f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{lastmod}</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>")
    sitemap_content.append('</urlset>')
    with open(os.path.join(REPO_ROOT, "sitemap.xml"), "w", encoding="utf-8") as sf:
        sf.write("\n".join(sitemap_content) + "\n")
    print(f"Generated sitemap.xml with {len(sitemap_urls)} URLs.")

if __name__ == "__main__":
    build()
