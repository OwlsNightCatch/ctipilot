Run id: 2026-12-24T0355Z-intel. Now (UTC): 2026-12-24T03:55Z. window_hours=26, developing_window_hours=72 (a source published before 2026-12-23T01:55Z is out of window unless the slice record's lookback_hours reaches further).
Domain: S2 — home region and sector. Your slice: work/2026-12-24T0355Z-intel/slice.S2.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
Dedup: read work/2026-12-24T0355Z-intel/prior_coverage_brief.research.md before fetching; check any candidate with `python3 tools/coverage_lookup.py check 2026-12-24T0355Z-intel …` and entity names with `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml.
Ledgers: work/2026-12-24T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-24T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Read pages with `python3 tools/fetch_source.py --run 2026-12-24T0355Z-intel extract <URL>`. Close with `python3 tools/findings_close.py 2026-12-24T0355Z-intel S2`.
Watchlist tasking: sector-lens (public-sector)
Fire extras:
- Standing policy watch as composed in your definition.
- The press sweep headlines sit at the end of slice.S4.md for S4; you own the home-region authority records and regional public-body stories.
