# Spawn brief S2

- Run id: 2027-01-02T0355Z-intel. Now: 2027-01-02T03:55Z (UTC). window_hours: 26. developing_window_hours: 72.
- Domain: S2: home region and sector
- Slice: work/2027-01-02T0355Z-intel/slice.S2.md
- Dedup: work/2027-01-02T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2027-01-02T0355Z-intel <CVE|name|url>` for any candidate. Entity names: `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
- Shared ledgers: work/2027-01-02T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2027-01-02T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache: `python3 tools/fetch_source.py --run 2027-01-02T0355Z-intel ...`. Close with `python3 tools/findings_close.py 2027-01-02T0355Z-intel S2`.
- surface_duty: sector-lens (the organization named no products and no suppliers)

## This fire
- Holiday period: check incidents and outages at Swiss public bodies over New Year's Eve/Day (emergency numbers, cantonal and communal services), DE/FR/IT.
