# Brief verify.iter5.s2: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter5.s2.yaml. Write verification.iter5.s2.claims.yaml, verification.iter5.s2.findings.yaml and verification.iter5.s2.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter5.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip.md
  - entries/2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command.md
  - entries/2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter5.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync.md (update, fields cves, evidence, headline, sources, sourcing_note, summary, tags, title, body)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (improvement, fields body)
  - entries/2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina.md (update, fields actions, body, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, title)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T05:35:54Z):
  - PASS quote-literal: 17 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 70 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 72 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 24 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F11 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce: A status that can change is stated without a date in the main analysis; Ubuntu's page adds 'A community fix might become publicly available in the future'. The new section already says 'as of 26 December'; add the same date to this sentenc… | applied: "as of 26 December" added to the Ubuntu Pro sentence
- 3. F11 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina: The takeaway names no check, sign or log for 'more than this one', and the cited notice only recommends updating ('Wir empfehlen deshalb dringend, auf Version 15.1.2 zu aktualisieren, am besten direkt auf den Hotfix 15.1.2.1'). Either poin… | applied: takeaway second half replaced with SEPPmail's own advice to upgrade
- 4. F11 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync: The first half repeats the Triage line of the main analysis ('any .php ... file under wp-content/uploads/elementor/forms/ is a compromise indicator'). Only 'look for backdoors' is new; the section could say just that. | applied: section no longer repeats the Triage indicator
- 17. F8 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command: Detection misses the two better signs in the cited advisory (https://www.redteam-pentesting.de/advisories/rt-sa-2026-002): the chain first asks the SignalR endpoint ('To get a valid discovery ID, the SignalR endpoint `OnlineDiscovery` can… | applied: Detection names the OnlineDiscovery SignalR endpoint and the DBG_ file-name prefix (advisory re-read)
- 18. F8 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command: Two decision facts sit in RedTeam's companion post, which the cited advisory links as 'RedTeam Blog' and the CVE record references (https://blog.redteam-pentesting.de/2026/docusnap-deserialization/, 8 December; not yet in sources[]). (1) I… | applied: RedTeam blog added: privileged AD account on the tested server, LegacyAuthEnabled; priority stays notable (no exploitation reported)
- 19. F11 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: 'It' follows 'RSA's advisory lists both', so the reader cannot tell what predates what, and as written the sentence changes nothing. Name it ('RSA's advisory, last modified 16 November, predates the CVE record of 25 December') or cut it. | applied: sentence names what predates what
- 20. F11 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: The takeaway restates 'needs no authentication by design' and the patch action (a takeaway beside actions[] is optional). Cut it. | applied: takeaway cut
- 21. F18 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password: A 7.0 installation cannot move to these releases as the action reads. MongoDB's upgrade page (https://www.mongodb.com/docs/ops-manager/current/tutorial/upgrade-ops-manager/, read this pass) says "you must first ... upgrade to the latest av… | applied: upgrade path corrected from MongoDB's upgrade guide, page added as a source and cited

## Notes from the main agent

- https://www.mongodb.com/docs/ops-manager/current/tutorial/upgrade-ops-manager/ is an undated living page; the entry dates it with the day it was read (2026-12-26) and its sources[] publisher says "undated".
- verify_in_this_iteration: the MongoDB 7.0 upgrade path (action and Exposure sentence) against that upgrade guide.
- verify_in_this_iteration: Docusnap sentences sourced to https://blog.redteam-pentesting.de/2026/docusnap-deserialization/ (privileged AD account, LegacyAuthEnabled) and the new Detection line against the advisory.
- verify_in_this_iteration: the Proxmox suspend-mode condition against post-878806 and the DHCP condition against post-878807, and the shortened Exposure line for any lost condition.
