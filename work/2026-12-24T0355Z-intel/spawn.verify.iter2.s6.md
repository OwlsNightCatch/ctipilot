# Brief verify.iter2.s6: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-24T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-24T0355Z-intel/scope.iter2.s6.yaml. Write verification.iter2.s6.claims.yaml, verification.iter2.s6.findings.yaml and verification.iter2.s6.notes.yaml under work/2026-12-24T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-24T0355Z-intel iter2.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-24T0355Z-intel --diff --out work/2026-12-24T0355Z-intel/verify.iter2.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title, verification)
- Run record: runs/2026-12-24/2026-12-24T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-24T0355Z-intel --pre-verify at 2026-12-24T05:07:35Z):
  - PASS quote-literal: 27 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 127 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 19 source date(s) match the publication date their page marks; 30 page(s) mark none; 4 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-24T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-24T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-24T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 37. F8 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs: The attack chain the release notes describe is missing, and Detection depends on it: "As the contents of pull requests are exposed in the base repository, and future pull requests could exploit their presence as a base branch, it was possi… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 38. F11 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs: The sentence asks for a rebuild without naming the flaw it closes: the release notes say "issue search from anonymous users leaks issues in public repos with private owners". Add that the rebuild closes this anonymous leak. | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 39. F11 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs: The syntax makes the attacker "work through" Actions. The post says the vulnerability (which needs a signed-in actor) is reached through Forgejo Actions. Reword, for example "says the flaw is reached through Forgejo Actions and needs a sig… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 40. F11 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs: "up to 17.0.5" can read as including the fixed release; the CVE record says "16.x before 17.0.5". Use "before". | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 41. F11 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs: A use is not a contributor. Write "the only use described is by a Forgejo contributor against the Forgejo organisation on Codeberg". | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 61. F3 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: The Detection sentence ends on a CERT-FR citation but opens with 'A key enrolled this way survives a patch'. The CERT-FR advisory gives only the exploitation date, a workaround pointer and 'see the vendor bulletin'; it says nothing about e… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 62. F3 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: The record summary has CCB itself urging revocation. CCB urges updating with highest priority; the audit-and-revoke advice is Evidian's, which CCB relays ('Evidian also recommends ...'), as this fire's section correctly says. Fix: 'and rel… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 65. F8 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: CERT-FR ('Mesure de contournement provisoire') says interim workarounds are published and links the CVE record JSON. That record (cve-record lookup, not citable itself) gives a workaround (on each WAM Authentication Server a RewriteRule th… | partial: CERT-FR's pointer to the published workaround added to the action and the new section; the fixed builds and the API path are only in the CVE record, which is not citable
- 66. F18 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: The interim step 'restrict the WebAuthn/FIDO2 API to trusted networks' is on no cited page. CERT-FR instead points to a published workaround, which blocks the whole webauthn API path and locks the registration service rather than allow-lis… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 70. F11 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: '(translated from French)' is quote-labelling left in running prose; nothing is quoted there. Fix: drop the parenthesis. | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim

## Notes from the main agent

- IBM's bulletin node/7301977 writes the CVE-2026-16995 base score as "9"; the entry's 9.0 is the same value, not a defect.
- The GitLab issue page for CVE-2026-137688 marks no publication date; finding 32 was declined for that reason.
