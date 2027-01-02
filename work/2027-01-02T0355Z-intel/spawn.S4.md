# Spawn brief S4

- Run id: 2027-01-02T0355Z-intel. Now: 2027-01-02T03:55Z (UTC). window_hours: 26. developing_window_hours: 72.
- Domain: S4: incidents and disclosures
- Slice: work/2027-01-02T0355Z-intel/slice.S4.md
- Dedup: work/2027-01-02T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2027-01-02T0355Z-intel <CVE|name|url>` for any candidate. Entity names: `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
- Shared ledgers: work/2027-01-02T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2027-01-02T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache: `python3 tools/fetch_source.py --run 2027-01-02T0355Z-intel ...`. Close with `python3 tools/findings_close.py 2027-01-02T0355Z-intel S4`.
- surface_duty: suppliers (the organization named no products and no suppliers)

## This fire
- Re-checks from the last fire (test, report only if the condition is met):
  - 'tl Lausanne ransom refusal' reopens on a readable statement by tl or a primary outlet: `news-search "tl Lausanne rançon cyberattaque"`.
  - 'Glomas parliamentary-software supplier cyberattack' reopens on a Swiss customer, a stated vector or actor, or confirmed data theft: `news-search "Glomas Cyberangriff Landtag"`.
  - 'Assura app and client area offline' reopens on a stated attack or data exposure: `news-search "Assura cyberattaque"`.
