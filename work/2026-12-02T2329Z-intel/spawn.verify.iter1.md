# Brief verify.iter1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-02T2329Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-02T2329Z-intel/scope.iter1.yaml. Write verification.iter1.claims.yaml, verification.iter1.findings.yaml and verification.iter1.notes.yaml under work/2026-12-02T2329Z-intel/ and close with `python3 tools/verify_close.py 2026-12-02T2329Z-intel iter1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md
- Run record: runs/2026-12-02/2026-12-02T2329Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-02T2329Z-intel --pre-verify at 2026-12-02T23:44:42Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 7 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 4 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 0 source date(s) match the publication date their page marks; 1 page(s) mark none
  - summary: 60 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-02T2329Z-intel <CVE|name|URL>`.

## Notes from the main agent

The one entry cites a single page (the JetBrains advisory, date printed 2026-12-02, `date_modified` the same day). `cves[].cvss` is null on purpose: the advisory rates the flaw Critical and prints no numeric score. The detection line quotes the advisory's log text, which sits inside a code span on the page. The run record's drop lines cite the research agents' findings files under work/, the verifier need not re-read those pages.
