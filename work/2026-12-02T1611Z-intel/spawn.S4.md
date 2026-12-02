# Brief S4: Incidents & disclosures

- Run id: 2026-12-02T1611Z-intel
- Today: 2026-12-02, now about 16:15 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T15:07Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S4, incidents and disclosures (SEC 8-K, data-protection authority notices, victim statements, breach journalism, leak-site claims per PD-6, under the PD-11 breach gate). Supplier-watchlist sweep (empty, a no-op; send the line anyway).
- Slice: work/2026-12-02T1611Z-intel/slice.S4.md (every record needs a source_ledger row)
- Ledgers: work/2026-12-02T1611Z-intel/url-liveness.tsv and work/2026-12-02T1611Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1611Z-intel`.
- Dedup: read work/2026-12-02T1611Z-intel/prior_coverage_brief.research.md first (96 entries, the last 14 days, includes the entries the 15:07Z fire published about an hour ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1611Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Watchlist tasking: suppliers.
- Extras for this fire:
  - Findings file: work/2026-12-02T1611Z-intel/findings.S4.yaml.
  - Open backlog row (held until 2026-12-12): AIM Consulting SA (Ticino managed-service provider, Canobbio), listed by the Aurora extortion group on 2026-11-26 with a client list the claimant says names a cantonal bank and public bodies. Check whether a victim statement, BACS or press confirmation exists now (`news-search` it), and report what you find either way.
  - Reopen conditions from earlier drops: Ionos Public Cloud (a Swiss customer, a customer-data statement or a named route), Czech DIA defacement (a Swiss analogue), Accenture and INC Ransom listing (a Swiss federal or cantonal client or a vector), Avaloq (tampering or a public-sector client), Smile (a Swiss or public-body client), Axess AG (a public body confirmed as client), Turnitin (a Swiss institution confirmed), pCloud Pass (a stated vector, now covered by an entry, so only a new fact).
