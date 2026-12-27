# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-27T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-27T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-27T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-27T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-27T0355Z-intel --diff --out work/2026-12-27T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm.md (correction, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title, verification)
  - entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md (update, fields body, evidence, summary, tags, techniques)
- Run record: runs/2026-12-27/2026-12-27T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-27T0355Z-intel --pre-verify at 2026-12-27T05:12:11Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 3 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 45 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 20 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 6 page(s) mark none
  - summary: 81 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-27T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-27T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-27T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be: Undated publisher revision. The FAQ is a second update on the page, stamped reported_at 2026-12-27T03:00Z in the page's JSON (the first notice is 2026-12-25T01:00Z), yet the clause says only 'A later FAQ' under a 25 December citation. Fix:… | applied: clause now names the post's second update, a FAQ (the date is in the page JSON as an epoch only, so prose names the update, not a date)
- 2. F3 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be: Same undated revision in this fire's section. The self-hosted statement in the sentence before it comes from the same 27 December FAQ update (PAFJ5FI) and reads as if it were in the 25 December notice. Fix: 'ZeroTier's FAQ update of 27 Dec… | applied: section and record summary name the second update
- 9. F11 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be: The record summary omits the other delta of the section (initial analysis points to a zero-day in Legacy Central, now patched), which also drove the new zero-day tag and T1190. Fix: add that sentence to the summary. | applied: record summary carries the zero-day sentence
- 10. F8 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication: No sentence or action says the 26.0.7/25.0.14 upgrade does not protect against the current PaperCut attacks. PaperCut's 24 December advance notice (https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-fo… | applied: 24 December advance notice added as source; takeaway and action carry the block until 26.0.8/25.0.15
- 11. F9 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication: The entry gives only the 17 December bulletin ("we are not aware of any of them being actively exploited"), but PaperCut's later notice of 24 December (https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-schedule… | applied: main text qualifies the bulletin statement with the later notice, names no CVE
- 12. F16 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication: Plainly clears the high bar: PaperCut NG/MF is widely deployed print management, the flaw is unauthenticated and affects the default allowed-addresses value (*), Previdian reports attempts since 18 December ("Prioritize patching and hunt f… | applied: priority high: unauthenticated, default setting, attempts reported, fix needs a configuration change
- 13. F8 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication: 18 December is only when Previdian's sensors first saw attempts; no source bounds compromise there (the flaw was disclosed on 10 December, the 26.0.7 fix shipped 23 November), so the date narrows the compromise check. Fix: drop "since 18 D… | applied: "since 18 December" removed from Detection
- 14. F8 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication: The bulletin's "If you can't upgrade straight away" table gives an interim step for CVE-2026-94182: "Restrict auth.release-station.allowed-addresses (reduces exposure; upgrade still required)". The action ties that setting to one maintenan… | applied: action leads with the allowed-addresses restriction
- 15. F11 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication: The Defender takeaway repeats actions[0] ("as that setting disconnects them until then"), and "the second setting" is never introduced in the body (only auth.release-station.allowed-addresses is named there). Cut it. | applied: duplicate takeaway replaced
- 23. F8 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm: This correction cut every affected range and fix statement from the analysis (word diff: 'CVE-2026-80325 affects PingIDM 7.3.0 to 7.3.3 ... upgrading to one of them requires a configuration update'), so no prose says which releases are 'li… | applied: affected ranges and configuration update restored in Exposure
- 24. F11 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm: The entry states no deadline and a KEV due date never bound Swiss readers (check 18: no KEV/BOD due date as a reason to act; the CISA page says BOD 26-04 applies only to FCEB agencies); the configuration-update clause repeats actions[0]. C… | applied: takeaway cut
- 25. F11 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm: 'this alert' has no antecedent in the prose (the sentence that named the 4 December listing was cut). Write 'with its alert of 4 December'. | applied: alert named as antecedent, no date token the page lacks
- 26. F11 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm: A current-state clause on a revised page cited by its 2 December publication date; both EUVD records print 'updated Dec 21, 2026', after CISA's removal. Write 'ENISA's records, updated 21 December, still carry ...'. | applied: "updated 21 December"

## Notes from the main agent

Delta checks for this pass:
- ZeroTier: prose now names the post's second update (a FAQ) instead of dating it; the date exists only as an epoch in the page JSON.
- PaperCut: the advance notice of 24 December was added as a source; priority raised to high; check the action and takeaway against both PaperCut pages.
