# Brief S2 — run 2027-01-01T0355Z-intel

1. Run id 2027-01-01T0355Z-intel. Today is 2027-01-01, 03:55 UTC (a holiday; expect a quiet window, never pad). window_hours 26, developing_window_hours 72.
2. Domain: S2: Home region & sector (standing policy watch included). Slice: work/2027-01-01T0355Z-intel/slice.S2.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: read work/2027-01-01T0355Z-intel/prior_coverage_brief.research.md before fetching. Check every candidate with `python3 tools/coverage_lookup.py check 2027-01-01T0355Z-intel <CVE|"name"|URL>`, entity names with `coverage_lookup.py entity`. Never read prior_coverage.json or entities/registry.yaml.
4. Ledgers: work/2027-01-01T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2027-01-01T0355Z-intel/claimed.tsv through tools/claim.py. Read pages with `fetch_source.py --run 2027-01-01T0355Z-intel`. Close with `python3 tools/findings_close.py 2027-01-01T0355Z-intel S2`.
5. surface_duty: sector-lens
6. Extras for this fire:
- Re-check of last fire's drop: France government incidents (PM warning on a cyberattack wave, defacements, DGFiP cadastre data theft). Reopen on a named vector, a confirmed actor or a Swiss case: `python3 tools/fetch_source.py --run 2027-01-01T0355Z-intel news-search 'DGFiP cadastre piratage' --days 3 --lang fr`.
- BACS publishes weekly reports on Tuesdays and ad-hoc warnings; check what is new since 2026-12-31.
