# Brief: S3 — Research & reporting

- Run id: 2026-12-06T0355Z-intel
- Today (UTC): 2026-12-06, run started 2026-12-06T03:55:51Z (clock cross-checked against network Date header, skew 0 s)
- window_hours: 26 (gap_hours 24, standard window; developing_window_hours 72)
- Domain: S3 — Research & reporting
- Slice: work/2026-12-06T0355Z-intel/slice.S3.md (JSON twin slice.S3.json)
- Dedup: work/2026-12-06T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-06T0355Z-intel <CVE|name|URL>`; entities via `python3 tools/coverage_lookup.py entity "<name>"`. Never the full prior_coverage.json or entities/registry.yaml.
- Shared ledgers: work/2026-12-06T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-06T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-06T0355Z-intel S3 "<key>" "<title>"`). Body cache on through `fetch_source.py --run 2026-12-06T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-06T0355Z-intel S3`.
- Watchlist tasking: none
- Domain extras for this fire:
  - Window is 26 h, no outage backfill needed (gap 24 h).
  - Re-check: Linux kernel Netfilter conntrack CVE-2026-139281 (reopen: PoC, exploitation, KEV or Debian/Ubuntu fix with exploitation signal).
