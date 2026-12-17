# Brief verify.iter3.s6: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter3.s6.yaml. Write verification.iter3.s6.claims.yaml, verification.iter3.s6.findings.yaml and verification.iter3.s6.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter3.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter3.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:32:23Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 96 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 85 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 17. F3 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: (low confidence) Censys's row reads 'No exploitation in the wild has been reported as of December 16, 2026.' (absence of reports), and the co-cited Tenable page says 'Xint says it does not know whether the flaw has been used in real-world… | applied: Oracle: Censys notes no reported exploitation, on summary, record summary, sourcing_note and section
- 20. F11 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: (low confidence) The entry now cites the vendor advisory plus Xint (the discoverer, https://www.oracle24shell.com/), Censys, Tenable and CISA's KEV record for the Brotli flaw. Check 6 asks the value to match who looked independently; the X… | declined: Oracle stays single-source: the 27-CVE count and every matrix row rest on Oracle alone; the added pages cover one flaw each
- 28. F3 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a: Body paragraph 1 keeps a flat verb the iteration-1 fix removed from title, headline and summary. SecurityWeek quotes F5: 'This vulnerability may allow a highly privileged attacker ... to escalate their privileges or bypass Appliance mode r… | applied: F5 body and Exposure: may let, can allow, could cross
- 30. F3 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a: (low confidence) The cited EUVD record lists 'F5 BIG-IP 16.1.0 <*' and a generic note 'Software versions which have reached End of Technical Support (EoTS) are not evaluated'; it never says 16.1 is past EoTS. F5's K000160932 and K000160916… | applied: F5: 16.1 stated as listed with no fixed version and ENISA note that versions past end of technical support are not evaluated, on summary, cves, actions, takeaway and correction section

## Notes from the main agent

- Redis (verify_in_this_iteration, delta 16): the Redis page carries two states, the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line. The keyring path, `rpm --import` and the pin-or-mirror advice are StepSecurity's (TL;DR item 1 and the "no sign the key has been misused" paragraph); the entry does not copy the key fingerprint.
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract.
- F5 (delta 30): the cited ENISA record lists "F5 BIG-IP 16.1.0 <*" and the note that versions past end of technical support are not evaluated; no readable page names 16.1 as past end of technical support, so the entry no longer says it. The 2026-10-21 record's own summary, an earlier fire's append-only text, still says it.
- BACS (delta 22): the report PDF's text is flattened (words split by spaces: "User - Agent s"); read the flattened body for the User-Agent and egress passages.
- Limes changelog and detection pages carry 2026-12-16; SAP stays `high` (finding 6 declined: NetWeaver AS ABAP is outside the v4.95 class); Oracle stays `single-source` (finding 20 declined).
