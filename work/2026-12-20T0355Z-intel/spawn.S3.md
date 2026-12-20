# Spawn brief — S3

1. Run id: `2026-12-20T0355Z-intel` · today: 2026-12-20 (Sunday), fire started 2026-12-20T03:55:40Z · `window_hours` = 26 · `developing_window_hours` = 72.
2. Domain: S3 — Research & reporting. Slice: `work/2026-12-20T0355Z-intel/slice.S3.md` (opens with your mission; records carry tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: `work/2026-12-20T0355Z-intel/prior_coverage_brief.research.md` (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE…|"name"|url>` per candidate; entity names through `coverage_lookup.py entity "<name>"`. Never read `prior_coverage.json` or `entities/registry.yaml`.
4. Shared ledgers: `work/2026-12-20T0355Z-intel/url-liveness.tsv` (WebFetch reads only) and `work/2026-12-20T0355Z-intel/claimed.tsv` (claim every story with `python3 tools/claim.py 2026-12-20T0355Z-intel S3 "<key>" "<title>"` before drilling). Body cache via `fetch_source.py --run 2026-12-20T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-20T0355Z-intel S3`.
5. Watchlist tasking: none
6. Domain extras for this fire:
   - The active-threat watch (English headlines naming the window's most-carried threat names) closes slice.S3.md: pivot each to the primary research.
   - Flag `ANNUAL REPORT — {name}` for any annual/quarterly threat report in the window (PD-9). Sunday window: expect thin research output; do not stretch.
   - Re-check: Lupovis "CVE farm" MiCollab round two — reopen on a Swiss victim or a second source. Unit 42 / Kaspersky / Elastic items dropped last fire: reopen only on a European public-sector victim or a new technique.
