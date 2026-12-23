# Spawn brief S1 (run 2026-12-23T0355Z-intel)

Defensive threat-intelligence research for a public-sector defender brief. No IOCs, no exploit code.

1. Run id 2026-12-23T0355Z-intel. Today is Wednesday 2026-12-23, 03:57 UTC. window_hours 26, developing_window_hours 72.
2. Domain: S1 active threats and vulnerabilities. Slice: work/2026-12-23T0355Z-intel/slice.S1.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: read work/2026-12-23T0355Z-intel/prior_coverage_brief.research.md before fetching; check any candidate with `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel "<CVE|name|url>"`; entity names with `coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml.
4. Shared ledgers: work/2026-12-23T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-23T0355Z-intel/claimed.tsv (claim before drilling: `python3 tools/claim.py 2026-12-23T0355Z-intel S1 "<key>" "<title>"`). Body cache: `fetch_source.py --run 2026-12-23T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-23T0355Z-intel S1`.
5. Watchlist tasking: products (the profile configures no product watchlist: no-op).
6. Extras for this fire:
- KEV additions CVE-2026-138442 (ServiceNow AI Platform) and CVE-2026-145459 (Apple iOS/iPadOS), both listed 2026-12-22, are already covered. The main agent tags them; report only a material new fact (exploitation detail, scope, fix change).
- Re-check of last fire's drops, only these commands: Xen Orchestra CVE-2026-91974/91975/91976 and ConnectWise R1Soft CVE-2026-155756 (reopen on exploitation, a public or weaponised PoC with scanning, or a Swiss public-sector deployment); LiteLLM December GHSAs (reopen on a KEV listing, a public PoC or exploitation reports). One news-search each.
