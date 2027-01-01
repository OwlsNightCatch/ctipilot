# Brief S1 — run 2027-01-01T0355Z-intel

1. Run id 2027-01-01T0355Z-intel. Today is 2027-01-01, 03:55 UTC (a holiday; expect a quiet window, never pad). window_hours 26, developing_window_hours 72.
2. Domain: S1: Active threats & vulns. Slice: work/2027-01-01T0355Z-intel/slice.S1.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: read work/2027-01-01T0355Z-intel/prior_coverage_brief.research.md before fetching. Check every candidate with `python3 tools/coverage_lookup.py check 2027-01-01T0355Z-intel <CVE|"name"|URL>`, entity names with `coverage_lookup.py entity`. Never read prior_coverage.json or entities/registry.yaml.
4. Ledgers: work/2027-01-01T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2027-01-01T0355Z-intel/claimed.tsv through tools/claim.py. Read pages with `fetch_source.py --run 2027-01-01T0355Z-intel`. Close with `python3 tools/findings_close.py 2027-01-01T0355Z-intel S1`.
5. surface_duty: products
6. Extras for this fire:
- CVE-2026-160777 (HaloPSA) was added to CISA KEV on 2026-12-31 and is already covered (2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated). The main agent tags it. Report only if CISA or Halo states something new (ransomware use, new fixed build).
- Vulnerability-stream CVEs in work/2027-01-01T0355Z-intel/slice.S8.md belong to S8 and S9: name one only when your source says more than its row.
- Re-checks of last fire's drops: CVE-2026-126501..126506 TP-Link Omada Controller (reopen on exploitation, public PoC or a statement that standalone controllers expose the service): `python3 tools/fetch_source.py --run 2027-01-01T0355Z-intel news-search 'TP-Link Omada Controller CVE-2026-126501 exploit' --days 3`. CVE-2026-157642 BunkerBuster Linux IPv6 (reopen on public PoC, exploitation or a distribution fix): `python3 tools/fetch_source.py --run 2027-01-01T0355Z-intel news-search 'CVE-2026-157642 BunkerBuster' --days 3`.
