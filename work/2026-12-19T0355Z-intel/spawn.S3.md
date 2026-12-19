# Brief S3 — run 2026-12-19T0355Z-intel

1. Run id: 2026-12-19T0355Z-intel. Today is 2026-12-19, now 2026-12-19T03:55:56Z (UTC). window_hours=26, developing_window_hours=72 (gap 24 h since the last intel fire 2026-12-18T0355Z-intel).
2. Domain: S3 Research & reporting. Slice: work/2026-12-19T0355Z-intel/slice.S3.md (read it in your first call with this brief and the slim coverage view).
3. Dedup: work/2026-12-19T0355Z-intel/prior_coverage_brief.research.md, then `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|url>` for every candidate; entity names through `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
4. Ledgers: work/2026-12-19T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-19T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache on via `fetch_source.py --run 2026-12-19T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-19T0355Z-intel S3`.
5. Watchlist tasking: none
6. Extras for this fire:
   - Slice ends with the active-threat watch (English headlines naming the window's most-carried threat names): triage them as discovery leads, then trace to the primary research.
   - borderline-drop re-checks: GhostBroker and DarkSwordBroker (reopen on a second lab or a European public-sector victim), WhiteArmor ransomware (reopen on a European public-sector victim or a new technique).
