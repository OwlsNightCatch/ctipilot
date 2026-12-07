# Brief: S1 — run 2026-12-07T0356Z-intel

1. Run id: 2026-12-07T0356Z-intel. Today is 2026-12-07, current time 2026-12-07T03:56Z (UTC). window_hours = 26, developing_window_hours = 72 (gap to previous intel fire 24 h; intraday-to-standard window, zero new items is a healthy outcome).
2. Domain: S1 Active threats & vulns. Slice: work/2026-12-07T0356Z-intel/slice.S1.md.
3. Dedup: work/2026-12-07T0356Z-intel/prior_coverage_brief.research.md; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-07T0356Z-intel …`; entities through `coverage_lookup.py entity`. A match is an update-of candidate with its delta, never a new item.
4. Ledgers: work/2026-12-07T0356Z-intel/url-liveness.tsv (WebFetch reads), work/2026-12-07T0356Z-intel/claimed.tsv (`tools/claim.py`). Body cache through `fetch_source.py --run 2026-12-07T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-07T0356Z-intel S1`.
5. Watchlist tasking: products (none configured, no-op; send the line in the findings notes)
6. Domain extras for this fire:
   - KEV window carries no additions (kev-window.txt: 0 in 26 h): no KEV row to primary-source.
   - Slice.S1 closes with the revision watch (2 changed advisories) and 13 EUVD critical records: triage each as update-of / new / drop with a reason.
   - Completeness duty: scheduled multi-product releases in the window, every exploited, publicly disclosed or pre-auth CVSS ≥ 9.0 CVE with a disposition read from the vendor's structured table.
   - Re-check (borderline-drop of 2026-12-04/05, reopen condition): vBulletin2Shell CVE-2026-137330 — reopen only on a CISA KEV listing or a named exploitation report (`python3 tools/fetch_source.py --run 2026-12-07T0356Z-intel cisa-kev CVE-2026-137330`).
