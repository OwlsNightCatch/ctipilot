# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/dicker-data-temporary-access-passes-delegated-admin.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, title)
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md (update, fields body, evidence, sources, summary, techniques)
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

- 26. F3 2026-12-23/dicker-data-temporary-access-passes-delegated-admin: Neither Dicker Data page recommends alerting on Temporary Access Pass creation (the word 'alert' is on neither page). The cited guide says 'turn off Temporary Access Pass if you do not use it' and, for every administrator, to look for 'a T… | applied: guide wording: turn off TAP if unused, check for unrecognised passes
- 30. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: XRX26-016 v8 states 'adds PHP 8.2.35' only on the VersaLink row. The AltaLink 82xx/81xx and EC81xx row reads just 'Remediated Install Version 123.PPP.006.34400. See Xerox AltaLink ... Product Enhancement Document', yet the clause gives PHP… | applied: PHP 8.2.35 scoped to VersaLink
- 31. F9 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: XRX26-022 says 'The New General Release, 123.xxx.006.29800 or later, also contains the fix'; XRX26-016 (2026-11-06/13) named 123.xxx.006.30100 as VersaLink's remediating release. This fire added the 29800 statement and dropped 30100 from '… | applied: 29800 parenthetical removed
- 32. F9 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: Superseded, though the fire rewrote the sentences around it. v8 (and v7) scope the interim measures to the mitigated-only 'AltaLink C80xx/B80xx, EC8036/EC8056, WorkCentre 3655 and EC7836/EC7856'; EC81xx and VersaLink are now fixed, as the… | applied: interim measures scoped to mitigated-only models
- 33. F8 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: This record adds 'exploited' to both CVE statuses, but the section, the record summary and the rewritten summary state only that no exploits are known against Xerox products. v8 says 'Known Exploitation Exploited in the wild. Both CVEs add… | applied: in-the-wild PHP exploitation stated
- 34. F11 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: The Defender takeaway (and the record summary's 'WorkCentre and AltaLink C80xx and B80xx class models') omits EC8036 and EC8056, which v8 lists as 'Mitigated' under XRX26-018 and which the actions, cves and section include. | applied: EC8036 and EC8056 added
- 35. F11 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: (low confidence) The fire dropped 'on AltaLink and VersaLink devices' from the SPAR clause (action and takeaway), so it now reads as covering EC81xx too. XRX26-022's affected table lists only AltaLink B81xx/C81xx/B82xx/C82xx and VersaLink… | applied: SPAR scoped to AltaLink and VersaLink
- 55. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: Lupa gives October 2023 as the start and says the attacker moved undetected until February 2025, with presence confirmed only in June 2025 (access 'at least 17 months'), so February 2025 is when indications first appeared, not the end. The… | applied: ran undetected until February 2025
- 56. F9 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: The cited CTK page's headline and first paragraph say the attack was not the main reason for the dismissal: PM Babiš says they differed on how the office should work ('Nedávný kybernetický útok na ministerstvo vnitra nebyl hlavním důvodem'… | applied: stated reason and minister answer added
- 57. F11 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: The fire's section states the attack came through an outside organisation's application placed in police infrastructure and used an old account (Lupa: 'Využit byl účet'): T1078 (valid accounts) and arguably T1199 (trusted relationship) are… | partial: T1078 and T1199 added; takeaway unchanged because the analysis is at its word bound

## Notes from the main agent

- The Proxmox entry was rebuilt around the whole advisory batch (path renamed to proxmox-ve-advisories-of-december-pam-login-ticket-flaw). The thread's anchor pages are cached as raw HTML (.html.txt); their extracts show only the first posts.
