# Brief verify.iter5.s2: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter5.s2.yaml. Write verification.iter5.s2.claims.yaml, verification.iter5.s2.findings.yaml and verification.iter5.s2.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter5.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap.md
  - entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md
  - entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter5.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields body, headline, sources, summary)
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md (update, fields body, evidence, sources, sourcing_note, summary)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:50:35Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 98 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 85 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F11 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap: stray space before the closing full stop of the first body paragraph; cosmetic only, remove the space | applied: Cisco: stray space before the closing full stop removed.
- 3. F4 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a: The body's 'Affected are ...' sentence (first paragraph, not in the claim ledger) still asserts as fact that the 16.1 branch is past end of technical support. The cited EUVD page says only 'Note: Software versions which have reached End of… | applied: F5: the "Affected are" sentence now says the 16.1 branch is listed from 16.1.0 with no fixed version and that ENISA's record notes versions past end of technical support are not evaluated, matching cves[].affected and the Correction sectio…
- 4. F11 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a: Advisory: title and headline carry no exploitation or KEV status although the update's news is the 2026-12-16 CISA listing and priority moved to high; only the summary, tags and Defender takeaway say so. A reader of the headline alone cann… | declined: F5 headline: it names the flaw and its effect; the KEV listing is carried by the summary, tags, priority and the Update section, and a longer headline would pass 120 characters.

## Notes from the main agent

- F5: the cited ENISA EUVD-2026-29986 record lists "F5 BIG-IP 16.1.0 <*" and the note "Software versions which have reached End of Technical Support (EoTS) are not evaluated"; no readable page says 16.1 has reached end of technical support, and the entry now says only what ENISA says. The 2026-10-21 record summary is an earlier fire's append-only text and a logged residual.
- Redis: the Defender takeaway cites StepSecurity for pin-or-mirror and the Redis page (redis.io/blog/security-incident-redis-development-systems-122026) for keeping APT signature verification on and swapping to the replacement key.
- BACS: the 2026-11-24 BACS page carries "shares technical indicators with critical-infrastructure operators"; the report PDF (flattened text, "User - Agent s") carries the User-Agent alert clause.
- Declined with reasons: SAP stays `high` (ERP application server, outside the v4.95 class, fourth time); F5 headline stays as is (120-character bound, KEV state is in summary, tags and the Update section); Bedag main analysis is 100 words before its labelled lines, inside the 120-word incident-floor bound.
- VMware Exposure "TCP 9080 and KB463535": the KB page is a JavaScript shell on every reader; the claim is an earlier fire's text and no source contradicts it.
