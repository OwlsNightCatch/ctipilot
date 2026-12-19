# Brief S4 — run 2026-12-19T0355Z-intel

1. Run id: 2026-12-19T0355Z-intel. Today is 2026-12-19, now 2026-12-19T03:55:56Z (UTC). window_hours=26, developing_window_hours=72 (gap 24 h since the last intel fire 2026-12-18T0355Z-intel).
2. Domain: S4 Incidents & disclosures. Slice: work/2026-12-19T0355Z-intel/slice.S4.md (read it in your first call with this brief and the slim coverage view).
3. Dedup: work/2026-12-19T0355Z-intel/prior_coverage_brief.research.md, then `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|url>` for every candidate; entity names through `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
4. Ledgers: work/2026-12-19T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-19T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache on via `fetch_source.py --run 2026-12-19T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-19T0355Z-intel S4`.
5. Watchlist tasking: suppliers (none configured — no-op)
6. Extras for this fire:
   - Slice closes with the press sweep (home-country incident headlines per language) and victim-page changes: triage for Swiss public-body incidents first.
   - borderline-drop re-checks (run `ransomware-live search <name>` and one news-search each): Axpo/Publica/tl (reopen on a vector or a changed instruction), GESBAC communiqué and the NemesIIS claim (reopen when the product is named as NemesIIS or a department statement names the flaw), Digitec Galaxus claim (reopen on confirmation or a public-body link), Aleno booking-software breach (reopen on a public-body customer or a vector).
