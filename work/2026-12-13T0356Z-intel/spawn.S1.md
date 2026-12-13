# Brief for S1 — S1 — Active threats & vulns

1. Run id: 2026-12-13T0356Z-intel. Today is 2026-12-13, now 2026-12-13T03:56Z (UTC). `window_hours` = 26, `developing_window_hours` = 72.
2. Domain: S1 — Active threats & vulns. Slice: work/2026-12-13T0356Z-intel/slice.S1.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: work/2026-12-13T0356Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-13T0356Z-intel …` for any candidate; entity names through `coverage_lookup.py entity`.
4. Shared ledgers: work/2026-12-13T0356Z-intel/url-liveness.tsv, work/2026-12-13T0356Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-13T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-13T0356Z-intel S1`.
5. Watchlist tasking: products (none configured — no-op, send the line anyway)
6. Domain extras for this fire: KEV window is empty (0 additions since 2026-12-12). The slice closes with 13 changed advisories from the revision watch and the window's EUVD 9.0+ records (20 critical, 2 exploited-listing): triage them as update-of / new candidates. Scheduled multi-product releases duty applies.
