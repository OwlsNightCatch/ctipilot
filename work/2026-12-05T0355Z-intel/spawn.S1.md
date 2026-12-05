# Brief S1 — run 2026-12-05T0355Z-intel

- Run id: 2026-12-05T0355Z-intel. Today is 2026-12-05, now 2026-12-05T03:55:54Z (UTC). window_hours = 26 (gap 24 h, intel fire), developing_window_hours = 72.
- Domain: S1 (see your definition). Slice: work/2026-12-05T0355Z-intel/slice.S1.md (records, lookbacks, the probe's unseen in-window items).
- Dedup: work/2026-12-05T0355Z-intel/prior_coverage_brief.research.md first; then `python3 tools/coverage_lookup.py check 2026-12-05T0355Z-intel <CVE|name|URL>` for any candidate; names through `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
- Ledgers: work/2026-12-05T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-05T0355Z-intel/claimed.tsv via `python3 tools/claim.py 2026-12-05T0355Z-intel S1 "<key>" "<title>"`. Body cache on through `fetch_source.py --run 2026-12-05T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-05T0355Z-intel S1`.
- Watchlist tasking: products (none configured: sweep is a no-op, send nothing for it)
- Extras for this fire: (1) KEV rows without coverage, give each a disposition with primary sourcing: CVE-2026-80325 and CVE-2026-80326 (Ping Identity PingIDM, added to CISA KEV 2026-12-04; see work/2026-12-05T0355Z-intel/kev-window.txt). Read the vendor advisory for affected/fixed versions and any exploitation statement. (2) The window's 9.0+ EUVD records and the changed-advisory list close slice.S1.md: triage each as an update-of candidate or drop with reason.
