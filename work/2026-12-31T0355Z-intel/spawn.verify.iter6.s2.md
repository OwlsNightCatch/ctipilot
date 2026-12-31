# Brief verify.iter6.s2: cold-reader verification, iteration 6, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 6, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter6.s2.yaml. Write verification.iter6.s2.claims.yaml, verification.iter6.s2.findings.yaml and verification.iter6.s2.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter6.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more.md
  - entries/2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers.md
  - entries/2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first.md
  - entries/2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter6.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md (update, fields sources, techniques, body)
  - entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md (update, fields actions, body, classification, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, verification)
  - entries/2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline.md (update, fields actions, body, summary)
  - entries/2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function.md (update, fields actions, body, cves, headline, priority, sources, summary, tags, techniques)
  - entries/2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do.md (update, fields body)
  - entries/2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox.md (update, fields body, headline, priority, sources, sourcing_note, summary, tags, techniques)
  - entries/2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported.md (update, fields actions, body, cves, headline, immediate_action, sources, sourcing_note, summary, title)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T06:37:35Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 164 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 187 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 2. F11 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first: The takeaway turns NSA's example into the whole set: the statement says 'DSA, the deprecated Diffie-Hellman groups, and pairing-based cryptography ... should be mitigated immediately', with IKE groups 22, 23 and 24 given as 'such as' (the… | applied: takeaway keeps the deprecated groups as a set with IKE 22 to 24 as examples | now: "**Defender takeaway:** mitigate DSA, deprecated Diffie-Hellman groups (IKE 22 to 24 among them) and pairing-based cryptography immediately and start moving off P-256 and Ed25519 now ("
- 5. F8 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: The record of 2026-12-31T04:48:33Z has no change line, although its section tells a team that already worked this 9-day-old entry to do something different: review from 16 December instead of 18, read the Dynamics CRM audit logs and, for o… | declined: entry_record refuses the change line again: this record's diff supports no change kind (actions were widened, none added), so the update stays quiet
- 6. F8 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: The Detection line gives no baseline, while the cited status page gives one. https://status.clickdimensions.com/incidents/ssjkfrq1f1h4: "Sign-in logs: Sign-in logs, under service principal sign-ins, for each of these applications. Look for… | applied: Detection names the source networks and client identifiers the status page lists, no values (status page re-read) | now: "); review them from 2026-12-16 for sign-ins from the networks and client identifiers the vendor's status page lists, and any other you do not recognise ("
- 8. F8 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more: A site owner who checks these three days misses other waves on the same page. https://reconx.io/research/darksword-iphone-hack-infected-websites, waves table: "10 July | 6", "13 August | 53", "26 August | 19", "3 September | 11", "19 Septe… | applied: takeaway gives the span of ReconX's waves and the largest day, with its advice to search every script file (page re-read) | now: "**Defender takeaway:** fetch your pages as an iPhone would and search every script file to its last line; ReconX's waves of altered files run from 10 July into December 2026, the largest on 13 August ("
- 9. F3 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function: Low severity: the hedge and the condition are dropped. https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/ says of baby.php only: "It can also leave a PHP process running from `/tmp`, from a file ending `xhand.Lock`, that resto… | applied: says one can restore deleted files | now: "…the host stop attacker processes running from /tmp (one can restore deleted files), delete all attacker files across the account together, remove cron jobs and administrator accounts you did not create, then change data…"

## Notes from the main agent

None.
