**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:09:06Z · ended_at=2026-12-29T05:16:23Z · duration_seconds=437

## Verification report: 2026-12-29T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim aca97d30df · "Defender takeaway: '... and treat associated credentials as exposed ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks))'"
  eSentire nests 'Treat associated credentials as exposed and rotate them' under 'If compromise is suspected, activate incident response procedures, secure current backups, wipe and rebuild ...'. The takeaway drops the condition and tells every reader to treat credentials as exposed (the pre-update text and actions[2] keep it). Fix: 'and, where compromise is suspected, treat associated credentials as exposed'.
  class: modality

### F8 Needs more research

#2 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "actions[0]: 'Upgrade every PaperCut NG and MF Application Server ... to 26.0.8 or 25.0.15 (24.x and earlier move to 26.0.8)'; immediate_action: 'Install 26.0.8 or 25.0.15 now'"
  Dropped condition. The bulletin (https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/) says of 25.0.15: 'If you are on macOS or Linux the recommendation is to install 26.0.8 or later.' Exposure only says 25.0.15 lacks the Print Provider fixes, and the actions let a macOS or Linux site take 25.0.15. It changes which version to install. Add to actions[0]: 'macOS and Linux installations to 26.0.8 or later'.
  class: actions

#3 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "actions[0]: 'keeping inbound internet access, reverse proxies included, blocked until upgraded'; change line: 'Upgrade every NG and MF server, then check each for compromise, upgraded or not.'"
  Two vendor conditions on the upgrade are dropped. The bulletin says 'If you suspect a compromise, follow your incident response process below before changing the server' and 'Before you reconnect a server to the internet, make sure you’ve upgraded, confirmed the version and checked for indicators of compromise'. A team following immediate_action, actions[0] or the change line upgrades a suspect server first (losing evidence) and reconnects before checking (only the takeaway keeps the second). Add both to actions[0]/immediate_action and reorder the change line (check first; a suspect server goes to incident response before it is changed; reconnect only after upgrade and check).
  class: actions

#4 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "Detection: 'scan actions, Site Servers or settings your team did not add.'"
  Dropped condition that changes a detection. The bulletin says 'Scan actions, Site Servers or settings your team didn’t add or change.' A hunter reading 'did not add' skips altered existing settings, which is what CVE-2026-160616 allows ('could modify restricted configuration and integration settings'). Write 'did not add or change'.

#5 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "Detection: 'On the server: plugin files under `[install dir]/server/lib-ext/`, ...'"
  The line gives no baseline, so a reader cannot tell which plugin file is a sign. The bulletin says 'Unexpected plug-ins in [install dir]/server/lib-ext/ (this directory usually contains no *.jar files for most installs)'. Add 'which usually holds no .jar files'.

### F10 Missed angles

#7 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "cut by this fire: '... a lower but not zero risk from someone inside the network, which PaperCut says to treat as a priority where students, guests or unmanaged devices share it'"
  A still-true sentence was cut and nothing newer replaces it: the advance notice still says 'If students, guests or unmanaged devices share the network, treat it as a priority' (education is in the entry's sectors), and the bulletin only says some flaws are usable from inside. Restore it in Exposure after 'Some flaws can be used from inside the network', cited to the advance notice. Query: 'PaperCut advance notice students guests unmanaged devices priority'.

#8 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "cut by this fire: 'Not using a feature does not protect a server' and 'since hiding the address or changing the port does not protect it'"
  Both are still true and unreplaced: the advance notice says 'Not using a feature doesn't protect your server' and 'Hiding the address or changing the port doesn't protect it', and the bulletin says to update 'even if one of them doesn’t apply to you'. The new cves[] conditions (scan-to-folder action, card scripts, MF device integration) invite a reader to skip the upgrade. Restore one sentence in Exposure. Query: 'PaperCut 29 December bulletin don't use every feature upgrade'.

#9 · runs/2026-12-29/2026-12-29T0355Z-intel.md · "borderline-drop: CVE-2026-149407 Apache Syncope — needs an administrator account or the demo configuration ([Apache](https://security.apache.org/projects/syncope/)). Reopen on an unauthenticated path or exploitation."
  The reopen condition is already met and the line omits the story. Check Point (28 Dec, in window, https://research.checkpoint.com/2026/28th-december-threat-intelligence-report-2/) says 'Attackers exploited the flaw through a publicly accessible demonstration instance to access Apache’s internal systems, backups and credentials'; the ASF notice (https://infra.apache.org/blog/security-notice-2026.html, 21 Dec) confirms unauthorised access on 8 December and says no release is believed affected. No entry or registry record covers it. Either publish a short notable incident entry (ASF intrusion via a demo instance with admin credentials) or rewrite the drop line to name the intrusion and why it does not clear the bar. Query: 'Apache Software Foundation security notice Syncope demo December 2026'.

### F18 Action-item discipline

#6 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim aa90e496e7 · "actions[2]: 'Check every NG or MF installation, upgraded or not, for compromise; if suspected, ...'"
  The compromise check names no artifact, log or vendor check, so it cannot be executed without re-reading the entry (the previous action named PaperCut's compromise checks). Name them, e.g. 'against the 29 December bulletin's signs: new or look-alike accounts, unknown scan actions or Site Servers, .jar files in server/lib-ext/, a missing or edited server.log'.
  class: actions

### Verdict

NEEDS_FIXES (truth: 1, editorial: 8, advisory: 0)

Coverage: 3 F10 findings: two still-true sentences cut from the PaperCut entry, and the ASF intrusion via a Syncope demo instance that the drop line leaves out. A short web search surfaced no other in-window miss.
Claims: 43 in scope, 43 with a verdict row (F18 1, F3 1, ok 41)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "aca97d30df"
  url_or_quote: "Defender takeaway: '... and treat associated credentials as exposed ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks))'"
  summary: "eSentire nests 'Treat associated credentials as exposed and rotate them' under 'If compromise is suspected, activate incident response procedures, secure current backups, wipe and rebuild ...'. The takeaway drops the condition and tells every reader to treat credentials as exposed (the pre-update text and actions[2] keep it). Fix: 'and, where compromise is suspected, treat associated credentials as exposed'."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "actions[0]: 'Upgrade every PaperCut NG and MF Application Server ... to 26.0.8 or 25.0.15 (24.x and earlier move to 26.0.8)'; immediate_action: 'Install 26.0.8 or 25.0.15 now'"
  summary: "Dropped condition. The bulletin (https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/) says of 25.0.15: 'If you are on macOS or Linux the recommendation is to install 26.0.8 or later.' Exposure only says 25.0.15 lacks the Print Provider fixes, and the actions let a macOS or Linux site take 25.0.15. It changes which version to install. Add to actions[0]: 'macOS and Linux installations to 26.0.8 or later'."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "actions[0]: 'keeping inbound internet access, reverse proxies included, blocked until upgraded'; change line: 'Upgrade every NG and MF server, then check each for compromise, upgraded or not.'"
  summary: "Two vendor conditions on the upgrade are dropped. The bulletin says 'If you suspect a compromise, follow your incident response process below before changing the server' and 'Before you reconnect a server to the internet, make sure you’ve upgraded, confirmed the version and checked for indicators of compromise'. A team following immediate_action, actions[0] or the change line upgrades a suspect server first (losing evidence) and reconnects before checking (only the takeaway keeps the second). Add both to actions[0]/immediate_action and reorder the change line (check first; a suspect server goes to incident response before it is changed; reconnect only after upgrade and check)."
- code: F8
  category: needs-more-research
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "Detection: 'scan actions, Site Servers or settings your team did not add.'"
  summary: "Dropped condition that changes a detection. The bulletin says 'Scan actions, Site Servers or settings your team didn’t add or change.' A hunter reading 'did not add' skips altered existing settings, which is what CVE-2026-160616 allows ('could modify restricted configuration and integration settings'). Write 'did not add or change'."
- code: F8
  category: needs-more-research
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "Detection: 'On the server: plugin files under `[install dir]/server/lib-ext/`, ...'"
  summary: "The line gives no baseline, so a reader cannot tell which plugin file is a sign. The bulletin says 'Unexpected plug-ins in [install dir]/server/lib-ext/ (this directory usually contains no *.jar files for most installs)'. Add 'which usually holds no .jar files'."
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "aa90e496e7"
  url_or_quote: "actions[2]: 'Check every NG or MF installation, upgraded or not, for compromise; if suspected, ...'"
  summary: "The compromise check names no artifact, log or vendor check, so it cannot be executed without re-reading the entry (the previous action named PaperCut's compromise checks). Name them, e.g. 'against the 29 December bulletin's signs: new or look-alike accounts, unknown scan actions or Site Servers, .jar files in server/lib-ext/, a missing or edited server.log'."
- code: F10
  category: missed-angle
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "cut by this fire: '... a lower but not zero risk from someone inside the network, which PaperCut says to treat as a priority where students, guests or unmanaged devices share it'"
  summary: "A still-true sentence was cut and nothing newer replaces it: the advance notice still says 'If students, guests or unmanaged devices share the network, treat it as a priority' (education is in the entry's sectors), and the bulletin only says some flaws are usable from inside. Restore it in Exposure after 'Some flaws can be used from inside the network', cited to the advance notice. Query: 'PaperCut advance notice students guests unmanaged devices priority'."
- code: F10
  category: missed-angle
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "cut by this fire: 'Not using a feature does not protect a server' and 'since hiding the address or changing the port does not protect it'"
  summary: "Both are still true and unreplaced: the advance notice says 'Not using a feature doesn't protect your server' and 'Hiding the address or changing the port doesn't protect it', and the bulletin says to update 'even if one of them doesn’t apply to you'. The new cves[] conditions (scan-to-folder action, card scripts, MF device integration) invite a reader to skip the upgrade. Restore one sentence in Exposure. Query: 'PaperCut 29 December bulletin don't use every feature upgrade'."
- code: F10
  category: missed-angle
  entry: runs/2026-12-29/2026-12-29T0355Z-intel.md
  url_or_quote: "borderline-drop: CVE-2026-149407 Apache Syncope — needs an administrator account or the demo configuration ([Apache](https://security.apache.org/projects/syncope/)). Reopen on an unauthenticated path or exploitation."
  summary: "The reopen condition is already met and the line omits the story. Check Point (28 Dec, in window, https://research.checkpoint.com/2026/28th-december-threat-intelligence-report-2/) says 'Attackers exploited the flaw through a publicly accessible demonstration instance to access Apache’s internal systems, backups and credentials'; the ASF notice (https://infra.apache.org/blog/security-notice-2026.html, 21 Dec) confirms unauthorised access on 8 December and says no release is believed affected. No entry or registry record covers it. Either publish a short notable incident entry (ASF intrusion via a demo instance with admin credentials) or rewrite the drop line to name the intrusion and why it does not clear the bar. Query: 'Apache Software Foundation security notice Syncope demo December 2026'."
```

## Retro

The entry's cut sentences could only be judged from the word diff plus a re-read of the advance notice; listing removed sentences whole beside the review view would save a call.
The borderline-drop lines carry no cached-page pointer, so checking them took one lookup per URL; a path column in the run notes would help.
Nothing else notable.
