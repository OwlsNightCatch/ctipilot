# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-20T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-20T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T0355Z-intel --diff --out work/2026-12-20T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710.md (update, fields actions, body, cves, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md (update, fields body, headline, sources, sourcing_note, summary)
  - entries/2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data.md (update, fields body, references, sources, sourcing_note, summary, techniques)
- Run record: runs/2026-12-20/2026-12-20T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-20T0355Z-intel --pre-verify at 2026-12-20T05:03:14Z):
  - PASS quote-literal: no web-sourced evidence quotes added by this run
  - PASS citation-cve: 16 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 20 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 97 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 13 page(s) mark none; 1 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-20T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 6. F3 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: (low confidence) None of the cited pages says samples: the FMEP alert reads "FrenchBreaches a analysé l'archive diffusée par les pirates, d'une taille de 43,7 Mo", the Kimai alert "a analysé six fichiers de bases de données", Cyberattaque.… | applied: BTEE section: FrenchBreaches analysed the archive, not samples; sourcing_note says the released archives
- 7. F3 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: (low confidence) Same word as the section: the three cited analyses say they analysed the archive ("a analysé l'archive diffusée par les pirates", "a analysé six fichiers de bases de données", "a analysé une archive de 30,9 Mo"), never sam… | applied: BTEE sourcing_note: later analysed the released archives
- 8. F13 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: (low confidence) The record summary gives the outlets as the party attributing the archives to JM Contactless SA, while the pages give it as Ven0m's claim: Cyberattaque.org "Selon Ven0m, cette fuite serait une conséquence de la compromissi… | applied: BTEE record summary: archives that Ven0m attributes to JM Contactless SA
- 9. F4 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710: (low confidence) (pre-existing) The cited KB article is subscriber-gated: its readable text stops at "Anyone holding a trusted key can create their own tokens and use them on any repository on the registry, incl" and then "Subscriber Exclu… | applied: Quay: the gated KB 7149923 clauses (on by default, survives password resets and token regeneration, standalone/Operator deployment types) removed; prerequisite re-cited to NCSC 13178 (anonymous or any valid account), persistence to NCSC (p…
- 10. F11 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: The entry is still about 313 words (185 in the main analysis, 126 in the update section, links collapsed) against the routine bound of about 120 words. The hedged press-reported online-form flaw and the unconfirmed N0M suggestion take it o… | applied: SIG update section cut to the count, the hedged online-form flaw and the unconfirmed N0M/Infomaniak lead (ransom-demand clause dropped); priority stays routine

## Notes from the main agent

- Red Hat solution 7149923 is subscriber-gated (readable text stops at "Subscriber Exclusive Content"); the Quay entry no longer cites it. verify_in_this_iteration: delta 9, that the NCSC 13178 post and the Red Hat CVE page state every clause the Quay prerequisite, persistence and Exposure sentences now rest on.
- The Samba entry now covers 11 of the release's 15 CVEs and says four are not detailed. verify_in_this_iteration: delta 1, the CVE-2026-142147 clause against its own advisory page (cached) and the BSI page for the count of 15.
- The Debian tracker page carries no publication date in its metadata; the entry dates it 2026-12-20, the day the fire read it.
