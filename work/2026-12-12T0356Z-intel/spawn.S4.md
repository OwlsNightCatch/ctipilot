# Brief for S4 — run 2026-12-12T0356Z-intel

- Run id: 2026-12-12T0356Z-intel · today (UTC): 2026-12-12 03:56Z · this is a verified clock.
- window_hours: 26 · developing_window_hours: 72 · gap_hours: 24 (intraday-to-standard window: only the new signal since the last fire; zero is healthy).
- Domain: Incidents & disclosures (S4)
- Slice: work/2026-12-12T0356Z-intel/slice.S4.md (records with tier, lookback, recipe notes and unseen in-window items) · JSON twin slice.S4.json.
- Dedup: work/2026-12-12T0356Z-intel/prior_coverage_brief.research.md; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|url>…`; entity names through `coverage_lookup.py entity "<name>"`. Never the full prior_coverage.json or entities/registry.yaml.
- Ledgers: work/2026-12-12T0356Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-12T0356Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-12T0356Z-intel S4 "<key>" "<title>"` before drilling). Body cache on via `fetch_source.py --run 2026-12-12T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-12T0356Z-intel S4`.
- Watchlist tasking: suppliers (none configured — no-op; send the line in findings anyway)
- Extras for this fire:
  1. Open backlog row expiring today (2026-12-12): AIM Consulting SA (Ticino managed-service provider, Canobbio), listed by the Aurora extortion group 2026-11-26. Last fire dropped it as still the leak-site claim only; reopen on a confirmation from the firm or a customer authority. Test: `python3 tools/fetch_source.py --run 2026-12-12T0356Z-intel ransomware-live search "AIM Consulting"` and one `news-search "AIM Consulting Canobbio"`.
  2. Backlog row held until 2026-12-21: Swiss wastewater treatment plant (operator and canton withheld) office-network compromise — check once for a new public source (operator/canton named, BACS/NCSC mention).
  3. The press-sweep headlines and the revision watch's victim-page changes close slice.S4.md: triage them (covered? markers point at existing entries — those become update records, not new entries).
  4. Apply the PD-11 breach gate strictly: no nexus to Switzerland/public sector/sectors means out unless it clears (a)-(d).
