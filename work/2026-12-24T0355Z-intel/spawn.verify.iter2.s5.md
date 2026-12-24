# Brief verify.iter2.s5: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-24T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-24T0355Z-intel/scope.iter2.s5.yaml. Write verification.iter2.s5.claims.yaml, verification.iter2.s5.findings.yaml and verification.iter2.s5.notes.yaml under work/2026-12-24T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-24T0355Z-intel iter2.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function.md
  - entries/2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-24T0355Z-intel --diff --out work/2026-12-24T0355Z-intel/verify.iter2.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md (update, fields cves, evidence, headline, sources, sourcing_note, summary, tags, body)
- Run record: runs/2026-12-24/2026-12-24T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-24T0355Z-intel --pre-verify at 2026-12-24T05:07:35Z):
  - PASS quote-literal: 27 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 127 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 19 source date(s) match the publication date their page marks; 30 page(s) mark none; 4 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-24T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-24T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-24T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 34. F4 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function: The title says the flaw gives unauthenticated PHP function execution on WordPress too, and no page says so. mySites.guru states and tested it for Joomla only ("On YOOtheme Pro 5.0.x on Joomla, a visitor with no account could make the site… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 35. F3 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function: The cited page says "4.5.37 has the security fixes, so a site already on it is not exposed to CVE-2026-154967" (4.5.38 only repairs a fatal error), and its affected table also lists "5.1.0 Beta 1 to Beta 3". The Exposure line calls 4.5.37… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 36. F3 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function: A dropped bound: the page says "in a short test we found no way for a guest to get a token". Without "in a short test" the negative reads as established. Restore those words. | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 42. F11 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function: The source scopes this to its own knowledge ("We know of no reports of exploitation as of 23 December 2026"). Attribute it: "mySites.guru knew of no exploitation reports as of 2026-12-23". | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 52. F3 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do: Fluxpunkt's step 2 is immediate, before evidence capture and cleanup: "Lassen Sie bei einem Befall die bisherigen Zugangsdaten sofort beim Provider sperren. Neue tragen Sie erst nach der Bereinigung ein." (heise says the same.) The entry d… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 53. F8 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do: Hotfixes exist only for branches 9, 10 and 11, yet the entry says pre-9 systems are affected and never says what to do with them. The cached Fluxpunkt page says for "STARFACE 9 und älter" to isolate the system and upgrade to STARFACE 11; B… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 54. F8 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do: The sourcing note refers to a "protection module it recommends" that the entry never mentions, and the compromised-system path jumps to reinstall with no immediate cleaning step. Fluxpunkt says "Bereinigen Sie die Anlage sofort mit Shield… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 55. F11 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do: Both evidence quotes are left in German in the reader-facing quote field (quote equals original). Translate each into English with "(translated from German)" and keep the German in original. | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 63. F3 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: Headline says the public PoC is 'for anonymous credential theft'. CSIRT Italia says only that a PoC exists for exploiting CVE-2026-125632 (a heap over-read) and that the flaw 'could' expose hashes and credentials; the credential theft was… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 64. F4 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: Translated evidence quote shifts the meaning: in the Italian original 'presente in Samba' qualifies the CVE (the flaw is in Samba), not where the PoC is. The English says the PoC 'is available in Samba'. Fix: 'A proof of concept is availab… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 68. F11 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The rewritten summary sentence is garbled: it reads as if low-privileged domain accounts hit domain controllers before authentication. Fix: 'Further flaws let low-privileged domain accounts take over the domain; others hit domain controlle… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 69. F11 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The note calls Samba's advisories 'the sole assessor of the flaws' and then reports CSIRT Italia's own, different score. Fix: 'Samba's advisories are the source for the flaws and the reporters' demonstrations'. | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 71. F14 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: (low confidence) 'No exploitation is reported as of 2026-12-24' is broader than the cited pages: they (Samba, CSIRT Italia) report none, but an aggregator read in this pass, linuxcompatible.org dated 2026-12-17, asserts without a source th… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim

## Notes from the main agent

- IBM's bulletin node/7301977 writes the CVE-2026-16995 base score as "9"; the entry's 9.0 is the same value, not a defect.
- The GitLab issue page for CVE-2026-137688 marks no publication date; finding 32 was declined for that reason.
