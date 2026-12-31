# Brief verify.iter2.s7: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-29T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-29T0355Z-intel/scope.iter2.s7.yaml. Write verification.iter2.s7.claims.yaml, verification.iter2.s7.findings.yaml and verification.iter2.s7.notes.yaml under work/2026-12-29T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-29T0355Z-intel iter2.s7` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-29/cve-2026-149118-apache-activemq-classic-websocket.md
  - entries/2026-12-29/datasport-attackers-copied-online-registrations-and-the-myds.md
  - entries/2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-29T0355Z-intel --diff --out work/2026-12-29T0355Z-intel/verify.iter2.s7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command.md (update internal, fields cves, evidence, sources)
- Run record: runs/2026-12-29/2026-12-29T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-29T0355Z-intel --pre-verify at 2026-12-29T05:26:47Z):
  - PASS quote-literal: 30 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 2 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 104 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 6 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 112 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 30 page(s) mark none; 2 not in the cache
  - summary: 87 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-29T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-29T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 58. F3 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: The rules on https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b reject more than this. The third, "^/*[^/?]*(%2f|%252f)", matches an encoded slash anywhere in the first path segment (/SOGo%2fso matches), not only a leading… | applied: mailcow rule description now states the query-string split and encoded slash in the first path segment. | now: "Web access logs: request URIs with, before any `?`, a backslash (raw or encoded) or an encoded null byte, a dot-dot segment (plain or encoded), or an encoded slash in the first path segment, which the interim nginx rule…"
- 59. F18 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: The action drops the command that applies SKIP_SOGO. The release says "Set SKIP_SOGO=y in mailcow.conf and run docker compose up -d", and The Hacker News keeps up -d for this option and docker compose restart for the nginx rules. Docker do… | applied: SKIP_SOGO action now carries docker compose up -d. | now: "A mailcow server that cannot update now: set SKIP_SOGO=y and run docker compose up -d (turns off webmail, CalDAV, CardDAV and ActiveSync), or add the project's nginx rules and run docker compose restart."
- 60. F18 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: The apply step is missing, here and in the Defender takeaway. https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html: "change it after updating and apply the change with docker compose up -d". A reader who only edit… | applied: Password change step and the nginx-rule path now carry their apply commands. | now: "…on every installation with SOGo enabled, 2026-12 and 2026-12a included, confirm the sogo 5.12.14-2 and dovecot 2.3.21.1-7 images run, and if you set DOVECOT_MASTER_PASS by hand change it and run docker compose up -d."
- 61. F8 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: The detection baseline omits a legitimate source the cited page names: "The same update accepts the generated master credential only from localhost and the SOGo container" (The Hacker News), and a hand-set password "keeps its old, wider re… | applied: Dovecot baseline now allows the SOGo container and localhost. | now: "Dovecot logs: master-user logins from anywhere other than the SOGo container or localhost, apart from your own use of a hand-set master password ("
- 62. F8 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: Who is exposed leaves out SOGo outside mailcow, which a team running standalone SOGo would read as "not us". The entry's own cited page says the SOPE patches are in no SOGo release and "That leaves SOGo servers outside mailcow with no fixe… | applied: Exposure names SOGo outside mailcow, with no fixed release from the maintainer. | now: "**Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a, and SOGo outside mailcow, for which the maintainer has no fixed release."
- 67. F11 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: The takeaway repeats the last clause of actions[0]. Cut it, or keep it and move the password step (with its docker compose up -d) out of the action so it is said once. | applied: SOGo takeaway that repeated actions[0] removed. | now: (the sentence no longer stands)
- 70. F5 2026-12-29/datasport-attackers-copied-online-registrations-and-the-myds: The first body paragraph carries no citation, and the one closing the next paragraph does not reach it. The facts are on https://datasport.com/en/cyberangriff. Fix: add the [Datasport, 2026-12-28] link to this paragraph or join the two par… | applied: Datasport first paragraph now cites the company's notice. | now: "On 28 December 2026, attackers copied about 100,000 online registrations and the myDS athlete database with more than one million entries: names, birth dates, contact and registration data, and for some participants the…"
- 76. F11 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket: Apache says the product "does not sufficiently restrict transport-factory selection"; "unrestricted" says there is no restriction at all. Fix: "insufficiently restricted transport-factory selection". | applied: "insufficiently restricted" replaces "unrestricted". | now: "CVE-2026-149118, Apache ActiveMQ Classic: insufficiently restricted transport-factory selection in WebSocket connectors"
- 77. F11 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket: A firewall log records connections, not HTTP upgrade requests, and the line does not name the port the entry itself gives (61614). Fix: "connections to the WebSocket ports (61614 in the shipped configuration) from outside the expected clie… | applied: ActiveMQ detection is now connections to the WebSocket port 61614 in firewall or proxy logs. | now: "**Detection:** connections to the WebSocket ports (61614 in the shipped configuration) from outside the expected client networks, in firewall or proxy logs, and process creation under the broker's Java process."

## Notes from the main agent

- The W3C incident post (w3.org/blog/2026/security-incident-of-19-20-december-2026/) answers 403 to the container; it reads through WebFetch.
- The Citrix incident notice on community.citrix.com answers 403 from here; its full text is in the run's cached RSS feed (work/2026-12-29T0355Z-intel/quote-bodies/).
- A CVE-record page (cve.org) is not citable on an entry first published before ADR 0055; the gate refuses it.
