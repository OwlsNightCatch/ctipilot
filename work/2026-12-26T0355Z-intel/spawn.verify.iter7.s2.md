# Brief verify.iter7.s2: cold-reader verification, iteration 7, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 7, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter7.s2.yaml. Write verification.iter7.s2.claims.yaml, verification.iter7.s2.findings.yaml and verification.iter7.s2.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter7.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/adminer-unauthenticated-remote-code-execution-through.md
  - entries/2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command.md
  - entries/2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password.md
  - entries/2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter7.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina.md (update, fields actions, body, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, title)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T06:04:05Z):
  - PASS quote-literal: 18 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 75 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 74 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 27 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter6*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter6.txt (check each fix first).

## Deltas

Iteration 6 findings on this brief's entries, numbered as in remediation.iter6.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F11 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina: In the update record summary the last 'it' reads as 15.1.2.1, the nearest noun; the certificate fix is in 15.1.2.2. Fix: 'SEPPmail released hotfix 15.1.2.2 on 25 December; unlike 15.1.2.1 it closes the GINA flaw, and it also fixes a second… | applied: record summary names which hotfix closes the flaw
- 5. F11 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina: Read on its own, this action re-enables GINA without the vendor's condition ('only re-enable GINA after the hotfix'); actions[0] carries it. Three words ('after the hotfix') after 're-enable GINA' would close it. | applied: re-enable GINA only after the hotfix
- 6. F11 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina: The line changes nothing for a team that installs 15.1.2.2 on every appliance (actions[0] and immediate_action), and 'urges upgrading' names no target (the notice's target, 15.1.2 or 15.1.2.1, is superseded). Fix: cut it. | applied: takeaway cut
- 11. F11 2026-12-26/adminer-unauthenticated-remote-code-execution-through: The advisory shows the attack under 'Apache mod_php and with nginx and php-fpm', and its proof of concept serves Adminer with 'php -S': under php-fpm the command is a child of php-fpm, not of the web server, so a parent-process rule on ngi… | applied: Detection names the PHP or web-server process
- 13. F9 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password: The entry's own cited release notes list 'Fixes an account takeover vulnerability where the password reset token was leaked in the error response for an empty-password login attempt' under 8.0.27 (Released 2026-09-30). Their 8.0.25 (2026-0… | applied: release notes put the reset-token fix in 8.0.27 (re-read); Exposure, cves and actions say so
- 15. F11 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command: The Exposure line and actions[0] ('check that `LegacyAuthEnabled` is off') state the same task twice; cut 'check that setting is off' from the Exposure line and keep the action. | applied: duplicate task cut from the Exposure line
- 16. F11 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: The Ninja Forms and Contact Form 7 floors are raised past the campaign fix to later security releases, Podlove's is not: the cited WordPress.org changelog (https://wordpress.org/plugins/podlove-podcasting-plugin-for-wordpress/) lists later… | applied: Podlove floor raised to 4.5.11, the newest release with security fixes (changelog re-read)
- 17. F11 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: For Podlove this sign is the plugin's normal behaviour (its changelog speaks of 'image downloads and resizing'), and no baseline is given; the attack's distinguishing result, a .php file under cache/podlove, is already bullet 1. Drop 'Podl… | applied: Podlove dropped from the outbound-fetch bullet
- 18. F11 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: The flaws are in the File Uploads add-on, not Ninja Forms itself (SecurityWeek: 'A critical-severity vulnerability in the File Uploads addon for the Ninja Forms WordPress plugin'), and the product page resolved from 'Ninja Forms' would sho… | applied: affected product is Ninja Forms File Uploads
- 19. F11 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: The primary describes defence evasion with no id: 'Each run inserts a random comment after the opening PHP tag. The operator labels it a "marker comment to evade hash AV".' Add T1027 (active, Obfuscated Files or Information). | applied: T1027 added

## Notes from the main agent

- https://www.mongodb.com/docs/ops-manager/current/tutorial/upgrade-ops-manager/ is an undated living page; the entry dates it with the day it was read (2026-12-26) and its sources[] publisher says "undated".
- verify_in_this_iteration: every sentence of the authentik entry against the five advisories; the three added ones carry no CVE id.
- verify_in_this_iteration: the MongoDB statement that the release notes list the reset-token fix under 8.0.27 and show none for 7.0.23.
- verify_in_this_iteration: the Proxmox port 8006 addition against StepSecurity.
