# Brief verify.iter5: cold-reader verification, iteration 5, role fix-check

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-29T0355Z-intel
- Iteration: 5, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-29T0355Z-intel/scope.iter5.yaml. Write verification.iter5.claims.yaml, verification.iter5.findings.yaml and verification.iter5.notes.yaml under work/2026-12-29T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-29T0355Z-intel iter5` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-29/ansible-galaxy-compromised-through-a-zero-day.md
  - entries/2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed.md
  - entries/2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code.md
  - entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md
- Run record: runs/2026-12-29/2026-12-29T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 4.
- Gate result (check_run.py 2026-12-29T0355Z-intel --pre-verify at 2026-12-29T06:04:18Z):
  - PASS quote-literal: 30 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 2 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 108 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 6 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 112 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 30 page(s) mark none; 2 not in the cache
  - summary: 88 pass · 1 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-29T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-29T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F18 2026-12-29/ansible-galaxy-compromised-through-a-zero-day: actions[0] asks for a role check but gives a failed one no consequence: escalation covers only 'a collection with an unexplained difference'. StepSecurity (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-… | applied: Ansible actions[0] now escalates on a role from an unexpected repository as well as an unexplained collection difference (StepSecurity steps 4 and 5). | now: "…and caches included. Check each role came from the expected repository, and compare collection archive SHA-256 with the checksum recorded at approval (without one, compare installed files with the publisher's git tag or…"
- 2. F3 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed: The paragraph cites only https://www.berikon.ch/_rte/information/3100099, and that update does not say the attack was targeted: it speaks of "den Cyberangriff auf den IT-Dienstleister" (its only "gezielt" is "gezielte Betrugsversuche", abo… | applied: Berikon first sentence now cites the 23 December notice, which states the attack was targeted and lists the taken data. | now: "A targeted attack on an external service provider of the Berikon electricity utility took e-mail directories with subject lines, user accounts with contact details and invoice data with amounts, due dates and payment st…"
- 3. F11 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: The bulletin (https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/) does not list "new" accounts as a sign: "Unfamiliar accounts, names that mimic an administrator's, accounts created and quickly deleted, or unexp… | applied: PaperCut actions[2] says unfamiliar or look-alike accounts, matching the bulletin. | now: "…or not, for the 29 December bulletin's signs (unfamiliar or look-alike accounts, changed administrator rights, unknown or changed scan actions, Site Servers or settings, unexpected .jar files in server/lib-ext/, a missi…"
- 4. F11 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The record summary of 2026-12-29T04:46:00Z states less than its section, which also says the flaw W3C says its attacker used now has CVE-2026-161211, rated critical and fixed in 26.12.22 (the reason title and cves changed). Fix: add to the… | applied: W3C record summary adds the CVE id, critical rating and fixed version. | now: "An update to W3C's post says it discovered a secondary intrusion of smaller scope on 26 December and has temporarily disabled more public services, publication tools among them, expecting to reopen them in early January…" | CHECK: this claim is unchanged since the finding

## Notes from the main agent

None.
