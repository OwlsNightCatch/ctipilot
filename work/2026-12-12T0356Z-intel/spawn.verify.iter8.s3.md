# Brief verify.iter8.s3: cold-reader verification, iteration 8, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 8, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter8.s3.yaml. Write verification.iter8.s3.claims.yaml, verification.iter8.s3.findings.yaml and verification.iter8.s3.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter8.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md
  - entries/2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template.md
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter8.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update, fields summary, immediate_action, actions, body)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T06:05:22Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 20 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter7*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter7.txt (check each fix first).

## Deltas

Iteration 7 findings on this brief's entries, numbered as in remediation.iter7.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F11 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template: affected_products names 'Magnolia DX Core' and this run registered product:magnolia-dx-core (entities/registry.yaml, first_seen 2026-12-12), but no entry carries the key (coverage_lookup entity shows the registry row and no ENTRY line). Sa… | applied: Magnolia entities now carry product:magnolia-dx-core.
- 7. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: (low confidence) The clause ends on the Novinky citation, which carries the CVE id, the 8 December announcement and fix, and NÚKIB's exploited-in-attacks statement, but no standalone 'IIS' or 'ASP.NET': it says only 'Bezpečnostní chyba naz… | applied: Czech Detection and summary no longer label the flaw: "NemesIIS, CVE-2026-142748" and "the exploited Microsoft flaw NemesIIS".
- 8. F11 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: The sentence ends on the dangling 'services were' before its citation (the DIA page says 'nedostupnosti podkladových služeb'); it reads as a truncated clause. Rewrite as '... because the ministry's underlying services were unavailable'. | applied: Czech DIA clause completed: "because the ministry's underlying services were unavailable".

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia and NetScaler entries cite the CISA KEV catalogue feed for "not in KEV" (catalogue release 2026-12-11). Magnolia's priority stays notable on purpose. The IIS entry names no Visual Studio fixed build on purpose (the gate refuses the MSRC record API as a citation; an earlier pass accepted the decline).
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday. The Czech entry's Detection sentence carries no date for the same reason.
- Iteration 7 fixes to check first: run-record NetScaler reopen note and NemesIIS six-finding count; Magnolia and Apache entities; NetScaler Detection line; Apache .htaccess and ASLR wording; Czech flaw label and DIA clause; NemesIIS record summary (second shutdown announced 2026-12-11).
