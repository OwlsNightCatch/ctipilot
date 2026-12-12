# Brief verify.iter6.s2: cold-reader verification, iteration 6, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 6, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter6.s2.yaml. Write verification.iter6.s2.claims.yaml, verification.iter6.s2.findings.yaml and verification.iter6.s2.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter6.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template.md
  - entries/2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter6.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, cves, entities, evidence, sources, sourcing_note, techniques, immediate_action)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:47:50Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 20 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter5*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Advisory, not blocking: the clause is true, but it describes the canton's own 2026-12-11 release and cites a police-news relay (Polizeiticker, 'Quelle der Nachricht: Kanton NE'). The canton's release is readable at https://www.ne.ch/commun… | applied: NemesIIS Neuchâtel clause now cites the canton's own 2026-12-11 communique (read fresh: "nouvelles vulnérabilités critiques", "durée ... pas connue", no CVE named); sources[] entry swapped from the Polizeiticker relay to the ne.ch page; ru…
- 6. F18 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template: (low confidence) The module qualifier ('that runs the Form or Public User Registration module') is stated by the 6.4.11 known-issues page for the mail-rendering CVE, but the 6.4.12-sp2 target rests on a different page: the 6.4.12 known-iss… | applied: Magnolia action split: module-limited update to the three -sp1 builds, and every 6.4.12 instance to 6.4.12-sp2 whether or not it runs those modules.
- 10. F10 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Citrix's own NemesIIS advisory (CTX697427, 'Citrix Security Advisory for CVE-2026-142748 - NemesIIS', initial publication 2026-12-10, listed in CERT-FR AVI-1724's documentation list) is cited by no entry in the store. It says NetScaler ADC… | applied: NemesIIS update section carries Citrix CTX697427 (read fresh: NetScaler ADC, Gateway, Console not impacted; Virtual Apps and Desktops components apply the Microsoft .NET Framework update and restart; WAF signatures); source added, record s…

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia and NetScaler entries cite the CISA KEV catalogue feed for "not in KEV" (catalogue release 2026-12-11; `python3 tools/fetch_source.py cisa-kev <CVE…>` prints "not in KEV"). Magnolia's priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday. The Czech entry's Detection sentence carries no date for the same reason.
- The IIS entry names no Visual Studio fixed build on purpose: the gate refuses the MSRC record API as a citation and the readable MSRC page extract drops the Security Updates table.
- The NemesIIS update section now carries Citrix CTX697427 (read fresh, initial publication 2026-12-10 per its change log) and the canton of Neuchâtel's own 2026-12-11 communique (read fresh, "Publié le 11 décembre 2026").
- Iteration 5 fixes to check first: Apache Exposure/takeaway/summary trigger and interim lists (Striga sections 3 and 9); Magnolia action split; NetScaler KEV citation; Czech "IIS flaw" wording; NemesIIS Citrix and Neuchâtel clauses and record summary; Secret Blizzard sourcing_note.
