# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race.md
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, cves, entities, evidence, sources, sourcing_note, techniques, immediate_action)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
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

- 7. F4 runs/2026-12-12/2026-12-12T0356Z-intel: (low confidence) The earlier clause ('the only interim measure Microsoft names is an Azure Front Door WAF rule for applications already behind it') matched its cited MSRC customer-guidance blog, which still reads 'Use Azure Front Door as a… | applied: notes now say the earlier clause is superseded by Microsoft's 2026-12-11 post.
- 13. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Hudson Rock's text is 'The reviewed second-server material does not independently establish ARTEX attribution, a particular AI model, or autonomous operation.' The entry drops 'independently', turns 'a particular AI model' into 'an AI mode… | applied: Hudson Rock's qualifiers restored in the section (second-server material, independently, a particular AI model).
- 18. F9 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) The immediate_action still dates the exploitation 'a day after' the 2026-12-08 fix, while the main analysis now says Huntress observed the first exploitation on 2026-12-08 (Huntress update #7: 'since the first exploitation… | applied: immediate action now "within a day of" the fix, fields extended in the fire's record.
- 20. F13 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: (low confidence) No cited page says the fire-service app or any emergency-service tool depends on the ministry's registers: POŽÁRY.cz says 'Systémy nezbytné pro operační řízení zůstaly funkční' and that RescueNavigator's operators suspende… | applied: the emergency-service dependency clause dropped from Exposure.
- 21. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: (low confidence) POŽÁRY.cz states 'Systémy nezbytné pro operační řízení zůstaly funkční, stejně jako tísňové linky 150 a 112' in its own voice and attributes only the RescueNavigator point to its operator ('podle provozovatele'); it does n… | applied: attributed to POŽÁRY.cz.

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`.
- The Magnolia entry now cites the 6.4.12 release notes and known-issues pages (read fresh this fire, both updated 2026-12-07) and labels the 6.4.11 release notes with the printed update date 2026-10-29 (its JSON-LD dateModified is 2026-12-02).
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday.
- The NetScaler entry carries the Console bulletin CTX697402 (Critical, published 2026-12-10, CVE-2026-141122 and CVE-2026-141123, fixed in NetScaler Console 14.1-74.36).
