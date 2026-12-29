# Spawn brief S4

- Run id: 2026-12-29T0355Z-intel. Today (UTC): 2026-12-29T03:55Z. Check no date against your own clock.
- window_hours: 26. developing_window_hours: 72.
- Slice: work/2026-12-29T0355Z-intel/slice.S4.md
- Dedup: work/2026-12-29T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|url>`; entity names through `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
- Ledgers: work/2026-12-29T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-29T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache: `fetch_source.py --run 2026-12-29T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-29T0355Z-intel S4`.
- surface_duty: suppliers
- Domain: S4, incidents and disclosures (PD-6 and the PD-11 breach gate).

## Extras for this fire
- Open backlog row (held until 2027-01-11): Ville de Lausanne claimed by the Wasp ransomware group (leak site 2026-12-27T21:05Z). Release condition: a City of Lausanne statement or an A/B press report. Test with `fetch_source.py --run 2026-12-29T0355Z-intel news-search "Lausanne cyberattaque Wasp"` and the city's press releases.
- Re-checks of last fire's drops (re-research only if the reopen fact appeared):
  - Rewst Classic unauthorised access: reopen on confirmed downstream abuse or European instances affected (`news-search "Rewst incident"`).
  - Frappe Cloud intrusion: reopen on a CVE for self-hosted ERPNext or a public body using it.
- Recent entries that may have moved: adesso cyberattack, Basware data breach, Blackboard SSO unauthorised access, MSPbots breach (2026-12-28). A material new fact comes back as an update-of item.
