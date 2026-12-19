# Brief S2 — run 2026-12-19T0355Z-intel

1. Run id: 2026-12-19T0355Z-intel. Today is 2026-12-19, now 2026-12-19T03:55:56Z (UTC). window_hours=26, developing_window_hours=72 (gap 24 h since the last intel fire 2026-12-18T0355Z-intel).
2. Domain: S2 Home region & sector. Slice: work/2026-12-19T0355Z-intel/slice.S2.md (read it in your first call with this brief and the slim coverage view).
3. Dedup: work/2026-12-19T0355Z-intel/prior_coverage_brief.research.md, then `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|url>` for every candidate; entity names through `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
4. Ledgers: work/2026-12-19T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-19T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache on via `fetch_source.py --run 2026-12-19T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-19T0355Z-intel S2`.
5. Watchlist tasking: sector-lens (public-sector / Switzerland) plus the standing policy watch
6. Extras for this fire:
   - Run the standing policy/regulatory watch (composed into your definition) and the press-sweep lines in the slice (S4 slice holds the home-country incident headlines; slice.S2.md points at them).
   - borderline-drop re-checks: CSIRT Italia BL01/261217 (reopen on a named campaign or product), 8Base indictment by the Swiss Attorney General (reopen on a new technique or a Swiss public-body victim).
