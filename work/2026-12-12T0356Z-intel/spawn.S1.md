# Brief for S1 — run 2026-12-12T0356Z-intel

- Run id: 2026-12-12T0356Z-intel · today (UTC): 2026-12-12 03:56Z · this is a verified clock.
- window_hours: 26 · developing_window_hours: 72 · gap_hours: 24 (intraday-to-standard window: only the new signal since the last fire; zero is healthy).
- Domain: Active threats & vulns (S1)
- Slice: work/2026-12-12T0356Z-intel/slice.S1.md (records with tier, lookback, recipe notes and unseen in-window items) · JSON twin slice.S1.json.
- Dedup: work/2026-12-12T0356Z-intel/prior_coverage_brief.research.md; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|url>…`; entity names through `coverage_lookup.py entity "<name>"`. Never the full prior_coverage.json or entities/registry.yaml.
- Ledgers: work/2026-12-12T0356Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-12T0356Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-12T0356Z-intel S1 "<key>" "<title>"` before drilling). Body cache on via `fetch_source.py --run 2026-12-12T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-12T0356Z-intel S1`.
- Watchlist tasking: products (none configured — no-op; send the line in findings anyway)
- Extras for this fire:
  1. KEV row needing a disposition: CVE-2026-140097 (Vite, listed 2026-12-11, NOT COVERED by the store, not in cves_seen). Primary-source it (Vite advisory / GitHub security advisory), state exposure (dev server vs production), exploitation, fixed versions, and whether it clears PD-11 for a Swiss public-sector constituency.
  2. Re-check last fire's borderline drops against their reopen conditions: Citrix NetScaler CTX697390 (four critical flaws; reopen on PoC, KEV or exploitation; the per-CVE table was unreadable — try `extract` or WebFetch on the bulletin), AD FS CVE-2026-96222 (reopen on exploitation/PoC/KEV), Webmin CVE-2026-149213 (reopen on exploitation/PoC), Ivanti ITSM CVE-2026-126124 and vTM CVE-2026-141275 (reopen on KEV/Ivanti statement/PoC). Run `coverage_lookup.py check 2026-12-12T0356Z-intel "<subject>"` for the drop reason, then one or two searches for the reopen condition only.
  3. The slice closes with the revision-watch changes (23 advisories changed): triage each as an update-of candidate against the covering entry.
  4. The EUVD window block closing slice.S1.md lists 57 critical / 7 exploited-listing records: give each exploited one a disposition.
