# Brief: S4 — Incidents & disclosures

- Run id: 2026-12-06T0355Z-intel
- Today (UTC): 2026-12-06, run started 2026-12-06T03:55:51Z (clock cross-checked against network Date header, skew 0 s)
- window_hours: 26 (gap_hours 24, standard window; developing_window_hours 72)
- Domain: S4 — Incidents & disclosures
- Slice: work/2026-12-06T0355Z-intel/slice.S4.md (JSON twin slice.S4.json)
- Dedup: work/2026-12-06T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-06T0355Z-intel <CVE|name|URL>`; entities via `python3 tools/coverage_lookup.py entity "<name>"`. Never the full prior_coverage.json or entities/registry.yaml.
- Shared ledgers: work/2026-12-06T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-06T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-06T0355Z-intel S4 "<key>" "<title>"`). Body cache on through `fetch_source.py --run 2026-12-06T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-06T0355Z-intel S4`.
- Watchlist tasking: suppliers (the supplier watchlist is empty, the sweep is a no-op; send nothing for it)
- Domain extras for this fire:
  - Open backlog row, held until 2026-12-12: AIM Consulting SA (Ticino MSP, Canobbio), listed by the Aurora extortion group on 2026-11-26, claimed client list naming a cantonal bank and public bodies. Hold condition: AIM, a client or Ticino press confirms an intrusion. Test it: `python3 tools/fetch_source.py ransomware-live search "AIM Consulting"` and one news-search (it, de) for 'AIM Consulting Canobbio'. Report only a changed fact.
  - slice.S4.md closes with the press sweep headlines for the home country (window only): triage them for Swiss public-body incidents first.
  - Re-check: Gironde Numerique / CHU Bordeaux (reopen: a Swiss link or confirmed vector), Ticino clinics Moncucco and Santa Chiara (reopen: public hospital impacted, actor or confirmed data theft).
