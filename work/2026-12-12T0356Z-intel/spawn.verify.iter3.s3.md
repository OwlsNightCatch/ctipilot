# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md
  - entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields summary, evidence, body)
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md (update, fields body, affected_products, cves, sources, evidence, summary, immediate_action, actions)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:14:25Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 15 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 84 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 23 source date(s) match the publication date their page marks; 16 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter2*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 5. F9 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: (low confidence) The summary, immediate_action and actions[0] were corrected to 'since revision 2, Visual Studio updates', but this body sentence still carries 'lists only' while the Exposure paragraph reports MSRC revision 2 of 2026-12-11… | applied: the Tenable sentence now reads "noted on 2026-12-10, before revision 2".
- 6. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: (pre-existing) The MSRC page (read via msrc cve, fresh) describes the bypass ('could bypass application access restrictions ... provide access to protected functionality') and says nothing about logs, responses or unauthenticated sessions;… | applied: the MSRC citation on the log hunt dropped, the clause says it turns the bypass mechanism into a hunt.
- 12. F11 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: Service status that can change is written undated ('the service stays suspended'); the bulletin's 2026-12-11 18:25 UTC update says 'HCP Terraform services continue to be suspended'. Write 'as of 2026-12-11' so a reader after restoration is… | applied: status dated "as of 2026-12-11" in the summary and Exposure.
- 17. F3 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: (low confidence) The GHSA page says 'By sending an HTTP request to the dev server, a arbitrary code execution was possible' and shows an unauthenticated-looking GET in its PoC, but never uses 'unauthenticated'; that word is on the EUVD rec… | applied: EUVD cite added on the "unauthenticated" clause.

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`.
- The Magnolia entry now cites the 6.4.12 release notes and known-issues pages (read fresh this fire, both updated 2026-12-07) and labels the 6.4.11 release notes with the printed update date 2026-10-29 (its JSON-LD dateModified is 2026-12-02).
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday.
- The NetScaler entry carries the Console bulletin CTX697402 (Critical, published 2026-12-10, CVE-2026-141122 and CVE-2026-141123, fixed in NetScaler Console 14.1-74.36).
