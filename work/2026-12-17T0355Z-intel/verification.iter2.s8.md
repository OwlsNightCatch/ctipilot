**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:19:50Z · ended_at=2026-12-17T05:25:56Z · duration_seconds=366

## Verification report: 2026-12-17T0355Z-intel (iter2.s8, role post-fix)

### Deltas

- 33 confirmed fixed: section and record say 'tried to log in' / 'a login attempt as the new administrator' (Lupovis: 'took under three seconds'; 'When the new accounts would not log in')
- 34 confirmed fixed: four sources used the session, three created accounts; record summary matches the section and the page
- 35 confirmed fixed: 'sensors' used; 'decoy' absent from all fields, sourcing_note says 'Lupovis's sensor telemetry names no victim'
- 36 confirmed fixed: 'sensors logged the first exploitation attempt at 00:11 UTC on 2026-11-27, 18 days before the KEV listing' matches the page
- 37 confirmed fixed: sourcing_note no longer says 'decoy'; Broadcom wording now paraphrases 'the versions mentioned in the response matrix are the latest available and contain all the fixes'
- 38 confirmed fixed: Detection line carries the SRP-bind-on-389 discriminator, account creation with non-expiring password and the lookback from 2026-11-24 (one clause, 'deserve an alert', is a low-confidence F3)
- 69 confirmed fixed: summary and body read 'can lead to code execution' / 'which can lead to remote code execution' as KB4893 does
- 70 partly fixed: CERT-FR 'restates the affected versions' and NCSC-NL 'the vulnerability descriptions' hold, but 'neither with independent assessment' conflicts with NCSC-NL's Kans/Schade rating (low-confidence F3)
- 71 confirmed fixed: section says the structured fields still read Exploited: No when read on 2026-12-17 (fresh MSRC extract and API confirm 'Exploited: No')
- 72 confirmed fixed: 'Previdian's page as read on 2026-12-12' matches the earlier section's 'as of 2026-12-12' and the page's 'the vulnerability is not in CISA KEV'
- 73 declined by the main agent; accepted, the section carries the exploited status and the December Windows updates, not re-raised

### F3 Citation does not support the claim

#1 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · claim 4367913931 · "that writes to the SRP-secret attribute or LDAP Password Modify operations from hosts that are not vCenter nodes deserve an alert"
  (low confidence) Lupovis lists 'Writes to vmwSRPSecret and LDAP Password Modify extended operations from hosts that are not vCenter nodes' as one of its 'New indicators from 16 December', and its hunting section says only 'ordinary clients do not bind with SRP'; the words 'worth an alert on their own' appear on the page only for calls on TCP 2012 (vmdirdbcp, vmdirsuperlog, CreateUser). Write 'lists ... among its new indicators' instead of 'deserve an alert'.
  class: modality

#2 · 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves · claim 49163695a4 · "CERT-FR restates the affected versions and NCSC-NL the vulnerability descriptions, neither with independent assessment"
  (low confidence) NCSC-NL's NCSC-2026-0276 prints its own '## Kans medium ## Schade high' rating and an '## Interpretaties' paragraph, and CERT-FR prints a '## Risques' list, so 'neither with independent assessment' overstates. Drop the clause or say they add only a generic risk rating to the vendor's content.
  class: scope

### F11 Editorial / less-is-more flags

#3 · 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves · claim ed6c2f548f · "a second authority for the exploitation the Canadian Centre for Cyber Security reported on 2026-12-02; upgrading the console is now the first task."
  Record summary states more than its section: the 2026-12-17 section carries only the CISA KEV addition and the CCCS context, and 'upgrading the console is now the first task' is stated only in the body's Defender takeaway and actions. End the summary at 'reported on 2026-12-02' (the actions, body and priority changes are declared in fields).

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 40 in scope, 40 with a verdict row (F3 2, ok 37, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  claim_id: '4367913931'
  url_or_quote: that writes to the SRP-secret attribute or LDAP Password Modify operations from hosts that are not vCenter nodes deserve an alert
  summary: (low confidence) Lupovis lists 'Writes to vmwSRPSecret and LDAP Password Modify extended operations from hosts that are not vCenter nodes' as one of its 'New indicators from 16 December', and its hunting section says only 'ordinary clients do not bind with SRP'; the words 'worth an alert on their own' appear on the page only for calls on TCP 2012 (vmdirdbcp, vmdirsuperlog, CreateUser). Write 'lists ... among its new indicators' instead of 'deserve an alert'.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: 49163695a4
  url_or_quote: CERT-FR restates the affected versions and NCSC-NL the vulnerability descriptions, neither with independent assessment
  summary: '(low confidence) NCSC-NL''s NCSC-2026-0276 prints its own ''## Kans medium ## Schade high'' rating and an ''## Interpretaties'' paragraph, and CERT-FR prints a ''## Risques'' list, so ''neither with independent assessment'' overstates. Drop the clause or say they add only a generic risk rating to the vendor''s content.'
- code: F11
  category: editorial-advisory
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: ed6c2f548f
  url_or_quote: a second authority for the exploitation the Canadian Centre for Cyber Security reported on 2026-12-02; upgrading the console is now the first task.
  summary: 'Record summary states more than its section: the 2026-12-17 section carries only the CISA KEV addition and the CCCS context, and ''upgrading the console is now the first task'' is stated only in the body''s Defender takeaway and actions. End the summary at ''reported on 2026-12-02'' (the actions, body and priority changes are declared in fields).'
```

## Retro

KB463535 (Broadcom KB) is a JS shell and sign-in wall on every rung, so the 9080 claim could not be read; a scope hint marking known-walled hosts would save the four fetch attempts
Scope passages for derived rows (Exposure, Defender takeaway) pointed at unrelated pages; mapping them to the entry's own cited page would save a lookup per row
none beyond that
