# Brief verify.iter6.s3: cold-reader verification, iteration 6, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 6, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter6.s3.yaml. Write verification.iter6.s3.claims.yaml, verification.iter6.s3.findings.yaml and verification.iter6.s3.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter6.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter6.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now.md (update, fields actions, body, entities, evidence, headline, immediate_action, priority, sectors, sources, sourcing_note, summary, tags, techniques, title)
  - entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md (update, fields sources, body)
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (update, fields body, sources, techniques)
  - entries/2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, techniques, title)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T06:06:45Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 18 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 149 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 122 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 22 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F18 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now: actions[1] is assembled from two lines the body already carries. The body's Detection line says 'process-creation telemetry for children of the Java CAS process ... egress logs for connections the server does not normally make', and the De… | applied: Apereo actions[1] dropped (restated Detection and the Defender takeaway); actions[0] stays.

## Notes from the main agent

- Iteration 5 fixes (8 findings, 7 applied, #7 Shibboleth immutable-record residual declined): the action-padding class was swept across every entry of the fire: actions[1] dropped on Apereo, Cisco and FortiManager (each restated Detection or the takeaway), the NemesIIS hunting tail dropped; Synology and Shibboleth were dropped in earlier iterations. TeamViewer title now hedges ("could allow"). F5 sourcing_note says "No cited source".
- Exchange OWA (2026-12-07 entry): the fire's record is now a reader-facing update, not an internal kev-tag. A fresh read of the Exchange Team blog (revised 2026-12-07 and 2026-12-08) shows the Mitigation Tool is now run with the CVE parameter set to CVE-2026-145693; the body, actions[0] and a new "Update" section state that, and the CISA catalogue feed is a new corroborating source for the KEV listing (cves[].status cisa-kev). The pre-existing body was written from the 2026-12-06 version of the blog.
- verify_in_this_iteration: the Exchange body paragraph on the Mitigation Tool, actions[0] and the new Update section; the NemesIIS actions[1]; the TeamViewer title; the F5 sourcing_note.
