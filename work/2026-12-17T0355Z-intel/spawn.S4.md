# Spawn brief — S4 (Incidents & disclosures)

1. Run id: 2026-12-17T0355Z-intel · today: 2026-12-17 · now: 2026-12-17T03:55:47Z (UTC) · window_hours: 26 · developing_window_hours: 72
2. Domain: S4 — Incidents & disclosures. Slice: work/2026-12-17T0355Z-intel/slice.S4.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: work/2026-12-17T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|url>` for any candidate; entity names via `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
4. Ledgers: work/2026-12-17T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-17T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `python3 tools/fetch_source.py --run 2026-12-17T0355Z-intel …`. Close with `python3 tools/findings_close.py 2026-12-17T0355Z-intel S4`.
5. Watchlist tasking: suppliers (the profile configures none: no-op, say so in the ledger)
6. Domain extras for this fire: 
- Press sweep (home-country incident headlines per language) and victim-page changes close slice.S4.md; the home-region incident entries of the last 72 h that cite no victim-own page are listed there for a one-time lookup each.
- Re-check of last fire's drop: Scalingo SSB-2026-009 (reopen: a Swiss customer or a published vector); test: one `news-search` / ransomware-live search naming Scalingo.
- Breach gate (PD-11 stricter) applies; leak-site claims per PD-6.
