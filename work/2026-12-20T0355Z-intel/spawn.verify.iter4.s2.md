# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T0355Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2026-12-20T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-20T0355Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T0355Z-intel --diff --out work/2026-12-20T0355Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710.md (update, fields actions, body, cves, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md (update, fields body, headline, sources, sourcing_note, summary)
  - entries/2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data.md (update, fields body, references, sources, sourcing_note, summary, techniques)
- Run record: runs/2026-12-20/2026-12-20T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-20T0355Z-intel --pre-verify at 2026-12-20T05:10:07Z):
  - PASS quote-literal: no web-sourced evidence quotes added by this run
  - PASS citation-cve: 16 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 21 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 97 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 13 page(s) mark none; 1 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-20T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 5. F11 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: Residual of the prior length finding: the entry is still about 290 words (185 in the main analysis, 107 in the update section, links collapsed) for a routine incident whose own primary names no vector or actor. The second 20 Minutes report… | applied: SIG main analysis: the containment sentence fragment (e-mailed those concerned, suspended some services) cut; priority stays routine

## Notes from the main agent

- The Samba entry's CVE-2026-142147 clause (verify_in_this_iteration: delta 3) must keep the advisory's bound: code execution as root demonstrated on one specific build together with a separate memory-disclosure flaw. The Debian tracker page carries no publication date; the entry states its status as of 2026-12-20, the day the fire read it.
- The summary now counts three more pre-authentication domain-controller flaws (CVE-2026-142149, 120375, 154253); verify_in_this_iteration: delta 1 against each of those pages and the "no workaround" statements in the action and takeaway.
