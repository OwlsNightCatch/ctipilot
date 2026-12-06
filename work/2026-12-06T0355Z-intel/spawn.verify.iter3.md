# Brief verify.iter3: cold-reader verification, iteration 3, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T0355Z-intel
- Iteration: 3, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-06T0355Z-intel/scope.iter3.yaml. Write verification.iter3.claims.yaml, verification.iter3.findings.yaml and verification.iter3.notes.yaml under work/2026-12-06T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-06T0355Z-intel iter3` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix.md
- Run record: runs/2026-12-06/2026-12-06T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
- Gate result (check_run.py 2026-12-06T0355Z-intel --pre-verify at 2026-12-06T04:38:07Z):
  - PASS quote-literal: 1 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: no cited clause names a CVE id
  - PASS citation-tokens: 15 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 3 source date(s) match the publication date their page marks; 1 page(s) mark none
  - summary: 64 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-06T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-06T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-06T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix: The cited RemoteToHome page (https://github.com/RemoteToHome-io/gl-security-incident-2026) gives the state-file boundary as '20 November 2026 or later' in its signs table and then widens it in the same row: 'The first calls we know of were… | applied: Confirmed on the RemoteToHome page (signs table: "Added 27 November 2026: a file dated 19 November counts too"): the Detection line now says the state file is dated 2026-11-19 or later.
- 2. F3 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix: (low confidence) BleepingComputer (https://www.bleepingcomputer.com/news/security/hackers-exploit-glinet-cloud-flaw-to-infect-routers-kvm-devices/) writes 'replacing the legitimate netstat utility with a modified shell script that filters… | applied: (low confidence) Confirmed on the BleepingComputer page ("potentially hiding the malware's communications"): the clause now says the script filters the server out of netstat's output, potentially hiding it from administrators.

## Notes from the main agent

None.
