# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition.md
  - entries/2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication.md
  - entries/2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins.md
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T05:15:36Z):
  - PASS quote-literal: 17 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 64 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 72 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 22 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: The fix changed "including" to "with", so the hunt is now limited to the three fallback extensions. Censys: "The scripts retry uploads as .PHTML, .php7, and .php. when a site rejects .php." Its webshell records for sites 1, 3 and 4 are pla… | applied: Detection lists .php and the fallback extensions for sites rejecting .php
- 2. F14 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: The rewording made in this remediation is false. The Censys page also lists no CVE for File Manager ("**File Manager, no CVE.**"), and its table gives "None" for File Manager, WP Event Aggregator, Bricksforge and Product Input Fields for W… | applied: says Censys lists no CVE for the Locate and Filter flaw
- 3. F8 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: The outbound sign is given to Podlove only, and the Locate and Filter process sign is missing. Censys: "The Locate and Filter scripts run id; uname -a and pwd; id -u on the site. They then download the webshell with wget or curl." A hunter… | applied: outbound and spawned-process signs given to Locate and Filter
- 4. F3 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition: The previous finding is recorded as 'applied: names the 22 December update', but the text names no date. The fix and version come only from the page's 'UPDATE 12/22/2026'; the 16 December text under the same label says 'fixes are in develo… | applied: names the 12/22/2026 update as the page writes it
- 6. F14 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition: (low confidence) 'alone' overstates: the CVE record for CVE-2026-155261 also carries CISA's SSVC decision 'Exploitation: active' (role CISA Coordinator, 2026-12-17), and Rocket's own wording is 'reported exploitation'. It may rest on Rocke… | applied: "alone" dropped

## Notes from the main agent

None.
