# Brief verify.iter5: cold-reader verification, iteration 5, role fix-check

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-01T0355Z-intel
- Iteration: 5, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2027-01-01T0355Z-intel/scope.iter5.yaml. Write verification.iter5.claims.yaml, verification.iter5.findings.yaml and verification.iter5.notes.yaml under work/2027-01-01T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-01T0355Z-intel iter5` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors.md
  - entries/2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets.md
- Run record: runs/2027-01-01/2027-01-01T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 4.
- Gate result (check_run.py, last run in gate.log):
  - summary: 83 pass · 0 warn · 11 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-01T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2027-01-01T0355Z-intel/verification.iter4*.findings.yaml and work/2027-01-01T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 2. F3 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors: Introduced by the iter3 fix (delta 6): Report URI replaced the iVerify citation for the whole sentence. The Report URI page has no 3 of 21, no harmless file, no unreliability and no "no theft"; it also now covers the uncited "keychain item… | applied: iVerify citation restored on the clauses it supports, Report URI's kept on its own clause | now: "…unreliable (a harmless system file was uploaded in 3 of 21 attempts on a virtual iOS 27.0.1 device), and iVerify has seen no theft from any device, though a slightly modified version read Safari cookies in its tests ("
- 3. F3 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets: eSentire, the source of this step, says "If user accounts signed in through the application from unfamiliar infrastructure, revoke their sessions" (https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-micro… | applied: "from infrastructure unfamiliar for that user", matching eSentire | now: "…applications, first those with an Azure role, mail or write permission, revoke sessions of users who signed in through them from infrastructure unfamiliar for that user, and export the logs before retention expires."

## Notes from the main agent

None.
