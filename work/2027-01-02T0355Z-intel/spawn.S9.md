# Spawn brief S9

- Run id: 2027-01-02T0355Z-intel. Now: 2027-01-02T03:55Z (UTC). window_hours: 26. developing_window_hours: 72.
- Domain: S8, vulnerability stream (second agent)
- Slice: work/2027-01-02T0355Z-intel/slice.S8.md
- Dedup: work/2027-01-02T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2027-01-02T0355Z-intel <CVE|name|url>` for any candidate. Entity names: `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
- Shared ledgers: work/2027-01-02T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2027-01-02T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache: `python3 tools/fetch_source.py --run 2027-01-02T0355Z-intel ...`. Close with `python3 tools/findings_close.py 2027-01-02T0355Z-intel S9`.
- surface_duty: none (the organization named no products and no suppliers)

## This fire
- Your rows are leads L16 to L30 of the slice. S8 takes L01 to L15: leave them. Name your files and telemetry S9.
