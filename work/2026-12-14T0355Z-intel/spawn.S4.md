# Spawn brief — S4

- Run id: 2026-12-14T0355Z-intel
- Today (UTC): 2026-12-14, run started 2026-12-14T03:55:47Z
- window_hours: 26 · developing_window_hours: 72 (gap_hours 24, standard window)
- Domain: S4 — Incidents & disclosures
- Slice: work/2026-12-14T0355Z-intel/slice.S4.md (records with tier, lookback, recipe notes, probe's unseen in-window items)
- Dedup: work/2026-12-14T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-14T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names through `coverage_lookup.py entity`.
- Shared ledgers: work/2026-12-14T0355Z-intel/url-liveness.tsv, work/2026-12-14T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-14T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-14T0355Z-intel S4`.
- Watchlist tasking: suppliers (supplier watchlist is empty: the sweep is a no-op, report 'suppliers checked=0')
- Domain extras: slice.S4.md carries the press sweep (45 headlines, home outlets first), victim-page changes and home-region incident entries that cite no victim page. Re-checks of last fire's borderline drops (each with its reopen condition; run the check, do not re-derive): (1) South Tyrol SIAG cyberattack — reopen on a vector, an actor or a Swiss link; (2) UK Atomic Energy Authority cyberattack — reopen on UKAEA/NCSC-UK naming the flaw; (3) Klinikum Chemnitz and the Nightmare Eclipse claim — reopen on a named vector or a second source; (4) French Health and Labour ministries hosting-platform attack — reopen on a named vector/provider. Open backlog row (held until 2026-12-21): Swiss wastewater treatment plant, office network compromised for months, found after a cantonal police warning in mid-August 2026 traced through fedpol — one `news-search` / primary check for a named operator, canton or vector; report whether the held condition changed.
