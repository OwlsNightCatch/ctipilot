# Spawn brief S1

- Run id: 2026-12-29T0355Z-intel. Today (UTC): 2026-12-29T03:55Z. Check no date against your own clock.
- window_hours: 26. developing_window_hours: 72.
- Slice: work/2026-12-29T0355Z-intel/slice.S1.md
- Dedup: work/2026-12-29T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|url>`; entity names through `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
- Ledgers: work/2026-12-29T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-29T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache: `fetch_source.py --run 2026-12-29T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-29T0355Z-intel S1`.
- surface_duty: products
- Domain: S1, active threats and vulnerabilities.

## Extras for this fire
- Every CVE that stands in slice.S8.md is S8's or S9's. Name one only when your source says more than the row (SonicWall SMA 1000 CVE-2026-152654 and HaloPSA CVE-2026-160777/160778 are theirs).
- KEV rows CVE-2026-139968 (Movable Type) and CVE-2026-155261 (Rocket Terminal Emulator) are already covered; the main agent records the KEV tag. No work needed unless a source says something new.
- Revision watch at the end of your slice: a changed advisory matters when it replaces a hotfix, states exploitation or an incomplete fix for a covered entry.
