**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:35:38Z · ended_at=2026-12-29T05:41:23Z · duration_seconds=345

## Verification report: 2026-12-29T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- #1 (takeaway condition, F3): confirmed fixed; eSentire nests rotation under 'If compromise is suspected'.
- #2 (macOS/Linux to 26.0.8, F8): confirmed fixed in actions[0] and immediate_action; the bulletin's same-release-branch condition is still missing (new F8).
- #3 (incident response first, reconnect after check, F8): confirmed fixed in immediate_action, actions[0], change line and section; wording of 'Otherwise' noted as F11.
- #4 (add or change, F8): confirmed fixed.
- #5 (lib-ext baseline, F8): confirmed fixed.
- #6 (named signs in the check action, F18): confirmed fixed; the list is partial (F11).
- #7 (students, guests, unmanaged devices, F10): confirmed restored and carried by the advance notice.
- #8 (unused features, hidden address, port, F10): confirmed restored and carried by the advance notice.
- #9 (run record drop line, F10): confirmed partial; the line matches the ASF notice (demo instance with administrator credentials, no release believed affected).
- #31 (W3C post cited for the attacker's use, F3): confirmed fixed.
- #32 (change kind exploited, F3): decline confirmed, tools/entry_record.py requires the kind for a first exploited CVE id with no actively-exploited tag at HEAD; the reworded line has two new defects (F3).
- #40 (secondary intrusion, F8): body, section and record summary confirmed correct; the frontmatter summary and the change line date the intrusion, not its discovery (F3).
- #44 (record reader-facing, F11): accepted, the 26 December intrusion is a real delta.

### F3 Citation does not support the claim

#1 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim d8f37b81cc · "summary: 'a second, smaller intrusion followed on 26 December'"
  W3C dates only the discovery: 'On 26 December 2026 we discovered a secondary intrusion of smaller scope and impact' (Updates note at https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/), and gives no date for the intrusion itself, so neither 'followed' nor 'on 26 December' for the act is supported (the body and section say 'discovered' correctly). Fix: 'W3C says it discovered a second, smaller intrusion on 26 December.'
  class: date

#2 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim ecf172f06e · "change line: 'W3C reports a second, smaller intrusion on 26 December; the first flaw is now CVE-2026-161211, so upgrade checker services to 26.12.22.'"
  Introduced by the iteration 1 rewording. 'intrusion on 26 December' dates the act on what the page dates as discovery ('On 26 December 2026 we discovered a secondary intrusion'), and 'the first flaw' implies a second flaw behind the second intrusion, while neither W3C's note nor the advisory names any flaw for it. Fix: 'W3C says it discovered a second, smaller intrusion on 26 December; the validator flaw now has CVE-2026-161211, fixed in 26.12.22.'
  class: date

### F8 Needs more research

#3 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "actions[0]: 'Upgrade every PaperCut NG and MF Application Server, Site Server and secondary print server to 26.0.8 or 25.0.15 (26.0.8 on macOS and Linux, and from 24.x or earlier)'"
  Dropped vendor condition that changes how a mixed estate upgrades. The bulletin (https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/, Steps to upgrade) says 'Upgrade the Application Server and all Site Servers together. Update secondary print servers as well. Use the same release branch across the installations.' No surface of the entry says so, and the added '26.0.8 on macOS and Linux' beside '26.0.8 or 25.0.15' invites a Windows server on 25.0.15 with Linux Site Servers on 26.0.8. Add to actions[0]: 'Application Server and Site Servers together, on one release branch'.
  class: actions

### F11 Editorial / less-is-more flags

#4 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "immediate_action: 'send a suspected one to incident response before changing it. Otherwise install 26.0.8 or 25.0.15 now (26.0.8 on macOS and Linux), keep internet access blocked until upgraded and checked'"
  'Otherwise' also scopes the internet block to servers that are not suspected, so the text gives no containment for a suspected one. The bulletin says 'Keep inbound internet access blocked until you’ve upgraded' for every public-facing server. Put the block first: 'Keep internet access blocked. Send a suspected server to incident response before changing it; otherwise install ...'.
  class: actions

#5 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "actions[2]: 'for the 29 December bulletin's signs (new or look-alike accounts, unknown or changed scan actions or Site Servers, .jar files in server/lib-ext/, a missing or edited server.log)'"
  The parenthesis reads as the bulletin's full list but leaves out changed settings and administrator rights, which the Detection bullet and the bulletin carry ('Scan actions, Site Servers or settings your team didn’t add or change', 'unexpected changes to administrator rights'). Add 'changed settings or administrator rights', or write 'among them'.
  class: actions

#6 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · "section: 'W3C says it discovered a secondary intrusion ... ([W3C, 2026-12-21])' and 'now has CVE-2026-161211 ... ([validator project, 2026-12-22])'"
  Both facts come from revisions of pages labelled with their publication date, and neither revision is named: W3C added the 26 December note under 'Updates', and the advisory, which carried no CVE when the entry was written, shows 'updated 2026-12-28'. Name them, e.g. 'In a 26 December update, W3C says ...' and 'its advisory, updated 28 December, now carries CVE-2026-161211'.
  class: revision

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 3)

Coverage: no missed angle found (whole-run checks 19 and 20 are not run on a post-fix pass)
Claims: 45 in scope, 45 with a verdict row (F3 2, ok 43)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "d8f37b81cc"
  url_or_quote: "summary: 'a second, smaller intrusion followed on 26 December'"
  summary: "W3C dates only the discovery: 'On 26 December 2026 we discovered a secondary intrusion of smaller scope and impact' (Updates note at https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/), and gives no date for the intrusion itself, so neither 'followed' nor 'on 26 December' for the act is supported (the body and section say 'discovered' correctly). Fix: 'W3C says it discovered a second, smaller intrusion on 26 December.'"
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "ecf172f06e"
  url_or_quote: "change line: 'W3C reports a second, smaller intrusion on 26 December; the first flaw is now CVE-2026-161211, so upgrade checker services to 26.12.22.'"
  summary: "Introduced by the iteration 1 rewording. 'intrusion on 26 December' dates the act on what the page dates as discovery ('On 26 December 2026 we discovered a secondary intrusion'), and 'the first flaw' implies a second flaw behind the second intrusion, while neither W3C's note nor the advisory names any flaw for it. Fix: 'W3C says it discovered a second, smaller intrusion on 26 December; the validator flaw now has CVE-2026-161211, fixed in 26.12.22.'"
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "actions[0]: 'Upgrade every PaperCut NG and MF Application Server, Site Server and secondary print server to 26.0.8 or 25.0.15 (26.0.8 on macOS and Linux, and from 24.x or earlier)'"
  summary: "Dropped vendor condition that changes how a mixed estate upgrades. The bulletin (https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/, Steps to upgrade) says 'Upgrade the Application Server and all Site Servers together. Update secondary print servers as well. Use the same release branch across the installations.' No surface of the entry says so, and the added '26.0.8 on macOS and Linux' beside '26.0.8 or 25.0.15' invites a Windows server on 25.0.15 with Linux Site Servers on 26.0.8. Add to actions[0]: 'Application Server and Site Servers together, on one release branch'."
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "immediate_action: 'send a suspected one to incident response before changing it. Otherwise install 26.0.8 or 25.0.15 now (26.0.8 on macOS and Linux), keep internet access blocked until upgraded and checked'"
  summary: "'Otherwise' also scopes the internet block to servers that are not suspected, so the text gives no containment for a suspected one. The bulletin says 'Keep inbound internet access blocked until you’ve upgraded' for every public-facing server. Put the block first: 'Keep internet access blocked. Send a suspected server to incident response before changing it; otherwise install ...'."
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "actions[2]: 'for the 29 December bulletin's signs (new or look-alike accounts, unknown or changed scan actions or Site Servers, .jar files in server/lib-ext/, a missing or edited server.log)'"
  summary: "The parenthesis reads as the bulletin's full list but leaves out changed settings and administrator rights, which the Detection bullet and the bulletin carry ('Scan actions, Site Servers or settings your team didn’t add or change', 'unexpected changes to administrator rights'). Add 'changed settings or administrator rights', or write 'among them'."
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  url_or_quote: "section: 'W3C says it discovered a secondary intrusion ... ([W3C, 2026-12-21])' and 'now has CVE-2026-161211 ... ([validator project, 2026-12-22])'"
  summary: "Both facts come from revisions of pages labelled with their publication date, and neither revision is named: W3C added the 26 December note under 'Updates', and the advisory, which carried no CVE when the entry was written, shows 'updated 2026-12-28'. Name them, e.g. 'In a 26 December update, W3C says ...' and 'its advisory, updated 28 December, now carries CVE-2026-161211'."
```

## Retro

The W3C post answers 403 to the container and has no cached body, so its claims took four WebFetch calls; caching the composer's copy would avoid that.
Scope file, passages and cached bodies were otherwise enough; the shard read at low cost.
