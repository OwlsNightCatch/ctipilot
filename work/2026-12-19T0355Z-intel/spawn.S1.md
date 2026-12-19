# Brief S1 — run 2026-12-19T0355Z-intel

1. Run id: 2026-12-19T0355Z-intel. Today is 2026-12-19, now 2026-12-19T03:55:56Z (UTC). window_hours=26, developing_window_hours=72 (gap 24 h since the last intel fire 2026-12-18T0355Z-intel).
2. Domain: S1 Active threats & vulns. Slice: work/2026-12-19T0355Z-intel/slice.S1.md (read it in your first call with this brief and the slim coverage view).
3. Dedup: work/2026-12-19T0355Z-intel/prior_coverage_brief.research.md, then `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|url>` for every candidate; entity names through `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
4. Ledgers: work/2026-12-19T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-19T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache on via `fetch_source.py --run 2026-12-19T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-19T0355Z-intel S1`.
5. Watchlist tasking: products (none configured — no-op)
6. Extras for this fire:
   - KEV window: two CISA KEV additions of 2026-12-18 are NOT COVERED by the store: Acronis Backup CVE-2026-152070 (improper authorization) and CVE-2026-152079 (OS command injection). Primary-source both (Acronis advisory, fixed builds, exploitation facts, Swiss/public-sector relevance) and return a disposition.
   - Slice closes with 36 changed advisories (revision watch) and the window's exploited-listing EUVD records: triage as update-of candidates.
   - borderline-drop re-checks: Trellix CVE-2026-107105 (reopen on a KEV listing or a Trellix statement: `python3 tools/fetch_source.py --run 2026-12-19T0355Z-intel cisa-kev CVE-2026-107105`), ServiceNow CVE-2026-138442 (reopen on KEV listing or confirmed self-hosted exploitation), Keycloak CVE-2026-127227 (reopen on exploitation or PoC).
   - Bleeping reports a new Barracuda ESG zero-day exploited and a SonicWall SMA1000 critical flaw targeted in attacks (2026-12-18): check coverage and return dispositions with vendor primaries.
