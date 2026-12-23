# Brief verify.iter2.s5: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter2.s5.yaml. Write verification.iter2.s5.claims.yaml, verification.iter2.s5.findings.yaml and verification.iter2.s5.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter2.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption.md
  - entries/2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter2.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md (update, fields body, evidence, headline, sources, sourcing_note, summary, tags)
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T04:55:10Z):
  - PASS quote-literal: 21 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 13 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 57 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 20 source date(s) match the publication date their page marks; 17 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 15. F3 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption: Two vendor fixed builds are missing. The 13.0.16 release (https://github.com/grafana/grafana/releases/tag/v13.0.16) and the 12.4.18 release (https://github.com/grafana/grafana/releases/tag/v12.4.18), both published 2026-12-22, each list 'S… | applied: 12.4.18 and 13.0.16 added and confirmed on their release pages
- 16. F3 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption: The advisory hedges both impacts: 'which could crash the Grafana server and could be used to execute arbitrary code'. Title and headline say 'can crash', and the summary says 'letting a user ... crash Grafana and could be used to run code'… | applied: could on title, headline, summary
- 17. F12 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption: The single source is Grafana's security advisory for its own product (plus its release notes), not a victim's account of an intrusion. Set verification to single-source: the store's other vendor-only vulnerability entries (Samba, ServiceNo… | applied: verification single-source
- 18. F11 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption: The advisory states a crash behaviour ('could crash the Grafana server'), and the entry is tagged dos, but no denial-of-service technique is mapped. Add T1499.004 (Application or System Exploitation). | applied: T1499.004 added
- 19. F7 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption: (low confidence) The vulnerability bar asks for action beyond the regular patch cycle. No exploitation or PoC is reported (CVE record ADP SSVC 'Exploitation none'), the default case needs a Viewer account, and the fix ships in Grafana's fo… | declined: kept: SQL expressions default on from 13.1.0 and anonymous-Viewer instances need no account, stated in the notes
- 41. F3 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The page says 'a number of staff and board mailboxes were copied or read'. The summary drops both bounds ('a number of' and 'or read'), so it reads as every staff and board mailbox being copied. Write 'copying hashed account passwords and… | applied: a number of, copied or read
- 42. F3 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: Same defect on the registry record the entity page shows: the page says 'a number of staff and board mailboxes were copied or read'. Carry both bounds. | applied: registry summary corrected
- 43. F3 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The page says 'a number of staff and board mailboxes were copied or read'; the body drops 'a number of', which reads as all of them. Insert it. | applied: a number of
- 44. F3 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: W3C reports one actor ('an attacker gained unauthorized access'; 'The attacker got in through a vulnerability'). The plural is not the source's and also disagrees with the summary and body. Write 'an attacker entered'. | applied: an attacker
- 45. F3 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The advisory gives these as alternatives: 'either don't expose the checker service to untrusted clients, or have a reverse proxy in front of it reject every request whose schema or preset parameter is non-empty and isn't exactly one of the… | applied: alternatives restored
- 46. F3 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The advisory asks for rotation only under 'If you run a public instance' / 'Treat a server that's been reachable this way as possibly compromised'; the action orders it for every web instance, internal ones included. It also says 'built-in… | applied: rotation limited to reachable instances, presets file
- 47. F3 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The advisory (fresh read) names no accessibility use, public web teams or build pipelines; the illustration sits inside a clause cited to it. Cut it, or move it outside the cited clause and phrase it as the brief's own assessment. | applied: illustration removed
- 48. F17 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The primary is a victim's statement about an intrusion into its own systems, which the profile rates B, not A ('A on a victim's statement about an intrusion into its own systems, which is B'). Set reliability B. | applied: reliability B
- 49. F8 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The entry omits that member and participant records were exposed and that W3C warns of phishing quoting real conversations and of bank-detail or urgent-payment requests; these are what affect outside organisations (public-sector staff in W… | applied: databases and phishing warning added
- 50. F11 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: W3C states the attacker 'used it to run commands on the servers' (T1059) and took over accounts it later locked (T1078), neither mapped; T1114.002 (remote collection) is more specific than 'copied or read'. Add T1059 and T1078 and consider… | applied: T1059 and T1078 added
- 64. F4 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms: Aargauer Politik carries no agency credit: it is bylined Mathias Küng, reprints Axpo's bullet statement and adds its own line ("Wir berichten an dieser Stelle darüber, weil die Axpo ... dem Kanton Aargau gehört"). Only SRF (sda) and watson… | applied: Aargauer Politik reprint
- 65. F3 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms: The release says "Es gibt keine Hinweise mehr auf unberechtigte Aktivitäten" (no more signs/indications of unauthorised activity); summary and record summary drop the hedge and state the activity itself has stopped (the body section keeps… | applied: no further signs, details such as
- 68. F11 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms: The tag belongs to quoted translations; on paraphrase it is noise for the reader. Drop both occurrences. | applied: labels removed

## Notes from the main agent

- The Proxmox entry was rebuilt around the whole advisory batch (path renamed to proxmox-ve-advisories-of-december-pam-login-ticket-flaw). The thread's anchor pages are cached as raw HTML (.html.txt); their extracts show only the first posts.
