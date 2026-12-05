# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-05T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-05T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-05T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-05T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-05/cve-2025-54253-adobe-experience-manager-forms-on-jee.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-05T0355Z-intel --diff --out work/2026-12-05T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields title, headline, summary, sources, sourcing_note, body)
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

- 8. F3 2026-12-05/cve-2025-54253-adobe-experience-manager-forms-on-jee: A clause about a page's current state must name the revision or day it was read. The Adobe page prints 'Last updated on Oct 16, 2025' (published August 5, 2025) and 'Adobe is not aware of these issues being exploited in the wild', but the… | applied: AEM summary, sourcing_note and body now say Adobe's bulletin, last updated 2025-10-16 (printed on the cached page), still says it is not aware of exploitation.
- 9. F3 2026-12-05/cve-2025-54253-adobe-experience-manager-forms-on-jee: (low confidence) The Adobe page prints 'Date Published August 5, 2025' and 'Last updated on Oct 16, 2025', and its Summary says 'Adobe is aware that CVE-2025-54253 and CVE-2025-54254 have a publicly available proof-of-concept' without sayi… | applied: Detection window now starts at the bulletin's publication date 2025-08-05 without tying it to when the proof-of-concept sentence was written.
- 10. F14 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol: (low confidence) 'only assessor' sits beside sources this update added: Limes Security (https://plc2shell.com/en/plc2shell-vulnerability/) lists CVE-2026-127148 as '9.8 Critical' with its own CVSS 3.1 vector, says 'We have developed a reli… | applied: CODESYS sourcing_note: CERT@VDE is the only source of the CVSS 3.1 9.8 score, which Limes also lists.

## Notes from the main agent

- The Confluence entry changed substantially in iteration 2: Rapid7's ETR post (https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/, published 2026-11-16, modified 2026-11-19) is a new primary source reporting MDR-observed exploitation against Confluence on 2026-11-13. Read the whole entry, including the two older sections whose "no source reports exploitation of Confluence" sentences were corrected where they stand, and check every behavior clause against that page. Priority moved notable to high; critical was considered and declined (exploitation outside the window, fix four weeks old).
- The Adobe bulletin page prints "Last updated on Oct 16, 2025" at line 272 of the cached extract; the AEM entry's present-tense clauses now carry it.
- Declined iteration-1 findings stay declined (remediation.iter1.txt): the Zimbra README date label, the Ping advisory URL as a source, CODESYS priority and epss.
