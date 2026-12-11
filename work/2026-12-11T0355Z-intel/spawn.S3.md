# Brief for S3 — 2026-12-11T0355Z-intel

1. Run id: 2026-12-11T0355Z-intel. Today: 2026-12-11, now 2026-12-11T03:55:59Z (UTC). window_hours=26, developing_window_hours=72.
2. Domain: S3. Slice: work/2026-12-11T0355Z-intel/slice.S3.md.
3. Dedup: work/2026-12-11T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel …` for every candidate; `coverage_lookup.py entity "<name>"` for entity names.
4. Ledgers: work/2026-12-11T0355Z-intel/url-liveness.tsv, work/2026-12-11T0355Z-intel/claimed.tsv (tools/claim.py). Body cache: fetch_source.py --run 2026-12-11T0355Z-intel. Close with `python3 tools/findings_close.py 2026-12-11T0355Z-intel S3`.
5. Watchlist tasking: none
6. Domain extras for this fire:
- No special extras. The slice ends with the active-threat watch headlines (most-carried threat names); triage them against coverage.
- Borderline-drop re-check: Emperador BYOVD tooling and Huntress Drupal module web shell — dropped yesterday; reopen only on new in-window primary research materially changing detection.
