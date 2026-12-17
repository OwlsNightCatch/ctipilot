# Brief verify.iter2.s5: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter2.s5.yaml. Write verification.iter2.s5.claims.yaml, verification.iter2.s5.findings.yaml and verification.iter2.s5.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter2.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/redis-development-systems-compromised-secret-dumping-github.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter2.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md (improvement, fields evidence, sources, sourcing_note, body)
  - entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:18:42Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 96 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 83 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 27. F8 2026-12-17/redis-development-systems-compromised-secret-dumping-github: the Redis primary supports two exposure facts the entry drops: 'the attacker retrieved 8.4 MB of backup data from a small set of 26 entry level Redis databases purchased through third-party services' (owners contacted directly), and 'We pu… | applied: Fixed earlier this session (Axpo, Redis)
- 28. F11 2026-12-17/redis-development-systems-compromised-secret-dumping-github: a status that can change is written 'so far' in headline, summary and body; the page prints 'Last updated: December 16, 2026, 18:00 UTC' and 'To date, we have no confirmed tampering', so write 'as of 2026-12-16'. | applied: Fixed earlier this session (Axpo, Redis)
- 62. F3 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: (low confidence) Censys states the third-party exploit as fact, but the co-cited Tenable page says 'A third-party GitHub repository that claims to provide exploit code appeared after Oracle released its patch. Tenable has not verified it.'… | applied: Oracle headline and actions[0]: third-party exploit reported, 19.33 and 23.26.4 fixed for CVE-2026-127507 only
- 63. F18 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: (low confidence) The action calls 19.33 and 23.26.4 'fixed releases', but Censys says '19.33 and 23.26.4 remain affected by CVE-2026-127506 in the same advisory, so apply the full patch update', and the Oracle matrix row for CVE-2026-12750… | applied: Oracle headline and actions[0]: third-party exploit reported, 19.33 and 23.26.4 fixed for CVE-2026-127507 only

## Notes from the main agent

- Acronis update notice (UPD-2612-a721-d5bc): its page body carries no date line; the extract copy is a script shell and the jina copy (`6c6677ef580dacf2.jina.txt`) holds the text. The label date 2026-12-15 is the publication date in Acronis's advisory-database feed. Read the jina copy for the quotes and the Fixed build line.
- Limes changelog (plc2shell.com/.../changelog/): the page's own `article:modified_time` is 2026-12-16, so every inline label and the sources[] row for it now read 2026-12-16 (they read 2026-12-09 before this round).
- verify_in_this_iteration: Cisco Fixed Releases table (ASA 9.20.4.54, 9.22.3.50, 9.24.10.3; FTD hot fixes) against the SSL VPN advisory's Fixed Releases section, and that "heap-based" is attributed to CISA only. Barracuda and FortiWeb are now `critical` with an `immediate_action`: check the exploitation, first-report and no-default-mitigation facts behind the v4.95 bar. The CODESYS record is retyped `update` and `updated_at` moved to the record's `at`.
