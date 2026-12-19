# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-19T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-19T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-19T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-19T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-19T0355Z-intel --diff --out work/2026-12-19T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, sources)
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, evidence, headline, immediate_action, sourcing_note, summary)
  - entries/2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api.md (update, fields body, evidence, sources, sourcing_note, summary)
- Run record: runs/2026-12-19/2026-12-19T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-19T0355Z-intel --pre-verify at 2026-12-19T05:32:13Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 51 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 50 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 6 page(s) mark none; 6 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-19T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-19T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 11. F14 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) ReversingLabs gives the advice without that scope: 'Security teams should inspect their Temporary ASP.NET Files directories for suspicious App_Web assemblies compiled since December 8'. 'For hosts exposed before patching'… | applied: "For hosts exposed before patching" dropped, ReversingLabs' advice stated without the narrowing

## Notes from the main agent

- Acronis advisory pages are client-rendered: `.extract.txt` is a JS shell, the readable copies are `quote-bodies/*.jina.txt`. The 2026-12-17 section now follows Help Net Security's 2026-12-16 read (1.9.3.1036, one high, five medium) and points to the 2026-12-19 update for the revised build 1.9.3.1039; the 2026-12-17 record summary is append-only and says 1.9.3.1036.
- 1Password: root-cause report is `b37218f7dddbfc57.extract.txt`, technical analysis `1d46e6945cb86e74.extract.txt`, the 2026-11-25 update post `2da10ebf7215a41b.extract.txt`. Check that each clause's citation is the page that states it (verifier statement: root-cause; SSO or emailed-code half, SCIM Bridge and Hosted Provisioning, notified by 2026-12-01: update post; CrowdStrike ongoing: root-cause).
