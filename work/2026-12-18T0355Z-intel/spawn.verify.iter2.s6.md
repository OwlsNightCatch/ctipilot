# Brief verify.iter2.s6: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter2.s6.yaml. Write verification.iter2.s6.claims.yaml, verification.iter2.s6.findings.yaml and verification.iter2.s6.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter2.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter2.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, entities, sources)
  - entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md (update internal, fields cves, evidence, sources, sourcing_note, tags, verification)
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

- 24. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Vendor-telemetry volume and country shares (and the same 26 million in the record summary) do not change a defender decision and ESET itself notes "Many of the 26 million attempts that we blocked over the week were directed at the same sys… | applied: NemesIIS: 26M count and country shares dropped from the section and the record summary.
- 26. F3 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: The EUVD page prints 'Published Sep 23, 2026, 5:20:20 PM, updated Dec 17, 2026, 4:56:28 AM' and 'Exploited since Nov 23, 2026'. An exploited marker for 23 November cannot be in the 23 September publication, so the clause states the record'… | applied: FileMaker: "ENISA's record, updated 2026-12-17" in summary, body and sourcing_note (EUVD page: updated Dec 17, 2026).
- 27. F3 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: The cited KEV row says 'contains an authorization bypass vulnerability that could allow a request containing an extended privilege header to bypass the disabled Custom Web Publishing with XML setting'. The clause drops 'could allow' into a… | applied: FileMaker Exposure keeps CISA's hedge ("could allow a request containing an extended privilege header...").
- 46. F12 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access: (low confidence) This fire added CISA's KEV listing as a corroborating source (dateAdded 2026-12-17; shortDescription: 'An unauthenticated remote attacker could exploit this vulnerability'), the cves[] status now carries cisa-kev, yet veri… | applied: Drupal: sourcing_note names CISA's KEV listing as corroboration; verification multi-source.

## Notes from the main agent

Iteration 1 left 51 numbered findings; remediation.iter1.txt records one decision each (50 applied, #11 declined: `probe.failed` is generated by run_record.py fill as the failed plus stale-feed sources, so calif-codex belongs there). Check every applied fix against the cited passage first. Entries touched by a fix text that a class sweep finds on a sibling surface (headline, summary, immediate_action, actions[], sourcing_note, record summary and section, run-record notes) count as the same defect.
