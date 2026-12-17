# Brief verify.iter1.s6: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-17T0355Z-intel/scope.iter1.s6.yaml. Write verification.iter1.s6.claims.yaml, verification.iter1.s6.findings.yaml and verification.iter1.s6.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter1.s6` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter1.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (improvement, fields body, sources)
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields body, cves, evidence, headline, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T04:54:48Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 10 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 48 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 37 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 2 not in the cache
  - summary: 76 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- The Drupal SA-CORE-2026-020 page extract is partial (1,062 characters); the full advisory text is in the fire's cached reader copy `work/2026-12-17T0355Z-intel/quote-bodies/057c44a00f415a16.jina.txt`. The advisory states no attacker precondition and no CVSS score.
- The Bedag incident page carries no metadata date (`date_guess` is inferred); its visible text dates the newest status 16.12.2026 and the earlier ones 11, 12 and 13 December (`dates_in_text`).
- The tl entry's start date comes from Radio LFM ("la soirée du mardi 15 décembre"); 20 Minutes says "depuis mardi soir".
- Acronis's update page UPD-2612-a721-d5bc is a script shell nobody could read; the two newly exploited bugs, the hotfix build and the credential advice rest on Help Net Security's quotation of it, and the record says so.
- Account and path names that the Lupovis page lists as attacker-chosen are left out of the VMware record on purpose (no IOCs).
