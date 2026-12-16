# Brief: S1 — Active threats & vulns

1. Run id: 2026-12-16T0355Z-intel · today 2026-12-16 · now 2026-12-16T03:55:59Z (UTC) · window_hours 26 · developing_window_hours 72.
2. Domain: Active threats & vulns. Slice: work/2026-12-16T0355Z-intel/slice.S1.md (records with tier, lookback, recipe notes, unseen in-window items).
3. Dedup: work/2026-12-16T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names via `coverage_lookup.py entity`.
4. Ledgers: work/2026-12-16T0355Z-intel/url-liveness.tsv, work/2026-12-16T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-16T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-16T0355Z-intel S1`.
5. Watchlist tasking: products (the lists are empty in this deployment: the sweep is a no-op, send the line anyway).
6. Domain extras for this fire:
- KEV window rows (work/2026-12-16T0355Z-intel/kev-window.txt): CVE-2026-142119 ONLYOFFICE Workspace (NOT COVERED: primary-source it from the vendor advisory, give exposure, exploitation facts, fixed version, whether it clears PD-11). CVE-2026-123903 VMware vCenter (COVERED-STALE by entry 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce: report the KEV listing and any fresh exploitation statement as update-of).
- The advisory changes (17 changed advisories) close slice.S1.md: triage each as update-of candidate.
- EUVD window records (78 critical, 5 exploited-listing) are at the end of slice.S1.md: disposition each exploited one.
- Re-checks of last fire's borderline drops (reopen conditions): ShareFile Storage Zones Controller six CVEs (reopen on PoC, scanning, KEV or a readable per-CVE table); NetScaler PoC claim relayed by Censys (reopen on located PoC, scanning or KEV); hotd0g iOS sandbox escape (reopen on Apple fix/CVE, KEV or confirmed abuse). Test with `coverage_lookup.py check 2026-12-16T0355Z-intel "<subject>"` then one `WebSearch`/news-search each.
