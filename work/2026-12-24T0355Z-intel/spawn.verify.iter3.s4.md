# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-24T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-24T0355Z-intel/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-24T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-24T0355Z-intel iter3.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas.md
  - entries/2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-24T0355Z-intel --diff --out work/2026-12-24T0355Z-intel/verify.iter3.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline.md (update, fields actions, body, evidence, headline, summary)
  - entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title, verification)
- Run record: runs/2026-12-24/2026-12-24T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-24T0355Z-intel --pre-verify at 2026-12-24T05:20:04Z):
  - PASS quote-literal: 27 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 94 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 128 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 19 source date(s) match the publication date their page marks; 31 page(s) mark none; 4 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-24T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-24T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-24T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F3 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas: Kansas counts states targeted, not affected: "KDOL was targeted along with over 30 other states" (governor.ks.gov, 2026-12-21). The AP figure counts states whose systems were "hit" (at least 17). Write two populations, e.g. "at least 17 st… | applied: sourcing_note states hit and targeted as two populations
- 6. F11 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas: In the summary and the registry record summary (claims 380511af7f, 2ba4d4b898) the appositive attaches "one of more than 30 states" to the insurance system, not to Kansas. Write "Kansas, one of more than 30 states it says were targeted, sa… | applied: appositive attached to Kansas in summary and registry
- 17. F3 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read: The university's exception is dropped. https://zid.univie.ac.at/it-security/e-mail/sicherheitsvorfall-matrix42 says "Da keine Passwörter ausgelesen wurden, müssen Sie Ihr Passwort nicht ändern – es sei denn, Sie vermuten, dass Sie es berei… | applied: suspicious-page exception added
- 18. F11 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read: "confirmed an attack on 13 December" (also in the body, "had confirmed ... on 13 December", and the registry record, "confirmed ... on 2026-12-13") still reads as the date of the confirmation; BornCity dates the attack and published on 202… | applied: attack date and customer e-mail reworded, registry too
- 19. F11 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: The summary still carries the unbounded form the action was fixed for: the status page says "If you use any of these connectors, no action is needed at this time: Oktopost ... and GoToWebinar". Say "revoke the listed connectors' credential… | applied: summary names the listed connectors
- 20. F11 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: Action, Defender takeaway, Exposure and summary give only the Entra ID route. The 2026-12-23 post repeats "Dynamics CRM On-Premises customers: please change the service account password used by your ClickDimensions application", which only… | applied: on-premises password change added to the action
- 21. F11 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: The connector facts in Exposure and Defender takeaway exist only in the status page's 23 December post, and neither line names that revision next to the 2026-12-21 label (only the update section does). Add "added 2026-12-23" in the takeawa… | applied: 23 December post named at the connector clauses

## Notes from the main agent

- IBM's bulletin node/7301977 writes the CVE-2026-16995 base score as "9"; the entry's 9.0 is the same value, not a defect.
- The GitLab issue page for CVE-2026-137688 marks no publication date; finding 32 was declined for that reason.
- YOOtheme (CVE-2026-154967) stays priority notable: no source shows YOOtheme Pro use in the constituency and no exploitation is reported. Its action keeps the web-root check because mySites.guru advises it. Both were decided in iteration 2; report them again only with a new source fact.
- The Quantum CatDV bulletin page prints no publication day, so it is cited as read on 2026-12-24.
