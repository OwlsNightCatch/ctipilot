# Brief verify.iter6: cold-reader verification, iteration 6, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T0355Z-intel
- Iteration: 6, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-20T0355Z-intel/scope.iter6.yaml. Write verification.iter6.claims.yaml, verification.iter6.findings.yaml and verification.iter6.notes.yaml under work/2026-12-20T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-20T0355Z-intel iter6` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md
- Run record: runs/2026-12-20/2026-12-20T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 5.
- Gate result (check_run.py 2026-12-20T0355Z-intel --pre-verify at 2026-12-20T05:27:14Z):
  - PASS quote-literal: no web-sourced evidence quotes added by this run
  - PASS citation-cve: 18 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 21 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 97 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 13 page(s) mark none; 1 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-20T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: https://www.samba.org/samba/security/CVE-2026-125632.html says 'change the affected passwords, including the machine account passwords of domain controllers and, on Active Directory domains, the krbtgt password (twice)'. The entry drops bo… | applied: Samba credential-reset clause restored to the advisory's bounds: the domain controllers' machine-account passwords and, on AD domains, the krbtgt password twice (passage re-read on the cached CVE-2026-125632 page)
- 2. F8 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The Detection line carries no telemetry for the headline pre-auth AD DC LDAP flaws although their advisories describe observable behaviour. CVE-2026-135113 page: 'This crashes the process, and it may allow the execution of code as root. Th… | applied: Samba Detection gains one cited clause: repeated LDAP server process crashes and restarts on domain controllers point to attempts at CVE-2026-135113 and CVE-2026-142149 (both pages re-read: crash, restart after a crash, worker processes ta…

## Notes from the main agent

- verify_in_this_iteration: delta 2, the new Detection clause against the cached CVE-2026-135113 and CVE-2026-142149 pages (crash, restart after a crash, worker processes taken down); delta 1, the credential-reset clause against the cached CVE-2026-125632 page.
