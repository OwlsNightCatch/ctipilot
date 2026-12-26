# Brief verify.iter1.s5: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-26T0355Z-intel/scope.iter1.s5.yaml. Write verification.iter1.s5.claims.yaml, verification.iter1.s5.findings.yaml and verification.iter1.s5.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter1.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command.md
  - entries/2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication.md
- Threat model records this fire wrote (check only the scope's claims, each against the page or the entry file its `urls` name. An operator's own text is context, never a finding):
  - threat-model/events/EVT-2027-wef-davos.md
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-26T0355Z-intel --pre-verify at 2026-12-26T04:47:45Z):
  - PASS quote-literal: 18 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 59 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 72 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 13 source date(s) match the publication date their page marks; 20 page(s) mark none; 12 not in the cache
  - summary: 79 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

None.
