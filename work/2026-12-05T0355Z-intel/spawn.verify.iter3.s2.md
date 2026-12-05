# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-05T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-05T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-05T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-05T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-05T0355Z-intel --diff --out work/2026-12-05T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev.md (update, fields title, headline, summary, tags, cves, sources, evidence, sourcing_note, body)
  - entries/2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce.md (update, fields title, headline, summary, tags, cves, sources, evidence, sourcing_note, body, priority, actions, verification)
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

- 1. F4 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce: Rapid7 ETR post https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ says "CVE-2026-90436 is now being actively exploited in the wild… | applied: Rapid7's ETR post read fresh (cached body): MDR detected exploitation against Confluence Data Center on 2026-11-13. Added as a primary source and evidence quote; summary, body, sourcing_note and headline rewritten; the two older sections t…
- 2. F4 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce: Same defect as the summary: https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ reports Rapid7 MDR detecting exploitation against Atl… | applied: Confluence sourcing_note now names Rapid7 MDR as the only source for the observed Confluence intrusion and the module's date, and keeps the KEV clause.
- 3. F8 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce: The disclaimer is now wrong and the entry misses the primary exploitation report: https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/… | applied: Detection now carries the observed behavior (unauthenticated requests answered HTTP 500, Bash and curl children of the Java process, credential and data-store access, Crowd, AS-REP attempt, legacy-authentication sign-in) and the takeaway d…
- 4. F16 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce: Once the Confluence exploitation in https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/ is recorded, the entry is a pre-authenticatio… | applied: Priority set to high, not critical: the observed exploitation is dated 2026-11-13, outside this window, the fix is four weeks old, and unsure means high. The action line now cites the Rapid7 intrusion.
- 5. F9 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce: (low confidence) The wrap-up lists pull request #22153 as a new module, while Rapid7's ETR post (https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-… | applied: Section says the post dates the module to 2026-11-17 (pull request 22153) and that the 2026-12-04 wrap-up lists the same pull request; the summary says the same.

## Notes from the main agent

- The Confluence entry changed substantially in iteration 2: Rapid7's ETR post (https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/, published 2026-11-16, modified 2026-11-19) is a new primary source reporting MDR-observed exploitation against Confluence on 2026-11-13. Read the whole entry, including the two older sections whose "no source reports exploitation of Confluence" sentences were corrected where they stand, and check every behavior clause against that page. Priority moved notable to high; critical was considered and declined (exploitation outside the window, fix four weeks old).
- The Adobe bulletin page prints "Last updated on Oct 16, 2025" at line 272 of the cached extract; the AEM entry's present-tense clauses now carry it.
- Declined iteration-1 findings stay declined (remediation.iter1.txt): the Zimbra README date label, the Ping advisory URL as a source, CODESYS priority and epss.
