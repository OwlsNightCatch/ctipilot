# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter2.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields actions, body, cves, evidence, headline, summary, tags)
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields actions, evidence, sources, summary)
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

- 23. F4 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: No cited page gives an end date for Basel-Landschaft: OnlineReports only says 'Baselland hat diese Massnahme bereits am 18. Dezember eingeführt'. The 4 January date is Basel-Stadt's, hedged as 'voraussichtlich'. The date is true for Basell… | applied: end date removed from the Basel-Landschaft clause
- 24. F3 2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin: The advisory hedges and the entry does not. CISA's CSAF (the body clause's only citation) says 'A potential attacker could login to that server with the default admin credentials and create channels that execute arbitrary scripts' and 'cou… | applied: could on title, summary, body
- 25. F3 2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin: The cited CSAF carries no statement that these engines are common, or anything about hospitals, health networks or data integration (no match for hospital or data integration). It states only 'Critical infrastructure sectors: Healthcare an… | applied: replaced by CISA sector and deployment wording
- 29. F11 2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin: 'Nobody created' is unreadable as written; say channels or scripts nobody on the team or its integrator created. The 'since 2026-12-01' bound also ties the channel check to the disclosure date although a default password could have been us… | applied: wording and date bound removed
- 51. F3 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: CCB (fresh read) says 'strict mode does not eliminate the risk' with no 'on unpatched firmware' (the word appears nowhere); it wrote on 12 November when no patch existed. This fire added the qualifier, which tells a reader CCB considers pa… | applied: CCB statement dated, qualifier removed
- 52. F3 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: (low confidence) The page says 'These vulnerabilities have been collectively registered as CVE-2026-129713, also acknowledged by Danfoss' in the passive; it does not say Midnight Blue registered them. The same wording is in the summary and… | applied: registered together
- 53. F11 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: The fix appeared in the 22 December revision but both main-text clauses carry only the 2026-11-20 label, which reads as a November fix (the 2026-12-20 section says no fix was then confirmed). Name the revision in the clause ('revised 22 De… | applied: revision of 22 December named
- 54. F11 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: The newly added update step sits under 'every such controller that was reachable from the internet', so AK-SM 800A units never exposed are not told to patch; the takeaway says update the AK-SM 800A without that condition. Make the update s… | applied: update applies to every AK-SM 800A

## Notes from the main agent

- The Proxmox entry was rebuilt around the whole advisory batch (path renamed to proxmox-ve-advisories-of-december-pam-login-ticket-flaw). The thread's anchor pages are cached as raw HTML (.html.txt); their extracts show only the first posts.
