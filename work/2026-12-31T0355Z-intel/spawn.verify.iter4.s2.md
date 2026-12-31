# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees.md
  - entries/2026-12-31/cve-2026-162357-and-two-9-6-flaws-ubiquiti-unifi-os.md
  - entries/2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch.md
  - entries/2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md (update, fields actions, body, cves, headline, sources, summary, tags, title)
  - entries/2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function.md (update, fields actions, body, cves, headline, priority, sources, summary, tags, techniques)
  - entries/2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module.md (update, fields body, classification, headline, sources, sourcing_note, summary, title, verification)
  - entries/2026-12-29/cve-2026-149118-apache-activemq-classic-websocket.md (update, fields actions, body, classification, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, techniques, verification)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T06:16:47Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 161 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 186 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 4. F11 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket: The record summary states less than its section, which since the last fix also gives Lupovis's advice (change the console login, keep /admin and /api/jolokia/ off the internet, remove unused WS and WSS connectors, search activemq.log for v… | applied: record summary names Lupovis's advice | now: "…and CVE-2026-154292, in the same releases. Lupovis advises changing the console login, keeping /admin and /api/jolokia/ off the internet, removing unused WS and WSS connectors and searching for vm:// connectors."
- 9. F11 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch: Both evidence quotes are untranslated Dutch in `quote`, which the entry page renders to readers; English throughout applies, with originals only in `evidence[].original`. Fix: put an English translation ending '(translated from Dutch)' in… | applied: English translation in quote, Dutch moved to original | now: (no claim row held the quoted text: check the file)
- 12. F18 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function: The action leaves out the stop-first step and so removes processes only after deleting files. The page: 'ask the host to stop its process in /tmp before you delete anything' and 'a PHP process running from /tmp ... that restores a deleted… | applied: stop-first step for processes running from /tmp added, no file names | now: "…file from both .user.ini files, wait 5 minutes, have the host stop attacker processes running from /tmp (they restore deleted files), delete all attacker files across the account together, remove cron jobs and administr…"
- 18. F3 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped: The next citation in the labelled line is the Zabbix 7.4 "What's new" page, so it vouches for the two sentences before it (claims b1c05128e7 and 3f704bf707, which the ledger binds to it). That page carries no 7.0.19-7.0.33, 7.4.3-7.4.17 or… | applied: cited the ticket after the autoregistration sentence | now: (no claim row held the quoted text: check the file)
- 20. F8 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: (Entry is named in this shard's brief but sits in s6's scope file.) This fire's headline drops the condition that decides who is exposed: the previous one read "with full PAM conversations on", and the VulnCheck title is "Authentication By… | applied: headline restores the full-PAM-conversations condition | now: "Webmin: root login bypass with full PAM conversations on now listed as exploited; upgrade to 2.690"
- 21. F11 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped: The sentence has lost a connective and reads as two list items. ZBX-28543 says the reply "contains the active checks of the host, with the values of secret macros, such as database passwords, in clear text". Fix: "receives that host's acti… | applied: restored the connective | now: "An attacker who can reach the trapper port 10051 and knows a host name connects unencrypted and receives that host's active checks with its secret macro values, such as database passwords, in clear text ("
- 25. F8 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function: The action puts process removal after file deletion and drops the one condition the cited cleanup sets before it. https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/ step 5 (before step 6, delete) reads "If you found `baby.php`… | applied: same edit as 12 | now: "…file from both .user.ini files, wait 5 minutes, have the host stop attacker processes running from /tmp (they restore deleted files), delete all attacker files across the account together, remove cron jobs and administr…"

## Notes from the main agent

None.
