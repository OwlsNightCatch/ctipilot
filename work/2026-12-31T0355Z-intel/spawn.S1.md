# Spawn brief — S1 (2026-12-31T0355Z-intel)

Run id: 2026-12-31T0355Z-intel. Today is 2026-12-31 (UTC), now about 03:58 UTC. State that date in your own checks.
window_hours=50 · developing_window_hours=72 (catch-up: the previous intel fire was 2026-12-29T0355Z, 48 h ago; no fire ran on 2026-12-30). An item enters only if its freshest source is inside the window, or inside a slice record's longer lookback_hours (or a threat-watch name's printed date).

Domain: S1 — active threats and vulnerabilities (National-CERT/CISA emergency advisories, vendor PSIRTs, scheduled releases, KEV additions, public PoC and exploit research)
Slice: work/2026-12-31T0355Z-intel/slice.S1.md
Dedup: read work/2026-12-31T0355Z-intel/prior_coverage_brief.research.md first; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE…> "<name>" <url>`; entity names through `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
Ledgers: work/2026-12-31T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-31T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache on: `python3 tools/fetch_source.py --run 2026-12-31T0355Z-intel …`. Close with `python3 tools/findings_close.py 2026-12-31T0355Z-intel S1`.
surface_duty: products

Extras for this fire:
- Every CVE standing in slice.S8.md is S8's/S9's: name it only when your source says more than the row.
- CISA KEV gained 12 entries since 2026-12-29 (work/2026-12-31T0355Z-intel/kev-window.txt); the ones needing research are assigned to S8/S9. Do not re-research them.
- The revision watch at the end of your slice lists 55 cited advisories that changed: an in-window revision that changes a covered entry's fix, exploitation status or scope is an `update-of` item.
