# Brief verify.iter2.s5: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter2.s5.yaml. Write verification.iter2.s5.claims.yaml, verification.iter2.s5.findings.yaml and verification.iter2.s5.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter2.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip.md
  - entries/2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter2.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated.md (update, fields evidence, headline, priority, sources, summary, body)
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

- 15. F3 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: The summary offers disabling CT-KIP as an equal alternative to patching. RSA's advisory heads it as a temporary mitigation ('Apply a Temporary Mitigation'; 'If you cannot upgrade immediately, implement one of the two mitigation options out… | applied: summary: disabling or filtering only if patching must wait
- 16. F3 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: Dropped conditions that decide whether the mitigation works. RSA's WAF option applies only to 'customers who already have a Web Application Firewall (WAF) or a reverse proxy' and requires 'Block the ingress of CT-KIP network traffic direct… | applied: WAF option only where one exists, direct CT-KIP traffic blocked
- 17. F3 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: 2026-12-25 is the CVE record's publication date. The primary, RSA-2026-21, shows 'Last Modified: 2026-11-16' and already names both CVEs and the fixed releases, so disclosure and patch are at least 39 days older than the entry presents. Fi… | applied: event_date 2026-11-16; body says advisory predates the CVE record; late-coverage note
- 18. F5 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: No cited page scores CVE-2026-90436: RSA's advisory gives no CVSS value (only 'Critical'), the KEV row has none, and the 9.8 on EUVD-2026-167280 belongs to CVE-2026-103052. The 9.8 matches CISA-ADP in the CVE record, which is not citable (… | applied: CVE-2026-90436 cvss null
- 19. F14 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: An absolute no cited page carries, and it reads against the entry's own record: CVE-2026-90436 (bundled here) is marked exploited, and the cited KEV row describes how it is delivered ('via a crafted SOAP fault message'). Fix: cut the sente… | applied: sentence cut
- 20. F8 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: A detection a reader cannot run: CT-KIP 'is designed to face untrusted networks' (CVE record), so there is no baseline of sources that should not provision. The cited KEV row gives a concrete sign for the Axis flaw: 'execute arbitrary code… | applied: Detection looks for CT-KIP requests carrying a SOAP fault
- 21. F8 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: The body never says RSA itself lists the KEV-exploited CVE: the advisory reads 'CVE-2026-103052, CVE-2026-90436' and 'The exposure is caused by a flaw in the Apache Axis 1.x bundled with the service', so the reader cannot tell that Authent… | applied: body states RSA advisory lists both CVEs
- 27. F11 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated: The evidence record this fire added carries untranslated Dutch in quote and no original. Fix: quote: 'the NCSC considers it likely that malicious actors will attempt exploitation. (translated from Dutch)' with the Dutch sentence moved to o… | applied: quote translated, Dutch moved to original
- 42. F3 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command: RedTeam gives 'Affected Versions: <14.0.2895.26300, <15.0.517.26300' and the CVE record (EUVD-2026-167270) 'Docusnap Docusnap <14.0.2895.26300' (CNA range starts at 0), with no lower bound of 14.0. '14.x before' tells a team on Docusnap 13… | applied: all releases before 14.0.2895.26300
- 43. F3 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command: Same narrowing in the CVE row: RedTeam and EUVD say all versions below 14.0.2895.26300, not only 14.x. Fix: '...; all releases before 14.0.2895.26300'. | applied: cves affected likewise
- 49. F8 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command: The cited RedTeam advisory names the path a rule needs ('https://docusnap:9001/Discovery/UploadSnapshot/{MD5}'). Replace 'the discovery snapshot upload endpoint' with '`/Discovery/UploadSnapshot/`' (same length, product path, not an indica… | applied: names /Discovery/UploadSnapshot/
- 50. F11 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command: 'used here' is composition rationale in a reader-facing field. Fix: 'RedTeam Pentesting names 15.0.517.26300 as the fixed Docusnap 15 build. Docusnap's release notes and the CVE record name 15.0.528.26302.' | applied: composition wording removed
- 51. F11 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command: A universal negative that no cited page states and the run cannot establish. Narrow to what was read: 'Neither RedTeam Pentesting, Docusnap nor the CVE record reports exploitation.' | applied: narrowed to RedTeam, Docusnap and CVE record

## Notes from the main agent

None.
