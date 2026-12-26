**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:09:22Z · ended_at=2026-12-26T05:13:33Z · duration_seconds=251

## Verification report: 2026-12-26T0355Z-intel (iter2.s6, role post-fix)

### Deltas

- #28 (F12, MongoDB single-source): confirmed fixed; verification single-source and sourcing_note names MongoDB, CERT-FR/release-note sentence holds.
- #29 (F3, 'local' dropped): confirmed fixed in summary and headline.
- #30 (F8, 'unexpected' baseline): baseline added, but the new wording limits resets to administrator accounts, which narrows the source (new F8).
- #35 (F3, repository not named): confirmed fixed in the section and record summary.
- #36 (F3, repository in this sentence): confirmed fixed in summary, change line, record summary, section and actions[1].
- #37 (F18, action 0 scope): confirmed fixed (VE 9).
- #38 (F8, VE 7 and port 3128): VE 7 present in section, change line and actions[1] but not in summary or headline; 3128 block lost 'from untrusted' in actions[1] (two new F8).
- #39 (F8, open consoles): confirmed fixed in actions[0] and the section.
- #40 (F8, Detection overflow threshold): benign-window and pre-upgrade text confirmed; the 27.5 billion threshold is not the source's hunting sign (new F8).
- #41 (F11, summary parse): sentence parses now, but the rewrite dropped the console-access condition (new F8).
- New defects from this fire's edits: takeaway left citing John JEAN for PAM advice (F3); change line wider than its section (F3).

### F3 Citation does not support the claim

#1 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · claim 8cdcb8a323 · "**Defender takeaway:** update now, PAM fixes first on nodes whose web interface others can reach ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/))."
  The John JEAN advisory never mentions PAM (no match in its text or raw page); it covers only the spiceterm and vncterm console flaws. This fire cut the half of the takeaway the page did support ('console right ... should stay with accounts that are trusted with the host') and left its citation on the PAM advice. Delete the takeaway (actions[0] already says to update), or keep it without this citation.
  class: attribution

#2 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · claim b3601d41ec · "No fixed VE 8 or 7 console packages found in pve-no-subscription; keep console rights with trusted accounts and move to VE 9. (change.line)"
  The change line is wider than its section: the Update section says neither 'keep console rights with trusted accounts' nor 'move to VE 9' (only actions[1] does). StepSecurity carries both ('move to Proxmox VE 9, because Proxmox VE 8 is no longer supported'; 'keep those privileges with people you would trust with root'). Add that one cited sentence to the section.
  class: fix

### F8 Needs more research

#3 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "StepSecurity found no fixed VE 8 console packages in pve-no-subscription. (summary; headline: 'no VE 8 console fix in no-subscription repo')"
  VE 7 was added to the section, change line and actions[1] but not to the summary, so a VE 7 operator reads it as not concerned. StepSecurity's table: 'Proxmox VE 7 (bullseye) | spiceterm 3.2-2, vncterm 1.7-1 | No fixed package found', as of December 24. Replace the sentence with 'StepSecurity found no fixed console packages for VE 8 or 7 in pve-no-subscription on 24 December.'
  class: scope

#4 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "and console flaws giving root; none reports exploitation. (summary)"
  The rewritten summary dropped who can use the console flaws. Proxmox: they 'allowed an authenticated attacker with access to such consoles to run arbitrary code as root user on the host'. Write 'console flaws that let users with console access run code as root'.
  class: scope

#5 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "a `spiceterm_resize` line with width times height above about 27.5 billion (Detection line)"
  27.5 billion is StepSecurity's threshold for the buffer to come out too small, not its sign to hunt for. Its command lists requests 'above one billion pixels, far beyond any real window', and 'From about 13.7 billion ... the allocation fails, which crashes the console instead', so attempts in that range are missed. Replace with 'width times height above one billion (StepSecurity's hunting filter)'; keep 27.5 billion, if wanted, as the size that overflows.
  class: scope

#6 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "and block port 3128 (SPICE path only). (actions[1])"
  Dropped condition. StepSecurity says 'Block port 3128 from untrusted networks and users' and 'It also blocks SPICE access to virtual machines'; a flat block cuts SPICE for administrators too. Write 'block port 3128 from untrusted users and networks (SPICE path only)'.
  class: actions

#7 · 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password · "Upgrade Ops Manager to 8.0.29 or 9.0.3, and 7.0 installations to 7.0.23. (actions[0])"
  7.0.23 is a dead end. The cited release notes say 'This is the final release of Ops Manager 7.0 ... reached end of life (EOL) ... Upgrade to at least Ops Manager 8.0 immediately', and the cited alerts page lists 7.0.23 itself as affected by further flaws (CVE-2026-87110, unauthenticated: '7.0.0 affects 7.0.23 and prior versions'). Write 'and move 7.0 installations (end of life) to 8.0.29 or later; 7.0.23 closes CVE-2026-159120 only as a stopgap'.
  class: fix

#8 · 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password · "for password resets on administrator accounts that their holders did not request (Detection line)"
  The fix for the earlier 'unexpected' wording narrowed the sign to administrators. The flaw resets any local user (BleepingComputer: 'reset the password of any local user'; its log check says 'unexpected password reset events' without that limit; the entry's own summary says 'another local user's password'). Write 'for password resets on any local account that its holder did not request'.
  class: scope

### F11 Editorial / less-is-more flags

#9 · 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw · "StepSecurity found no fixed console packages for Proxmox VE 8 or 7 in the pve-no-subscription repository as of 24 December. (updates[] record summary)"
  The record summary states less than its section: it omits that consoles opened before an upgrade keep the old code until closed, that blocking port 3128 covers only SPICE, and that the xterm.js default is no mitigation. Add a clause for them.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 6, advisory: 1)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 37 in scope, 37 with a verdict row (F3 2, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  claim_id: "8cdcb8a323"
  url_or_quote: "**Defender takeaway:** update now, PAM fixes first on nodes whose web interface others can reach ([John JEAN, 2026-12-22](https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/))."
  summary: "The John JEAN advisory never mentions PAM (no match in its text or raw page); it covers only the spiceterm and vncterm console flaws. This fire cut the half of the takeaway the page did support ('console right ... should stay with accounts that are trusted with the host') and left its citation on the PAM advice. Delete the takeaway (actions[0] already says to update), or keep it without this citation."
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  claim_id: "b3601d41ec"
  url_or_quote: "No fixed VE 8 or 7 console packages found in pve-no-subscription; keep console rights with trusted accounts and move to VE 9. (change.line)"
  summary: "The change line is wider than its section: the Update section says neither 'keep console rights with trusted accounts' nor 'move to VE 9' (only actions[1] does). StepSecurity carries both ('move to Proxmox VE 9, because Proxmox VE 8 is no longer supported'; 'keep those privileges with people you would trust with root'). Add that one cited sentence to the section."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "StepSecurity found no fixed VE 8 console packages in pve-no-subscription. (summary; headline: 'no VE 8 console fix in no-subscription repo')"
  summary: "VE 7 was added to the section, change line and actions[1] but not to the summary, so a VE 7 operator reads it as not concerned. StepSecurity's table: 'Proxmox VE 7 (bullseye) | spiceterm 3.2-2, vncterm 1.7-1 | No fixed package found', as of December 24. Replace the sentence with 'StepSecurity found no fixed console packages for VE 8 or 7 in pve-no-subscription on 24 December.'"
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "and console flaws giving root; none reports exploitation. (summary)"
  summary: "The rewritten summary dropped who can use the console flaws. Proxmox: they 'allowed an authenticated attacker with access to such consoles to run arbitrary code as root user on the host'. Write 'console flaws that let users with console access run code as root'."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "a `spiceterm_resize` line with width times height above about 27.5 billion (Detection line)"
  summary: "27.5 billion is StepSecurity's threshold for the buffer to come out too small, not its sign to hunt for. Its command lists requests 'above one billion pixels, far beyond any real window', and 'From about 13.7 billion ... the allocation fails, which crashes the console instead', so attempts in that range are missed. Replace with 'width times height above one billion (StepSecurity's hunting filter)'; keep 27.5 billion, if wanted, as the size that overflows."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "and block port 3128 (SPICE path only). (actions[1])"
  summary: "Dropped condition. StepSecurity says 'Block port 3128 from untrusted networks and users' and 'It also blocks SPICE access to virtual machines'; a flat block cuts SPICE for administrators too. Write 'block port 3128 from untrusted users and networks (SPICE path only)'."
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password
  url_or_quote: "Upgrade Ops Manager to 8.0.29 or 9.0.3, and 7.0 installations to 7.0.23. (actions[0])"
  summary: "7.0.23 is a dead end. The cited release notes say 'This is the final release of Ops Manager 7.0 ... reached end of life (EOL) ... Upgrade to at least Ops Manager 8.0 immediately', and the cited alerts page lists 7.0.23 itself as affected by further flaws (CVE-2026-87110, unauthenticated: '7.0.0 affects 7.0.23 and prior versions'). Write 'and move 7.0 installations (end of life) to 8.0.29 or later; 7.0.23 closes CVE-2026-159120 only as a stopgap'."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password
  url_or_quote: "for password resets on administrator accounts that their holders did not request (Detection line)"
  summary: "The fix for the earlier 'unexpected' wording narrowed the sign to administrators. The flaw resets any local user (BleepingComputer: 'reset the password of any local user'; its log check says 'unexpected password reset events' without that limit; the entry's own summary says 'another local user's password'). Write 'for password resets on any local account that its holder did not request'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw
  url_or_quote: "StepSecurity found no fixed console packages for Proxmox VE 8 or 7 in the pve-no-subscription repository as of 24 December. (updates[] record summary)"
  summary: "The record summary states less than its section: it omits that consoles opened before an upgrade keep the old code until closed, that blocking port 3128 covers only SPICE, and that the xterm.js default is no mitigation. Add a clause for them."
```

## Retro

The John JEAN body (31 KB) spilled to a saved file and had to be read a second time.
No gate or scope hint flags a labelled line whose citation survived a cut of the clause it supported; a check for a changed labelled line with an unchanged URL would have caught the takeaway.
