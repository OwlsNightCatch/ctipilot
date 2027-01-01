# Brief S8 — run 2027-01-01T0355Z-intel

1. Run id 2027-01-01T0355Z-intel. Today is 2027-01-01, 03:55 UTC (a holiday; expect a quiet window, never pad). window_hours 26, developing_window_hours 72.
2. Domain: S8, vulnerability stream (slice.S8.md), leads L01 to L15 only. Slice: work/2027-01-01T0355Z-intel/slice.S8.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: read work/2027-01-01T0355Z-intel/prior_coverage_brief.research.md before fetching. Check every candidate with `python3 tools/coverage_lookup.py check 2027-01-01T0355Z-intel <CVE|"name"|URL>`, entity names with `coverage_lookup.py entity`. Never read prior_coverage.json or entities/registry.yaml.
4. Ledgers: work/2027-01-01T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2027-01-01T0355Z-intel/claimed.tsv through tools/claim.py. Read pages with `fetch_source.py --run 2027-01-01T0355Z-intel`. Close with `python3 tools/findings_close.py 2027-01-01T0355Z-intel S8`.
5. surface_duty: none
6. Extras for this fire:
- Take leads L01-L15 of work/2027-01-01T0355Z-intel/slice.S8.md, S9 takes L16-L30. L31 and L32 are already covered. There are no due findings.
- Leads named in an earlier fire (L01, L02, L05, L11) carry a history in cve-stream.json: say what changed since, if anything. Report exploitation, public exploit code, fix state and the vendor's conditions per lead.
