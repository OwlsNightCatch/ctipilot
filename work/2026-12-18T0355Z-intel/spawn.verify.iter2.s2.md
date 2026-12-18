# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve.md (update, fields actions, body, cves, headline, sources, sourcing_note, summary, tags, techniques)
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md (update, fields body, entities, references, sources)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:07:15Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 125 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 97 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 11 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 21. F3 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: The cited tracker page says "The published CVE record, updated on December 10, lists 10.1.16 through 10.1.21 as affected", and the CVE Program record (cveawg.mitre.org/api/cve/CVE-2026-93643, dateUpdated 2026-12-10) gives version 10.1.16 l… | applied: Zimbra: body, sourcing_note and cves fixed text now say the CVE record, updated 2026-12-10, lists 10.1.16 through 10.1.21 as affected (tracker page passage re-read).
- 22. F3 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: (low confidence) In a fixed field, "the CVE record names 10.1.21" reads as the record naming 10.1.21 as the fix; the CVE record (dateUpdated 2026-12-10) names 10.1.21 only as the upper bound of the affected range (10.1.16 lessThanOrEqual 1… | applied: Zimbra: same rewrite on the cves[CVE-2026-93643].fixed surface and the sourcing_note.
- 23. F8 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: The update adds four root-escalation CVEs with public PoCs and gives no detection for them, though Rapid7's part 4 states one: "Preserve sudo logs, including /var/log/auth.log and its rotations on Ubuntu, together with available process an… | applied: Zimbra update section: Rapid7's sudo-log preservation and historical-log guidance added with citations.
- 28. F3 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: 20 Minutes says 'Selon un communiqué diffusé ce jeudi'. The bluewin/Keystone-ATS page (cached body and raw HTML, grep 'communiqu' = 0) never mentions a communiqué and attributes its sentences to no document. Say that 20 Minutes cites a SIG… | applied: SIG: sourcing_note says only 20 Minutes calls it a communique.
- 29. F3 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: (low confidence) The registry note ties the Keystone-ATS text to a SIG communiqué; only the 20 Minutes page names one ('Selon un communiqué diffusé ce jeudi'), the bluewin/Keystone-ATS page does not. Same gap as the sourcing_note finding;… | applied: SIG: registry incident summary reworded the same way.
- 30. F4 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports: (pre-existing text in a sentence this fire edited) No cited page names Abraxas. Read fresh: Inside IT 2026-12-15 (modified 2026-12-17) says only 'Zuständig dafür sind die jeweiligen Informatikämter und kantonalen Dienstleister ... Das Prod… | applied: Bedag: unsupported "(Abraxas for St. Gallen and Zurich)" dropped.
- 31. F11 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: 'The transfer ground' is composition rationale in reader-facing prose. State the lesson directly ('The follow-on risk is impersonation of SIG: ...'). | applied: SIG: "The transfer ground is" replaced by "The follow-on risk is".

## Notes from the main agent

Iteration 1 left 51 numbered findings; remediation.iter1.txt records one decision each (50 applied, #11 declined: `probe.failed` is generated by run_record.py fill as the failed plus stale-feed sources, so calif-codex belongs there). Check every applied fix against the cited passage first. Entries touched by a fix text that a class sweep finds on a sibling surface (headline, summary, immediate_action, actions[], sourcing_note, record summary and section, run-record notes) count as the same defect.
