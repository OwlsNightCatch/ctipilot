# Spawn brief — S2 (2026-12-31T0355Z-intel)

Run id: 2026-12-31T0355Z-intel. Today is 2026-12-31 (UTC), now about 03:58 UTC. State that date in your own checks.
window_hours=50 · developing_window_hours=72 (catch-up: the previous intel fire was 2026-12-29T0355Z, 48 h ago; no fire ran on 2026-12-30). An item enters only if its freshest source is inside the window, or inside a slice record's longer lookback_hours (or a threat-watch name's printed date).

Domain: S2 — home region and sector (home-region CERTs and regulators, regional press DE/FR/IT incl. fetch_source.py news-search, sector-targeting reports, the standing policy watch)
Slice: work/2026-12-31T0355Z-intel/slice.S2.md
Dedup: read work/2026-12-31T0355Z-intel/prior_coverage_brief.research.md first; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE…> "<name>" <url>`; entity names through `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
Ledgers: work/2026-12-31T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-31T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache on: `python3 tools/fetch_source.py --run 2026-12-31T0355Z-intel …`. Close with `python3 tools/findings_close.py 2026-12-31T0355Z-intel S2`.
surface_duty: sector-lens

Extras for this fire:
- Threat-model question(s) sit at the top of your slice; answer or note what you searched.
- Re-check from the last fire (run one news-search each, report only if the reopen condition is met): French cadastre data theft — reopen when DGFiP or ANSSI states the vector; d-you wallet relay flaw — reopen on go-live with the flaw unfixed.
