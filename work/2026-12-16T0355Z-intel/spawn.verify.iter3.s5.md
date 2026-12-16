# Brief verify.iter3.s5: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter3.s5.yaml. Write verification.iter3.s5.claims.yaml, verification.iter3.s5.findings.yaml and verification.iter3.s5.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter3.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter3.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix.md (update, fields actions, body, evidence, sources, summary, techniques)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields evidence, sources, techniques, body)
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-16T0355Z-intel --pre-verify at 2026-12-16T05:37:11Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 107 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 160 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 13 page(s) mark none; 5 not in the cache
  - summary: 76 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-16T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-16T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 8. F3 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long: 20 Minuten's lede says 'Nach monatelangen Versuchen gelang es Hackern, ins Büronetz einer Schweizer Kläranlage einzudringen' (after months of attempts the hackers got in) and the body says 'Die ersten Angriffe hatten bereits Monate zuvor b… | applied: Wastewater body: attacks began months before the warning; the damage is the manager's estimate, staff effort included; "said in a 20 Minuten article".
- 9. F3 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long: Same defect as the body: the article dates months of attacks ('Die ersten Angriffe hatten bereits Monate zuvor begonnen'), not months inside the network ('Nach monatelangen Versuchen gelang es Hackern ... einzudringen'). 'damage is CHF 60,… | applied: Wastewater summary: same rewording; registry record summary reworded alike.
- 10. F3 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long: The article reports months of attack attempts before entry ('Nach monatelangen Versuchen gelang es Hackern ... einzudringen'), not a months-long compromise, and the damage is the manager's estimate ('schätzt er den finanziellen Schaden auf… | applied: Wastewater title rewritten around attacks that began months before a police warning and an estimated CHF 60,000 to 80,000.
- 11. F3 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long: The article says 'Die ersten Angriffe hatten bereits Monate zuvor begonnen' and 'Nach monatelangen Versuchen gelang es Hackern ... einzudringen': months of attacks, with no statement of how long the attackers were inside. Reword, for examp… | applied: Wastewater headline rewritten around attacks that began months before a police warning.
- 12. F11 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long: The sourcing_note is reader-visible and names a frontmatter field ('tag') and a composition rationale. Cut it to two sentences of provenance: one 20 Minuten article of 2026-12-03 carries the operator's account, and the plant, canton and op… | applied: Wastewater sourcing_note cut to provenance only.
- 13. F11 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long: The English quote includes 'says the plant's manager', which is not in the `original` ('Wir mussten die ganze IT-Infrastruktur ersetzen'); the attribution sits outside the quoted German in the article ('sagt der Geschäftsführer der betroff… | applied: Wastewater evidence quote keeps the translated sentence only.
- 18. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) The ReversingLabs page dates the sighting to its own dataset: 'First seen in the RL file repository on December 9, 2026, CVE-2026-142748-main.zip is a clone of a GitHub repository containing a Chinese-language proof-of-con… | applied: NEMESIIS: first seen in ReversingLabs's file repository on 2026-12-09 (confirmed on the page).
- 20. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The record summary ties the leak to the flaw, but the section never says so: it reports only that 'one of its IIS servers leaked partner-portal data'. The notice does make the link (the Japanese notice opens: NemesIIS を悪用した攻撃の影響を受け、お客さまの情報… | applied: NEMESIIS section says attacks exploiting NemesIIS led to Trend Micro's leak.
- 24. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: the KEV feed (and fetch_source cisa-kev) gives CVE-2026-20316 dateAdded 2026-07-29; 2026-09-09 is the date CVE-2026-20079 was added. The label on the CVE-2026-20316 clause should read 2026-07-29 (or the clause should drop the date label). | applied: FMC: the CVE-2026-20316 clause now says added on 2026-07-29 (confirmed in the KEV feed).
- 25. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: (low confidence) Sophos writes 'a direct link to the Cyclops Blink activity was difficult to establish based on available logs', a hedge about the logs, not an inability to tie; 'could not tie directly' hardens it. Consider 'for which a di… | applied: FMC: Sophos hedge restored (difficult to establish from the available logs).
- 26. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: (pre-existing) the authbypass advisory prints 'First Published: 2026 March 4' and its revision table dates v2.3 'Updated CLI command. Indicators of Compromise' 2026-AUG-05 and v2.4 'Updated information about customer action with hot fixes.… | applied: FMC: v2.3 and v2.4 dated 2026-08-05 per the advisory's revision table (confirmed on the page); summary "most recently on 2026-08-05".
- 29. F11 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: 'the same remote address' has no antecedent in the sentence; Sophos ties it to the address the file was downloaded from. Say 'to the address it was downloaded from'. | applied: FMC: "the address it was downloaded from".

## Notes from the main agent

- The CISA KEV feed gives CVE-2026-20316 dateAdded 2026-07-29 and CVE-2026-20079 dateAdded 2026-09-09; the FMC entry's source label for the feed stays 2026-09-09 (the feed's page date), and the CVE-2026-20316 clause now states the addition date in its own words. The Cisco authbypass advisory's revision table dates v2.1 and v2.2 2026-JUL-31, v2.3 and v2.4 2026-AUG-05 and v2.5 and v2.6 2026-SEP-16.
- The TYPO3 EXT-SA-2026-054 page names the setting `enableGeneratorPhp` in its last sentence on the affected configuration (read fresh).
- The ONLYOFFICE EUVD record reads "updated Dec 16, 2026" on a fresh read; the entry anchors its living-record clauses on the 2026-12-15 update and keeps the 2026-12-07 label.
- The BTEE entry is now `notable` (an actor, an extortion demand and a shared-hosting mechanism, with Swiss public-sector data claimed). The DrayTek repository's commit history lists its initial public release commit under 30 November 2026.
- Entity keys were added to the ONLYOFFICE, DrayTek and Oracle entries (the registry records exist). The Brotli entry's cves[] affected and fixed fields now carry the Schneider Electric and Oracle products of this fire's update.
- verify_in_this_iteration: confirm the wastewater entry's title, headline, summary and body say attacks began months before the warning and that the damage is the manager's estimate, and that the FMC summary was cut to the current state.
