# Spawn brief — S8 (2026-12-31T0355Z-intel)

Run id: 2026-12-31T0355Z-intel. Today is 2026-12-31 (UTC), now about 03:58 UTC. State that date in your own checks.
window_hours=50 · developing_window_hours=72 (catch-up: the previous intel fire was 2026-12-29T0355Z, 48 h ago; no fire ran on 2026-12-30). An item enters only if its freshest source is inside the window, or inside a slice record's longer lookback_hours (or a threat-watch name's printed date).

Domain: S8, vulnerability stream
Slice: work/2026-12-31T0355Z-intel/slice.S8.md
Dedup: read work/2026-12-31T0355Z-intel/prior_coverage_brief.research.md first; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE…> "<name>" <url>`; entity names through `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
Ledgers: work/2026-12-31T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-31T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache on: `python3 tools/fetch_source.py --run 2026-12-31T0355Z-intel …`. Close with `python3 tools/findings_close.py 2026-12-31T0355Z-intel S8`.
surface_duty: none

Slice file: work/2026-12-31T0355Z-intel/slice.S8.md (no other slice). Your rows: both due findings (due-8a36f7bd PaperCut NG/MF, due-dfe17f9e VMware vCenter) and leads L01–L13. S9 takes L14–L30; do not touch those.
Read prompts/rule-admitted.md for what a due finding needs. For due-8a36f7bd and due-dfe17f9e, PaperCut and vCenter entries already exist: say exactly what is new against them (CISA KEV listing 2026-12-30, any vendor revision, exploitation evidence) and read the current vendor pages (bulletin, KB) fresh. L03 (CVE-2026-145930, ENISA says exploited): check which public source states exploitation. L01/L02 are also CISA KEV additions (GLPI and GenericObject plugin). L04 (OTRS) and L05 (ArangoDB) were dropped before: say whether a new fact removes the old reason. L08/L09: Ubiquiti UniFi OS Server bulletin.
