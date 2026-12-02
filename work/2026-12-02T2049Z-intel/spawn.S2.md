# Brief S2: S2, home region and sector (home-region CERTs and regulators, regional press in DE/FR/IT including `fetch_source.py news-search`, sector-targeting reports from any region, the standing policy and regulatory watch).

- Run id: 2026-12-02T2049Z-intel
- Today: 2026-12-02, now about 20:52 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T18:23Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Ledgers: work/2026-12-02T2049Z-intel/url-liveness.tsv and work/2026-12-02T2049Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T2049Z-intel`.
- Dedup: read work/2026-12-02T2049Z-intel/prior_coverage_brief.research.md first (99 entries, the last 14 days). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T2049Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Domain: S2, home region and sector (home-region CERTs and regulators, regional press in DE/FR/IT including `fetch_source.py news-search`, sector-targeting reports from any region, the standing policy and regulatory watch).
- Slice: work/2026-12-02T2049Z-intel/slice.S2.md (every record needs a source_ledger row)
- Watchlist tasking: sector-lens (the watchlists are empty, so the sweep is a no-op; send the line anyway).
- Extras for this fire:
  - Findings file: work/2026-12-02T2049Z-intel/findings.S2.yaml.
  - A window under 12 hours is not this one (24 h), but the fire is intraday: for the standing policy watch check what moved since the 18:23Z fire (`news-search --days 1`), not the whole watch again.
  - Reopen conditions from earlier drops: NoName057(16) and the Lugano OSCE ministerial council on 3 and 4 December (a BACS advisory for the council or a NoName claim naming a Swiss target), Graubünden ePortal AGOV migration and Kanton Aargau CyRA pilot (a deadline or obligation for communes), Greek Foreign and Justice Ministry breaches (a named vector, tool or a primary Greek source), BACS AI-cryptanalysis technology note (a deadline or a named weakness in a deployed algorithm), Basel-Stadt data-protection commissioner cloud VPN and proxy directive (upheld, overturned, or another canton or the federal administration takes a comparable position), Czech DIA citizen-portal defacement (a stated product or flaw, or a Swiss analogue), Smile credential intrusion (a Swiss or public-body client), peer-government AI-enabled intrusions at the European Commission, UK DWP and Canada NEXCOL (a named vector, tool or actor), Flemish eSignFlow supplier (a Swiss link), Quimper and QBO (a Swiss link), Turnitin (a Swiss institution or BACS confirmation).
