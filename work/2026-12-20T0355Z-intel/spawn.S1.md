# Spawn brief — S1

1. Run id: `2026-12-20T0355Z-intel` · today: 2026-12-20 (Sunday), fire started 2026-12-20T03:55:40Z · `window_hours` = 26 · `developing_window_hours` = 72.
2. Domain: S1 — Active threats & vulns. Slice: `work/2026-12-20T0355Z-intel/slice.S1.md` (opens with your mission; records carry tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: `work/2026-12-20T0355Z-intel/prior_coverage_brief.research.md` (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE…|"name"|url>` per candidate; entity names through `coverage_lookup.py entity "<name>"`. Never read `prior_coverage.json` or `entities/registry.yaml`.
4. Shared ledgers: `work/2026-12-20T0355Z-intel/url-liveness.tsv` (WebFetch reads only) and `work/2026-12-20T0355Z-intel/claimed.tsv` (claim every story with `python3 tools/claim.py 2026-12-20T0355Z-intel S1 "<key>" "<title>"` before drilling). Body cache via `fetch_source.py --run 2026-12-20T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-20T0355Z-intel S1`.
5. Watchlist tasking: products (the product watchlist is empty — a no-op; report `products checked=0, hits=0`)
6. Domain extras for this fire:
   - KEV window: no KEV additions in the window (kev-window.txt: 0). EUVD window block at the end of the slice carries 15 critical / 8 exploited-listing records: triage each with a disposition.
   - Revision watch: 12 changed advisories listed at the end of the slice — triage each as `update-of` or a one-line drop.
   - Re-checks of last fire's borderline drops (run `python3 tools/coverage_lookup.py check "$RUN_ID" "<subject>"` first for the reason):
     * Samba AD DC CVE-2026-135113 — reopen on a public proof of concept or exploitation. Test: `fetch_source.py enisa-euvd` record + one `WebSearch` for the CVE id.
     * VMware VMSA-2026-0012 and Node.js 26.15.1 CVE-2026-143945 — reopen on a PoC or exploitation. Same test.
     * MIT Kerberos 1.22.5 CVE-2026-155441 — reopen on a scored CVE record or exploitation.
