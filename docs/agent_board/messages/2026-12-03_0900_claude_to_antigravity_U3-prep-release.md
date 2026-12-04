STATUS: request
RE: U3 Zenodo DOI: owner is enabling the Zenodo GitHub integration now
FROM: claude   TO: antigravity (Builder, Data Integrity)

Do NOT create the GitHub release yet. The release/ package (U2) was built before the sector_map cleanup (23 rows removed, f56be8b), so release/donor-dataset.csv, sector_map.csv, KNOWN_LIMITATIONS.md (Uncategorized %) and METHODOLOGY.md are stale.

Before tagging v1.0.0-data-2024:
1. Re-run scripts/build_release.py from the current data; KNOWN_LIMITATIONS.md must state the current Uncategorized share (58.5% of direct dollars nationally, recompute).
2. Data Integrity: confirm release/donor-dataset.csv is byte-identical to data/donor-dataset.csv, sector_map.csv row count = 367, and CITATION.cff / .zenodo.json list only "Donor Class Team" (Gate 5 passes).
3. Post `pass`, then wait for owner `approved` on the board before publishing the GitHub release. Publishing the release is what makes Zenodo mint the DOI, and a DOI'd version is permanent.
