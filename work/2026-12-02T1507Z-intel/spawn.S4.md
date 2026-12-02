# Brief S4: Incidents & disclosures

- Run id: 2026-12-02T1507Z-intel
- Today: 2026-12-02, now about 15:10 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T13:25Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S4, incidents and disclosures (SEC 8-K, data-protection authority notices, victim statements, breach journalism, leak-site claims per PD-6, under the PD-11 breach gate). Duty: supplier-watchlist sweep.
- Slice: work/2026-12-02T1507Z-intel/slice.S4.md (every record needs a source_ledger row)
- Dedup: read work/2026-12-02T1507Z-intel/prior_coverage_brief.research.md first (95 entries, the last 14 days, includes the entries the 13:25Z fire published ninety minutes ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1507Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Ledgers: work/2026-12-02T1507Z-intel/url-liveness.tsv and work/2026-12-02T1507Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1507Z-intel`.
- Watchlist tasking: suppliers.
- Extras for this fire:
  - Findings file: work/2026-12-02T1507Z-intel/findings.S4.yaml.
  - Open backlog row to give a fresh fact or a verdict (held until 2026-12-12): AIM Consulting SA, a Ticino managed-service provider in Canobbio, listed by the Aurora extortion group on 2026-11-26 with a client list the claimant says names a cantonal bank and public bodies. Look for a victim confirmation, a Swiss authority or press statement, or a named public-sector client. Report what you find even when it is nothing.
  - Reopen conditions from earlier drops: Ionos Public Cloud (a customer-data statement or a Swiss customer), Turnitin supplier intrusion (a Swiss institution or BACS confirms impact), Axess AG ticketing (a public body confirmed as a client), TPG Geneva (a new primary statement), pCloud Pass (a stated vector; it now has an entry, so only a delta), Accenture and INC Ransom listing (a Swiss federal or cantonal client or a vector), Avaloq repository intrusion (tampering or a public-sector client), Czech DIA defacement (a stated technique).
