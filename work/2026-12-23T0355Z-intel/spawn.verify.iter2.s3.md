# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup.md (update internal, fields cves, evidence, sources, sourcing_note)
  - entries/2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer.md (update, fields actions, body, evidence, sources, sourcing_note, summary, techniques)
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T04:55:10Z):
  - PASS quote-literal: 21 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 13 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 57 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 20 source date(s) match the publication date their page marks; 17 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 20. F3 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: The line cites only CCB, which says 'rotate relevant credentials and secrets' and 'contain affected identities and integrations'. It does not say that every secret is compromised, nor to disable service principals. It also asks to review f… | applied: Expel and Microsoft cited, review bound restored
- 21. F8 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: This run's rewrite of the Detection line cut two hunting facts its own source carries. Nomios names the table ('Using AADServicePrincipalSignInLogs, investigate'). It also warns that Graph access 'may appear in Exchange audit records using… | applied: table name and source-address caveat restored
- 22. F3 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: (low confidence) Ivanti's 2026-12-22 statement is bounded to 'all commercial ITSM customers' (Expel, The Hacker News). The Exposure line drops 'commercial', which the summary and section keep. Write 'Ivanti tells all commercial ITSM custom… | applied: all commercial ITSM customers
- 36. F18 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: Planck's README offers the two as alternatives and warns of lock-out: 'Turn off "Support full PAM conversations?" ... Alternatively, turn off PAM-only logins ... Check first that you can still log in another way.' The action orders both an… | applied: alternative and lock-out warning
- 37. F8 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: The entry cites this page only for the option's default, and omits that 2.680 itself fixed an earlier remote-root in the same full-PAM mode. A server below 2.680 with the option on has both flaws, so upgrading to 2.680 is still required an… | applied: pre-2.680 root flaw added with hedge-free attribution to the security page
- 38. F8 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: The cited README gives what a responder needs and the entry drops it: the exposure check is pam_conv=1 and pamany=<user> in /etc/webmin/miniserv.conf (it also ships a read-only check.sh), and the benign lookalike is 'A normal PAM login use… | applied: config keys and benign lookalike added
- 39. F11 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: Two statuses that can change are undated in the summary; the README dates both ('Not in CISA KEV on 2026-12-21', 'latest release on 2026-12-21 was still 2.680'). Add 'as of 2026-12-21'. | applied: as of 2026-12-21
- 40. F9 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup: This fire's internal update adds CISA's Known Exploited Vulnerabilities listing (dateAdded 2026-12-22) to status, sources and evidence, so Apple is no longer the only party stating exploitation and the reader-facing note is stale. Reword i… | applied: sourcing note states the KEV listing

## Notes from the main agent

- The Proxmox entry was rebuilt around the whole advisory batch (path renamed to proxmox-ve-advisories-of-december-pam-login-ticket-flaw). The thread's anchor pages are cached as raw HTML (.html.txt); their extracts show only the first posts.
