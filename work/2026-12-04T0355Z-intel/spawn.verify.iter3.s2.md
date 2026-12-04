# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-04T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-04T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-04T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-04T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-04T0355Z-intel --diff --out work/2026-12-04T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, title)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (correction, fields body)
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title, priority)
- Run record: runs/2026-12-04/2026-12-04T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-04T0355Z-intel --pre-verify at 2026-12-04T04:58:07Z):
  - PASS quote-literal: 2 quote(s) not machine-checkable, no direct transport read the page (e.g. https://security-advisory.acronis.com/advisories/SEC-12645), so the verifier checks these by hand
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 24 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 3 source date(s) match the publication date their page marks; 7 page(s) mark none; 4 not in the cache
  - summary: 69 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-04T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-04T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-04T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 6. F11 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858: The record summary states two things the 2026-12-04T04:26:50Z section does not: "no account" (the section mentions only the guessed agent ID) and the priority and action change, which narrates the entry's own metadata. The iteration-1 fix… | applied: TeamCity: record summary trimmed to the exploitation observation, the agent-ID prerequisite and the JetBrains contrast
- 10. F3 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: The Equinor page's metadata prints date_published 2026-11-17 (JSON-LD datePublished) and date_modified 2026-11-20, and the page body opens 'Original news item, 17 November 2026, 18.55 CET'. The label and sources[].date carry the revision d… | applied: APIM: Equinor citation and sources[].date relabelled 2026-11-17, the page's publication date
- 11. F13 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: (low confidence) The sentence compares the Microsoft record with what NSM reported, but cites only the Microsoft page. NSM's page (https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management) never says 'Classic' and gives… | applied: APIM: update section gives each basis its source (NSM for the exposure, SecurityWeek for the 2026-11-19 closure)
- 12. F9 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: Supersession (check 10h): the new state says Microsoft tells only customers with exposed Classic instances to rotate ('For exposed instances, rotate credentials and secrets stored in APIM'; 'Azure API Management v2 and Consumption tiers ar… | applied: APIM: takeaway scoped to Classic instances beside NSM's blanket advice, with the Microsoft citation; one sentence cut from Detection for the word bound

## Notes from the main agent

- Acronis SEC-12645 (https://security-advisory.acronis.com/advisories/SEC-12645) is a JavaScript single-page app: the cached `.extract.txt` is an empty shell and the rendered text is in the jina copy `work/2026-12-04T0355Z-intel/quote-bodies/28e08a7ff1d3c51d.jina.txt` (grep it with `fetch_source.py --run 2026-12-04T0355Z-intel --grep '<regex>' cached <URL>`). The page prints no CVE id and no issue date: the id comes from the Acronis atom feed title ("[HIGH] CVE-2026-87887 ...", entry updated 2026-12-03) and the EUVD record EUVD-2026-143373, and the page's update links print "published December 3, 2026".
- The CISA alert 2026-12-03 has no cached body (WebFetch read by S1); the KEV record itself reads through `fetch_source.py cisa-kev CVE-2026-87887`.
- MSRC CVE-2026-139934 is cached as the structured extract of the Security Update Guide API (the page is JavaScript-rendered).
- Mitel MISA-2026-0015 carries no date metadata; the page prints "First Issue Date: 2026-12-02, Last Updated: 2026-12-02, Revision: 1.0". CERT-FR AVI-1668 prints "03 décembre 2026" as its first-version date.
- The updated TeamCity entry: JetBrains' "not aware of any active exploitation" sentence is still on the advisory as read 2026-12-04, watchTowr's page is dated 2026-12-04.
- Zimbra OnlyOffice entry: the Rapid7 tracker page for CVE-2026-93643 prints "publication_date 2026-09-25" (dated so in sources[]); the CVE-2026-93646 page and the tracker root print no date and are dated 2026-12-02 by the commit-history page (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/commits/main, "Commits on Dec 2, 2026"), which is cited. Zimbra's ZCS 10.1.21 release notes print "Release Date: Sept 24, 2026".
- The TeamCity record's priority was raised to high and its fields now include priority; the Mitel and Acronis as-of clauses cite the pages as read on 2026-12-04 and keep the page's own publication date in the citation label.
- Iteration 2 fixes: Zimbra wording on the CVE record, Zimbra's release notes and "normally"; APIM Equinor label 2026-11-17 and the Classic-scoped takeaway; Mitel as-of titles and the scope of the takeaway and action. verify_in_this_iteration: the APIM update section's new sentence (NSM for the exposure, SecurityWeek for the closure the day after the 2026-11-18 identification) and the Zimbra takeaway's new sentence (tokens without expiry, verification step).
