# Spawn brief — S3 (Research & reporting)

1. Run id: 2026-12-18T0355Z-intel · today is 2026-12-18, now 2026-12-18T03:55:44Z (UTC, verified against an external Date header) · window_hours=26 · developing_window_hours=72 (previous intel fire 2026-12-17T0355Z-intel, gap 24 h).
2. Domain: S3 — Research & reporting. Slice: work/2026-12-18T0355Z-intel/slice.S3.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: work/2026-12-18T0355Z-intel/prior_coverage_brief.research.md (read before fetching); `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE…> "<name>" <url>` for any candidate; `coverage_lookup.py entity "<name>"` for names. Never the full prior_coverage.json or entities/registry.yaml.
4. Shared ledgers: work/2026-12-18T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-18T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-18T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-18T0355Z-intel S3`. Findings go to work/2026-12-18T0355Z-intel/findings.S3.yaml.
5. Watchlist tasking: none (no watchlist duty)
6. Extras for this fire:
   - The active-threat watch (English headlines naming the window's most-carried threat names) closes slice.S3.md: triage those headlines against the coverage brief.
   - Borderline-drop re-checks (reopen conditions): Zimperium Coruna and DarkSword (reopen on a second lab, an Apple advisory or a confirmed iOS 26 chain); QuoIntelligence synthesis (reopen when the BACS or a lab states the same figures first-hand); ESET RandReaper (reopen on a European or Swiss victim); CERT-EU "Close the doors before the break" / ENISA CNW-2026-08 (reopen on a named technique, product or Swiss body the ARTEX, VAPOR PANDA and BACS entries lack).
