# Brief S3 — run 2026-12-05T0355Z-intel

- Run id: 2026-12-05T0355Z-intel. Today is 2026-12-05, now 2026-12-05T03:55:54Z (UTC). window_hours = 26 (gap 24 h, intel fire), developing_window_hours = 72.
- Domain: S3 (see your definition). Slice: work/2026-12-05T0355Z-intel/slice.S3.md (records, lookbacks, the probe's unseen in-window items).
- Dedup: work/2026-12-05T0355Z-intel/prior_coverage_brief.research.md first; then `python3 tools/coverage_lookup.py check 2026-12-05T0355Z-intel <CVE|name|URL>` for any candidate; names through `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
- Ledgers: work/2026-12-05T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-05T0355Z-intel/claimed.tsv via `python3 tools/claim.py 2026-12-05T0355Z-intel S3 "<key>" "<title>"`. Body cache on through `fetch_source.py --run 2026-12-05T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-05T0355Z-intel S3`.
- Watchlist tasking: none
- Extras for this fire: No outage backfill (gap 24 h). Flag ANNUAL REPORT items per PD-9.
