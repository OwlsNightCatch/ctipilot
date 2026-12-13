# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-13T0356Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-13T0356Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-13T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-13T0356Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-13T0356Z-intel --diff --out work/2026-12-13T0356Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md (update, fields body, entities, regions, sources, sourcing_note, summary)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields actions, body, entities, evidence, headline, sources, sourcing_note, summary, tags, techniques)
- Run record: runs/2026-12-13/2026-12-13T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-13T0356Z-intel --pre-verify at 2026-12-13T04:48:33Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 22 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 13 source date(s) match the publication date their page marks; 1 page(s) mark none; 1 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-13T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-13T0356Z-intel/verification.iter2*.findings.yaml and work/2026-12-13T0356Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: the SOCRadar page carries only 'Every figure in this post is what the operator recorded in its own files' and 'No attacker or victim system was accessed for this analysis'; it names no Hudson Rock and says nothing on whether a victim has c… | applied: NemesIIS: the SOCRadar clause is back to the operator's-own-files bound; the same-workspace and not-victim-confirmed wording left that citation.
- 2. F13 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) the InfoStealers page never names SOCRadar and calls its workspace 'a second exposed NemesIIS workspace' (second to Hudson Rock's own earlier government-focused one, which the 2026-12-12 section describes with 91 hostnames… | applied: NemesIIS: the Hudson Rock paragraph says it is a second workspace of Hudson Rock's, distinct from the 91-hostname one, whose 594 endpoints on 532 hosts and 25,405 target entries match SOCRadar's figures (InfoStealers page re-read: 594 endp…
- 4. F4 runs/2026-12-13/2026-12-13T0356Z-intel: stale after the iteration 1 remediation: entries/2026-12-13/french-treasury-directorate-breached-through-a-recent.md now has 'references: []' (the fix for finding 16 emptied it, 'no cited page links the intrusion to the two IIS flaws'). Dr… | applied: Run record: the clause that said the Treasury entry references the two IIS entries is gone (references[] was emptied in iteration 1).
- 9. F9 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: (low confidence) The 'unaffected' clause is RESE's own claim ('Ce qui n'est pas affecté : les installations de production d'eau potable et de traitement des eaux usées'), but ICI, cited in the same update, reports 'La cyberattaque a en rev… | applied: Booba summary and record summary: RESE says production and treatment are unaffected, though ICI reports the data link between its sites was cut.

## Notes from the main agent

- Fix round 2 changed: the SOCRadar and Hudson Rock clauses in the NemesIIS entry, the IIS Exposure citation and the revision clauses (MSRC page versus MSRC customer guidance, the guidance's 2026-12-12 clarification), the Czech entry's wording for the BleepingComputer-linked announcement, the Booba summary's RESE unaffected clause and the run record's Published paragraph.
- Finding 3 of iteration 2 (T1190 on the Treasury entry, low confidence) was declined with a rebuttal in remediation.iter2.txt.
