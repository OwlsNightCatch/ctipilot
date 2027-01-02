# Spawn brief S1

- Run id: 2027-01-02T0355Z-intel. Now: 2027-01-02T03:55Z (UTC). window_hours: 26. developing_window_hours: 72.
- Domain: S1: active threats and vulns
- Slice: work/2027-01-02T0355Z-intel/slice.S1.md
- Dedup: work/2027-01-02T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2027-01-02T0355Z-intel <CVE|name|url>` for any candidate. Entity names: `python3 tools/coverage_lookup.py entity "<name>"`. Never read prior_coverage.json or entities/registry.yaml whole.
- Shared ledgers: work/2027-01-02T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2027-01-02T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache: `python3 tools/fetch_source.py --run 2027-01-02T0355Z-intel ...`. Close with `python3 tools/findings_close.py 2027-01-02T0355Z-intel S1`.
- surface_duty: products (the organization named no products and no suppliers)

## This fire
- KEV window since 2027-01-01 carries no addition.
- CVEs that stand in work/2027-01-02T0355Z-intel/slice.S8.md belong to S8/S9: name one only when your source says more than the row.
- Re-checks from the last fire (test, report only if the condition is met): 'GitHub Actions control-plane flaw' reopens on a detailed report, a CVE or stated customer impact (`news-search "GitHub Actions control plane vulnerability"`). 'CVE-2026-157642 BunkerBuster Linux IPv6 firewall bypass' reopens on public exploit code or exploitation (`news-search "CVE-2026-157642 exploit"`).
