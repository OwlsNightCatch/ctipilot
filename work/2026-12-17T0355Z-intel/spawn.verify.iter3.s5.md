# Brief verify.iter3.s5: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter3.s5.yaml. Write verification.iter3.s5.claims.yaml, verification.iter3.s5.findings.yaml and verification.iter3.s5.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter3.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md
  - entries/2026-12-17/redis-development-systems-compromised-secret-dumping-github.md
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

- 16. F8 2026-12-17/redis-development-systems-compromised-secret-dumping-github: The cited StepSecurity page (https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline, 'TL;DR for defenders') carries consumer-side facts that the Exposure, Detection and actions lines drop and that make the key swap executabl… | partial: Redis actions[0] and takeaway: keyring path, rpm --import, StepSecurity pin or mirror advice while Redis has not said whether the key was exposed; the old key fingerprint is referred to StepSecurity, not copied
- 25. F8 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives: Both cited pages give all five stable fixes (THN table and the agus.red timeline: 6.1.195, 6.6.165, 6.12.122, 6.18.68, 7.3.9; mainline 7.4-rc6 on Dec 6), but the entry names only two branches in cves[].fixed and none in the body. A defende… | applied: Dirty Wrap cves[].fixed lists all five stable kernels and the mainline fix
- 26. F11 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives: (low confidence) agus.red credits 'Discovered by: Kyle Zeng, Eddy Tsalolikhin, and Juan Agustin Niccolini' and says Zeng sent the first public patch on 2026-10-30; The Hacker News says the other two 'independently' reported the bug. 'The d… | applied: Dirty Wrap: one of the discoverers, one of the discoverers on the source label, exploit author on the sourcing_note

## Notes from the main agent

- Redis (verify_in_this_iteration, delta 16): the Redis page carries two states, the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line. The keyring path, `rpm --import` and the pin-or-mirror advice are StepSecurity's (TL;DR item 1 and the "no sign the key has been misused" paragraph); the entry does not copy the key fingerprint.
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract.
- F5 (delta 30): the cited ENISA record lists "F5 BIG-IP 16.1.0 <*" and the note that versions past end of technical support are not evaluated; no readable page names 16.1 as past end of technical support, so the entry no longer says it. The 2026-10-21 record's own summary, an earlier fire's append-only text, still says it.
- BACS (delta 22): the report PDF's text is flattened (words split by spaces: "User - Agent s"); read the flattened body for the User-Agent and egress passages.
- Limes changelog and detection pages carry 2026-12-16; SAP stays `high` (finding 6 declined: NetWeaver AS ABAP is outside the v4.95 class); Oracle stays `single-source` (finding 20 declined).
