# Brief verify.iter5.s1: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter5.s1.yaml. Write verification.iter5.s1.claims.yaml, verification.iter5.s1.findings.yaml and verification.iter5.s1.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter5.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md
  - entries/2026-12-17/redis-development-systems-compromised-secret-dumping-github.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter5.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-06/veeam-service-provider-console-veeam-one-ten-cves.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags)
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields body, evidence, sources, sourcing_note, summary)
  - entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md (update, fields body, evidence, sources, sourcing_note)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 4, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 4.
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

- 6. F3 2026-12-17/redis-development-systems-compromised-secret-dumping-github: The clause is cited only to StepSecurity, whose page carries the pin-versions-and-checksums or own-mirror advice ('Until Redis says whether the key was exposed, pin package versions and checksums in automated builds, or install from your o… | applied: Redis takeaway: Redis citation added after "as Redis advises", StepSecurity keeps the pin-or-mirror clause.
- 7. F3 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: (low confidence) The User-Agent half is now right ('Web-Anfragen von unbekannten externen IP-Adressen mit solchen HTTP-User-Agents sollten einen Alarm auslösen'). The clause that shares its terminal citation, 'shares technical indicators w… | applied: BACS Detection: 2026-11-24 BACS page cited after "operators", the report PDF keeps the User-Agent clause.

## Notes from the main agent

- F5: the cited ENISA EUVD-2026-29986 record lists "F5 BIG-IP 16.1.0 <*" and the note "Software versions which have reached End of Technical Support (EoTS) are not evaluated"; no readable page says 16.1 has reached end of technical support, and the entry now says only what ENISA says. The 2026-10-21 record summary is an earlier fire's append-only text and a logged residual.
- Redis: the Defender takeaway cites StepSecurity for pin-or-mirror and the Redis page (redis.io/blog/security-incident-redis-development-systems-122026) for keeping APT signature verification on and swapping to the replacement key.
- BACS: the 2026-11-24 BACS page carries "shares technical indicators with critical-infrastructure operators"; the report PDF (flattened text, "User - Agent s") carries the User-Agent alert clause.
- Declined with reasons: SAP stays `high` (ERP application server, outside the v4.95 class, fourth time); F5 headline stays as is (120-character bound, KEV state is in summary, tags and the Update section); Bedag main analysis is 100 words before its labelled lines, inside the 120-word incident-floor bound.
- VMware Exposure "TCP 9080 and KB463535": the KB page is a JavaScript shell on every reader; the claim is an earlier fire's text and no source contradicts it.
