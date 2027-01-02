# Brief verify.iter1.s1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-02T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2027-01-02T0355Z-intel/scope.iter1.s1.yaml. Write verification.iter1.s1.claims.yaml, verification.iter1.s1.findings.yaml and verification.iter1.s1.notes.yaml under work/2027-01-02T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-02T0355Z-intel iter1.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2027-01-02T0355Z-intel --diff --out work/2027-01-02T0355Z-intel/verify.iter1.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md (update, fields actions, affected_products, body, cves, entities, evidence, headline, sources)
- Run record: runs/2027-01-02/2027-01-02T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py, last run in gate.log):
  - summary: 89 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-02T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

None.
