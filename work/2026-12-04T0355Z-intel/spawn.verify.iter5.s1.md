# Brief verify.iter5.s1: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-04T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-04T0355Z-intel/scope.iter5.s1.yaml. Write verification.iter5.s1.claims.yaml, verification.iter5.s1.findings.yaml and verification.iter5.s1.notes.yaml under work/2026-12-04T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-04T0355Z-intel iter5.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-04T0355Z-intel --diff --out work/2026-12-04T0355Z-intel/verify.iter5.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-05/vaud-m365-device-code-phishing-campaign-romandie.md (update, fields actions, body, evidence, sources, sourcing_note, summary, techniques, title)
- Run record: runs/2026-12-04/2026-12-04T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-04T0355Z-intel --pre-verify at 2026-12-04T05:13:07Z):
  - PASS quote-literal: 2 quote(s) not machine-checkable, no direct transport read the page (e.g. https://security-advisory.acronis.com/advisories/SEC-12645), so the verifier checks these by hand
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 24 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 3 source date(s) match the publication date their page marks; 7 page(s) mark none; 4 not in the cache
  - summary: 69 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-04T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-04T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-04T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F11 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: Rapid7's chain-PoC term is used without explanation and, read cold, contradicts the body's own 'run a command as the zimbra user, not root' and the CVE-2026-93643 page's 'The demonstrated direct boundary is remote command execution as zimb… | applied: Zimbra: the two operators are glossed from the CVE-2026-93643 page's own sentence (root step is a separate local vulnerability documented only in chain write-ups)
- 4. F11 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: The Detection paragraph and the CVE-2026-93646 page describe planting a previously absent libpthread.so.0 beside the x2t converter so that the $ORIGIN library search path loads it (a loader hijack, T1574.006 resolves in attack_data as Dyna… | applied: Zimbra: T1574.006 added to techniques (a library planted beside the converter is loaded through its search path; the body describes it in plain language)

## Notes from the main agent

- Acronis SEC-12645 (https://security-advisory.acronis.com/advisories/SEC-12645) is a JavaScript single-page app: the cached `.extract.txt` is an empty shell and the rendered text is in the jina copy `work/2026-12-04T0355Z-intel/quote-bodies/28e08a7ff1d3c51d.jina.txt` (grep it with `fetch_source.py --run 2026-12-04T0355Z-intel --grep '<regex>' cached <URL>`). The page prints no CVE id and no issue date: the id comes from the Acronis atom feed title ("[HIGH] CVE-2026-87887 ...", entry updated 2026-12-03) and the EUVD record EUVD-2026-143373, and the page's update links print "published December 3, 2026".
- The CISA alert 2026-12-03 has no cached body (WebFetch read by S1); the KEV record itself reads through `fetch_source.py cisa-kev CVE-2026-87887`.
- MSRC CVE-2026-139934 is cached as the structured extract of the Security Update Guide API (the page is JavaScript-rendered).
- Mitel MISA-2026-0015 carries no date metadata; the page prints "First Issue Date: 2026-12-02, Last Updated: 2026-12-02, Revision: 1.0". CERT-FR AVI-1668 prints "03 décembre 2026" as its first-version date.
- The updated TeamCity entry: JetBrains' "not aware of any active exploitation" sentence is still on the advisory as read 2026-12-04, watchTowr's page is dated 2026-12-04.
- Zimbra OnlyOffice entry: the Rapid7 tracker page for CVE-2026-93643 prints "publication_date 2026-09-25" (dated so in sources[]); the CVE-2026-93646 page and the tracker root print no date and are dated 2026-12-02 by the commit-history page (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/commits/main, "Commits on Dec 2, 2026"), which is cited. Zimbra's ZCS 10.1.21 release notes print "Release Date: Sept 24, 2026".
- The TeamCity record's priority was raised to high and its fields now include priority; the Mitel and Acronis as-of clauses cite the pages as read on 2026-12-04 and keep the page's own publication date in the citation label.
- Iteration 4 fixes: the TeamCity source's publisher name (the page byline is Daniel Gallo, raw HTML `div.author-post`), the Zimbra root-step gloss (CVE-2026-93643 page: "transition from that service account to root is a separate local vulnerability and is documented only in applicable chain writeups"), T1574.006 added, and the NFS2ROOT correction's as-of date.
