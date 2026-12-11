**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:59:44Z · ended_at=2026-12-11T06:04:45Z · duration_seconds=301

## Verification report: 2026-12-11T0355Z-intel (iter4.s4, role post-fix)

### Deltas

- 3 (NemesIIS record summary, Neuchatel order): confirmed fixed. Record summary now reads 'Neuchatel says its analyses during the outage found no compromise before it restored its sites'; ICTjournal: 'Les analyses de securite menees durant l'interruption n'ont mis en evidence ni exploitation ... ni compromission' and sites restored in the night of 9 to 10 December. Matches the section.
- 4 (Contracon actions[0] and Defender takeaway, SOCRadar rebuild and rotate step): confirmed fixed. SOCRadar: 'Treat impacted devices as compromised; perform full system rebuilds, rotate all administrator, VPN, and LDAP credentials, and reissue VPN certificates (simply removing the stitch is insufficient)'. Action and takeaway carry it, cited to SOCRadar.
- 5 (Contracon sourcing_note, victim confirmation): confirmed fixed. Now 'no cited page carries a victim's confirmation'; SOCRadar page read for confirm|notified|acknowledg|disclos|statement|responded carries no victim confirmation (only that SOCRadar notified Fortinet).
- 8 (NemesIIS vendor scale counts, declined): left as advisory F11 class, no new finding; Bitdefender 08:44 UTC first-exploitation and 3 hours hands-on timing and Elastic 280 of 630 are on the cited pages.
- 16 (PAN-OS sourcing_note, CERT-FR absence clause): confirmed fixed. The clause is gone; the note now says vendor advisory is the only source for the exploitation report and that CISA added the flaw on 2026-12-10 without naming its evidence; KEV lists CVE-2026-0342 added 2026-12-10, CISA alert says only 'based on evidence of active exploitation'.
- 17 (FortiWeb actions[0] ranges and fixed builds): confirmed fixed for truth, versions and builds match the PSIRT table exactly; one advisory F11 on the run-on wording.

### F11 Editorial / less-is-more flags

#1 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim 18c34b13cf · "Upgrade each FortiWeb on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to 7.4.12 or 7.2.12 to 8.0.6, 7.6.10, 7.4.14 or 7.2.13 respectively."
  Advisory only: the versions and fixed builds are right (PSIRT table: 8.0.2 through 8.0.5 -> 8.0.6, 7.6.5 through 7.6.9 -> 7.6.10, 7.4.10 through 7.4.12 -> 7.4.14, 7.2.12 -> 7.2.13), but the run-on list reads '7.2.12 to 8.0.6' as a cross-branch upgrade path until the closing 'respectively' is reached. A pairwise wording such as 'Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.12 to 7.4.14 and 7.2.12 to 7.2.13 or above' reads without the re-parse.
  class: actions

### Verdict

CLEAN

Coverage: no missed angle found (shard s4; whole-run checks 19 and 20 belong to shard s1)
Claims: 46 in scope, 46 with a verdict row (ok 46)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  claim_id: 18c34b13cf
  url_or_quote: "Upgrade each FortiWeb on 8.0.2 to 8.0.5, 7.6.5 to 7.6.9, 7.4.10 to 7.4.12 or 7.2.12 to 8.0.6, 7.6.10, 7.4.14 or 7.2.13 respectively."
  summary: "Advisory only: the versions and fixed builds are right (PSIRT table: 8.0.2 through 8.0.5 -> 8.0.6, 7.6.5 through 7.6.9 -> 7.6.10, 7.4.10 through 7.4.12 -> 7.4.14, 7.2.12 -> 7.2.13), but the run-on list reads '7.2.12 to 8.0.6' as a cross-branch upgrade path until the closing 'respectively' is reached. A pairwise wording such as 'Upgrade FortiWeb 8.0.2 through 8.0.5 to 8.0.6, 7.6.5 through 7.6.9 to 7.6.10, 7.4.10 through 7.4.12 to 7.4.14 and 7.2.12 to 7.2.13 or above' reads without the re-parse."
```

## Retro

The scope file exceeded one Read (530 lines); two Reads were needed. Splitting the pages: block into its own Read would save one call.
NCSC-CH security-hub posts are never cached (SPA hash URL); the ncsc-csh post recipe read the post in one call, a scope hint naming that recipe for security-hub.ncsc.admin.ch URLs would save a probe.
