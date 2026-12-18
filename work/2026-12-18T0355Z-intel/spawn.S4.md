# Spawn brief — S4 (Incidents & disclosures)

1. Run id: 2026-12-18T0355Z-intel · today is 2026-12-18, now 2026-12-18T03:55:44Z (UTC, verified against an external Date header) · window_hours=26 · developing_window_hours=72 (previous intel fire 2026-12-17T0355Z-intel, gap 24 h).
2. Domain: S4 — Incidents & disclosures. Slice: work/2026-12-18T0355Z-intel/slice.S4.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: work/2026-12-18T0355Z-intel/prior_coverage_brief.research.md (read before fetching); `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE…> "<name>" <url>` for any candidate; `coverage_lookup.py entity "<name>"` for names. Never the full prior_coverage.json or entities/registry.yaml.
4. Shared ledgers: work/2026-12-18T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-18T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-18T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-18T0355Z-intel S4`. Findings go to work/2026-12-18T0355Z-intel/findings.S4.yaml.
5. Watchlist tasking: suppliers (supplier watchlist is empty: the sweep is a no-op, say so in the ledger)
6. Extras for this fire:
   - The press sweep (45 headlines) and the victim-page changes close slice.S4.md; the slice also lists home-region incident entries of the last 72 h that cite no page of the victim's own: look each up once.
   - Borderline-drop re-checks (reopen conditions): NemesIIS claim at a US DoJ system (reopen on a department-confirmed data theft or a European public body; `ransomware-live search` is irrelevant, use one news-search); Dutch GGD sexual-health outage (reopen on confirmed data theft, named product/CVE or a Swiss body running the same application); Pendlock / AhsayCBS (reopen on a Swiss or DACH victim or confirmed vector — S2 checks too, claim first).
