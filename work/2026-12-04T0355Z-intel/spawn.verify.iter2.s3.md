# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-04T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-04T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-04T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-04T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-04T0355Z-intel --diff --out work/2026-12-04T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, title)
- Run record: runs/2026-12-04/2026-12-04T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-04T0355Z-intel --pre-verify at 2026-12-04T04:48:09Z):
  - PASS quote-literal: 2 quote(s) not machine-checkable, no direct transport read the page (e.g. https://security-advisory.acronis.com/advisories/SEC-12645), so the verifier checks these by hand
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 24 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 3 source date(s) match the publication date their page marks; 7 page(s) mark none; 4 not in the cache
  - summary: 69 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-04T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-04T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-04T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 14. F10 run-record: (low confidence) The Acquia Cloud Platform incident (status page https://status.acquia.com/incidents/8kf9kzhr6p21, customer-actions page revised 2026-12-03, Risky Bulletin pickup 2026-12-04) has the vendor telling every Drupal customer to… | declined: Acquia Cloud Platform: no Swiss or European customer link is established, PD-11 resolves relevance doubt toward drop; the borderline-drop line keeps the reopen condition (a Swiss Acquia customer)
- 15. F3 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: Microsoft's record conditions rotation on exposure: 'review the Azure Service Health notification ... for exposure criteria ... For exposed instances, rotate credentials and secrets stored in APIM'. Only NSM tells every APIM user 'må rulle… | applied: APIM: headline says NSM tells everyone to rotate and Microsoft tells exposed instances
- 16. F3 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: MSRC page: 'Customers using Azure API Management Classic Developer, Basic, Standard, or Premium should review the Azure Service Health notification ... for exposure criteria and immediate recommended actions. For exposed instances, rotate… | applied: APIM: summary says customers with exposed instances
- 17. F3 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: The update record's summary states an unconditional 'must rotate' for customers; the MSRC page says 'For exposed instances, rotate credentials and secrets stored in APIM' and sends customers to the notification for exposure criteria, and t… | applied: APIM: record summary carries the exposed-instance bound
- 18. F13 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: (low confidence) The entry binds CVE-2026-139934 to the NSM-reported attacks on Equinor and Skagerak Energi, but no cited page states that link. The MSRC record (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934) says o… | applied: APIM: update section says the record does not name NSM or the victims and the link rests on tier scope and the remediation date
- 19. F9 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: (low confidence) The update added cves[].fixed 'platform remediated by Microsoft on 2026-11-19, no update to install' from the MSRC page ('Why is there no downloadable security update? Microsoft remediated the platform issue on November 19… | applied: APIM: update section says Microsoft's record mentions no RuntimeVersion check and describes a platform-side fix
- 22. F11 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: The update record's summary ends on composition narration (what the entry now carries, and a 'shortened action' the section never mentions). The changelog summary should state only what the section states. | applied: APIM: record summary trimmed to what the section states
- 27. F11 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: Title ('no update yet'), headline ('exploited with no update') and summary ('has no security update yet') state a status that can change without an as-of date. The advisory, read 2026-12-04, still prints Revision 1.0, Last Updated 2026-12-… | applied: Mitel: as of 2026-12-04 still revision 1.0, no security update, in summary and body

## Notes from the main agent

- Acronis SEC-12645 (https://security-advisory.acronis.com/advisories/SEC-12645) is a JavaScript single-page app: the cached `.extract.txt` is an empty shell and the rendered text is in the jina copy `work/2026-12-04T0355Z-intel/quote-bodies/28e08a7ff1d3c51d.jina.txt` (grep it with `fetch_source.py --run 2026-12-04T0355Z-intel --grep '<regex>' cached <URL>`). The page prints no CVE id and no issue date: the id comes from the Acronis atom feed title ("[HIGH] CVE-2026-87887 ...", entry updated 2026-12-03) and the EUVD record EUVD-2026-143373, and the page's update links print "published December 3, 2026".
- The CISA alert 2026-12-03 has no cached body (WebFetch read by S1); the KEV record itself reads through `fetch_source.py cisa-kev CVE-2026-87887`.
- MSRC CVE-2026-139934 is cached as the structured extract of the Security Update Guide API (the page is JavaScript-rendered).
- Mitel MISA-2026-0015 carries no date metadata; the page prints "First Issue Date: 2026-12-02, Last Updated: 2026-12-02, Revision: 1.0". CERT-FR AVI-1668 prints "03 décembre 2026" as its first-version date.
- The updated TeamCity entry: JetBrains' "not aware of any active exploitation" sentence is still on the advisory as read 2026-12-04, watchTowr's page is dated 2026-12-04.
- Zimbra OnlyOffice entry: the Rapid7 tracker page for CVE-2026-93643 prints "publication_date 2026-09-25" (dated so in sources[]); the CVE-2026-93646 page and the tracker root print no date and are dated 2026-12-02 by the commit-history page (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/commits/main, "Commits on Dec 2, 2026"), which is cited. Zimbra's ZCS 10.1.21 release notes print "Release Date: Sept 24, 2026".
- The TeamCity record's priority was raised to high and its fields now include priority; the Mitel and Acronis as-of clauses cite the pages as read on 2026-12-04 and keep the page's own publication date in the citation label.
