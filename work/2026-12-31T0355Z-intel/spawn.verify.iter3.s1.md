# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution.md
  - entries/2026-12-31/livewire-4-3-2-to-4-4-13-unauthenticated-remote-code.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md (update, fields body, cves, evidence, sources, sourcing_note)
  - entries/2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline.md (update, fields actions, body, summary)
  - entries/2026-12-29/cve-2026-149118-apache-activemq-classic-websocket.md (update, fields actions, body, classification, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, techniques, verification)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - borderline-drop: France government incidents (PM warning on a cyberattack wave, site defacements, DGFiP cadastre data theft) — no vector published; the 0xRuby claim is unconfirmed. Reopen on a named vector, a confirmed actor or a Swiss case.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T05:59:33Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 160 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 186 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket: The change line is wider than its section. The section says only that an operator used CVE-2026-34197 with the default login and moved into an Alfresco database, that a mining crew ran its payload on 19 brokers, and that two authentication… | applied: added a section sentence citing Lupovis for the console login, Jolokia, WS/WSS connectors and vm:// search | now: "Intrusions hit ActiveMQ brokers: change default logins, block Jolokia and unused WS/WSS connectors, and search for vm:// connectors."
- 2. F8 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket: This line (added by the fix for finding 5) drops the bypass, so a team on 5.19.4 to 5.19.6 or 6.2.3 to 6.2.5 reads "not exposed to the exploited Jolokia route" (the very releases The Hacker News says ship an active ws connector). The cited… | applied: Exposure bound 5.19.7/6.2.6 citing Lupovis and Rapid7; Rapid7 added to sources; CVE-2026-45505 recorded in cves_seen | now: "…for CVE-2026-34197, any broker before 5.19.7 or 6.2.6 whose console or `/api/jolokia/` is reachable and accepts the default or a stolen login, since CVE-2026-45505 bypasses the fix shipped in 5.19.4 and 6.2.3 ("
- 3. F5 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution: Residual of finding 35: "open-source" was dropped but the virtual-desktop statement still has no source. The paragraph's citation, the Orange Cyberdefense advisory, names only "UPC Ravada" and its "rvd_front web frontend"; the issue's visi… | applied: cited github.com/UPC/ravada | now: "Ravada is a virtual desktop broker ("
- 11. F11 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket: Can be read as "before 6.4.0". Apache lists "6.4.0 before 6.4.1" and "before 5.19.13". Fix: "before 5.19.13, and 6.4.0; blocking TLS transports". | applied: before 5.19.13, and 6.4.0 | now: "{"id": "CVE-2026-154292", "cvss": null, "status": ["patch-available"], "affected": "before 5.19.13, and 6.4.0; blocking TLS transports", "fixed": "5.19.13; 6.4.1", "auth": "pre-auth", "vector": "zero-click"}" | CHECK: this claim is unchanged since the finding
- 12. F11 runs/2026-12-31/2026-12-31T0355Z-intel: The reopen trigger reads as if no actor were named, but the run's own pages report a named claimant: franceinfo says 0xRuby defaced the two sites and had also claimed the cadastre theft (IT-Connect likewise; unconfirmed). Fix: "no vector p… | applied: run note names the unconfirmed 0xRuby claim | now: (no claim row of this entry)
- 50. F4 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: All three cited records now read "Exploitation": "active" (timestamp 2026-12-30T16:42, KEV dateAdded 2026-12-30), so "reads exploitation none" is false and the cited pages say the opposite; the iter1 F9 fix only reached sourcing_note, whic… | applied: reader-facing update with KEV listing; the ADP exploitation-none sentence and its three sources removed | now: (no claim row held the quoted text: check the file)
- 66. F8 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: This fire's rewrite removed 'secrets added to other applications' from the action and now asks for Entra audit logs only where the registration was over-privileged. The vendor's 30 December post asks everyone to 'Examine sign-in logs and a… | applied: action restores the Entra audit of secrets, certificates, owners and permissions | now: "…the application's service-principal sign-ins, the Entra audit logs for secrets, certificates, owners or permissions added to it or any other application registration, the Dynamics CRM audit logs for its service user and…"

## Notes from the main agent

None.
