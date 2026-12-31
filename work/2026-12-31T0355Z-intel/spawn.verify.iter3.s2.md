# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md (update, fields actions, body, cves, sources)
  - entries/2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest.md (update, fields actions, body)
  - entries/2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported.md (update, fields actions, body, cves, headline, immediate_action, sources, sourcing_note, summary, title)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T05:59:33Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 160 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 186 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 19. F8 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: The compromise check for standalone SOGo names only Dovecot master-user logins, a mailcow sign. The cited Alinto advisory says, after a status 200: "Check your database, LDAP and mail server logs for connections from unknown addresses." Ne… | applied: action and section name database, LDAP and mail log checks | now: (no claim row held the quoted text: check the file)
- 20. F11 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: The section also gives the interim workaround and the password change after a status 200 hit; the record summary states neither. Add one clause on the password change, since updating does not revoke stolen secrets. | applied: record summary adds the password change | now: (no claim row held the quoted text: check the file)
- 26. F3 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The trixie fix for CVE-2026-125632 ('this flaw') is cited to the CVE-2026-135113 tracker page, which never names CVE-2026-125632; the DLA page covers bookworm only, and no other cited page ties trixie deb13u3 to 125632. The fact is true: h… | applied: restored and cited the Debian CVE-2026-125632 tracker page | now: (no claim row held the quoted text: check the file)
- 32. F14 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch: NCSC-NL says the reverse of 'often' and gives the digit only as an example: 'Soms worden e-mailadressen met daarin namen van medewerkers met vakspecifieke kennis gebruikt (bijv. naam met een cijfer erachter)' (sometimes; e.g. a name with a… | applied: sometimes, with the digit as an example | now: "…without a valid identity check, temporary e-mail accounts and, sometimes, sign-up addresses built from specialist staff names (for example a name with a digit added); login logs for password spraying and brute force ("
- 36. F8 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch: The cited NCSC-NL page also reports 'password spraying en andere vormen van brute-force aanvallen waargenomen' (password spraying and other brute-force attacks observed), confirmed on a fresh raw read; the cached extract dropped the glossa… | applied: Detection adds password spraying and brute force; T1110.003 added (NCSC-NL names both) | now: "…without a valid identity check, temporary e-mail accounts and, sometimes, sign-up addresses built from specialist staff names (for example a name with a digit added); login logs for password spraying and brute force ("
- 70. F5 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest: The sentence follows the section's only citation, so nothing cites it. Red Hat's page carries both facts (the 'Affected' package rows and 'expect a modest increase in host CPU usage and slightly lower VM network throughput'). Fix: move the… | applied: citation repeated at paragraph end | now: "RHEL 8, 9, 10 and OpenShift packages are still marked affected, and the change costs some CPU and network throughput ("

## Notes from the main agent

None.
