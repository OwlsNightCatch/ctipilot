# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md (update, fields body, evidence, sources, sourcing_note, summary, techniques)
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields body, summary)
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T05:01:22Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 85 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-15T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-15T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 8. F11 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: The entry is dated 2026-12-15 04:37 UTC, after the 8 pm Eastern expectation, and the 2026-12-14 19:31 UTC bulletin update is the latest state the page gives (no restoration notice). A status that can change reads "as of <date>": name the 2… | applied: HashiCorp Exposure names the 2026-12-14 bulletin update as the last state and says no later confirmation appears.
- 10. F3 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: Neither cited page says laptops or workshops. Microsoft's post names 'diagnostic and other specialized-software workstations' and Field Effect names only 'Windows endpoints'. Replace with 'diagnostic and other specialized-software workstat… | applied: DEUTZ Exposure uses Microsoft's "diagnostic and other specialized-software workstations" (passage re-read).
- 11. F3 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: (low confidence) Microsoft says the framework was used 'to fully or partially automate the attack', not that it ran the operation, and on the incrementing intent number it says 'this incrementing has not been directly confirmed by our own… | applied: DEUTZ body says the actor used the framework to fully or partially automate the attack and that the later increment is not directly confirmed by Microsoft's own data (passage re-read).
- 12. F3 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: (low confidence) Same wording in the summary: Microsoft's page says the actor 'used an AOF, potentially ARTEX-derived, to fully or partially automate the attack'. 'Ran the operation' reads stronger than 'fully or partially automate'. | applied: Same wording in the DEUTZ summary, headline (117 chars) and the registry campaign summary and edge note.
- 13. F3 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: (low confidence) Microsoft: 'The updater placed scripts, zz9911.exe, and zz9911.lnk in the all-users Startup folder ... At sign-in, Explorer launches the executable and opened the VBScript files with wscript.exe.' The sentence puts the Gro… | applied: DEUTZ Startup sentence split: scripts, executable and shortcut in the all-users Startup folder (Explorer launches the executable, wscript.exe opens the VBScript files), a further script in the Group Policy folder (passage re-read).
- 14. F18 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: (low confidence) Microsoft warns 'Do not delete legitimate Startup content solely because it shares a directory'; the action says to remove 'the scripts and shortcuts' from the folder without saying only the campaign's, so it cannot be run… | applied: DEUTZ actions[0] says "the campaign's scripts, executable and shortcuts".
- 27. F3 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: (low confidence) 'since' after the ThreatDown water-plant sentence reads as later than that incident, yet ThreatDown (published 2026-11-25) dates the plant attack only 'in November' and Inside IT dates the school's discovery to 21 November… | applied: Booba summary says "has also hit".

## Notes from the main agent

- Etherscan status page: the extract carries no date; the raw HTML (`quote-bodies/b04186c9ee0bb64f.html.txt`) prints "Posted Dec 14, 2026" with `data-datetime-unix="1797229072000"` = 2026-12-14 06:17:52 UTC. The NemesIIS sourcing_note and the two "Etherscan, 2026-12-14" cites rest on that.
- AIR page: "385 repositories across about 50 hijacked accounts" in the summary and "By 10 December AI Hulud had reached more than 400 repositories in about 50 accounts" in the body, both AIR; Dark Reading relays the second.
- Microsoft DEUTZ page: "to fully or partially automate the attack", "this incrementing has not been directly confirmed by our own data", and the Startup-folder paragraph are in the cached extract.
- Huntress page: the "Cloudflare WARP and several commercial VPN exits ... thousands of legitimate users" line sits in its blocking-guidance paragraph.
- verify_in_this_iteration: the PAN-OS `mitigation-only` status was dropped because every supported branch lists a fixed build (re-read the advisory's Solution table, and the unsupported-versions row).
- verify_in_this_iteration: the Vite Detection clause and section sentence added from SecurityWeek (Havoc Demon loader continuation).
