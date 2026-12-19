# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-19T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-19T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-19T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-19T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-19T0355Z-intel --diff --out work/2026-12-19T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-26/1password-employee-github-account-backend-compromise.md (update, fields body, evidence, headline, references, sources, sourcing_note, summary, tags, techniques, title)
- Run record: runs/2026-12-19/2026-12-19T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Gate result (check_run.py 2026-12-19T0355Z-intel --pre-verify at 2026-12-19T05:32:13Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 51 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 50 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 6 page(s) mark none; 6 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-19T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-19T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-11-26/1password-employee-github-account-backend-compromise: The 2026-11-25 post has no occurrence of the word verifier; it lists only 'protocol parameters (which cannot be used to access your account)'. The verifier statement ('The verifier is non-reversible, and possessing it does not give anyone… | applied: verifier half moved into the sentence cited to the root-cause report ("verifiers, which give no way to sign in"); the update post keeps the SSO or emailed-code half
- 2. F3 2026-11-26/1password-employee-github-account-backend-compromise: The cited root-cause report never says SCIM; it says 'A provisioning invite is specifically used for automated provisioning when 1Password is connected to an Identity Provider such as Okta or Microsoft’s Entra ID.' SCIM Bridge and Hosted P… | applied: Exposure line now says "automated identity-provider provisioning", the root-cause report's own wording, instead of SCIM
- 3. F3 2026-11-26/1password-employee-github-account-backend-compromise: The subject of every verb is the technical analysis, but that page carries neither 'ongoing' nor the notification: it says only 'We also engaged CrowdStrike for a full independent investigation and advise on our containment efforts' and 'w… | applied: record summary split by page: technical analysis (first use, three GitHub App keys, AI assistance), root-cause report (CrowdStrike ongoing), 2026-11-25 post (notified by 2026-12-01)
- 4. F3 2026-11-26/1password-employee-github-account-backend-compromise: (low confidence) The root-cause report's 'What we changed' list has no fix that keeps repository secrets away from workflows on unreviewed branches; the nearest items are 'moved long-lived release tokens into protected environments' and pu… | applied: the unreviewed-branch secrets item removed from the fixes list and replaced with "move long-lived release tokens into protected environments", which the root-cause report's change list carries
- 5. F3 2026-11-26/1password-employee-github-account-backend-compromise: (low confidence) The root-cause report says only 'Workflows running on the threat actor’s branch of code were able to access repository-level secrets, despite that branch being unreviewed' and 'downloaded 1Password’s repositories'; the ove… | applied: summary now names "1Password's reports of 2026-12-17"
- 6. F11 2026-11-26/1password-employee-github-account-backend-compromise: Stray comma before the citation in the Update section; drop it. | applied: stray comma before the citation dropped

## Notes from the main agent

- Acronis advisory pages are client-rendered: `.extract.txt` is a JS shell, the readable copies are `quote-bodies/*.jina.txt`. The 2026-12-17 section now follows Help Net Security's 2026-12-16 read (1.9.3.1036, one high, five medium) and points to the 2026-12-19 update for the revised build 1.9.3.1039; the 2026-12-17 record summary is append-only and says 1.9.3.1036.
- 1Password: root-cause report is `b37218f7dddbfc57.extract.txt`, technical analysis `1d46e6945cb86e74.extract.txt`, the 2026-11-25 update post `2da10ebf7215a41b.extract.txt`. Check that each clause's citation is the page that states it (verifier statement: root-cause; SSO or emailed-code half, SCIM Bridge and Hosted Provisioning, notified by 2026-12-01: update post; CrowdStrike ongoing: root-cause).
