# Brief: S3 — Research & reporting

1. Run id: 2026-12-16T0355Z-intel · today 2026-12-16 · now 2026-12-16T03:55:59Z (UTC) · window_hours 26 · developing_window_hours 72.
2. Domain: Research & reporting. Slice: work/2026-12-16T0355Z-intel/slice.S3.md (records with tier, lookback, recipe notes, unseen in-window items).
3. Dedup: work/2026-12-16T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names via `coverage_lookup.py entity`.
4. Ledgers: work/2026-12-16T0355Z-intel/url-liveness.tsv, work/2026-12-16T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-16T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-16T0355Z-intel S3`.
5. Watchlist tasking: none (the lists are empty in this deployment: the sweep is a no-op, send the line anyway).
6. Domain extras for this fire:
- Active-threat watch headlines (17 on 10 names) close slice.S3.md: use them to find primary research for the window's most-carried threat names.
- Flag any ANNUAL REPORT — {name} (PD-9). Gap is 24 h so no lookback catch-up beyond what the slice hands you.
