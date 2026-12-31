# Spawn brief — S9 (2026-12-31T0355Z-intel)

Run id: 2026-12-31T0355Z-intel. Today is 2026-12-31 (UTC), now about 03:58 UTC. State that date in your own checks.
window_hours=50 · developing_window_hours=72 (catch-up: the previous intel fire was 2026-12-29T0355Z, 48 h ago; no fire ran on 2026-12-30). An item enters only if its freshest source is inside the window, or inside a slice record's longer lookback_hours (or a threat-watch name's printed date).

Domain: S9, vulnerability stream (second half)
Slice: work/2026-12-31T0355Z-intel/slice.S8.md
Dedup: read work/2026-12-31T0355Z-intel/prior_coverage_brief.research.md first; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE…> "<name>" <url>`; entity names through `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
Ledgers: work/2026-12-31T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-31T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache on: `python3 tools/fetch_source.py --run 2026-12-31T0355Z-intel …`. Close with `python3 tools/findings_close.py 2026-12-31T0355Z-intel S9`.
surface_duty: none

Slice file: work/2026-12-31T0355Z-intel/slice.S8.md (no other slice). Your rows: leads L14–L30 only. S8 takes the due findings and L01–L13. Apache ActiveMQ/Artemis/Airflow/Answer/Beam/Perl records are on lists.apache.org: group them by project and read each vendor page once; state for each lead whether it is pre-auth in a default configuration, exploitation status, affected and fixed versions. Note which leads you could not source beyond the CVE record.
