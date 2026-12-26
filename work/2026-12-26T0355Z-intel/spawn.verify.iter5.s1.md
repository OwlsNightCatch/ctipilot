# Brief verify.iter5.s1: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter5.s1.yaml. Write verification.iter5.s1.claims.yaml, verification.iter5.s1.findings.yaml and verification.iter5.s1.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter5.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/adminer-unauthenticated-remote-code-execution-through.md
  - entries/2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition.md
  - entries/2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter5.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md (update, fields actions, body, cves, headline, sources, sourcing_note, summary)
  - entries/2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december.md (update, fields affected_products, body, cves, entities, headline, sources, summary)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 4, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - Backlog: eight open rows published or recorded and one (amendes.gouv.fr) dropped, all moved to Struck.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T05:35:54Z):
  - PASS quote-literal: 17 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 70 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 72 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 24 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F4 runs/2026-12-26/2026-12-26T0355Z-intel.md: False for the amendes.gouv.fr row. state/coverage_backlog.md (this fire's diff) marks it 'published on 2026-12-26 as `2026-12-26/amendes-gouv-fr-anssi-confirms-compromise-of-french-fine` by `2026-12-26T0355Z-intel`', but no such file exist… | applied: backlog amendes row rewritten as dropped; run note now says eight published or recorded, one dropped
- 5. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: (low confidence) The cited PSA-2026-00132-1 (post-878807) limits its write to 'containers using host-managed DHCP'; the body and Exposure drop that condition. The wording is partly saved by PSA-2026-00131-1 (post-878806, uncited, read this… | applied: DHCP and suspend-mode conditions added to the body and Exposure, PSA-2026-00131-1 (post-878806) added and cited
- 6. F8 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: (low confidence) The StepSecurity post cited by this update gives a runnable check for that flaw which the Detection line lacks: 'check /etc/pve/sdn/subnets.cfg ... If an entry has shell characters such as ; or $ in that name, treat every… | declined: optional check with no reported exploitation, and the update section is at its bound
- 8. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: sourcing_note was not revised with this update: the VE 8/7 status (headline, summary, actions[1], change line), the one-billion-pixel resize sign, the port 3128 and open-console advice now come from StepSecurity, which the note does not na… | applied: sourcing_note names StepSecurity
- 9. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: This update replaced the published hunt sign ('width above 2560 or a height above 1440') without the section or record summary saying so. A team that hunted on the old sign should learn that sizes just above 2560 by 1440 occur in normal us… | declined: Detection states the current sign; the earlier sign only over-matched and the section is at its bound
- 11. F18 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition: The tail of actions[1] is an open-ended hunt with no sign or baseline (it repeats Rocket's 'review access and network logs for unusual activity'), while the entry's Detection line already states the sign. Fix: cut the clause, or bound it,… | applied: open-ended log review replaced with a bounded network-log check
- 12. F3 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition: (low confidence) Rocket's update puts CVE-2026-155261 among the RTE Web flaws only ('RTE Web 10.3.1.5 ... fixes the RTE Web vulnerabilities, including CVE-2026-155261'; 'WDM 10.3.1.5 ... fixes the WDM vulnerabilities'), and the CVE record… | applied: cves fixed is now RTE Web 10.3.1.5 only; Rocket's update lists this CVE under RTE Web
- 13. F3 2026-12-26/adminer-unauthenticated-remote-code-execution-through: The cited Hacker News page does not make rotation conditional on a file change. It says to compare the files and 'change database logins that were created during an installation that may have been tampered with'. 'if they changed' turns th… | applied: rotation no longer conditional on an observed file change (The Hacker News passage re-read)
- 14. F8 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: (low confidence) The update carries no change.line. The entry as published on 25 December said the 26.10 backport was still in preparation, so a team that had worked it now has something new to do: install 2.3-50ubuntu1.1 on Ubuntu 26.10 a… | declined: the record tool refuses a change kind on a notable entry; the earlier "update or remove anacron" covers the work
- 15. F8 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: (low confidence) This fire's rewrite dropped the condition 'from a file a local user places' from the summary. The cited CNA record says it is 'exploitable by a user able to create /tmp content that matches a specific SHA-256 hash' and tha… | applied: summary restores the local planted-file condition
- 16. F11 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: The new headline, cves fixed field and section now name Kali, and the cited Tenable page says 'Affected versions reached Kali Linux', but affected_products still lists only Debian and Ubuntu and no sentence of the entry says Kali shipped a… | applied: Kali Linux added to affected_products and entities (Tenable)
- 22. F8 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: Detection omits `.phar`, which the cited Censys page shows ran attacker code: the Ninja Forms scan row for site 7 is 'EXEC | [site 7] | ... /wp-content/uploads/ninja-forms/tmp/<name>.phar', and the .htaccess override turns execution on for… | applied: .phar added to the Detection bullet
- 23. F8 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins: Dropped condition on CVE-2026-5718: the cited EUVD record says the flaw 'occurs when custom blacklist types are configured' (CVSS AC:H). The Exposure line says every version up to 1.3.9.7 is exposed. Name the condition, for example 'up to… | applied: custom-blacklist condition added to Exposure and cves affected (EUVD record re-read)

## Notes from the main agent

- https://www.mongodb.com/docs/ops-manager/current/tutorial/upgrade-ops-manager/ is an undated living page; the entry dates it with the day it was read (2026-12-26) and its sources[] publisher says "undated".
- verify_in_this_iteration: the MongoDB 7.0 upgrade path (action and Exposure sentence) against that upgrade guide.
- verify_in_this_iteration: Docusnap sentences sourced to https://blog.redteam-pentesting.de/2026/docusnap-deserialization/ (privileged AD account, LegacyAuthEnabled) and the new Detection line against the advisory.
- verify_in_this_iteration: the Proxmox suspend-mode condition against post-878806 and the DHCP condition against post-878807, and the shortened Exposure line for any lost condition.
