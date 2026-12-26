**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:48:00Z · ended_at=2026-12-26T05:52:38Z · duration_seconds=278

## Verification report: 2026-12-26T0355Z-intel (iter6.s5, role confirmation)

### F9 Surface contradiction

#1 · 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password · "Exposure: 'CVE-2026-159120 affects 7.0.0 to before 7.0.23 and 8.0.0 to before 8.0.25'; actions[0]: 'at least 7.0.23 (closes CVE-2026-159120)'; https://www.mongodb.com/docs/ops-manager/current/release-notes/application/"
  The entry's own cited release notes list 'Fixes an account takeover vulnerability where the password reset token was leaked in the error response for an empty-password login attempt' under 8.0.27 (Released 2026-09-30). Their 8.0.25 (2026-07-03) and 7.0.23 (2026-02-17, final 7.0 release) sections carry no such line. The EUVD-2026-166250 record gives <8.0.25 and <7.0.23 yet links the v8.0 notes anchor #ops-manager-server-8027, which lists the same line under 8.0.27. The alerts page gives the same ranges as EUVD. The entry resolves this silently, so a host on 8.0.25 or 8.0.26 (for example one with invitationOnly=true, which the entry advises) reads as unaffected. Fix: keep the alerts citation on the ranges sentence, replace 'MongoDB's alerts list further Ops Manager flaws fixed in the same releases' with 'MongoDB's release notes list this reset-token fix under 8.0.27, not 8.0.25, and name none for 7.0.23' cited to the release notes, and drop '(closes CVE-2026-159120)' from actions[0].
  class: version

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 0)

Coverage: no missed angle found
Claims: 36 in scope, 36 with a verdict row (ok 36)

### Findings summary (machine-readable)

```yaml
- code: F9
  category: surface-contradiction
  class: version
  entry: 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password
  url_or_quote: "Exposure: 'CVE-2026-159120 affects 7.0.0 to before 7.0.23 and 8.0.0 to before 8.0.25'; actions[0]: 'at least 7.0.23 (closes CVE-2026-159120)'; https://www.mongodb.com/docs/ops-manager/current/release-notes/application/"
  summary: "The entry's own cited release notes list 'Fixes an account takeover vulnerability where the password reset token was leaked in the error response for an empty-password login attempt' under 8.0.27 (Released 2026-09-30). Their 8.0.25 (2026-07-03) and 7.0.23 (2026-02-17, final 7.0 release) sections carry no such line. The EUVD-2026-166250 record gives <8.0.25 and <7.0.23 yet links the v8.0 notes anchor #ops-manager-server-8027, which lists the same line under 8.0.27. The alerts page gives the same ranges as EUVD. The entry resolves this silently, so a host on 8.0.25 or 8.0.26 (for example one with invitationOnly=true, which the entry advises) reads as unaffected. Fix: keep the alerts citation on the ranges sentence, replace 'MongoDB's alerts list further Ops Manager flaws fixed in the same releases' with 'MongoDB's release notes list this reset-token fix under 8.0.27, not 8.0.25, and name none for 7.0.23' cited to the release notes, and drop '(closes CVE-2026-159120)' from actions[0]."
```

## Retro

The Ops Manager release-notes page is about 340 KB and its extract empties each 'Fixes the following CVEs' list, so matching a fix to its release took awk over headings and a raw-HTML parse.
The scope passages for cves[] rows pointed at alerts and EUVD only; a passage from the cited release notes naming the release that lists the fix would have shown the 8.0.25 versus 8.0.27 split at once.
