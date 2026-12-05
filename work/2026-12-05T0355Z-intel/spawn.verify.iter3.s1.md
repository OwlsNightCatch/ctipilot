# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-05T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-05T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-05T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-05T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-05T0355Z-intel --diff --out work/2026-12-05T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws.md (update, fields title, headline, summary, techniques, cves, sources, sourcing_note, body)
- Run record: runs/2026-12-05/2026-12-05T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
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

- 6. F14 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws: (low confidence) Read against the entry's own 26 unfixed flaws, the cited README index (https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/README.md) also lists CVE-2026-93648 as "9.3 Critical ... No confirmed… | applied: Zimbra: "Four of the 21 further unfixed flaws are rated 9.3".
- 7. F11 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws: "covered here" and "the main analysis" describe the entry's own composition (the check 18 pattern "tracked here", "this entry"). State the scope in the reader's terms instead, for example "26 of the 32 Rapid7-tracked Zimbra flaws named in… | applied: Zimbra title and headline restated without "covered here"; the section and summary say "18 of them outside these 32 ids" (44 index rows minus 26).

## Notes from the main agent

- The Confluence entry changed substantially in iteration 2: Rapid7's ETR post (https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/, published 2026-11-16, modified 2026-11-19) is a new primary source reporting MDR-observed exploitation against Confluence on 2026-11-13. Read the whole entry, including the two older sections whose "no source reports exploitation of Confluence" sentences were corrected where they stand, and check every behavior clause against that page. Priority moved notable to high; critical was considered and declined (exploitation outside the window, fix four weeks old).
- The Adobe bulletin page prints "Last updated on Oct 16, 2025" at line 272 of the cached extract; the AEM entry's present-tense clauses now carry it.
- Declined iteration-1 findings stay declined (remediation.iter1.txt): the Zimbra README date label, the Ping advisory URL as a source, CODESYS priority and epss.
