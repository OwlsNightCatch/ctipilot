# Brief: S2 — run 2026-12-07T0356Z-intel

1. Run id: 2026-12-07T0356Z-intel. Today is 2026-12-07, current time 2026-12-07T03:56Z (UTC). window_hours = 26, developing_window_hours = 72 (gap to previous intel fire 24 h; intraday-to-standard window, zero new items is a healthy outcome).
2. Domain: S2 Home region & sector. Slice: work/2026-12-07T0356Z-intel/slice.S2.md.
3. Dedup: work/2026-12-07T0356Z-intel/prior_coverage_brief.research.md; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-07T0356Z-intel …`; entities through `coverage_lookup.py entity`. A match is an update-of candidate with its delta, never a new item.
4. Ledgers: work/2026-12-07T0356Z-intel/url-liveness.tsv (WebFetch reads), work/2026-12-07T0356Z-intel/claimed.tsv (`tools/claim.py`). Body cache through `fetch_source.py --run 2026-12-07T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-07T0356Z-intel S2`.
5. Watchlist tasking: sector-lens (public-sector; Swiss federal, cantonal, communal) plus the standing policy watch in your definition
6. Domain extras for this fire:
   - Press sweep headlines are at the top of slice.S4.md (home outlets first); slice.S2 points at it. Read the S2-relevant ones (Swiss/DACH public bodies) and claim before drilling.
   - Policy watch: sweep NCSC.ch/BACS, ISG, NIS2/CRA, e-ID/e-government, CoE cybercrime convention, sanctions/law-enforcement actions inside 26 h.
   - Re-check (borderline-drop, reopen conditions): Federal Council critical-infrastructure protection act (reopen on a consultation draft or BACS reporting threshold); BACS CSRM/CyRA methods (reopen on a link to ISG duties, a deadline or obligation for communes); AI-cryptanalysis / ANSSI 2030 PQC (reopen on a BACS deadline or a named weakness in a deployed algorithm).
