# Brief: S2 — Home region & sector

1. Run id: 2026-12-16T0355Z-intel · today 2026-12-16 · now 2026-12-16T03:55:59Z (UTC) · window_hours 26 · developing_window_hours 72.
2. Domain: Home region & sector. Slice: work/2026-12-16T0355Z-intel/slice.S2.md (records with tier, lookback, recipe notes, unseen in-window items).
3. Dedup: work/2026-12-16T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names via `coverage_lookup.py entity`.
4. Ledgers: work/2026-12-16T0355Z-intel/url-liveness.tsv, work/2026-12-16T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-16T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-16T0355Z-intel S2`.
5. Watchlist tasking: sector-lens (the lists are empty in this deployment: the sweep is a no-op, send the line anyway).
6. Domain extras for this fire:
- Sweep the standing policy/regulatory watch (cti-research definition) through authority records and one OR-joined `news-search` per language covering window_hours. The press-sweep headlines are in slice.S4.md (S4 owns them); S2 reads home-region CERT/regulator records and sector-targeting reports.
- Re-check (reopen on a Swiss or European public body named, a stated vector or a proof of concept): Abacus Research AG attack (Swiss ERP vendor, mail server attacked, no vector so far), Swica (reopen on a vector or public-body customer impact).
