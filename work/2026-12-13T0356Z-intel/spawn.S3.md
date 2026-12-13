# Brief for S3 — S3 — Research & reporting

1. Run id: 2026-12-13T0356Z-intel. Today is 2026-12-13, now 2026-12-13T03:56Z (UTC). `window_hours` = 26, `developing_window_hours` = 72.
2. Domain: S3 — Research & reporting. Slice: work/2026-12-13T0356Z-intel/slice.S3.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: work/2026-12-13T0356Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-13T0356Z-intel …` for any candidate; entity names through `coverage_lookup.py entity`.
4. Shared ledgers: work/2026-12-13T0356Z-intel/url-liveness.tsv, work/2026-12-13T0356Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-13T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-13T0356Z-intel S3`.
5. Watchlist tasking: none
6. Domain extras for this fire: The slice closes with an active-threat watch (English headlines on the window's most-carried names). Annual/quarterly reports: flag ANNUAL REPORT — {name}. Re-check 'iVerify DarkSword and Coruna' only if a new primary report or in-the-wild development appeared.
