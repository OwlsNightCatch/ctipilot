# Brief verify.iter2.s6: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter2.s6.yaml. Write verification.iter2.s6.claims.yaml, verification.iter2.s6.findings.yaml and verification.iter2.s6.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter2.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter2.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md (improvement internal, fields cves, sources, evidence)
  - entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md (update, fields actions, body, cves, headline, sources, summary)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T05:07:29Z):
  - PASS quote-literal: 17 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 19 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 64 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 71 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 22 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 28. F12 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password: Every source restates MongoDB: EUVD is the CNA's own record (Assigner: mongodb), CERT-FR cites MongoDB bulletin CLOUDP-483114, BleepingComputer writes 'MongoDB says ...', the release notes are MongoDB's. No independent look. Set verificati… | applied: verification single-source; sourcing_note names MongoDB as sole originator
- 29. F3 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password: EUVD (and BleepingComputer) limit it to 'another local user account' / 'any local user'; the summary drops 'local', so LDAP/SAML/OIDC-only installations read as exposed. Write 'another local user's password' as the body and title do. | applied: summary and headline say local
- 30. F8 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password: Detection line: 'unexpected' has no baseline (BleepingComputer's own words). The cited mechanics give one: a password reset on a Global Owner or other administrator account that its holder did not request, after a new look-alike registrati… | applied: reset on administrator account the holder did not request
- 35. F3 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The page limits this to one repository: 'The newest packages in its pve-no-subscription repository on December 24 were ...', and says it 'could not check' pve-enterprise. Add 'in the public pve-no-subscription repository'. | applied: repository named
- 36. F3 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: StepSecurity: 'no fixed package for it in the pve-no-subscription repository as of December 24, 2026'; enterprise repository not checked. An enterprise subscriber reads a search of all packages. Name the repository in this sentence (record… | applied: repository named in summary, change line, record summary, section, action
- 37. F18 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: Superseded by this fire's section: StepSecurity found no fixed spiceterm/vncterm for VE 8 (or VE 7), so 'every Proxmox VE node' cannot be done; the advisories' fixed versions are VE 9 builds, and actions[1] names only the consoles as unfix… | applied: action 0 scoped to VE 9
- 38. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: StepSecurity's table also lists Proxmox VE 7 (bullseye: spiceterm 3.2-2, vncterm 1.7-1) as 'No fixed package found'. A VE 7 operator reads only VE 8 as unfixed. Widen the section, change line and actions[1] to 'VE 8 and 7'. For nodes that… | applied: VE 7 added; port 3128 block noted
- 39. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: Upgrade is not enough on its own: StepSecurity says 'A console that was open during the upgrade keeps running the old code until it is closed.' Add 'then close console sessions started before the upgrade' to the action or takeaway. | applied: close consoles opened before the upgrade
- 40. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The newly added StepSecurity source holds the benign lookalike: 'A size slightly above 2560 by 1440 is not proof of an attack ... ordinary large client windows also went past that limit'; the overflow needs width times height above about 2… | applied: Detection states the overflow threshold, benign large windows and pre-upgrade logs
- 41. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The sentence parses as the PAM flaw issuing console paths; the rewrite also dropped 'passwordless PAM accounts accepted any password' and 'no exploitation is reported'. E.g. 'fix PAM flaws (login tickets, passwordless accounts) and console… | applied: summary rewritten

## Notes from the main agent

None.
