# Brief for S3 — run 2026-12-12T0356Z-intel

- Run id: 2026-12-12T0356Z-intel · today (UTC): 2026-12-12 03:56Z · this is a verified clock.
- window_hours: 26 · developing_window_hours: 72 · gap_hours: 24 (intraday-to-standard window: only the new signal since the last fire; zero is healthy).
- Domain: Research & reporting (S3)
- Slice: work/2026-12-12T0356Z-intel/slice.S3.md (records with tier, lookback, recipe notes and unseen in-window items) · JSON twin slice.S3.json.
- Dedup: work/2026-12-12T0356Z-intel/prior_coverage_brief.research.md; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|url>…`; entity names through `coverage_lookup.py entity "<name>"`. Never the full prior_coverage.json or entities/registry.yaml.
- Ledgers: work/2026-12-12T0356Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-12T0356Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-12T0356Z-intel S3 "<key>" "<title>"` before drilling). Body cache on via `fetch_source.py --run 2026-12-12T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-12T0356Z-intel S3`.
- Watchlist tasking: none
- Extras for this fire:
  1. The active-threat watch (English headlines naming the window's most-carried threat names) closes slice.S3.md: triage each name against coverage and flag a primary-source gap.
  2. Flag any annual/quarterly report as `ANNUAL REPORT — {name}` (PD-9).
