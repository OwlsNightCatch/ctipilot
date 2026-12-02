# Brief verify.iter1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-02T2049Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-02T2049Z-intel/scope.iter1.yaml. Write verification.iter1.md, verification.iter1.findings.yaml and verification.iter1.claims.yaml under work/2026-12-02T2049Z-intel/.
- Updated entries (read each whole, check this fire's section and every field its record names, and that the record summary states what the section states; `python3 tools/entry_record.py review <id> --run-id 2026-12-02T2049Z-intel` shows the changes):
  - entries/2026-08-06/veeam-service-provider-console-veeam-one-ten-cves.md (update, fields body, evidence, sources, sourcing_note, summary)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, body, entities, sources)
  - entries/2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds.md (update, fields body, entities, evidence, sources, sourcing_note, techniques, verification)
- Run record: runs/2026-12-02/2026-12-02T2049Z-intel.md
- Gate result (check_run.py 2026-12-02T2049Z-intel --pre-verify at 2026-12-02T21:15:12Z):
  - PASS quote-literal: 3 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 2 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 8 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 4 source date(s) match the publication date their page marks
  - summary: 63 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-02T2049Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Date labels: the Arista Security Advisory 0228 page prints "Date: November 19, 2026" (initial release) and a revision table with 1.1 on 2026-12-02, while its JSON-LD metadata says 2026-12-02. The entry cites it as 2026-11-19 (publication) and names the revision date in prose. The CCCS advisory AV26-777 prints "Date: August 4, 2026" and "Updated: December 2, 2026", and the entry cites it as 2026-08-04 with the 2026-12-02 update named in prose. The Cisco advisory keeps the label the entry already used (2026-11-30).
- Three entries are updated and no entry is new. In the Java4Shell entry three older sentences that said Cisco offers no workaround were cut where they stood because Cisco's page now says workarounds exist. In the Veeam entry the old sentence that no vendor or CERT reports exploitation was replaced by the CCCS statement, and the entry's frontmatter gained the `updated_at` and `updates` keys it predated.
- The S1 research item claimed Veeam KB4893 states no exploitation. The page has no such statement and no entry text relies on it.
