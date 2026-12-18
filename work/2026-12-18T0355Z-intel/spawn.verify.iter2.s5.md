# Brief verify.iter2.s5: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter2.s5.yaml. Write verification.iter2.s5.claims.yaml, verification.iter2.s5.findings.yaml and verification.iter2.s5.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter2.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter2.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, evidence, immediate_action, sources, sourcing_note, summary, techniques, verification)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:07:15Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 125 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 97 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 11 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 38. F3 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api: SNWLID-2026-0024 (psirt page and psirtapi record) says only 'This vulnerability does not affect SMA1000 models 6210, 7210, and 8200v running firmware version 12.5.0-03082 (platform-hotfix) or 12.5.* earlier versions.' The summary drops tha… | applied: SonicWall summary: "not affected on 12.5.0-03082 or earlier 12.5.x".
- 39. F3 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api: (low confidence) The psirt.global page as extracted (fresh extract and jina, this iteration) carries the 12.5.0-03082 sentence but not the SSL-VPN / SMA 100 note; that note is only in the psirtapi record ('This vulnerability does not affec… | applied: SonicWall: SSL-VPN / SMA100 non-affected note now cites the psirtapi advisory JSON, which carries it.
- 40. F3 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api: (low confidence) The fixed version 12.4.3-04052 does not appear in the psirt.global page as extracted (grep for 04052 on the cached body and a fresh extract returns 0); it is only in the psirtapi record's Fixed Version table ('SMA1000 Mode… | applied: SonicWall: fixed-version clause cites the psirtapi JSON (already in sources).
- 41. F9 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api: (low confidence) The advisory text says 'Until you can install the fixed firmware ...' and 'Install the fixed firmware once it is released.' while its table lists 12.4.3-04052 as the fixed version. The entry states the fix as available and… | applied: SonicWall: added that the advisory's mitigation list still says "once it is released" while its table names 12.4.3-04052.
- 47. F14 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: Lava's account table and IOC table (https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild) show only five sources creating an account; the sources 130.94.122[.]108, 149.102.224[.]170 and 176.123.21[.]248 read 'None' und… | applied: FortiWeb section: five of the eight sources created an administrator account (Lava's table lists five).
- 50. F11 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: As rewritten, the clause can be read as saying the scanning tool belongs to Censys; Censys (https://censys.com/advisory/cve-2026-142383/) says only that public PoC code on GitHub includes 'a tool for scanning and exploitation at scale'. Th… | applied: FortiWeb sourcing_note: "the report of the scanning tool" restored.
- 51. F11 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: Lava (https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild) clearly describes 'more than 120 password guesses at the server's admin console' (T1110.001) and the device's 'full configuration backup' download (T1602.002)… | applied: FortiWeb techniques: T1110.001 and T1602.002 added (active ids; both behaviors are in the Lava section).

## Notes from the main agent

Iteration 1 left 51 numbered findings; remediation.iter1.txt records one decision each (50 applied, #11 declined: `probe.failed` is generated by run_record.py fill as the failed plus stale-feed sources, so calif-codex belongs there). Check every applied fix against the cited passage first. Entries touched by a fix text that a class sweep finds on a sibling surface (headline, summary, immediate_action, actions[], sourcing_note, record summary and section, run-record notes) count as the same defect.
