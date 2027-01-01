# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-01T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2027-01-01T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2027-01-01T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-01T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-01/cve-2026-160458-cinc-server-and-chef-infra-server-account.md
  - entries/2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2027-01-01T0355Z-intel --diff --out work/2027-01-01T0355Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md (update, fields affected_products, body, cves, sources)
  - entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md (update, fields actions, affected_products, body, cves, headline, sources, summary, techniques)
- Run record: runs/2027-01-01/2027-01-01T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 3, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 3.
- Gate result (check_run.py, last run in gate.log):
  - summary: 83 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-01T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2027-01-01T0355Z-intel/verification.iter3*.findings.yaml and work/2027-01-01T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F9 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: The sudo-login fix left this sentence in place. The entry's Exposure line now says 'Sudo logins expose it too', and https://webmin.com/security/ (2.690 list) says 'Webmin also allows sudo logins or logins by Unix users without a Webmin acc… | applied: the "only when" sentence replaced: the fix commit names PAM-only users, the security page adds sudo logins | now: (no claim row held the quoted text: check the file)
- 2. F8 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: The record summary does not state what its section now states: 'Besides PAM-only users, sudo logins also open the login bypass fixed in 2.690' (added after iteration 2). That widens who was exposed, so who has to check logs for earlier use… | applied: record summary states that sudo logins also open the bypass | now: (no claim row held the quoted text: check the file)
- 8. F11 2027-01-01/cve-2026-160458-cinc-server-and-chef-infra-server-account: 'it' reads as the key alone, while the advisory says 'If its email address, password or key looks changed, or you aren't sure, write to security@cinc.sh before changing anything' and the entry's own Detection line sends the reader to look… | applied: "email address, password or key" | now: "Do not delete or replace `pivotal`'s key, which `cinc-server-ctl` signs in with; if its email address, password or key looks changed, write to Cinc before changing anything ("

## Notes from the main agent

- The DGFiP page states no date of its own: 2026-12-31 comes from its address, and "30/12/2026" on it is a template stamp.
- verify_in_this_iteration: Webmin precondition wording (analysis, Exposure, record summary) against webmin.com/security, "prior to 2.690" list.
- verify_in_this_iteration: Foxit actions[1] and first Detection bullet against eSentire.
