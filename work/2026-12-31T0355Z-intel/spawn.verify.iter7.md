# Brief verify.iter7: cold-reader verification, iteration 7, role fix-check

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 7, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-31T0355Z-intel/scope.iter7.yaml. Write verification.iter7.claims.yaml, verification.iter7.findings.yaml and verification.iter7.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter7` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset.md
  - entries/2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first.md
  - entries/2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped.md
  - entries/2026-12-29/cve-2026-149118-apache-activemq-classic-websocket.md
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 6.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T06:46:00Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 165 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 187 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter6*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter6.txt (check each fix first).

## Deltas

Iteration 6 findings on this brief's entries, numbered as in remediation.iter6.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F9 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset: (low confidence) The summary was not narrowed when the OpenShift branch went into the body and cves[].fixed. The entry now says Red Hat lists OpenShift 4 and 5 node images (RHEL CoreOS) as affected with no fix listed, and https://access.re… | applied: summary says current Linux distribution releases, none yet for OpenShift node images | now: "…setuid programs such as su and sudo (CVE-2026-136270). Fixes for current Linux distribution releases shipped from 8 December, none yet for OpenShift node images; the technical write-up is public since 29 December."
- 2. F11 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket: Record summary and section drop the bound of the page: https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s says "We do not know which of the two bugs the crew used against each broker; the payload works with both." As written,… | applied: says one of the two flaws, section and record summary (Lupovis page re-read) | now: "Lupovis reports intrusions into ActiveMQ brokers: an operator it assesses to be an AI agent used CVE-2026-34197 with the default login and moved from the broker into an Alfresco database."
- 4. F3 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first: An undated publisher revision. The page prints 'Update (12/11/2026): This post has been updated to clarify ...' (11 December 2026, dateModified 2026-12-11), so the sentence cited to the 2026-12-03 post must name it. Fix: 'an update of 11 D… | applied: the Chrome post's update is dated 2026-12-11 | now: "Chrome intends to stop trusting publicly rooted chains with a P-256 CA key from 15 March 2027; an update of 2026-12-11 says locally trusted private PKIs are not blocked ("
- 5. F3 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped: Low severity: the ticket facts are cited only to CERT-Bund, whose 29 December record (version 1) carries no ticket status and no reproducer and only lists ZBX-28543 as a reference; the 'unpatched' half holds (portal flag noPatch: true). Th… | applied: ticket status cited to the ticket, CERT-Bund keeps its own clause | now: "This is a researcher's report on Zabbix's tracker, published with a reproducer, that Zabbix has not confirmed; the ticket was unresolved as of 31 December 2026 ("

## Notes from the main agent

None.
