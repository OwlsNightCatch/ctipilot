# Brief S4: Incidents & disclosures

- Run id: 2026-12-02T1135Z-intel
- Today: 2026-12-02, now about 11:40 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T03:55Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S4, incidents and disclosures (SEC 8-K, data-protection authority notices, victim statements, breach journalism, leak-site claims per PD-6, under the PD-11 breach and incident gate). Supplier-watchlist sweep (the list is empty, so a no-op; send the line anyway).
- Slice: work/2026-12-02T1135Z-intel/slice.S4.md (every record needs a source_ledger row)
- Dedup: read work/2026-12-02T1135Z-intel/prior_coverage_brief.md first (92 entries, the last 14 days, includes the entries the 03:55Z fire published a few hours ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1135Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Ledgers: work/2026-12-02T1135Z-intel/url-liveness.tsv and work/2026-12-02T1135Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1135Z-intel`.
- Watchlist tasking: suppliers.
- Extras for this fire:
  - Findings file: work/2026-12-02T1135Z-intel/findings.S4.yaml.
  - Open backlog row to give a fresh fact or a verdict (held until 2026-12-12): AIM Consulting SA, a Ticino managed-service provider in Canobbio, listed by the Aurora extortion group on 2026-11-26 with a client list the claimant says names a cantonal bank and public bodies. Look for a victim confirmation, a Swiss authority or press statement, or a named public-sector client. Report what you find even when it is nothing.
  - Reopen conditions from earlier borderline drops: Turnitin supplier intrusion (a Swiss institution or BACS confirms impact), Axess AG ticketing (a public body confirmed as a client), TPG Geneva (a new primary statement), pCloud Pass (a stated vector).
