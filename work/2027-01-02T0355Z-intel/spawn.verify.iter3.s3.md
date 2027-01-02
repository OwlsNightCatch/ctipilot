# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-02T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2027-01-02T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2027-01-02T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-02T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked.md
  - entries/2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2027-01-02T0355Z-intel --diff --out work/2027-01-02T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors.md (update, fields actions, body, cves, entities, evidence, headline, references, sources, sourcing_note, summary, title, verification)
- Run record: runs/2027-01-02/2027-01-02T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py, last run in gate.log):
  - summary: 89 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-02T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2027-01-02T0355Z-intel/verification.iter2*.findings.yaml and work/2027-01-02T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 6. F8 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated: Decision: which build to deploy and who is still exposed. The only per-branch version list in the body is the fix list of the OTHER flaw (the GHSA-275v paragraph the iteration-1 fix added), and most of those builds are still open to the ex… | applied: Exposure and actions[0] name the seven fixed releases; the other advisory's version list removed | now: "A separate Rocket.Chat advisory of 10 December describes an unauthenticated remote code execution chain (GHSA-275v-8m8g-q3wq, no CVE) in 7.9.0 to 9.1.0-rc.4 ("
- 7. F11 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated: The relative clause cannot apply to administrator accounts (an account owner does not make them), so the item gives no sign for those. The advisory says only "Review administrator accounts and recent password changes". Fix: "password chang… | applied: Detection line separates password changes from administrator accounts | now: "Application logs: password changes the account owner did not make, and administrator accounts your administrators cannot account for ("
- 12. F11 2027-01-02/chatgpt-desktop-uploaded-uncommitted-git-diffs-and-untracked: The build date is in a follow-up comment posted 2027-01-01, not in the 31 December report, and it says 'earliest verified release containing the dedicated raw-diff analytics implementation' (code inspection, no upload observed). Say 'and i… | applied: dated to the reporter's 1 January follow-up and worded as code found | now: "A second user reproduced it on a clean Linux ARM64 install and in a 1 January follow-up found the upload code from build 26.601.20914 of 2 June 2026 ("
- 13. F8 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors: iPhones on iOS 26 are in none of the three groups, and the Exposure line ('version 27 below 27.3, iPadOS 26 below 26.7.4 and iOS 13 to 18.7.2') leaves them out too. They are affected: the entry's own cves[CVE-2026-132519] says 'iOS and iPa… | applied: action and Exposure cover iOS 26 iPhones below 27.3 | now: "Update every iPhone and iPad below 27.3 to 27.3.1 or later, iPads staying on iPadOS 26 to 26.7.4 or later and devices that cannot run 27 to their latest release, possibly exposed ones after their scan, personal phones w…"
- 17. F11 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors: The entry already names two flaws the kit uses (CVE-2026-132519 and CVE-2026-113897), and this update adds two more, so 'a second flaw' miscounts: it is a second server's entry flaw. Fix: 'A second server enters through another Safari flaw… | applied: change line says a second server enters through another flaw | now: "A second server enters through another Safari flaw, CVE-2026-112615; the first server's infected pages also target iOS 13 to 18.7.2: scan those devices too."

## Notes from the main agent

None.
