**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-27T05:14:01Z · ended_at=2026-12-27T05:18:23Z · duration_seconds=262

## Verification report: 2026-12-27T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- 1. ZeroTier F3 (undated FAQ): confirmed fixed, the clause names the post's second update (the page JSON holds exactly two updates, PAFJ5FI the second).
- 2. ZeroTier F3 (section and record summary): confirmed fixed; one pronoun slip remains in the section (F11 below).
- 9. ZeroTier F11 (record summary zero-day sentence): confirmed fixed.
- 10. PaperCut F8 (upgrade does not cover current attacks): confirmed fixed, the advance notice is a source and the takeaway carries it; the action's block clause now duplicates the 25 December action (F18 below).
- 11. PaperCut F9 (bulletin vs 24 December notice): confirmed fixed.
- 12. PaperCut F16: confirmed, priority high.
- 13. PaperCut F8 (since 18 December in Detection): confirmed removed.
- 14. PaperCut F8 (allowed-addresses first): confirmed, the action leads with it.
- 15. PaperCut F11 (takeaway repeats action): the old sentence is gone; the replacement takeaway again repeats the action's block clause (covered by the F18 below).
- 23. PingIDM F8: confirmed, affected ranges and the configuration update are back in Exposure and match both EUVD records.
- 24. PingIDM F11: confirmed, takeaway cut.
- 25. PingIDM F11: confirmed, 'that alert' has its antecedent.
- 26. PingIDM F11: confirmed, 'updated 21 December' matches both EUVD records.

### F8 Needs more research

#1 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · claim c995fd52dc · "upgrade to 26.0.7 (25.0.14 on 25.x) or later and add security.release-station.legacy-authentication-enabled=N in server/security.properties, reconfiguring Release Stations in the same task."
  Dropped step: the action says to reconfigure Release Stations but not to upgrade them. The bulletin (https://www.papercut.com/kb/Main/security-bulletin-dec-2026/) says "step 2.b stops existing Release Station connections until they are upgraded and configured with the new authentication settings", and step 1 lists Release Stations among the components to upgrade. A team that upgrades the server and only reconfigures the stations leaves them disconnected. Fix: "upgrading and reconfiguring Release Stations in the same task".
  class: actions

### F11 Editorial / less-is-more flags

#3 · 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · claim 2addeb56ca · "The post's second update, a FAQ, says networks on self-hosted controllers are unaffected, because it never held their keys."
  "it" has no antecedent in the section (nothing there names ZeroTier), so it reads as the FAQ or the post never holding the keys. The page says "your controller keys were never held by ZeroTier". Fix: "because ZeroTier never held their keys".

### F18 Action-item discipline

#2 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · claim c995fd52dc · "and keep internet access blocked until 26.0.8 or 25.0.15 is installed"
  This clause duplicates actions[0] of the in-window entry 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing ("Block all inbound internet access to PaperCut NG and MF servers at the firewall ... until 26.0.8 or 25.0.15 is installed"), and read on its own it is not executable: "keep ... blocked" never says to block, nor whose access (the notice says block all inbound connections from the internet to the server). The Defender takeaway states the same block again. Fix: drop the clause from the action and leave the block to the takeaway and the 25 December action.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 1)

Coverage: no missed angle found (checks 19 and 20 belong to shard s1)
Claims: 43 in scope, 43 with a verdict row (F18 1, ok 42)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  claim_id: "c995fd52dc"
  url_or_quote: "upgrade to 26.0.7 (25.0.14 on 25.x) or later and add security.release-station.legacy-authentication-enabled=N in server/security.properties, reconfiguring Release Stations in the same task."
  summary: 'Dropped step: the action says to reconfigure Release Stations but not to upgrade them. The bulletin (https://www.papercut.com/kb/Main/security-bulletin-dec-2026/) says "step 2.b stops existing Release Station connections until they are upgraded and configured with the new authentication settings", and step 1 lists Release Stations among the components to upgrade. A team that upgrades the server and only reconfigures the stations leaves them disconnected. Fix: "upgrading and reconfiguring Release Stations in the same task".'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  claim_id: "c995fd52dc"
  url_or_quote: "and keep internet access blocked until 26.0.8 or 25.0.15 is installed"
  summary: 'This clause duplicates actions[0] of the in-window entry 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing ("Block all inbound internet access to PaperCut NG and MF servers at the firewall ... until 26.0.8 or 25.0.15 is installed"), and read on its own it is not executable: "keep ... blocked" never says to block, nor whose access (the notice says block all inbound connections from the internet to the server). The Defender takeaway states the same block again. Fix: drop the clause from the action and leave the block to the takeaway and the 25 December action.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be
  claim_id: "2addeb56ca"
  url_or_quote: "The post's second update, a FAQ, says networks on self-hosted controllers are unaffected, because it never held their keys."
  summary: '"it" has no antecedent in the section (nothing there names ZeroTier), so it reads as the FAQ or the post never holding the keys. The page says "your controller keys were never held by ZeroTier". Fix: "because ZeroTier never held their keys".'
```

## Retro

Cheap pass: the scope's page list and cached bodies covered every claim. The scope passages for the PingIDM rows repeat the same CCB and EUVD windows, so a page-level read did the work.
