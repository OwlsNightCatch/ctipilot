**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T05:10:45Z · ended_at=2026-12-24T05:15:28Z · duration_seconds=283

## Verification report: 2026-12-24T0355Z-intel (iter2.s5, role post-fix)

### Deltas

- 34 (YOOtheme title said WordPress too): confirmed fixed, title and headline say Joomla only, body says default Joomla installs.
- 35 (4.5.37 and beta line): confirmed fixed, Exposure gives 4.5.0-4.5.36, 5.0.0-5.0.59, 5.1.0 Beta 1-3 and notes 4.5.37 carries the fix; actions[0] has the Beta 4 path.
- 36 (short-test bound): confirmed fixed.
- 42 (exploitation attribution): confirmed fixed, attributed to mySites.guru as of 2026-12-23.
- 52 (immediate SIP trunk block): confirmed fixed in takeaway and actions[1], matches Fluxpunkt step 2.
- 53 (pre-9 systems): clause added but it introduced a new defect, the cited Fluxpunkt page does not say there is no hotfix below version 9 (F3 below).
- 54 (Shield and reinstall path): confirmed fixed, Shield, STARFACE 10 and later, and reinstall order match Fluxpunkt.
- 55 (German evidence quotes): confirmed fixed, translations faithful and originals verbatim on the cached pages.
- 63 (PoC headline): confirmed fixed, no longer says the PoC is for credential theft.
- 64 (evidence translation): confirmed fixed, "present in Samba" qualifies the CVE.
- 68 (garbled summary sentence): confirmed fixed.
- 69 (sole assessor wording): confirmed fixed.
- 71 (exploitation scope): confirmed fixed, limited to Samba advisories and CSIRT Italia; CSIRT table shows exploitation "-", CVE-2026-125632 not in KEV.

### F3 Citation does not support the claim

#1 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · claim d07d0a0d3e · "Below version 9 there is no hotfix: isolate the system and upgrade it to STARFACE 11 ([Fluxpunkt, 2026-12-22])"
  Introduced by the fix for finding 53. The cited Fluxpunkt page says nothing about a missing hotfix: its "STARFACE 9 und älter" row is about the Shield module ("Shield bietet diesen Schutz hier nicht. Anlage abschotten, auf STARFACE 11 aktualisieren und danach Shield installieren."), its patch section predates any patch ("Einen Termin gibt es bisher nicht"), and its 16:26 update announces a STARFACE 9 hotfix. That none exists below 9 rests on the release notes, which list hotfixes only as 9.0.3.13, 10.0.2.10 and 11.0.0.19 (STARFACE's partner mail on BornCity had announced an update "für alle STARFACE-Versionen"). Fix: "STARFACE's release notes list hotfixes only for branches 9, 10 and 11 ([STARFACE release notes]); for older systems Fluxpunkt advises isolating them and upgrading to STARFACE 11 ([Fluxpunkt])", and word actions[0] "no hotfix is listed below version 9".
  class: fix

### F8 Needs more research

#2 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · "remove the known malicious modules with Fluxpunkt's Shield module (STARFACE 10 and later), plan a reinstall ... / actions[1]: "on a hit, have the provider block the SIP trunk credentials at once, reinstall and rotate""
  The cited source puts evidence preservation before any cleanup and the entry drops it, so the reader removes modules or reinstalls first and loses the evidence. Fluxpunkt, step 3 of "Die richtige Reihenfolge": "Beweise sichern. Erstellen Sie bei einer VM einen Snapshot und exportieren Sie Logs und Ruflisten, bevor Sie etwas löschen." (heise repeats the VM snapshot). Fix: add "snapshot the VM and export logs and call lists before deleting anything" to the takeaway and to actions[1].
  class: actions

### F11 Editorial / less-is-more flags

#3 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · "sourcing_note: "The attack path, the persistence and the data read out are Fluxpunkt's analysis""
  The vendor also reports the data read-out: STARFACE's partner mail, reproduced on the cited BornCity page, says "konnten wir feststellen, dass SIP-Zugangsdaten ausgelesen wurden". Fix: keep Fluxpunkt for the attack path and persistence and say STARFACE's partner notice, relayed by BornCity, also reports SIP credentials read out.

### F16 Org-triage or priority miscalibration

#4 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · claim e202cb36fb · "priority: notable / "treat the update as an out-of-band patch for every public site on YOOtheme Pro""
  (low confidence) The entry itself asks for an out-of-band patch of a default-install, no-login flaw (CVSS 9.3) on public web sites whose mechanism mySites.guru lays out step by step ("a guest gets a token, submits a layout, and the layout's query names the PHP function the site then runs"); that reads as clearing the high bar (plausible exposure plus a decision within 7 days). Fix: raise to high, or keep notable if YOOtheme Pro exposure in the constituency is judged marginal.

### F18 Action-item discipline

#5 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · claim db4ada187d · "actions[0]: "..., then check the web root for files that should not be there.""
  (low confidence) The trailing clause restates the Detection line ("on disk files that no update or administrator placed") for a flaw with no reported exploitation, so the exploited-flaw exception does not apply. mySites.guru does advise the check, so keeping it is defensible; otherwise end the action at the update targets.
  class: actions

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 3)

Coverage: no missed angle found
Claims: 38 in scope, 38 with a verdict row (F16 1, F18 1, F3 1, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  claim_id: d07d0a0d3e
  url_or_quote: 'Below version 9 there is no hotfix: isolate the system and upgrade it to STARFACE 11 ([Fluxpunkt, 2026-12-22])'
  summary: 'Introduced by the fix for finding 53. The cited Fluxpunkt page says nothing about a missing hotfix: its "STARFACE 9 und älter" row is about the Shield module ("Shield bietet diesen Schutz hier nicht. Anlage abschotten, auf STARFACE 11 aktualisieren und danach Shield installieren."), its patch section predates any patch ("Einen Termin gibt es bisher nicht"), and its 16:26 update announces a STARFACE 9 hotfix. That none exists below 9 rests on the release notes, which list hotfixes only as 9.0.3.13, 10.0.2.10 and 11.0.0.19 (STARFACE''s partner mail on BornCity had announced an update "für alle STARFACE-Versionen"). Fix: "STARFACE''s release notes list hotfixes only for branches 9, 10 and 11 ([STARFACE release notes]); for older systems Fluxpunkt advises isolating them and upgrading to STARFACE 11 ([Fluxpunkt])", and word actions[0] "no hotfix is listed below version 9".'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  url_or_quote: 'remove the known malicious modules with Fluxpunkt''s Shield module (STARFACE 10 and later), plan a reinstall ... / actions[1]: "on a hit, have the provider block the SIP trunk credentials at once, reinstall and rotate"'
  summary: 'The cited source puts evidence preservation before any cleanup and the entry drops it, so the reader removes modules or reinstalls first and loses the evidence. Fluxpunkt, step 3 of "Die richtige Reihenfolge": "Beweise sichern. Erstellen Sie bei einer VM einen Snapshot und exportieren Sie Logs und Ruflisten, bevor Sie etwas löschen." (heise repeats the VM snapshot). Fix: add "snapshot the VM and export logs and call lists before deleting anything" to the takeaway and to actions[1].'
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  url_or_quote: 'sourcing_note: "The attack path, the persistence and the data read out are Fluxpunkt''s analysis"'
  summary: 'The vendor also reports the data read-out: STARFACE''s partner mail, reproduced on the cited BornCity page, says "konnten wir feststellen, dass SIP-Zugangsdaten ausgelesen wurden". Fix: keep Fluxpunkt for the attack path and persistence and say STARFACE''s partner notice, relayed by BornCity, also reports SIP credentials read out.'
- code: F16
  category: org-triage
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  claim_id: e202cb36fb
  url_or_quote: 'priority: notable / "treat the update as an out-of-band patch for every public site on YOOtheme Pro"'
  summary: '(low confidence) The entry itself asks for an out-of-band patch of a default-install, no-login flaw (CVSS 9.3) on public web sites whose mechanism mySites.guru lays out step by step ("a guest gets a token, submits a layout, and the layout''s query names the PHP function the site then runs"); that reads as clearing the high bar (plausible exposure plus a decision within 7 days). Fix: raise to high, or keep notable if YOOtheme Pro exposure in the constituency is judged marginal.'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  claim_id: db4ada187d
  url_or_quote: 'actions[0]: "..., then check the web root for files that should not be there."'
  summary: (low confidence) The trailing clause restates the Detection line ("on disk files that no update or administrator placed") for a flaw with no reported exploitation, so the exploited-flaw exception does not apply. mySites.guru does advise the check, so keeping it is defensible; otherwise end the action at the update targets.
```

## Retro

The STARFACE release-notes page is a 727 KB cache with mojibake; a context grep over it flooded the output, so a hotfix-section slice in the scope would have saved two calls.
The scope passages for the STARFACE pre-9 sentence pointed nowhere (no passage row); showing the Fluxpunkt version table for version-boundary claims would have shown the gap at once.
