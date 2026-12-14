# Brief verify.iter2: cold-reader verification, iteration 2, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-14T0355Z-intel
- Iteration: 2, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-14T0355Z-intel/scope.iter2.yaml. Write verification.iter2.claims.yaml, verification.iter2.findings.yaml and verification.iter2.notes.yaml under work/2026-12-14T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-14T0355Z-intel iter2` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
- Run record: runs/2026-12-14/2026-12-14T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 1.
- Gate result (check_run.py 2026-12-14T0355Z-intel --pre-verify at 2026-12-14T04:31:35Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: no cited clause names a CVE id
  - PASS citation-tokens: 4 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 1 source date(s) match the publication date their page marks
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-14T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-14T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-14T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The honeypot observations (four clusters, the 75-second intrusion, the 4.5-hour and 45-minute intervals, the miner, the /24 scan) exist on the Unit 42 page only through its revision note 'Updated Dec. 13, 2026 at 2:20 PT to add additional… | applied: The section now opens "Unit 42 added to its brief on 2026-12-13 that ..." (the page's own revision note of 2026-12-13 dates the honeypot additions), and the record summary says the same; the citation label keeps the 2026-12-11 publication…

## Notes from the main agent

None.
