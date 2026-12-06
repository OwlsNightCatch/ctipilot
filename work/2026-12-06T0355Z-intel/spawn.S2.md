# Brief: S2 — Home region & sector

- Run id: 2026-12-06T0355Z-intel
- Today (UTC): 2026-12-06, run started 2026-12-06T03:55:51Z (clock cross-checked against network Date header, skew 0 s)
- window_hours: 26 (gap_hours 24, standard window; developing_window_hours 72)
- Domain: S2 — Home region & sector
- Slice: work/2026-12-06T0355Z-intel/slice.S2.md (JSON twin slice.S2.json)
- Dedup: work/2026-12-06T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-06T0355Z-intel <CVE|name|URL>`; entities via `python3 tools/coverage_lookup.py entity "<name>"`. Never the full prior_coverage.json or entities/registry.yaml.
- Shared ledgers: work/2026-12-06T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-06T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-06T0355Z-intel S2 "<key>" "<title>"`). Body cache on through `fetch_source.py --run 2026-12-06T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-06T0355Z-intel S2`.
- Watchlist tasking: sector-lens (public-sector, Switzerland; standing policy watch per your definition)
- Domain extras for this fire:
  - slice.S2.md points at the press sweep that closes slice.S4.md (home-country incident headlines): read it for Swiss public-body incidents before duplicating with your own news-search.
  - Policy watch: windows under 30 h check what moved since the last fire (news-search --days 1).
  - Re-check: BACS reporting duty / Information Security Act items, Federal Council critical-infrastructure act (reopen: consultation draft or reporting threshold), Swiss CA use of ECDSA P-256 roots (reopen: a Swiss CA named).
