# Brief verify.iter6: cold-reader verification, iteration 6, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-04T0355Z-intel
- Iteration: 6, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-04T0355Z-intel/scope.iter6.yaml. Write verification.iter6.claims.yaml, verification.iter6.findings.yaml and verification.iter6.notes.yaml under work/2026-12-04T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-04T0355Z-intel iter6` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve.md
  - entries/2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory.md
- Run record: runs/2026-12-04/2026-12-04T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
- Gate result (check_run.py 2026-12-04T0355Z-intel --pre-verify at 2026-12-04T05:19:54Z):
  - PASS quote-literal: 2 quote(s) not machine-checkable, no direct transport read the page (e.g. https://security-advisory.acronis.com/advisories/SEC-12645), so the verifier checks these by hand
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 24 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 3 source date(s) match the publication date their page marks; 7 page(s) mark none; 4 not in the cache
  - summary: 69 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-04T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-04T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-04T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F8 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: Detection presents the planted libpthread.so.0 as the artefact to find but drops what the already cited pages say about it. The CVE-2026-93646 page: "They remove the planted library and temporary command-output files. ... the generated tas… | applied: Zimbra: Detection says Rapid7's command PoCs remove the planted library afterwards, so an absent file proves nothing, and the generated conversion cache remains until OnlyOffice's normal expiry (cited to the CVE-2026-93643 page); the redun…
- 2. F3 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: The only citation ending this clause is the MSRC record, read fresh this iteration: it carries the Microsoft half ("For exposed instances, rotate credentials and secrets stored in APIM"; "Azure API Management v2 and Consumption tiers are n… | applied: APIM: the takeaway cites NSM after the NSM clause ("exposed", the entry's wording above) and Microsoft after the Microsoft clause; the Norwegian contact-NSM clause was cut for the word bound

## Notes from the main agent

- Acronis SEC-12645 (https://security-advisory.acronis.com/advisories/SEC-12645) is a JavaScript single-page app: the cached `.extract.txt` is an empty shell and the rendered text is in the jina copy `work/2026-12-04T0355Z-intel/quote-bodies/28e08a7ff1d3c51d.jina.txt` (grep it with `fetch_source.py --run 2026-12-04T0355Z-intel --grep '<regex>' cached <URL>`). The page prints no CVE id and no issue date: the id comes from the Acronis atom feed title ("[HIGH] CVE-2026-87887 ...", entry updated 2026-12-03) and the EUVD record EUVD-2026-143373, and the page's update links print "published December 3, 2026".
- The CISA alert 2026-12-03 has no cached body (WebFetch read by S1); the KEV record itself reads through `fetch_source.py cisa-kev CVE-2026-87887`.
- MSRC CVE-2026-139934 is cached as the structured extract of the Security Update Guide API (the page is JavaScript-rendered).
- Mitel MISA-2026-0015 carries no date metadata; the page prints "First Issue Date: 2026-12-02, Last Updated: 2026-12-02, Revision: 1.0". CERT-FR AVI-1668 prints "03 décembre 2026" as its first-version date.
- The updated TeamCity entry: JetBrains' "not aware of any active exploitation" sentence is still on the advisory as read 2026-12-04, watchTowr's page is dated 2026-12-04.
- Zimbra OnlyOffice entry: the Rapid7 tracker page for CVE-2026-93643 prints "publication_date 2026-09-25" (dated so in sources[]); the CVE-2026-93646 page and the tracker root print no date and are dated 2026-12-02 by the commit-history page (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/commits/main, "Commits on Dec 2, 2026"), which is cited. Zimbra's ZCS 10.1.21 release notes print "Release Date: Sept 24, 2026".
- The TeamCity record's priority was raised to high and its fields now include priority; the Mitel and Acronis as-of clauses cite the pages as read on 2026-12-04 and keep the page's own publication date in the citation label.
