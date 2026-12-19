# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-19T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-19T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-19T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-19T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-19T0355Z-intel --diff --out work/2026-12-19T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, evidence, headline, immediate_action, sourcing_note, summary)
  - entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md (update, fields body, evidence, headline, sources, sourcing_note, summary, title)
- Run record: runs/2026-12-19/2026-12-19T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-19T0355Z-intel --pre-verify at 2026-12-19T05:20:29Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 43 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 3 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 50 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 6 page(s) mark none; 6 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-19T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-19T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 23. F3 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The cited CISA alert says only 'CISA has added 22 new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation' and lists 'CVE-2026-142383 Fortinet FortiWeb Path Traversal Vulnerability… | applied: Fortinet citation added beside CISA
- 24. F5 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: Uncited sentence stating the earlier state of the advisory. The only page cited in the section (FG-IR-26-280) now shows 'Workaround: Disable HTTP or HTTPS ...' and 'Known Exploited | Yes' and cannot carry the earlier state, and its timelin… | applied: earlier state now cites NCSC-CH and Censys, worded as earlier reads
- 25. F3 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: (low confidence) The advisory's timeline records only '2026-12-18: Adding Known exploited'; it does not say the Workaround section was added in that revision. The inference rests on Censys (2026-12-15) and NCSC-CH (2026-12-10) reporting no… | applied: workaround worded as now listed
- 29. F3 2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal: OnlineReports: 'Wer hinter dem Angriff steckt und ob die Daten bereits veröffentlicht wurden, ist derzeit unbekannt'; Blick/ATS: 'On ignore pour l'heure qui est à l'origine du piratage et si les données dérobées ont déjà été rendues publiq… | applied: summary says no vector is reported
- 30. F11 2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal: The evidence quote is untranslated German (identical to original:). Reader-facing text is English: give an English quote marked '(translated from German)' and keep the German only in original:. | applied: English translation in quote, marked translated from German
- 31. F3 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack: the Watson page says only "Les TL assurent en revanche qu'aucune donnée bancaire ni aucun mot de passe n'ont été volés"; it has no equivalent of "other confidential information" (no 'confidentielle' or 'autre information' anywhere on the p… | applied: the other-confidential-information clause cites blue News
- 34. F9 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack: blue News/Keystone-ATS, cited in the same section for the data theft, writes 'la cyberattaque détectée mercredi dernier par les transports publics lausannois (tl)' (detected Wednesday), while 20 Minutes writes 'Les TL confirment avoir déte… | applied: section names both the Tuesday and the Wednesday accounts

## Notes from the main agent

- Acronis advisory pages (security-advisory.acronis.com) are client-rendered: the `.extract.txt` of a cached page is a JS shell; the readable copies are the `quote-bodies/*.jina.txt` snapshots. Link-text CVE ids on those pages are not visible to the gate.
- 1Password pages are cached as `b37218f7dddbfc57.extract.txt` (root-cause post) and `1d46e6945cb86e74.extract.txt` (technical analysis).
- Two iteration-1 findings were declined with a rebuttal in remediation.iter1.txt (#8 1Password event_date; #17 Keycloak CVE-2026-114461 auth pre-auth): check the rebuttals against the cited passages rather than re-raising them unseen.
