# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication.md
  - entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (improvement, fields body)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T05:07:29Z):
  - PASS quote-literal: 17 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 19 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 64 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 71 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 22 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 44. F3 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication: As written, 'up to 2026.8.6' covers everything below 2026.8.7, so the fixed 2026.5.9 reads as affected, against the upgrade advice. The cached EUVD-2026-167330 says 'before 2026.5.9 and 2026.8.0 before 2026.8.7' (the cves[] rows already sa… | applied: before 2026.5.9 and 2026.8.0 to 2026.8.6, EUVD cited
- 45. F3 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication: GHSA-6v2c says 'Anyone who can get such a source to issue a JWT with a username of their choice can act as any existing user wherever that provider's tokens are accepted'. The summary drops the attacker's precondition, so it reads as open… | applied: summary states attacker precondition
- 46. F3 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication: The advisory bounds the impersonation: 'can act as any existing user wherever that provider's tokens are accepted'. The sentence drops that bound, which is what tells a defender which applications are exposed. Fix: 'can act as that user wh… | applied: bounded to where the provider tokens are accepted
- 47. F12 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication: Both primaries are authentik's own advisories and the two EUVD records restate the VulnCheck CVE entries ('Assigner: VulnCheck', referencing the GHSA pages); VulnCheck's forward-auth advisory, read in this pass, credits the same reporters… | applied: single-source with sourcing_note
- 48. F8 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication: The detection leans on 'unexpectedly' with no baseline. The cited GHSA-6v2c gives the sign: exploitation 'turns that user's account into a service account'. Replace with 'a person's user account that has turned into a service account' (no… | applied: person account turned into service account
- 52. F3 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be: 25 December is when the notice was posted. The primary dates the event itself: 'On December 21, 2026, we detected unauthorized access' and 'unauthorized access between December 18 and December 22, 2026'. Set event_date to the incident date… | applied: event_date 2026-12-21
- 53. F17 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be: The only source is ZeroTier's statement about an intrusion into its own systems ('we detected unauthorized access to ZeroTier systems'); CyberInsider relays it. No tampered product is reported. A victim statement is reliability B, credibil… | applied: reliability B
- 59. F11 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be: Fetch-transport narration in a reader-facing field (the cited address in fact serves JSON). Cut the sentence and keep 'Only ZeroTier's own account.' | applied: fetch narration cut
- 60. F11 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be: Changes nothing: the headline, summary and first action already have every network recreated. The second half of actions[1] also repeats the Detection line. Cut the clause and keep the check in one of the two places. | partial: recreate clause cut from Detection; action keeps the bounded compromise check

## Notes from the main agent

None.
