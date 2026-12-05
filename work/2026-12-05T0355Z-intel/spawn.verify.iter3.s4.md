# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-05T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-05T0355Z-intel/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-05T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-05T0355Z-intel iter3.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm.md
  - entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md
- Run record: runs/2026-12-05/2026-12-05T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-05T0355Z-intel at 2026-12-05T05:28:27Z):
  - PASS quote-literal: 6 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 8 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 71 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 89 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 8 source date(s) match the publication date their page marks; 9 page(s) mark none; 5 not in the cache
  - summary: 64 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-05T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-05T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-05T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 11. F4 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm: The summary's closing clause contradicts the entry's own first sentence, its cves[] status (both exploited, cisa-kev) and actions[0] ('CISA lists both flaws as exploited'). The CISA alert (https://www.cisa.gov/news-events/alerts/2026/12/04… | applied: Ping summary now says no cited source says how, by whom or against whom either flaw was exploited.
- 12. F4 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm: (low confidence) Same defect as the summary in the body clause: the CISA alert and both EUVD records ('Exploited since Dec 4, 2026') name both flaws as exploited, so 'which flaw' is stated; the 'or chain' hedge softens it but the clause st… | applied: Ping body clause aligned.
- 13. F13 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm: (low confidence) The EUVD records print only 'Exploited since Dec 4, 2026, 12:00:00 AM' and name no source for the marker, so the page does not say it mirrors CISA's KEV listing; that provenance is the composer's inference. Say 'ENISA's re… | applied: Ping sourcing_note: CISA states the exploitation; ENISA's records carry a marker of the same date and name no source.
- 14. F3 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: (low confidence) Fuites Infos (https://fuitesinfos.fr/article/2026-12-04-infomaniak) says only 'La partie de la notification consultée ne date pas l'intrusion' (a bound on the part it consulted) and 'Infomaniak ne communique pas le nombre… | applied: Infomaniak sourcing_note: neither outlet reports a vector, the actor, a customer count or an intrusion date.
- 15. F3 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: (low confidence) The cited Fuites Infos page says only 'Le courriel reçu par chaque client liste les bases de données qui le concernent'; it says nothing about a spam folder or about where the e-mail lands. 'Spam folder included' is advice… | applied: "spam folder included" removed from the Exposure line.
- 16. F11 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: An incident with no access vector, actor or behaviour beyond impact is routine and 'two sentences at most'; the main paragraph is still three sentences before Exposure and Defender takeaway. The French Breaches sentence (public institution… | applied: The French Breaches sentence moved into the Exposure line; the main paragraph is two sentences.

## Notes from the main agent

- The Confluence entry changed substantially in iteration 2: Rapid7's ETR post (https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/, published 2026-11-16, modified 2026-11-19) is a new primary source reporting MDR-observed exploitation against Confluence on 2026-11-13. Read the whole entry, including the two older sections whose "no source reports exploitation of Confluence" sentences were corrected where they stand, and check every behavior clause against that page. Priority moved notable to high; critical was considered and declined (exploitation outside the window, fix four weeks old).
- The Adobe bulletin page prints "Last updated on Oct 16, 2025" at line 272 of the cached extract; the AEM entry's present-tense clauses now carry it.
- Declined iteration-1 findings stay declined (remediation.iter1.txt): the Zimbra README date label, the Ping advisory URL as a source, CODESYS priority and epss.
