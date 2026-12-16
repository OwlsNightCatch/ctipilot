# Brief: S4 — Incidents & disclosures

1. Run id: 2026-12-16T0355Z-intel · today 2026-12-16 · now 2026-12-16T03:55:59Z (UTC) · window_hours 26 · developing_window_hours 72.
2. Domain: Incidents & disclosures. Slice: work/2026-12-16T0355Z-intel/slice.S4.md (records with tier, lookback, recipe notes, unseen in-window items).
3. Dedup: work/2026-12-16T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names via `coverage_lookup.py entity`.
4. Ledgers: work/2026-12-16T0355Z-intel/url-liveness.tsv, work/2026-12-16T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-16T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-16T0355Z-intel S4`.
5. Watchlist tasking: suppliers (the lists are empty in this deployment: the sweep is a no-op, send the line anyway).
6. Domain extras for this fire:
- Press-sweep headlines (45) and victim-page changes close slice.S4.md.
- Backlog row (held until 2026-12-21): Swiss wastewater treatment plant, office network compromised for months, found after cantonal police warning mid-August 2026 via fedpol; run `coverage_lookup.py check 2026-12-16T0355Z-intel "wastewater"` and look for a victim confirmation or new Swiss-press detail that would lift the hold.
- Re-checks (reopen on a vector, an actor or a Swiss link): Berlin Senatskanzlei, Klinikum Chemnitz (primary unreadable), Nigeria Immigration Service, Mailbird tampered installers, DomiFa.
