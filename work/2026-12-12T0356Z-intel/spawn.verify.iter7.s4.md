# Brief verify.iter7.s4: cold-reader verification, iteration 7, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 7, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter7.s4.yaml. Write verification.iter7.s4.claims.yaml, verification.iter7.s4.findings.yaml and verification.iter7.s4.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter7.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md
  - entries/2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter7.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, cves, entities, evidence, sources, sourcing_note, techniques, immediate_action)
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields summary, evidence, body)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:56:16Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 20 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter6*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter6.txt (check each fix first).

## Deltas

Iteration 6 findings on this brief's entries, numbered as in remediation.iter6.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 5. F3 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries: (low confidence) The Exposure sentence ends on the Eaton Works citation, but that page carries no 'service passports' and no Swiss federal, cantonal or communal officials (it shows a US State Department 'Diplomatic/Consular application' in… | applied: God Mode Exposure: the diplomatic or service passports clause is cited to 20 Minuten, Eaton Works keeps the country-system list.

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia and NetScaler entries cite the CISA KEV catalogue feed for "not in KEV" (catalogue release 2026-12-11). Magnolia's priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field. The IIS entry names no Visual Studio fixed build on purpose (the gate refuses the MSRC record API as a citation; an earlier pass accepted the decline).
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday. The Czech entry's Detection sentence carries no date for the same reason.
- Iteration 6 fixes to check first: NetScaler first-wave wording (actions[0] and takeaway), entities and the Exposure precondition wording; Jira ticket dates; God Mode diplomatic/service passports cite; Apache Exposure split and .htaccess wording; Booba update paragraph citations (Proven Data, The Record, Nau.ch); Czech takeaway.
