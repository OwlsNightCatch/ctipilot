# Spawn brief S8

- Run id: 2026-12-29T0355Z-intel. Today (UTC): 2026-12-29T03:55Z. window_hours: 26. developing_window_hours: 72.
- Domain: S8, vulnerability stream. Slice: work/2026-12-29T0355Z-intel/slice.S8.md
- Your rows: due-2c42f1f4 L01 L02 L03 L04 L05 L06 L07 L08 L09 L10 L11 L12 L13 L14 L15. The rest (L16 to L30) are S9's. L31 (CVE-2026-44815) is already covered: nothing to do.
- Dedup: work/2026-12-29T0355Z-intel/prior_coverage_brief.research.md and `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|url>`. Ledgers: work/2026-12-29T0355Z-intel/url-liveness.tsv, work/2026-12-29T0355Z-intel/claimed.tsv. Body cache: `fetch_source.py --run 2026-12-29T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-29T0355Z-intel S8`.
- surface_duty: none

## Extras for this fire
- due-2c42f1f4 (SonicWall SMA 1000 CVE-2026-152654, CISA KEV 2026-12-28): the entry 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api holds it and says suspected exploitation. Bring back what the KEV listing, SonicWall's advisory (read fresh) and NCSC-CH say today.
- L05 (HaloPSA CVE-2026-160777/160778): yesterday's entry 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated says no fixed version is named. Read Halo's status page and CVE records fresh (the rows name HaloPSA < 2.250.115 and Beta < 2.264.9), plus any report of exploitation. Return as update-of.
- Leads with a history (L01 to L04) were dropped yesterday; say what new fact brought each back and whether it removes the old reason.
