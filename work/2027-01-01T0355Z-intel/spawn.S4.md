# Brief S4 — run 2027-01-01T0355Z-intel

1. Run id 2027-01-01T0355Z-intel. Today is 2027-01-01, 03:55 UTC (a holiday; expect a quiet window, never pad). window_hours 26, developing_window_hours 72.
2. Domain: S4: Incidents & disclosures. Slice: work/2027-01-01T0355Z-intel/slice.S4.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: read work/2027-01-01T0355Z-intel/prior_coverage_brief.research.md before fetching. Check every candidate with `python3 tools/coverage_lookup.py check 2027-01-01T0355Z-intel <CVE|"name"|URL>`, entity names with `coverage_lookup.py entity`. Never read prior_coverage.json or entities/registry.yaml.
4. Ledgers: work/2027-01-01T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2027-01-01T0355Z-intel/claimed.tsv through tools/claim.py. Read pages with `fetch_source.py --run 2027-01-01T0355Z-intel`. Close with `python3 tools/findings_close.py 2027-01-01T0355Z-intel S4`.
5. surface_duty: suppliers
6. Extras for this fire:
- Re-checks of last fire's drops: SYNLAB France data theft from a supplier-run Ivanti ITSM (reopen on a named CVE, KEV listing or Swiss customer): `python3 tools/fetch_source.py --run 2027-01-01T0355Z-intel news-search 'SYNLAB Ivanti vol de données' --days 3 --lang fr`. Phoenix Contact cyberattack (reopen on product, update-channel or customer-data impact, or a Swiss statement): `python3 tools/fetch_source.py --run 2027-01-01T0355Z-intel news-search 'Phoenix Contact Cyberangriff' --days 3 --lang de`.
- Follow-ups worth a look where new facts exist: City of Lausanne cyberattack (2026-12-27) and Abacus Research (2026-12-09 intrusion).
