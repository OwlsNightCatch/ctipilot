# Brief: S4 — Incidents & disclosures
Run id: 2026-12-21T0355Z-intel
Today (UTC): 2026-12-21, now 03:5x UTC (run started 2026-12-21T03:55:55Z). Clock verified against external Date header.
window_hours: 26 · developing_window_hours: 72
Slice: work/2026-12-21T0355Z-intel/slice.S4.md
Dedup: work/2026-12-21T0355Z-intel/prior_coverage_brief.research.md (slim view) and `python3 tools/coverage_lookup.py check 2026-12-21T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names via `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
Shared ledgers: work/2026-12-21T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-21T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-21T0355Z-intel S4 "<key>" "<title>"` before drilling). Body cache on: always `fetch_source.py --run 2026-12-21T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-21T0355Z-intel S4`.
Findings file: work/2026-12-21T0355Z-intel/findings.S4.yaml
Domain: S4 — Incidents & disclosures (breaches / ransomware): victim statements, DPA notices, leak-site claims per PD-6, under the PD-11 breach gate. The press sweep headlines close slice.S4.md (home outlets first), then the victim-page changes and the home-region incident entries of the last 72 h whose victim pages need a lookup.
Watchlist tasking: suppliers (none configured: no-op; send the line anyway).
Domain extras: re-check these borderline drops of the last fire with their reopen conditions: (1) Neuchâtel preventive shutdowns — reopen when the canton names a product or CVE or reports a compromise; (2) Feratel Deskline — reopen when Feratel or a Swiss public body names the flaw or confirms data theft; (3) University of Basel — reopen on a vector, an actor or a publication; (4) Axpo / tl Lausanne — reopen on a vector or a changed customer instruction; (5) Digitec Galaxus — reopen on a named partner serving public bodies or a vector. Commands: `python3 tools/fetch_source.py --run 2026-12-21T0355Z-intel news-search "<name>" --langs de,fr,it --days 3` and `ransomware-live search <name>` where available.
