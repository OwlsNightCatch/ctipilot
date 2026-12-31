# Spawn brief — S4 (2026-12-31T0355Z-intel)

Run id: 2026-12-31T0355Z-intel. Today is 2026-12-31 (UTC), now about 03:58 UTC. State that date in your own checks.
window_hours=50 · developing_window_hours=72 (catch-up: the previous intel fire was 2026-12-29T0355Z, 48 h ago; no fire ran on 2026-12-30). An item enters only if its freshest source is inside the window, or inside a slice record's longer lookback_hours (or a threat-watch name's printed date).

Domain: S4 — incidents and disclosures (SEC 8-K, data-protection authorities, victim statements, breach journalism, outages without an attacker, leak-site claims per PD-6, under the PD-11 breach gate; sweep the suppliers)
Slice: work/2026-12-31T0355Z-intel/slice.S4.md
Dedup: read work/2026-12-31T0355Z-intel/prior_coverage_brief.research.md first; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE…> "<name>" <url>`; entity names through `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
Ledgers: work/2026-12-31T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-31T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache on: `python3 tools/fetch_source.py --run 2026-12-31T0355Z-intel …`. Close with `python3 tools/findings_close.py 2026-12-31T0355Z-intel S4`.
surface_duty: suppliers

Extras for this fire (re-checks from the last fire; report only if the reopen condition is met):
- City of Krakow cyberattack — reopen on a stated vector or actor (news-search "Krakow cyberattack").
- Federation Wallonie-Bruxelles intrusion — reopen on a stated vector, actor or confirmed data theft (news-search "Federation Wallonie-Bruxelles cyberattaque").
- Kelag website access (Austrian utility) — reopen on a stated vulnerability or method.
- Rewst Classic unauthorised access — reopen on confirmed downstream abuse or European instances.
- Frappe Cloud intrusion — reopen on a CVE for self-hosted ERPNext or a public body using it.
- Basware/Alstom aggregator relay — reopen on a victim or vendor statement.
