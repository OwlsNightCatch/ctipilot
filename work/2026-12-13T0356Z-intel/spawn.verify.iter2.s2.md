# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-13T0356Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-13T0356Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-13T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-13T0356Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-13T0356Z-intel --diff --out work/2026-12-13T0356Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md (update, fields body, entities, regions, sources, sourcing_note, summary)
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md (update, fields body, sources, sourcing_note, summary, immediate_action)
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md (update, fields body, headline, sources, sourcing_note, summary)
- Run record: runs/2026-12-13/2026-12-13T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-13T0356Z-intel --pre-verify at 2026-12-13T04:40:12Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 21 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 13 source date(s) match the publication date their page marks; 1 page(s) mark none; 1 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-13T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-13T0356Z-intel/verification.iter1*.findings.yaml and work/2026-12-13T0356Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 4. F3 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: On the ICI page 'Les données ne remontaient plus au gestionnaire de l'eau potable' is the reporter's own sentence after 'La cyberattaque a en revanche impacté la transmission d'information entre les différents sites de la RESE'; Hortense B… | applied: Booba: ICI's report of the data-transmission loss is separated from the director general's quoted no-takeover statement (ICI page re-read).
- 5. F4 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: The entry's own body and cited pages list more public-sector victims than three: 'Merrimack County, New Hampshire, a listed victim' (The Record: 'small county governments, including Merrimack County'), the University of Illinois Chicago Co… | applied: Booba record summary: ordinal dropped, "a further public-sector victim ... the first of the named victims whose own statement names the ransomware".
- 6. F9 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: (low confidence) The summary now also covers RESE, where ICI reports 'Les données ne remontaient plus au gestionnaire de l'eau potable' and agents were redeployed, and RESE says 'le fonctionnement quotidien des services est fortement pertu… | applied: Booba summary: "no interruption of water supply is reported".
- 7. F7 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: (low confidence) The RESE (Charente-Maritime) ransomware is a separate incident in another country with no MDR-coverage angle, filed as an update under a title and headline about the US MDR gap, and it has its own registry key (incident:re… | declined: The entry is the Booba actor's living victim record: the Swiss school was added to it the same way on 2026-12-12 and the RESE case is Booba's own, named by the victim, so a second entry would split one actor's activity. Title and headline…
- 8. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: Microsoft's page, as revised on 2026-12-12 (revision 2.1, Updated FAQ information), now reads 'Successful exploitation requires an affected application to use ASP.NET Forms authentication or URL based authorization', and the MSRC customer-… | applied: IIS: Forms authentication or URL-based authorization in the summary, immediate_action, body paragraph, Exposure and Defender takeaway; section dates the 2026-12-12 revision 2.1 (MSRC page re-read: "Forms authentication or URL based authori…
- 9. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: (low confidence) the only page cited for the 'not the .NET Framework update' half is Tenable's 2026-12-10 FAQ ('Microsoft's advisory ... lists only its out-of-band Windows updates, not the December 8 .NET Framework updates'), which the bod… | applied: IIS section cites the MSRC guidance of 2026-12-12 for "separate from, and does not include, the December 8 .NET Framework update" (blog re-read).
- 10. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: 0patch writes 'The main condition for RCE exploitability is therefore WebForms authentication and a static `machineKey` in `web.config`'. The section turns 'the main condition' into 'needs', dropping the page's bound; the record summary's… | applied: IIS section: "main condition" kept as 0patch states it.
- 11. F8 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: The update section drops the mechanism 0patch gives for that condition: 'this issue only allows reading protected files on the server. This, however, can be elevated to code execution if the file is web application's `web.config` holding `… | applied: IIS section: the read-protected-files to web.config machineKey to ViewState chain added, attributed to 0patch (page re-read).
- 12. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: (low confidence) the record summary's subject is the ministry ('The ministry says ... It also says ...'), so the last item reads as the ministry reporting that SÚKL and the central bank took precautions. Those facts come from SÚKL's own pa… | applied: Czech record summary: the update, not the ministry, reports the institute's and the bank's precautions.

## Notes from the main agent

- Fix round 1 changed: the Sophos citation date (2026-12-09 page, ransomware paragraph in its 2026-12-11 update), the SOCRadar and Hudson Rock same-workspace wording, ICI attribution in the Booba entry, the IIS authorization condition (Microsoft revision 2.1 of 2026-12-12 on the MSRC page and the MSRC customer guidance), the 0patch chain, the Czech record summary and the Treasury Exposure and takeaway wording and references.
- Finding 7 of iteration 1 (separate entry for the RESE case) was declined with a rebuttal in remediation.iter1.txt.
