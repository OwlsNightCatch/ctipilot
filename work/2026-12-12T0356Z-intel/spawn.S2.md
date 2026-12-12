# Brief for S2 — run 2026-12-12T0356Z-intel

- Run id: 2026-12-12T0356Z-intel · today (UTC): 2026-12-12 03:56Z · this is a verified clock.
- window_hours: 26 · developing_window_hours: 72 · gap_hours: 24 (intraday-to-standard window: only the new signal since the last fire; zero is healthy).
- Domain: Home region & sector (S2): Swiss/DACH CERTs, regulators, regional press, sector-targeting reports, the standing policy watch
- Slice: work/2026-12-12T0356Z-intel/slice.S2.md (records with tier, lookback, recipe notes and unseen in-window items) · JSON twin slice.S2.json.
- Dedup: work/2026-12-12T0356Z-intel/prior_coverage_brief.research.md; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|url>…`; entity names through `coverage_lookup.py entity "<name>"`. Never the full prior_coverage.json or entities/registry.yaml.
- Ledgers: work/2026-12-12T0356Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-12T0356Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-12T0356Z-intel S2 "<key>" "<title>"` before drilling). Body cache on via `fetch_source.py --run 2026-12-12T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-12T0356Z-intel S2`.
- Watchlist tasking: sector-lens (public-sector / Switzerland; apply the profile's sector and region lens)
- Extras for this fire:
  1. The standing policy/regulatory watch (composed into your definition) is swept every fire: report what moved inside the window, or one line saying nothing did.
  2. slice.S2.md points at the press sweep lines at the end of slice.S4.md (home-language incident headlines); S4 owns triaging them, but claim and drill any Swiss public-body incident you reach first.
