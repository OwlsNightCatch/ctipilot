# Spawn brief S4 (run 2026-12-23T0355Z-intel)

Defensive threat-intelligence research for a public-sector defender brief. No IOCs, no exploit code.

1. Run id 2026-12-23T0355Z-intel. Today is Wednesday 2026-12-23, 03:57 UTC. window_hours 26, developing_window_hours 72.
2. Domain: S4 incidents and disclosures. Slice: work/2026-12-23T0355Z-intel/slice.S4.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: read work/2026-12-23T0355Z-intel/prior_coverage_brief.research.md before fetching; check any candidate with `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel "<CVE|name|url>"`; entity names with `coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml.
4. Shared ledgers: work/2026-12-23T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-23T0355Z-intel/claimed.tsv (claim before drilling: `python3 tools/claim.py 2026-12-23T0355Z-intel S4 "<key>" "<title>"`). Body cache: `fetch_source.py --run 2026-12-23T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-23T0355Z-intel S4`.
5. Watchlist tasking: suppliers (the profile configures no supplier watchlist: no-op).
6. Extras for this fire:
- Re-check of last fire's drops, only these: HUG Geneva outage (reopen if the cause proves malicious or HUG's account is contradicted), tl Lausanne (reopen on a restoration notice, vector, actor or changed customer instruction), Axpo (reopen on a vector or changed customer instruction), LMU Munich student-administration flaw (reopen on the product or CVE being named). One news-search each.
