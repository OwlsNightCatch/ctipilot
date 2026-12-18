# Brief verify.iter3.s6: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter3.s6.yaml. Write verification.iter3.s6.claims.yaml, verification.iter3.s6.findings.yaml and verification.iter3.s6.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter3.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api.md
  - entries/2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine.md
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:19:07Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 130 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 100 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 12 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 24. F18 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api: (low confidence) The single action bundles the upgrade with the interim hardening and the compromise check, and the check list repeats the Detection line almost word for word and the hardening repeats the Defender takeaway (F18 b). The v4.… | applied: SonicWall actions[0]: compromise check shortened to the bounded form (advisory's check on appliances whose management interface was reachable from an untrusted network).
- 27. F3 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: (low confidence) The EUVD page prints 'updated Dec 17, 2026, 4:56:28 AM' and, separately, 'Exploited since Nov 23, 2026'; it does not say the 17 December update added the exploited marker (the CVE record's CISA-ADP SSVC entry is dated 2026… | applied: FileMaker body: "a record updated 2026-12-17" (summary and note already used it).

## Notes from the main agent

Iteration 2 left 31 findings (4 truth, 4 editorial); remediation.iter2.txt records one decision each, all applied. Check each applied fix against its cited passage first. Class sweep done by the main agent beyond the findings: "no source ..." quantifiers in the SIG, Ti&m, FileMaker and PingAM entries were bounded to the pages read ("neither outlet", "Inside IT names no", "no cited page").
