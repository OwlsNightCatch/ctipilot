**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T05:23:28Z · ended_at=2026-12-24T05:28:03Z · duration_seconds=275

## Verification report: 2026-12-24T0355Z-intel (iter3.s3, role post-fix)

### Deltas

- #10 (Dicker Owner-role citation): confirmed fixed, the 23 December post says to remove the Foreign Principal from the Owner role and the takeaway cites it.
- #12 (NFS2ROOT Ubuntu Pro condition): confirmed fixed on action, takeaway, section and cves[].fixed; the Ubuntu page marks 20.04 and 18.04 fixes as Ubuntu Pro.
- #13 (NFS2ROOT 20.04 HWE kernel): confirmed fixed, linux-hwe-5.15 on 20.04 is listed Vulnerable and the action, takeaway and section say so.
- #14 (NFS2ROOT superseded CoreOS clause): confirmed fixed, the main analysis no longer says the CoreOS images are affected.
- #15 (IBM sourcing_note): confirmed fixed.
- #23 (STARFACE older versions): confirmed fixed, release notes list hotfixes for 9, 10 and 11 only and Fluxpunkt's advice for older systems is attributed to it.
- #24 (STARFACE evidence preservation): confirmed fixed in takeaway and action.
- #25 (STARFACE SIP read-out credit): confirmed fixed, BornCity reproduces the partner notice reporting SIP credentials read out.

### F8 Needs more research

#1 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · "actions[1] and takeaway: 'then reinstall and rotate every stored credential at its target system' / 'then change every other stored credential, Entra app secrets and directory service accounts included'"
  The vendor's required measures include a step the entry never names: STARFACE release notes (https://www.starface.de/support/de/versionhistory.php, all three hotfix records) say 'Bei Nutzung von STARFACE Connect zusätzlich einen Hardware-ID-Wechsel durchführen', and Fluxpunkt says the automatically issued Connect credentials hang on the system's hardware ID ('STARFACE Connect | Hardware-ID wechseln'). Rotating credentials 'at its target system' does not renew them, so a STARFACE Connect user following the entry keeps read-out SIP credentials valid. Add one clause to actions[1] and the takeaway: with STARFACE Connect, also change the hardware ID after cleanup.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 0)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 37 in scope, 37 with a verdict row (ok 37)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  url_or_quote: "actions[1] and takeaway: 'then reinstall and rotate every stored credential at its target system' / 'then change every other stored credential, Entra app secrets and directory service accounts included'"
  summary: >-
    The vendor's required measures include a step the entry never names: STARFACE release notes (https://www.starface.de/support/de/versionhistory.php, all three hotfix records) say 'Bei Nutzung von STARFACE Connect zusätzlich einen Hardware-ID-Wechsel durchführen', and Fluxpunkt says the automatically issued Connect credentials hang on the system's hardware ID ('STARFACE Connect | Hardware-ID wechseln'). Rotating credentials 'at its target system' does not renew them, so a STARFACE Connect user following the entry keeps read-out SIP credentials valid. Add one clause to actions[1] and the takeaway: with STARFACE Connect, also change the hardware ID after cleanup.
```

## Retro

The Ubuntu CVE page needed raw-page parsing to see the Ubuntu Pro chip; a per-package, per-release status table in the scope passages would save two calls. Otherwise none.
