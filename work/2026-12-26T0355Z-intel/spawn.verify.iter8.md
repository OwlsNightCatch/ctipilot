# Brief verify.iter8: cold-reader verification, iteration 8, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 8, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-26T0355Z-intel/scope.iter8.yaml. Write verification.iter8.claims.yaml, verification.iter8.findings.yaml and verification.iter8.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter8` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication.md
  - entries/2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins.md
  - entries/2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce.md
  - entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 7.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T06:10:37Z):
  - PASS quote-literal: 18 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 75 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 74 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 27 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter7*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter7.txt (check each fix first).

## Deltas

Iteration 7 findings on this brief's entries, numbered as in remediation.iter7.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F14 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication: No page says this of the releases' other flaws, and the analysis itself says they fix 'several security flaws'. The same releases fix GHSA-9r9v-255q-7ffr (25 November, High), which needs none of those: 'Only users who can create or edit Ku… | applied: the clause now covers only the four other flaws the entry describes
- 2. F8 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication: Dropped condition. GHSA-j3px-vjgh-6p6f: 'Only proxy providers with Unauthenticated Paths or Unauthenticated URLs entries that match more than an exact path are affected', and the workaround is to 'limit Unauthenticated Paths and Unauthenti… | applied: Unauthenticated URLs added to the sentence and to actions[1]
- 3. F11 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce: This run's cut of the triage clause left a space before the full stop ('this path .'). Delete the space. | applied: stray space removed
- 4. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The added parenthesis sits inside the xterm.js clause and splits it from its 'since' reason, so 8006 reads as the answer to the xterm.js point. StepSecurity ties 8006 to the other flaws ('CVE-2026-157866 and CVE-2026-157310 are reached thr… | applied: port 8006 note moved next to the port 3128 clause
- 5. F11 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: Under PHP-FPM these commands are children of php-fpm, not of the web server, so a parent-process rule on nginx or Apache misses them. Censys names no parent ('The Locate and Filter scripts run id; uname -a and pwd; id -u on the site. They… | applied: bullet names the PHP or web-server process; the unbaselined outbound-fetch half cut

## Notes from the main agent

None.
