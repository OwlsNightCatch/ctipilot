# Spawn brief — S3 (Research & reporting)

1. Run id: 2026-12-03T0356Z-intel · today (UTC): 2026-12-03T03:57Z · window_hours: 24 (gap to previous intel fire 4.5 h, intraday: only the new signal since 2026-12-02T23:29Z matters, dedup decides the rest).
2. Domain: S3 — Research & reporting. Slice: work/2026-12-03T0356Z-intel/slice.S3.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: work/2026-12-03T0356Z-intel/prior_coverage_brief.research.md before fetching; `python3 tools/coverage_lookup.py check 2026-12-03T0356Z-intel <CVE|name|URL> …` for any candidate; entity names through `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
4. Ledgers: work/2026-12-03T0356Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-03T0356Z-intel/claimed.tsv via `python3 tools/claim.py 2026-12-03T0356Z-intel S3 "<key>" "<title>"`. Body cache on through `fetch_source.py --run 2026-12-03T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-03T0356Z-intel S3`.
5. Watchlist tasking: none
6. Extras for this fire: none beyond the slice.
