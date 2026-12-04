# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-04T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-04T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-04T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-04T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-04T0355Z-intel --diff --out work/2026-12-04T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-05/vaud-m365-device-code-phishing-campaign-romandie.md (update, fields actions, body, evidence, sources, sourcing_note, summary, techniques, title)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (correction, fields body)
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
- 20. F3 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: (low confidence) Acronis: 'Exploitation of this vulnerability has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments.' It does not say the Plesk extension is exploited, and the… | applied: Acronis: title and headline name the cPanel & WHM plugin as exploited and the Plesk extension as also affected
- 21. F11 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: A status that can change (Acronis: 'If you are on version 1.9.4: we are currently preparing a fixed build') appears in the summary, cves[].fixed and the Fixes paragraph with no 'as of 2026-12-03' (the date the advisory was read is the only… | applied: Acronis: as of 2026-12-04 on the 1.9.4 no-fixed-build statement in summary, cves[].fixed and body
- 23. F3 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: The paragraph is dated 'as read on 2026-12-03', but the RHEL 6 'not affected' clause comes from the 2026-12-04 re-read (the Correction section says 'now lists', the record summary says 're-read on 2026-12-04, lists RHEL 6 as not affected,… | applied: NFS2ROOT: the paragraph names the 2026-12-04 re-read of Red Hat's record
- 24. F3 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie: (low confidence) 'redeems it' has the code as its antecedent. Huntress says the victim's approval hands tokens over and 'The threat actor immediately redeemed that token, targeting the device registration service' (and 'handing access and… | applied: Vaud: body says the operator redeems the resulting token
- 25. F13 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie: (low confidence) The sentence chains the Vaud campaign's lure to Huntress's registered-device step with 'operators'. Huntress describes a separate November campaign (305 organisations, Adobe-protected NDA lure, sign-ins mostly from US and… | applied: Vaud: summary attributes the registered-device step to Huntress's separate campaign
- 26. F11 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie: The last sentence of the update record's summary narrates the edit (the entry, 'a second action' is the actions[] field) instead of stating the finding; the section states no such thing (check 10d, 18). Fix: end the summary after the Prima… | applied: Vaud: record summary states the finding, not the edit

## Notes from the main agent

- Acronis SEC-12645 (https://security-advisory.acronis.com/advisories/SEC-12645) is a JavaScript single-page app: the cached `.extract.txt` is an empty shell and the rendered text is in the jina copy `work/2026-12-04T0355Z-intel/quote-bodies/28e08a7ff1d3c51d.jina.txt` (grep it with `fetch_source.py --run 2026-12-04T0355Z-intel --grep '<regex>' cached <URL>`). The page prints no CVE id and no issue date: the id comes from the Acronis atom feed title ("[HIGH] CVE-2026-87887 ...", entry updated 2026-12-03) and the EUVD record EUVD-2026-143373, and the page's update links print "published December 3, 2026".
- The CISA alert 2026-12-03 has no cached body (WebFetch read by S1); the KEV record itself reads through `fetch_source.py cisa-kev CVE-2026-87887`.
- MSRC CVE-2026-139934 is cached as the structured extract of the Security Update Guide API (the page is JavaScript-rendered).
- Mitel MISA-2026-0015 carries no date metadata; the page prints "First Issue Date: 2026-12-02, Last Updated: 2026-12-02, Revision: 1.0". CERT-FR AVI-1668 prints "03 décembre 2026" as its first-version date.
- The updated TeamCity entry: JetBrains' "not aware of any active exploitation" sentence is still on the advisory as read 2026-12-04, watchTowr's page is dated 2026-12-04.
- Zimbra OnlyOffice entry: the Rapid7 tracker page for CVE-2026-93643 prints "publication_date 2026-09-25" (dated so in sources[]); the CVE-2026-93646 page and the tracker root print no date and are dated 2026-12-02 by the commit-history page (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/commits/main, "Commits on Dec 2, 2026"), which is cited. Zimbra's ZCS 10.1.21 release notes print "Release Date: Sept 24, 2026".
- The TeamCity record's priority was raised to high and its fields now include priority; the Mitel and Acronis as-of clauses cite the pages as read on 2026-12-04 and keep the page's own publication date in the citation label.
