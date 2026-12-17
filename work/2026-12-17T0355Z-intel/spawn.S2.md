# Spawn brief — S2 (Home region & sector)

1. Run id: 2026-12-17T0355Z-intel · today: 2026-12-17 · now: 2026-12-17T03:55:47Z (UTC) · window_hours: 26 · developing_window_hours: 72
2. Domain: S2 — Home region & sector. Slice: work/2026-12-17T0355Z-intel/slice.S2.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: work/2026-12-17T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|url>` for any candidate; entity names via `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
4. Ledgers: work/2026-12-17T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-17T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `python3 tools/fetch_source.py --run 2026-12-17T0355Z-intel …`. Close with `python3 tools/findings_close.py 2026-12-17T0355Z-intel S2`.
5. Watchlist tasking: sector-lens (public-sector / Swiss federal, cantonal, communal lens)
6. Domain extras for this fire: 
- Press sweep headlines are at the end of slice.S4.md and slice.S2.md points at it; S2 still owns the standing policy/regulatory watch (composed in your definition) with one OR-joined news-search per language covering window_hours.
- Re-check of last fire's drop: France NIS2/resilience/DORA final adoption (reopen: a Swiss transposition dependency); BACS AI and cryptology outlook (primary 2026-12-01, outside window, no re-check needed).
