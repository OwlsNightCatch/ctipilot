# Brief for S2 — S2 — Home region & sector

1. Run id: 2026-12-13T0356Z-intel. Today is 2026-12-13, now 2026-12-13T03:56Z (UTC). `window_hours` = 26, `developing_window_hours` = 72.
2. Domain: S2 — Home region & sector. Slice: work/2026-12-13T0356Z-intel/slice.S2.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: work/2026-12-13T0356Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-13T0356Z-intel …` for any candidate; entity names through `coverage_lookup.py entity`.
4. Shared ledgers: work/2026-12-13T0356Z-intel/url-liveness.tsv, work/2026-12-13T0356Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-13T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-13T0356Z-intel S2`.
5. Watchlist tasking: sector-lens (public-sector, Switzerland)
6. Domain extras for this fire: Standing policy watch applies. Re-check (borderline-drop of the last fire): 'Federal Council Army support policy and the E-CSC founding (NCSC-CH, 2026-12-11)' — reopen if a further NCSC/ISG step or deadline lands; and 'Abacus Research and the SRF energy-sector cybersecurity centre' — reopen if Swiss public-sector impact is stated. Test with one news-search per language over --days 3.
