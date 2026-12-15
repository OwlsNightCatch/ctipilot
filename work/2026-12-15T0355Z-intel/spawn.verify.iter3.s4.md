# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter3.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter3.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md (update, fields body, evidence, sources, sourcing_note, summary, techniques)
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md (update, fields body, headline, sources, sourcing_note, summary)
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T05:09:55Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-15T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-15T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 9. F3 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: (low confidence) Unit 42: 'This group does not appear to be using ransomware-as-a-service (RaaS) operations at this time.' The record summary drops the hedge ('sees no'), while the entry's own summary and section keep 'does not appear to r… | applied: Booba record summary says Unit 42 "says it does not appear to run" a RaaS programme.
- 10. F9 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: (low confidence) The main analysis still says no public investigation has reconstructed Booba's entry, but the new Unit 42 section the entry now cites says 'incident responders have identified the following patterns: Initial access and lat… | applied: Booba main analysis drops "no public investigation has reconstructed how Booba gets in"; it keeps "no victim confirms a route", matching the Detection line and Unit 42's typical routes.
- 11. F11 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: The section refers to the entry's own earlier changelog section ('the earlier update carried'), which is edit narration rather than a neutral current fact. State the date instead (the 2026-12-11 Nau.ch report had ransomware.live dating the… | applied: Booba section states the Wednesday 2026-12-09 ransomware.live date instead of "the earlier update".
- 12. F11 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: (low confidence) For the school, the victim's statement as Inside IT quotes it confirms the attack and a ransom demand but does not name the group; the Booba link rests on 'Zum Angriff hat sich die Ransomware-Bande Booba Project alias Boob… | applied: Booba sourcing_note separates Proven Data/The Record's differences from Unit 42, and names the school's statement plus the group's own claim for the school case.
- 15. F5 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: The Detection sentence carries no citation, and the paragraph's only cite (forum24) states neither the CVE id nor a fix. The body never names CVE-2026-142748 or the fix; the earlier cited clause to Novinky was removed in this fire's rewrit… | applied: Czech Detection restores the Novinky.cz cite on the NemesIIS clause (fix announced two days before the attack, per Novinky's headline).

## Notes from the main agent

- Czech Novinky clause: the Novinky.cz page is Czech and its headline says Microsoft fixed the flaw two days before the attack ("dva dny před útokem"); the body says "Tuesday 8. prosince" for the announcement and fix. The entry states only the headline's "two days before the attack".
- NemesIIS: "to the list of affected products" is Siemens's own V1.2 revision-note wording ("Added SENTRON Powermanager V8, V9, and V10 to the list of affected products").
- Booba: the 2026-12-09 Wednesday date is the one the Nau.ch article of 2026-12-11 gives for ransomware.live's listing ("the Wednesday before" a Friday article).
- verify_in_this_iteration: Dystopia's LeMagIT and BleepingComputer sentence now states both accounts of the leak site.
