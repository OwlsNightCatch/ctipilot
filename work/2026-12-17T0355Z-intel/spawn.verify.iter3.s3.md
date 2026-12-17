# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields body, headline, sources, summary)
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, cves, evidence, headline, immediate_action, priority, sources, sourcing_note, summary, tags, title)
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

- 9. F14 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The 2026-12-17 section names no affected build in its own text, and 'every FortiWeb' reaches builds the advisory does not list. Fortinet's table (https://fortiguard.fortinet.com/psirt/FG-IR-26-280) lists only 8.0.2-8.0.5, 7.6.5-7.6.9, 7.4.… | applied: FortiWeb section: every FortiWeb on an affected build whose GUI is reachable
- 15. F11 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol: (low confidence) the section also states the free Zeek analyser's out-of-order-block alert (eight or more missing blocks) and the command ID 0xFFFF request the public exploits send; the record summary names neither. Advisory only: add the… | applied: CODESYS record summary adds the Zeek analyser alert

## Notes from the main agent

- Redis (verify_in_this_iteration, delta 16): the Redis page carries two states, the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line. The keyring path, `rpm --import` and the pin-or-mirror advice are StepSecurity's (TL;DR item 1 and the "no sign the key has been misused" paragraph); the entry does not copy the key fingerprint.
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract.
- F5 (delta 30): the cited ENISA record lists "F5 BIG-IP 16.1.0 <*" and the note that versions past end of technical support are not evaluated; no readable page names 16.1 as past end of technical support, so the entry no longer says it. The 2026-10-21 record's own summary, an earlier fire's append-only text, still says it.
- BACS (delta 22): the report PDF's text is flattened (words split by spaces: "User - Agent s"); read the flattened body for the User-Agent and egress passages.
- Limes changelog and detection pages carry 2026-12-16; SAP stays `high` (finding 6 declined: NetWeaver AS ABAP is outside the v4.95 class); Oracle stays `single-source` (finding 20 declined).
