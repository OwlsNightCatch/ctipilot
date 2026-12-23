# Brief verify.iter5.s1: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter5.s1.yaml. Write verification.iter5.s1.claims.yaml, verification.iter5.s1.findings.yaml and verification.iter5.s1.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter5.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption.md
  - entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter5.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields actions, evidence, sources, summary)
  - entries/2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup.md (update internal, fields cves, evidence, sources, sourcing_note)
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 4, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 4.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T05:15:04Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 65 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 21 source date(s) match the publication date their page marks; 18 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: Introduced by the iteration-3 fix: delegated SDN administrators are listed as holders of console or snapshot rights, and the SDN flaw itself has no clause in Exposure. PSA-2026-00136-1 (thread, post-878811) needs 'A privilege level of PVES… | applied: SDN administrators removed from the console list, SDN clause added
- 2. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The virtual-machine route of the vncterm flaw is missing, so a site running VMs only cannot tell whether tenants reach it. The cited John JEAN page: 'The console right on a virtual machine whose display is a serial terminal gives the same… | applied: virtual-machine serial-console route added
- 3. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The package in PSA-2026-00140-1 is 'proxmox-datacenter-manager >= 1.2.2'; 'datacenter-manager' is not a package name a reader can look up. Write 'proxmox-datacenter-manager 1.2.2'. | applied: package name proxmox-datacenter-manager
- 4. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: Reads as 'one of the 22 December fixes'; the noun is missing after the sentence before it. Write 'An advisory of 22 December fixes a perlmod flaw ...'. | applied: noun restored
- 5. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The reporter's successful run logs 'spiceterm_resize: width=563714472 height=1024', whose height is under 1440, so a rule requiring both bounds would miss it. Write 'with a width above 2560 or a height above 1440'. | applied: width or height condition

## Notes from the main agent

None.
