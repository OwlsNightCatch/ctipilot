**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:35:19Z · ended_at=2027-01-02T05:38:03Z · duration_seconds=164

## Verification report: 2027-01-02T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- #18 Registry line names the three values, whatever sets them: confirmed fixed
- #19 benign lookalike sentence: cut, confirmed
- #20 Locatoraid Triage line: cut, confirmed
- #21 data upload in title, headline, summary, body and Network telemetry: confirmed against the page
- #22 service install pair in Audit logs: confirmed
- #23 takeaway removes tasks and startup script before reboot and resets credentials: applied; order against the page's 'first' raised as a low-confidence F3
- #24 sourcing_note says exploitation is also worded as expected: confirmed
- #25 body says Patchstack itself marks it known exploited: confirmed
- #26 Locatoraid takeaway cut: confirmed
- #27 'on whole server drives, on workstation profiles over SMB': confirmed

### F3 Citation does not support the claim

#2 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · claim 5ae69815e7 · "remove the proxy and tunnel tasks and any planted startup script, bump the policy version before any reboot, then reset the used account"
  (low confidence) The page says 'Reset the domain account used by the crew first, then rotate krbtgt twice ..., then every privileged and service account'; the task removal follows in a separate sentence. The entry's 'then' puts the used-account reset after the removals. The page's 'first' may order only the credential resets. Fix: 'reset the used account first, rotate krbtgt twice (replicating between), then every privileged and service account; remove the proxy and tunnel tasks and any planted startup script, and bump the policy version before any reboot'.
  class: modality

### F8 Needs more research

#1 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · "With tamper protection on, Defender ignores most of the preference and policy changes the crew made"
  The driver layer is left without a countermeasure or a sign, and the one mitigation named can read as enough. Lupovis: 'With tamper protection on, most of this bounces ... The crew expected that, which is why the second layer exists', 'Enable the Microsoft vulnerable driver block list ... enforce it on servers too' and 'Hunt for driver loads from C:\\Windows\\Temp or any user-writable path, and for a new kernel service created right before it (System event 7045 with service type kernel driver, Sysmon event 6)'. Decision: block vulnerable drivers; detection: driver load. Fix: on the Exposure line say tamper protection does not stop the driver kill and to enable the vulnerable driver block list on servers too; add a Detection item for a kernel-driver service install or driver load from C:\\Windows\\Temp. It can replace the Application logs line (the Triage line already carries 5013).
  class: scope

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 1)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 33 in scope, 33 with a verdict row (F3 1, ok 32)

### Findings summary (machine-readable)

```yaml
- code: "F8"
  category: "needs-more-research"
  class: "scope"
  entry: "2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida"
  url_or_quote: "With tamper protection on, Defender ignores most of the preference and policy changes the crew made"
  summary: "The driver layer is left without a countermeasure or a sign, and the one mitigation named can read as enough. Lupovis: 'With tamper protection on, most of this bounces ... The crew expected that, which is why the second layer exists', 'Enable the Microsoft vulnerable driver block list ... enforce it on servers too' and 'Hunt for driver loads from C:\\Windows\\Temp or any user-writable path, and for a new kernel service created right before it (System event 7045 with service type kernel driver, Sysmon event 6)'. Decision: block vulnerable drivers; detection: driver load. Fix: on the Exposure line say tamper protection does not stop the driver kill and to enable the vulnerable driver block list on servers too; add a Detection item for a kernel-driver service install or driver load from C:\\Windows\\Temp. It can replace the Application logs line (the Triage line already carries 5013)."
- code: "F3"
  category: "claim-not-supported"
  class: "modality"
  entry: "2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida"
  claim_id: "5ae69815e7"
  url_or_quote: "remove the proxy and tunnel tasks and any planted startup script, bump the policy version before any reboot, then reset the used account"
  summary: "(low confidence) The page says 'Reset the domain account used by the crew first, then rotate krbtgt twice ..., then every privileged and service account'; the task removal follows in a separate sentence. The entry's 'then' puts the used-account reset after the removals. The page's 'first' may order only the credential resets. Fix: 'reset the used account first, rotate krbtgt twice (replicating between), then every privileged and service account; remove the proxy and tunnel tasks and any planted startup script, and bump the policy version before any reboot'."
```

## Retro

none
