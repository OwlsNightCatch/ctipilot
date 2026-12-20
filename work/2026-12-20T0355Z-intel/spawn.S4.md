# Spawn brief — S4

1. Run id: `2026-12-20T0355Z-intel` · today: 2026-12-20 (Sunday), fire started 2026-12-20T03:55:40Z · `window_hours` = 26 · `developing_window_hours` = 72.
2. Domain: S4 — Incidents & disclosures. Slice: `work/2026-12-20T0355Z-intel/slice.S4.md` (opens with your mission; records carry tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: `work/2026-12-20T0355Z-intel/prior_coverage_brief.research.md` (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE…|"name"|url>` per candidate; entity names through `coverage_lookup.py entity "<name>"`. Never read `prior_coverage.json` or `entities/registry.yaml`.
4. Shared ledgers: `work/2026-12-20T0355Z-intel/url-liveness.tsv` (WebFetch reads only) and `work/2026-12-20T0355Z-intel/claimed.tsv` (claim every story with `python3 tools/claim.py 2026-12-20T0355Z-intel S4 "<key>" "<title>"` before drilling). Body cache via `fetch_source.py --run 2026-12-20T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-20T0355Z-intel S4`.
5. Watchlist tasking: suppliers (the supplier watchlist is empty — a no-op; report `suppliers checked=0, hits=0`)
6. Domain extras for this fire:
   - The press sweep (45 headlines) and the victim-page changes close slice.S4.md; items marked `[covered? <term> → <entry>]` are likely update-of candidates, not new entries.
   - PD-11 breach gate applies: a breach with no home-region/sector/watchlist nexus needs (a)–(d) stated.
   - Re-checks of last fire's borderline drops: GESBAC (reopen on a Swiss customer or the flaw named), Aleno booking-software breach, Axpo/Publica, Belgian SPF Finances (reopen on a vector or Swiss link), Digitec Galaxus claim by Syntax (reopen on confirmation). Tests: `python3 tools/fetch_source.py ransomware-live search <name>`, one `news-search "<name>" --days 4`.
