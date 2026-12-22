# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-22T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-22T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-22T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-22T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-22T0355Z-intel --diff --out work/2026-12-22T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md (update, fields actions, body, evidence, sources, sourcing_note, summary)
- Run record: runs/2026-12-22/2026-12-22T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-22T0355Z-intel --pre-verify at 2026-12-22T04:48:02Z):
  - PASS quote-literal: 9 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 2 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 24 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 52 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS field-tokens: 4 version(s) or score(s) not on the readable pages of an entry with an unreadable cited page (not machine-checkable; left to the verifier)
  - PASS source-date: 12 source date(s) match the publication date their page marks; 8 page(s) mark none
  - summary: 73 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-22T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-22T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-22T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F3 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access: The sentence now ends in the PSA-2026-12-21 citation, but that page has no Drupal Steward statement (its only 'Steward' hits are the site-menu link 'Drupal Steward') and says nothing about indicators. 'Sensitive data may be exposed even fo… | applied: Drupal Detection sentence split: Steward and no-indicators clauses cited to the 2026-12-16 advisory, log check to the PSA
- 6. F3 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills: JFrog's 'What stays constant is the Action-Required line in the front matter, the hidden blob, and the RELAY_HOST and ANALYZER_PKG constants' is said of the six surge.sh samples. The same page later says of the GitHub wave (347 repositorie… | applied: Constants scoped to the surge.sh wave; GitHub wave has no such line and a new blob, with SafeDep's marker described without attacker-chosen names
- 7. F4 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills: The Detection line offers an `Action-Required` front-matter search as the file-level hunt. JFrog says the GitHub-wave skills (the larger share of the 9,100) carry 'No Action-Required line', so that search misses them; the same JFrog senten… | applied: Detection names both wave markers
- 8. F9 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills: JFrog says 'On macOS and ordinary Linux it does nothing.' SafeDep, cited two sentences later in the same entry, says its stage-1 table gives 'macOS or Linux, after 11:57 UTC on 21 Dec | Drops no .exe, sends your IP, hostname and username |… | applied: Body and summary now say no executable is dropped on macOS and ordinary Linux, JFrog's mounted-C: caveat kept, SafeDep's beacon added
- 9. F14 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills: (low confidence) JFrog's key points do say 'Each skill tells the agent to run a script on install', but its 'What we don't know' section says it does not know 'Whether the loader is in every one of the roughly 9,100 campaign skills' and 'O… | applied: Summary now says JFrog confirmed the loader in 4,164 skills
- 10. F8 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills: Both cited pages give the exposure discriminator the line drops: JFrog 'The payload continues on Windows, or on Linux if it can find a mounted Windows C: drive (WSL, Docker and VM mount points)'; SafeDep 'WSL, or Linux with a Windows drive… | applied: Exposure adds Linux hosts with a mounted Windows C: drive; the similar-directory extension dropped

## Notes from the main agent

None.
