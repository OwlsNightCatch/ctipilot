# Brief: S1 — Active threats & vulns

- Run id: 2026-12-06T0355Z-intel
- Today (UTC): 2026-12-06, run started 2026-12-06T03:55:51Z (clock cross-checked against network Date header, skew 0 s)
- window_hours: 26 (gap_hours 24, standard window; developing_window_hours 72)
- Domain: S1 — Active threats & vulns
- Slice: work/2026-12-06T0355Z-intel/slice.S1.md (JSON twin slice.S1.json)
- Dedup: work/2026-12-06T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-06T0355Z-intel <CVE|name|URL>`; entities via `python3 tools/coverage_lookup.py entity "<name>"`. Never the full prior_coverage.json or entities/registry.yaml.
- Shared ledgers: work/2026-12-06T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-06T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-06T0355Z-intel S1 "<key>" "<title>"`). Body cache on through `fetch_source.py --run 2026-12-06T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-06T0355Z-intel S1`.
- Watchlist tasking: products (the product watchlist is empty, the sweep is a no-op; send nothing for it)
- Domain extras for this fire:
  - KEV window: CISA KEV had 0 additions in the window (kev-window.txt), so no KEV rows need primary-sourcing.
  - slice.S1.md closes with the revision-watch changes (3 changed advisory pages, 1 unreadable: Acronis SEC-12645) and the EUVD 9.0+ window records (29 critical, 3 exploited-listing): triage them as update-of candidates against covered entries (the Debian tracker rows for Ghostscript, NFS2ROOT and OpenJDK show new fixed builds: decide whether a fix-availability change matters to the covered entry).
  - Re-check (reopen-condition tests from the last fires' borderline drops): ZKTeco BioTime PRO CVE-2026-118323, ManageEngine Applications Manager CVE-2026-121827, Jira DC CVE-2026-21606, vBulletin CVE-2026-137330 for any exploitation report or KEV listing since 2026-12-05 (`python3 tools/fetch_source.py cisa-kev <CVE>`, one search each). Report only a changed fact.
