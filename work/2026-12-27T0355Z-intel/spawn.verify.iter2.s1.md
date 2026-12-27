# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-27T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-27T0355Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-27T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-27T0355Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-27/freshworks-intruder-reached-freshdesk-production-databases.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-27T0355Z-intel --diff --out work/2026-12-27T0355Z-intel/verify.iter2.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags)
- Run record: runs/2026-12-27/2026-12-27T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 1, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - borderline-drop: Apinizer API gateway CVE-2026-160189, CVE-2026-160190 and CVE-2026-160191 — the CNA records name a weakness class for each (signature verification, missing authentication, hard-coded key) and versions before 2027.01.02 as affected, with no proof of concept, exploitation or vendor…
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

- 3. F3 2026-12-27/freshworks-intruder-reached-freshdesk-production-databases: The FAQ names two categories: '1. Credential and secret exposure: Customer data and authentication-related information' and '2. Customer content exposure: Primarily support ticket subjects, bodies, and, in some cases, associated conversati… | applied: two categories stated separately, "primarily" on customer content only
- 4. F4 runs/2026-12-27/2026-12-27T0355Z-intel: False. The TR-CERT CNA records name the mechanism of each: -160189 'Improper verification of cryptographic signature', -160190 'Missing authentication for critical function' (title: Cache Module), -160191 'Use of hard-coded cryptographic k… | applied: run-record drop line states the weakness class and fixed version per CNA record
- 5. F8 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: Dropped condition. This fire's rewrite removed the one limit on who can exploit it (the previous summary said 'an attacker intercepting the traffic could forge ...'); a reader now sees an actively exploited, unpatched SMB flaw with no hint… | applied: summary restores the on-path attacker condition
- 6. F8 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: Dropped condition on the primary mitigation: enforced encryption does not protect sessions already open. MSRC ADV260003: 'The change takes effect immediately; however, a reboot is recommended to protect sessions established before the chan… | applied: reboot for open sessions added to the encryption step
- 7. F11 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: The '(translated from Italian)' tag is on a paraphrase, not a quotation, and covers 'names no actor or victim', which is the composer's observation, not something CSIRT Italia wrote. It appears in the body, the Update section and the recor… | applied: translation marker removed from paraphrases, SMB and konfipay (class sweep)
- 8. F11 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: The record summary states less than its section: it omits that Microsoft's advisory, read on 27 December, still marks the flaw 'Exploited: No' and lists no Windows update. Fix: add that clause to the summary. | applied: record summary carries the "Exploited: No" clause

## Notes from the main agent

Delta checks for this pass:
- ZeroTier: prose now names the post's second update (a FAQ) instead of dating it; the date exists only as an epoch in the page JSON.
- PaperCut: the advance notice of 24 December was added as a source; priority raised to high; check the action and takeaway against both PaperCut pages.
