# Spawn brief — S1

- Run id: 2026-12-14T0355Z-intel
- Today (UTC): 2026-12-14, run started 2026-12-14T03:55:47Z
- window_hours: 26 · developing_window_hours: 72 (gap_hours 24, standard window)
- Domain: S1 — Active threats & vulns
- Slice: work/2026-12-14T0355Z-intel/slice.S1.md (records with tier, lookback, recipe notes, probe's unseen in-window items)
- Dedup: work/2026-12-14T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-14T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names through `coverage_lookup.py entity`.
- Shared ledgers: work/2026-12-14T0355Z-intel/url-liveness.tsv, work/2026-12-14T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-14T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-14T0355Z-intel S1`.
- Watchlist tasking: products (product watchlist is empty: the sweep is a no-op, report 'products checked=0')
- Domain extras: KEV window carries 0 additions (kev-window.txt). The slice closes with the window's 9.0+ EUVD records (8 critical, 0 exploited-listing) and the revision watch (4 advisories changed): triage each as update-of candidates against covered entries. Honour the scheduled multi-product release and revised-advisory duties.
- Re-check from last fire's borderline drop: "SolarWinds Web Help Desk, Unbound 1.26.3, Cisco Finesse CVE-2026-20362, MediaTek mt_wifi and the window's EUVD 9.0+ records" — reopen only on an exploitation signal or a forced-timeline mechanic. One `coverage_lookup.py check 2026-12-14T0355Z-intel "<subject>"` prints the reason.
