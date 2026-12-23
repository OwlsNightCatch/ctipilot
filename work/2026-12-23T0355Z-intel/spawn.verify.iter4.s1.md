# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md
  - entries/2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code.md
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 3, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 3.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T05:08:34Z):
  - PASS quote-literal: 24 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 10 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 65 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 21 source date(s) match the publication date their page marks; 18 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: PSA-2026-00133-1 is a file write with no container involved: 'Incomplete validation of the NBD URI returned by the target of a remote migration could trick the source node into writing VM disk contents into arbitrary host paths' (thread pa… | applied: remote-migration targets added to Exposure
- 2. F3 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: PSA-2026-00142-1 has no Backup Server or Datacenter Manager build: the perlmod library 'is used by Proxmox VE and Proxmox Mailgateway', packages librust-perlmod-dev, libpve-rs-perl, libpmg-rs-perl (post-878886). Introduced by the iteration… | applied: 00142 limited to VE and Mail Gateway builds
- 3. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: PSA-2026-00140-1 gives the fixed builds 'pmg-api >= 9.1.11', 'proxmox-backup-server >= 4.2.16-3' and 'proxmox-datacenter-manager >= 1.2.2' (post-878881); none appears anywhere in the entry although affected_products names all three product… | applied: three fixed builds added
- 4. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The cited record for CVE-2026-158251 (EUVD-2026-165072) says the flaw lets SDN administrators execute commands 'as root on every cluster node'. The entry states neither root nor the cluster-wide reach, and Exposure leaves out delegated SDN… | applied: root on every cluster node, delegated SDN administrators in Exposure
- 5. F9 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: (low confidence) The cited record for CVE-2026-157866 (EUVD-2026-164616) scores the LibVNCServer flaw PR:N and speaks of 'connected VNC clients', so for other LibVNCServer applications a login may not be needed. 'post-auth' is right for th… | applied: library flaw stated as needing no privileges, from its record
- 14. F11 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The body and the advisory also name wrappers as affected ('a service that hands untrusted schema URLs to the CLI, or to `SimpleDocumentValidator`, is affected the same way'); the action's parenthetical limits the search to the three web-se… | applied: library-based services added to the action

## Notes from the main agent

None.
