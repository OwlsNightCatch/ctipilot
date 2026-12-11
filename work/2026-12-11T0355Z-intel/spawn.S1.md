# Brief for S1 — 2026-12-11T0355Z-intel

1. Run id: 2026-12-11T0355Z-intel. Today: 2026-12-11, now 2026-12-11T03:55:59Z (UTC). window_hours=26, developing_window_hours=72.
2. Domain: S1. Slice: work/2026-12-11T0355Z-intel/slice.S1.md.
3. Dedup: work/2026-12-11T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel …` for every candidate; `coverage_lookup.py entity "<name>"` for entity names.
4. Ledgers: work/2026-12-11T0355Z-intel/url-liveness.tsv, work/2026-12-11T0355Z-intel/claimed.tsv (tools/claim.py). Body cache: fetch_source.py --run 2026-12-11T0355Z-intel. Close with `python3 tools/findings_close.py 2026-12-11T0355Z-intel S1`.
5. Watchlist tasking: products (none configured; sweep is a no-op, send nothing)
6. Domain extras for this fire:
- KEV NOT COVERED row: CVE-2026-105519 (Microsoft Windows, path-equivalence vuln, KEV-listed 2026-12-10). Primary-source it (MSRC update guide / Microsoft advisory, CISA KEV entry via fetch_source.py cisa-kev CVE-2026-105519): affected versions, patch/KB, exploitation statement, attack mechanics. Return as a candidate item.
- KEV RANSOMWARE row: CVE-2026-142748 (Microsoft .NET Framework) is carried by entry 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net; the KEV record now flags known ransomware campaign use. Confirm from the KEV catalog record (fetch_source.py cisa-kev CVE-2026-142748) and from any in-window report naming the ransomware use; return an update-of item.
- Re-check (reopen condition): Entra Connect Syncjacking CVE-2026-20961 — dropped yesterday as disclosed/not exploited, CVSS 7.2 PR:H. Reopen on exploitation reporting or a public write-up of the technique with PoC. Test: coverage_lookup.py check, one WebSearch / news-search for the CVE.
- Revision-watch changes close slice.S1.md: triage each as update-of candidate.
