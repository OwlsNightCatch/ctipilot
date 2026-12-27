# Brief verify.iter4: cold-reader verification, iteration 4, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-27T0355Z-intel
- Iteration: 4, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-27T0355Z-intel/scope.iter4.yaml. Write verification.iter4.claims.yaml, verification.iter4.findings.yaml and verification.iter4.notes.yaml under work/2026-12-27T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-27T0355Z-intel iter4` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised.md
  - entries/2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm.md
  - entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md
- Run record: runs/2026-12-27/2026-12-27T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 3.
- Gate result (check_run.py 2026-12-27T0355Z-intel --pre-verify at 2026-12-27T05:26:37Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 3 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 45 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 18 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 6 page(s) mark none
  - summary: 81 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-27T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-27T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-27T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be: The revision carries no date, and the only date beside it is the 25 December post label. The page data gives the FAQ update reported_at 1798340400000 (2026-12-27 03:00 UTC) and the first notice 1798160400000 (2026-12-25 01:00 UTC), so a re… | applied: both mentions say the FAQ was added two days after the first notice (page data: 50 hours); no date token the page does not print
- 2. F11 2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised: (low confidence) S-EDV says "geplante Übertragungen aus ERP und Buchhaltung stoppen, damit sich nach der Rückkehr des Dienstes keine alten Aufträge stauen". The entry drops the purpose and can read as stopping all scheduled payments. Fix:… | applied: purpose and target of the stop step restored
- 3. F11 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm: "authenticated or lower-privileged" reads as two alternatives, although a lower-privileged user is authenticated too; the records say "an authenticated user" (CVE-2026-80325) and "a lower privileged user" (CVE-2026-80326). Fix: "An attacke… | applied: "a user account; low privileges are enough", cited to CCB

## Notes from the main agent

None.
