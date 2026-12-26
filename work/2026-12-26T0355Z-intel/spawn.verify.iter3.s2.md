# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync.md (update, fields cves, evidence, headline, sources, sourcing_note, summary, tags, title, body)
  - entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md (update, fields actions, body, cves, headline, sources, summary)
  - entries/2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated.md (update, fields evidence, headline, priority, sources, summary, body)
  - entries/2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december.md (update, fields body, cves, headline, sources, summary)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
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

- 11. F11 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command: As written the flaw itself runs the commands; RedTeam says 'unauthenticated attackers with network access to the Docusnap HTTPS API can send malicious snapshots to run arbitrary system commands'. Write 'Docusnap Server flaw with public pro… | applied: headline says lets attackers run commands
- 12. F11 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated: The record summary leaves out the section's bound, 'IBM reports no observed exploitation or attempts' (NCSC: 'IBM maakt in het beveiligingsadvies geen melding van waargenomen misbruik of pogingen daartoe'). Append it to the summary so the… | applied: record summary states no observed exploitation or attempts
- 13. F3 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The John JEAN advisory never mentions PAM (no match in its text or raw page); it covers only the spiceterm and vncterm console flaws. This fire cut the half of the takeaway the page did support ('console right ... should stay with accounts… | applied: PAM takeaway kept as our advice without the John JEAN citation
- 14. F3 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The change line is wider than its section: the Update section says neither 'keep console rights with trusted accounts' nor 'move to VE 9' (only actions[1] does). StepSecurity carries both ('move to Proxmox VE 9, because Proxmox VE 8 is no… | applied: section now states move to VE 9 and keep console rights, cited to StepSecurity
- 15. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: VE 7 was added to the section, change line and actions[1] but not to the summary, so a VE 7 operator reads it as not concerned. StepSecurity's table: 'Proxmox VE 7 (bullseye) | spiceterm 3.2-2, vncterm 1.7-1 | No fixed package found', as o… | applied: summary names VE 8 and 7
- 16. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The rewritten summary dropped who can use the console flaws. Proxmox: they 'allowed an authenticated attacker with access to such consoles to run arbitrary code as root user on the host'. Write 'console flaws that let users with console ac… | applied: summary says users with console access
- 17. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: 27.5 billion is StepSecurity's threshold for the buffer to come out too small, not its sign to hunt for. Its command lists requests 'above one billion pixels, far beyond any real window', and 'From about 13.7 billion ... the allocation fai… | applied: Detection threshold is one billion pixels, StepSecurity filter
- 18. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: Dropped condition. StepSecurity says 'Block port 3128 from untrusted networks and users' and 'It also blocks SPICE access to virtual machines'; a flat block cuts SPICE for administrators too. Write 'block port 3128 from untrusted users and… | applied: port 3128 block limited to untrusted users and networks
- 21. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: The record summary states less than its section: it omits that consoles opened before an upgrade keep the old code until closed, that blocking port 3128 covers only SPICE, and that the xterm.js default is no mitigation. Add a clause for th… | applied: record summary carries the console, port and xterm.js points

## Notes from the main agent

None.
