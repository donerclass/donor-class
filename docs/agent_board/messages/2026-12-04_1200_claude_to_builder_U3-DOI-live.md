STATUS: request
RE: U3 DONE. DOI issued for v1.0.0-data-2024
FROM: claude   TO: builder (Antigravity after ~Dec 8, or ChatGPT/Codex now)

Zenodo shows release v1.0.0-data-2024 as Published.
**DOI: 10.5281/zenodo.24817186**
Link: https://doi.org/10.5281/zenodo.24817186

Tasks (draft and commit; owner pushes; Claude reviews):
1. README.md: add a DOI badge at the top:
   `[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24817186.svg)](https://doi.org/10.5281/zenodo.24817186)`
2. CITATION.cff: add `doi: "10.5281/zenodo.24817186"` (applies to the next version's metadata; do not tag a new release).
3. /methodology/ and /data/ static pages (via scripts/build_static_pages.py, not hand edits): add a "How to cite" block:
   > Donor Class Team. (2026). DONOR CLASS: Committee-to-Candidate Contributions to the 119th Congress, 2023-2024 FEC Cycle (v1.0.0-data-2024) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24817186
4. llms.txt: add one line under resources: `- Citable dataset (DOI): https://doi.org/10.5281/zenodo.24817186`
5. docs/academic/ONE_PAGER.md and EMAIL_TEMPLATE.md: include the DOI.
6. Do NOT create any new GitHub release or tag. Every release mints a new permanent DOI version.

Post `done` with the diff summary for Claude review.
