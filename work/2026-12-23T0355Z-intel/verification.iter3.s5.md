**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:02:27Z · ended_at=2026-12-23T05:07:48Z · duration_seconds=321

## Verification report: 2026-12-23T0355Z-intel (iter3.s5, role post-fix)

### Deltas

- 9 (Vaudoise, Q&A attribution): confirmed fixed. The questions-and-answers clause now sits on the banking details, which Le Matin attributes to the FAQ, and former customers are in the Exposure line; no new defect.
- 18 (Danfoss, BSI credential change): confirmed fixed in the takeaway ('BSI asks to change all credentials on suspicion of compromise' matches 'Bei Verdacht auf eine Kompromittierung sollten alle Zugangsdaten gewechselt werden'). actions[1] still says nothing about passwords (advisory finding).
- 19 (Danfoss, takeaway revision date): confirmed fixed ('since its 22 December revision', matching the advisory's update log '22 December,2026: Update').

### F11 Editorial / less-is-more flags

#1 · 2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin · "**Exposure:** a Mirth Connect, BridgeLink or Open Integration Engine server ... whose administrator password is still the default and whose API can be reached"
  Low severity. CISA adds a third condition for Mirth Connect: 'and the Role Based Access Control extension (Mirth Connect only) is not installed or configured to limit API privileges'. The body states it, but the Exposure line (who is affected) and the summary drop it. Add 'and, on Mirth Connect, no RBAC extension limiting API privileges' to Exposure.
  class: scope

#2 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · "actions[1]: 'check the configuration (defrost ranges, alarm thresholds, notification recipients) ... and factory-reset any Danfoss unit that may have been taken over before restoring access only through a VPN or protected network'"
  The action's recovery order has no password change or account review. The NCSC post's checklist ends '...notification recipients and user accounts', and its CERT-FR recovery steps include '4. Rotate passwords and other secrets. 5. Review existing accounts.' The takeaway now carries BSI's credential change, so advisory only: add 'user accounts' to the check and 'change all passwords' after the reset (the text predates this run).
  class: actions

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 39 in scope, 39 with a verdict row (ok 39)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin
  url_or_quote: "**Exposure:** a Mirth Connect, BridgeLink or Open Integration Engine server ... whose administrator password is still the default and whose API can be reached"
  summary: "Low severity. CISA adds a third condition for Mirth Connect: 'and the Role Based Access Control extension (Mirth Connect only) is not installed or configured to limit API privileges'. The body states it, but the Exposure line (who is affected) and the summary drop it. Add 'and, on Mirth Connect, no RBAC extension limiting API privileges' to Exposure."
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  url_or_quote: "actions[1]: 'check the configuration (defrost ranges, alarm thresholds, notification recipients) ... and factory-reset any Danfoss unit that may have been taken over before restoring access only through a VPN or protected network'"
  summary: "The action's recovery order has no password change or account review. The NCSC post's checklist ends '...notification recipients and user accounts', and its CERT-FR recovery steps include '4. Rotate passwords and other secrets. 5. Review existing accounts.' The takeaway now carries BSI's credential change, so advisory only: add 'user accounts' to the check and 'change all passwords' after the reset (the text predates this run)."
```

## Retro

The BSI PDF cache file is JSON with a header line, so a direct json.load failed once; the --grep and sed route worked.
The CISA CSAF extract is one long JSON; parsing the raw .url.txt with python cost one call but settled all Mirth version and condition claims at once. None otherwise.
