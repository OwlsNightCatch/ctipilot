Domain: S1 — active threats and vulnerabilities
Run id: 2026-12-25T0355Z-intel. Today is 2026-12-25 (verified UTC, run started 2026-12-25T03:55:52Z). window_hours: 26, developing_window_hours: 72 (previous intel run 2026-12-24T0355Z).
Slice: work/2026-12-25T0355Z-intel/slice.S1.md. Dedup: work/2026-12-25T0355Z-intel/prior_coverage_brief.research.md (read before fetching), then `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|url>`; entity names via `coverage_lookup.py entity`.
Ledgers: work/2026-12-25T0355Z-intel/url-liveness.tsv and work/2026-12-25T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-25T0355Z-intel S1 "<key>" "<title>"` before drilling). Body cache: `python3 tools/fetch_source.py --run 2026-12-25T0355Z-intel ...`.
Close with `python3 tools/findings_close.py 2026-12-25T0355Z-intel S1`.
Watchlist tasking: products (the watchlists are empty, so the sweep is a no-op).

Extras for this fire:
- KEV window: no additions since 2026-12-24 (nothing to primary-source).
- Re-checks of last fire's borderline drops (drop again unless the reopen condition is met, one line each):
  * LemonLDAP::NG 16 flaws: reopen on exploitation, a Swiss public deployment, or a default-configuration takeover path.
  * MongoDB Ops Manager CVE-2026-155101 / CVE-2026-159120: reopen on exploitation or public PoC.
- Christmas-day window: vendor/CERT output may be thin. Report an honest zero rather than padding.
