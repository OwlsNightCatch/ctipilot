# Brief verify.iter5: cold-reader verification, iteration 5, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T1406Z-audit
- Iteration: 5, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-06T1406Z-audit/scope.iter5.yaml. Write verification.iter5.claims.yaml, verification.iter5.findings.yaml and verification.iter5.notes.yaml under work/2026-12-06T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-06T1406Z-audit iter5` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited.md
  - entries/2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day.md
- Run record: runs/2026-12-06/2026-12-06T1406Z-audit.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
- Audit report: docs/audits/2026-12-06-quality-audit.md is yours only where a fix moved a fact it states.
- Gate result (check_run.py 2026-12-06T1406Z-audit --pre-verify at 2026-12-06T17:04:06Z):
  - PASS quote-literal: 5 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 10 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 36 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 3 source date(s) match the publication date their page marks; 6 page(s) mark none; 2 not in the cache
  - summary: 66 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-06T1406Z-audit <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-06T1406Z-audit/verification.iter4*.findings.yaml and work/2026-12-06T1406Z-audit/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F3 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day: The cited GitHub advisory lists the affected range as 'Package: other cacti/cacti · affected <= 1.2.31 · patched 1.2.32' (HTML 'Affected versions <= 1.2.31'), and Previdian writes '1.2.31 and earlier, according to the vendor advisory'. The… | applied: Cacti Exposure line: "Cacti Core 1.2.31 and earlier" (GitHub advisory GHSA-5x85-g4vc-gq53: "affected <= 1.2.31", patched 1.2.32)
- 4. F11 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited: (low confidence) The wording can be read as Huntback publishing the module's code; Huntback's post is an analysis of it and says 'We do not reproduce the exploit request'. Suggest 'published on 2026-12-04 an analysis of the Zimbra module o… | applied: (low confidence) Zimbra section: Huntback published "an analysis of" the Zimbra module (its post says "We do not reproduce the exploit request")

## Notes from the main agent

None.
