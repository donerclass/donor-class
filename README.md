# DONOR CLASS: Who Funds the U.S. Congress?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24817185.svg)](https://doi.org/10.5281/zenodo.24817185)
![Data](https://img.shields.io/badge/Data-FEC_bulk_files_2023--2024-0ea5e9)
![Members](https://img.shields.io/badge/Congress-539_members-10b981)
![License](https://img.shields.io/badge/Data-CC_BY_4.0-f59e0b)

A nonpartisan, open-source tracker of political action committee (PAC) and committee money flowing to the 539 sitting members of the 119th U.S. Congress. Built directly from official FEC bulk files, with links to the source filings.

**Live site:** [donorclass.info](https://donorclass.info) | **Citable dataset:** [doi.org/10.5281/zenodo.24817185](https://doi.org/10.5281/zenodo.24817185)

---

## What the data covers

- **Cycle:** 2023-2024 FEC election cycle, filings through December 31, 2024.
- **Sources:** FEC bulk files `pas2`, `cm`, `cn`, `ccl`, and `weball24`. File hashes and download dates are in `data/SOURCES.json`.
- **Direct contributions:** committee contributions to a member's campaign (FEC transaction types 24K and 24Z), net of refunds.
- **Independent spending:** outside spending supporting (24E) or opposing (24A) a member. Reported separately and never added to direct contributions. It is not money the member received.
- **Sectors (8):** Defense & Aerospace; Big Pharma & Health; Wall St & Finance; Fossil Fuels & Energy; Big Tech & Telecom; Pro-Israel & Foreign Policy PACs; Labor Unions; Uncategorized Committees. Each classification in `data/sector_map.csv` has a documented basis. Committees without one stay Uncategorized (currently 58.5% of direct dollars).
- **Committee-level only:** no individual donor names or records.

## How accurate it is

- **433 of 517** members match the FEC's own candidate summary within 10%.
- Every larger difference has a written explanation in `data/documented_variances.json` and the [reconciliation audit](docs/RECONCILIATION_AUDIT_2024.md).
- Every member page links to the FEC committee filings behind its numbers.
- Corrections are posted publicly when figures change.

## How to cite

> Donor Class Team. (2026). *DONOR CLASS: Committee-to-Candidate Contributions to the 119th Congress, 2023-2024 FEC Cycle* (Version 1.0.0-data-2024) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24817186

To always cite the latest version, use the concept DOI: https://doi.org/10.5281/zenodo.24817185. See also `CITATION.cff`.

## Data downloads

- `release/`: the versioned dataset archived on Zenodo, with data dictionary, methodology, known limitations, and reconciliation audit
- `data/donor-dataset.csv`: member-level dataset
- `data/sector_map.csv`: committee-to-sector classifications with basis
- Site downloads: [donorclass.info/data/](https://donorclass.info/data/)

## Repository layout

```text
index.html, app.js, styles.css   Interactive map and explorer (static, client-side)
members/, states/, sectors/      Static HTML pages, one per member, state, and sector
data/                            Dataset, sector map, documented variances, sources
release/                         Versioned dataset package (archived on Zenodo)
scripts/                         Data pipeline and checks
docs/                            Methodology, reconciliation audit, rules, agent board
archive/                         Retired modeled-data generator (not used; kept for transparency)
```

## Rebuilding from source

```bash
python3 scripts/fetch_fec_bulk.py        # download FEC bulk files, record hashes
python3 scripts/build_dataset.py         # parse, de-duplicate, classify, aggregate
python3 scripts/validate_rebuild.py      # reconcile against the FEC candidate summary
python3 scripts/build_static_pages.py    # generate member, state, and sector pages
python3 scripts/build_release.py         # assemble the release/ package
```

Run locally: `python3 -m http.server 8080`, then open `http://localhost:8080`.

## History

Launch figures (November 2026) were modeled estimates, not FEC records. They were withdrawn and every number was rebuilt from FEC bulk data. The old generator is archived in `archive/` and is not part of the build.

## License

Code: MIT (`LICENSE`). Data and derived classifications: CC BY 4.0 (`DATA_LICENSE.md`), attribution "Donor Class Team, donorclass.info". Underlying FEC records are public U.S. government data.
