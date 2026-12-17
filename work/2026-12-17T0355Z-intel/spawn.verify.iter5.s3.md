# Brief verify.iter5.s3: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter5.s3.yaml. Write verification.iter5.s3.claims.yaml, verification.iter5.s3.findings.yaml and verification.iter5.s3.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter5.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md
  - entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter5.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md (update, fields actions, body, evidence, sources, sourcing_note, summary)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields cves, entities, evidence, sources, body)
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, cves, evidence, headline, immediate_action, priority, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md (improvement, fields evidence, sources, sourcing_note, body)
  - entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags)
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

No iteration 4 finding falls on this brief's entries: walk the scope.

## Notes from the main agent

- F5: the cited ENISA EUVD-2026-29986 record lists "F5 BIG-IP 16.1.0 <*" and the note "Software versions which have reached End of Technical Support (EoTS) are not evaluated"; no readable page says 16.1 has reached end of technical support, and the entry now says only what ENISA says. The 2026-10-21 record summary is an earlier fire's append-only text and a logged residual.
- Redis: the Defender takeaway cites StepSecurity for pin-or-mirror and the Redis page (redis.io/blog/security-incident-redis-development-systems-122026) for keeping APT signature verification on and swapping to the replacement key.
- BACS: the 2026-11-24 BACS page carries "shares technical indicators with critical-infrastructure operators"; the report PDF (flattened text, "User - Agent s") carries the User-Agent alert clause.
- Declined with reasons: SAP stays `high` (ERP application server, outside the v4.95 class, fourth time); F5 headline stays as is (120-character bound, KEV state is in summary, tags and the Update section); Bedag main analysis is 100 words before its labelled lines, inside the 120-word incident-floor bound.
- VMware Exposure "TCP 9080 and KB463535": the KB page is a JavaScript shell on every reader; the claim is an earlier fire's text and no source contradicts it.
