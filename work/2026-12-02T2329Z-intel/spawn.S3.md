# Brief: S3 (S3 Research & reporting)

1. **Run:** 2026-12-02T2329Z-intel · today is 2026-12-02, now 2026-12-02T23:29:11Z (UTC) · `window_hours` = 24 (gap to the previous intel fire 2.7 h: an intraday window, only the new signal since 20:49Z matters, zero items is a healthy answer) · `developing_window_hours` = 72.
2. **Domain and slice:** S3 Research & reporting. Slice: `work/2026-12-02T2329Z-intel/slice.S3.md` (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. **Dedup:** `work/2026-12-02T2329Z-intel/prior_coverage_brief.research.md` first (slim view: headline, CVEs, entity keys per entry of the last 14 days), then `python3 tools/coverage_lookup.py check 2026-12-02T2329Z-intel <CVE|name|URL> …` for any candidate. Entity names through `coverage_lookup.py entity`. The brief's last section lists the recent fires' borderline drops: do not re-research one unless its stated reopen condition fired.
4. **Ledgers:** `work/2026-12-02T2329Z-intel/url-liveness.tsv` (WebFetch reads only), `work/2026-12-02T2329Z-intel/claimed.tsv` (claim every story with `python3 tools/claim.py 2026-12-02T2329Z-intel S3 "<key>" "<title>"` before drilling it). Body cache on through `fetch_source.py --run 2026-12-02T2329Z-intel`. Close with `python3 tools/findings_close.py 2026-12-02T2329Z-intel S3`.
5. **Watchlist tasking:** none
6. **Extras for this fire:** No outage backfill (gap 2.7 h). Flag any `ANNUAL REPORT — {name}` (PD-9). Recent drops to leave alone unless corroborated: Apiiro, Island DevGating, Endor Labs ARTEX, Sophos State of Ransomware, Unit 42 XiSe RAT.
