# Spawn brief — S3 (Research & reporting)

1. **Run:** 2026-12-04T0355Z-intel · today is 2026-12-04, now 2026-12-04T03:55Z (UTC, clock verified against network date) · `window_hours` = 26 (gap 24 h; developing_window_hours = 72).
2. **Domain:** S3 — Research & reporting. Slice: `work/2026-12-04T0355Z-intel/slice.S3.md` (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. **Dedup:** `work/2026-12-04T0355Z-intel/prior_coverage_brief.research.md` (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-04T0355Z-intel <CVE|name|URL> …` for any candidate; entity names through `python3 tools/coverage_lookup.py entity "<name>"`.
4. **Ledgers:** `work/2026-12-04T0355Z-intel/url-liveness.tsv` (WebFetch reads only), `work/2026-12-04T0355Z-intel/claimed.tsv` via `python3 tools/claim.py 2026-12-04T0355Z-intel S3 …`. Body cache on through `fetch_source.py --run 2026-12-04T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-04T0355Z-intel S3`.
5. **Watchlist tasking:** none.
6. **Extras for this fire:**
- Outage backfill is NOT needed (gap 24 h). Sweep the slice's research labs for new primary technical analysis of the window; the ARTEX / agentic-offensive-framework thread is heavily covered (ARTEX entry, Unit 42, Microsoft, Sophos CTU, Accenture, Okta), so only a genuinely new technique or constituency-relevant finding enters.
- Flag any ANNUAL REPORT item (PD-9).
