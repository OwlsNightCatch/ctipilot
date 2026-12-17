# Spawn brief — S3 (Research & reporting)

1. Run id: 2026-12-17T0355Z-intel · today: 2026-12-17 · now: 2026-12-17T03:55:47Z (UTC) · window_hours: 26 · developing_window_hours: 72
2. Domain: S3 — Research & reporting. Slice: work/2026-12-17T0355Z-intel/slice.S3.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: work/2026-12-17T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|url>` for any candidate; entity names via `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
4. Ledgers: work/2026-12-17T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-17T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `python3 tools/fetch_source.py --run 2026-12-17T0355Z-intel …`. Close with `python3 tools/findings_close.py 2026-12-17T0355Z-intel S3`.
5. Watchlist tasking: none
6. Domain extras for this fire: 
- The active-threat watch headlines (English press naming the window's most-carried threat names) close slice.S3.md; follow any that reveal primary research not yet covered.
- Re-check of last fire's drops (reopen = a named technique or a Swiss victim/product match): Fastly Threat Insights / Symantec 'Machine Speed' whitepaper; Unit 42 Open VSX Ethereum C2 / PickBucket / Expel VZLoader fake FTK Imager / CL-CRI-1331 / 0day Rubbish and Plumb; Krebs ARTEX scale / NorForge camouflaged ARTEX.
- A window over 26 h hands S3 unread research records; this window is 26 h so no hand sweep is expected.
