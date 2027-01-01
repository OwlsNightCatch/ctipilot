# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-01T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2027-01-01T0355Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2027-01-01T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-01T0355Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors.md
  - entries/2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2027-01-01T0355Z-intel --diff --out work/2027-01-01T0355Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-29/cve-2026-160357-hitachi-content-platform.md (update, fields actions, body, cves, summary)
- Run record: runs/2027-01-01/2027-01-01T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py, last run in gate.log):
  - summary: 83 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-01T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2027-01-01T0355Z-intel/verification.iter3*.findings.yaml and work/2027-01-01T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 3. F8 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets: The cited eSentire advisory asks to 'Review user and service principal sign-ins to the application' and, 'If user accounts signed in through the application from unfamiliar infrastructure, revoke their sessions'. The entry names service pr… | applied: user and service principal sign-ins in action and Detection, and session revocation, per eSentire | now: (no claim row held the quoted text: check the file)
- 4. F8 2026-12-29/cve-2026-160357-hitachi-content-platform: The advisory says 'keep copies of the relevant logs'; its compromise review names 'the HCP gateway access logs ... Apache Solr administrative activity' and its monitoring step 'the gateway, Solr and security logs'. A responder who follows… | applied: "gateway and Solr logs" | now: (no claim row held the quoted text: check the file)
- 5. F3 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors: (low confidence) iVerify says 'd0wnp0ur targets iPhones on iOS 27.0, 27.0.1, 27.2 and 27.2.1' and Report URI speaks of 'a vulnerable iPhone'; neither says the kit attacks iPads. iPads come in through iVerify's update advice and its FAQ hea… | applied: summary and registry summary name iPhones as the target; update advice keeps iPads | now: "An exploit kit that iVerify and Report URI call d0wnp0ur attacks unpatched iPhones on iOS 27 through websites, using a public Safari exploit. Update iPhones and iPads to 27.3.1 or later."
- 6. F9 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors: (low confidence) Report URI, which the entry also cites, says iVerify 'made a minor modification to the kit and demonstrated the ability to extract Safari cookies with high reliability'; iVerify says the exploit 'is unreliable, but it work… | applied: Report URI's "high reliability" for the modified build added and cited | now: "…in 3 of 21 attempts on a virtual iOS 27.0.1 device), and iVerify has seen no theft from any device, though a slightly modified version read Safari cookies in its tests, with high reliability according to Report URI ("
- 7. F11 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors: A device already updated cannot be scanned 'before updating', and 'every other ... scanned ones' excludes the scanned devices and then includes them (it also reads as every second device). Fix: actions[0] '... since 28 December, updated si… | applied: scan action and update action reworded | now: (no claim row held the quoted text: check the file)

## Notes from the main agent

- The DGFiP page states no date of its own: 2026-12-31 comes from its address, and "30/12/2026" on it is a template stamp.
- verify_in_this_iteration: Webmin precondition wording (analysis, Exposure, record summary) against webmin.com/security, "prior to 2.690" list.
- verify_in_this_iteration: Foxit actions[1] and first Detection bullet against eSentire.
