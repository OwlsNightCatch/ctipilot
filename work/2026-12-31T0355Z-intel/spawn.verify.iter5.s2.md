# Brief verify.iter5.s2: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter5.s2.yaml. Write verification.iter5.s2.claims.yaml, verification.iter5.s2.findings.yaml and verification.iter5.s2.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter5.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset.md
  - entries/2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution.md
  - entries/2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more.md
  - entries/2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter5.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass.md (update, fields actions, body, sources, sourcing_note, summary)
  - entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md (update, fields body, classification, cves, evidence, sources, sourcing_note, title)
  - entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md (update, fields actions, body, classification, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, verification)
  - entries/2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline.md (update, fields actions, body, summary)
  - entries/2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function.md (update, fields actions, body, cves, headline, priority, sources, summary, tags, techniques)
  - entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md (update, fields actions, body, classification, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, techniques, verification)
  - entries/2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox.md (update, fields body, headline, priority, sources, sourcing_note, summary, tags, techniques)
  - entries/2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through.md (update, fields actions, body, headline, sources, summary)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T06:27:58Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 163 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 186 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 3. F11 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass: The summary names 13.1 FIPS as exposed and then gives only the non-FIPS builds (the record summary repeats them). The cited SOCRadar table gives 'NetScaler ADC 13.1 FIPS and NDcPP | 13.1-37.296', which the section and actions[0] carry. Fix… | applied: both summaries name the 13.1 FIPS/NDcPP build | now: (no claim row held the quoted text: check the file)
- 5. F8 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped: The entry never says that a working reproducer for this unfixed flaw is published on the cited ticket. https://support.zabbix.com/browse/ZBX-28543: "The attached Dockerfile builds Zabbix server and agent from commit `0f1bb6c73fee63c79e8af5… | applied: says the ticket carries a reproducer, poc-public tag added (ticket re-read) | now: "This is a researcher's report on Zabbix's tracker, published with a reproducer, that Zabbix has not confirmed; the ticket was unresolved as of 31 December 2026, and CERT-Bund marks the flaw unpatched ("
- 9. F8 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more: The entry never says what a compromised iPhone loses, or what to do for a phone that visited an infected site, so a log hit under its Detection line leads nowhere. ReconX: 'Once it is inside, it collects messages, saved passwords, location… | applied: states what the kits take and what to do after a hit (ReconX re-read) | now: "DarkSword (iOS 18.4 to 18.7.2) and Coruna (iOS 13 to 17.2.1) can attack as soon as an infected page opens (" | CHECK: this claim is unchanged since the finding
- 10. F8 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives: A branch without a fix is missing. The cited Red Hat record (re-read fresh 31 December) lists 'Red Hat OpenShift Container Platform 4' and '5', packages openshift/ose-rhel-coreos-8, -9 and -10, with fix_state 'Affected' and no release for… | applied: OpenShift 4 and 5 node images named as affected without a fix, summaries say RHEL (Red Hat record re-read) | now: "Red Hat has released fixed kernels since 2026-12-21 (RHEL 8 4.18.0-553.201.1.el8_10, RHEL 9 5.14.0-741.38.1.el9_9, RHEL 10 6.12.0-264.29.1.el10_3) (" | CHECK: this claim is unchanged since the finding
- 12. F17 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: (low confidence) This fire moved the entry to multi-source on CISA's listing ('based on evidence of active exploitation') and Lupovis' own sensor, but left credibility at 2 ('probably true'), while it raised Trellix to 1 on the same patter… | applied: credibility set to 1, classification added to the record fields | now: "{"classification": {"credibility": 1, "reliability": "A"}, "event_date": "2026-12-24", "priority": "critical", "techniques": ["T1190", "T1136.001", "T1059.007", "T1496"], "verification": "multi-source"}"
- 13. F11 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: The new Detection line describes a registerPrinter4 request 'carrying a JavaScript `convert` function, `java.lang` or `ProcessBuilder`', and Lupovis' ATT&CK table lists 'T1059.007 JavaScript | convert() in the PaperCut script engine'. No i… | applied: added T1059.007 (Lupovis ATT&CK table) | now: "{"classification": {"credibility": 1, "reliability": "A"}, "event_date": "2026-12-24", "priority": "critical", "techniques": ["T1190", "T1136.001", "T1059.007", "T1496"], "verification": "multi-source"}"
- 14. F11 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: The record summary states less than its section, which also asks to 'review every approved card-number script and any unrecognised printers registered since 24 December' after upgrading. Fix: add that clause to the record summary. | applied: record summary adds the post-upgrade review | now: "…that cannot move to 26 use 25.0.15, and Lupovis reports a mining crew using a PaperCut route from 25 December; after upgrading, review approved card-number scripts and unrecognised printers registered since 24 December."
- 15. F11 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: True of Trellix, but after this update CISA lists all three CVEs as exploited, and neither the title nor the summary says so; the card still reads as if the exploited flaw were unknown. Fix, if wanted: end the title with 'CISA lists all th… | applied: title says CISA lists all three as exploited, shortened to the limit | now: (no claim row held the quoted text: check the file)

## Notes from the main agent

None.
