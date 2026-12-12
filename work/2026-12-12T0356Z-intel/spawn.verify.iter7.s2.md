# Brief verify.iter7.s2: cold-reader verification, iteration 7, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 7, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter7.s2.yaml. Write verification.iter7.s2.claims.yaml, verification.iter7.s2.findings.yaml and verification.iter7.s2.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter7.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race.md
  - entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md
  - entries/2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith.md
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

- 4. F11 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center: JSWSERVER-27106 and 27107 print Created 12/Nov/2026 and Resolved 17/Nov/2026, and the CCB's vendor source is Atlassian's 17 November bulletin, so the parenthetical placed beside 'fixes in 10.3.27 and 11.3.13' can read as the fix date. The… | applied: Jira summary: "Atlassian's tickets were opened 2026-11-12 and resolved 2026-11-17".
- 6. F3 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race: The first clause of the Exposure line rests on the Striga citation that ends the sentence, but the Striga page never mentions CVE-2026-130807 or its affected range: its only Affected line reads "2.4.17 through 2.4.71 with HTTP/2 and any co… | applied: Apache Exposure split: the mod_ssl range and HTTP/2 condition cite the Apache advisory, the host-name list cites Striga.
- 7. F3 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race: (low confidence) The colon list reads as four .htaccess rules, but Striga says only "The first two are also valid in `.htaccess`" (Require host; Allow from and Deny from with a host name), while HostnameLookups On and UseCanonicalName DNS… | applied: Apache Exposure says which two directives are also valid in .htaccess (Require host; Allow from and Deny from).

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia and NetScaler entries cite the CISA KEV catalogue feed for "not in KEV" (catalogue release 2026-12-11). Magnolia's priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field. The IIS entry names no Visual Studio fixed build on purpose (the gate refuses the MSRC record API as a citation; an earlier pass accepted the decline).
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday. The Czech entry's Detection sentence carries no date for the same reason.
- Iteration 6 fixes to check first: NetScaler first-wave wording (actions[0] and takeaway), entities and the Exposure precondition wording; Jira ticket dates; God Mode diplomatic/service passports cite; Apache Exposure split and .htaccess wording; Booba update paragraph citations (Proven Data, The Record, Nau.ch); Czech takeaway.
