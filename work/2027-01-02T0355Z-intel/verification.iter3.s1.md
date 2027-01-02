**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:46:25Z · ended_at=2027-01-02T05:49:50Z · duration_seconds=205

## Verification report: 2027-01-02T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- #5 Keycloak record summary: confirmed fixed (now adds 'Siemens advises disabling external identity providers', carried by SSA-252411).
- #8 Rhysida driver layer: confirmed fixed (block list on Exposure, kernel-driver service or driver-load Detection item, both on the Lupovis page); the removed Application logs line left event 5013 without its log (F8) and 'Its' reads as Defender's (F11).
- #9 Rhysida takeaway order: confirmed fixed (used account first, then krbtgt, then privileged and service accounts, as the page orders them).
- #10 Belgian insurer Power BI control: confirmed fixed (service-principal API setting limited to one security group, on the page).
- #11 Belgian insurer Exposure: confirmed fixed (client-credentials secrets in code, configuration or documents, carried by the page).

### F8 Needs more research

#1 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · "**Triage:** ... and 5013 on a server means someone is trying to change protected settings"
  The entry now names no log for event 5013: the iteration 2 fix removed the 'Application logs: Defender Operational events 5001, 5007 and 5013' line, so a reader cannot tell which channel to watch (detection). Lupovis: 'Defender's own log (Microsoft-Windows-Windows Defender/Operational) records the attempt: ... 5013 (tamper protection blocked a change)'. Fix, in the same Triage line: 'and Defender Operational event 5013 (tamper protection blocked a change) on a server means someone is trying to change protected settings'.

### F11 Editorial / less-is-more flags

#2 · 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida · "With tamper protection on, Defender ignores most of the preference and policy changes the crew made. Its vulnerable driver is the fallback, so enable the vulnerable driver block list on servers too"
  'Its' follows a sentence whose subject is Defender, so it reads as Defender's driver; the page means the crew's second layer ('The crew expected that, which is why the second layer exists'). Fix: 'The crew's fallback is a vulnerable driver, so enable ...'. Same paragraph pattern one line up: 'It then forced off virtual machines' follows a sentence about the uploader; write 'The crew then'.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 1)

Coverage: not assessed: a post-fix pass runs no whole-run check
Claims: 29 in scope, 29 with a verdict row (ok 29)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  url_or_quote: "**Triage:** ... and 5013 on a server means someone is trying to change protected settings"
  summary: "The entry now names no log for event 5013: the iteration 2 fix removed the 'Application logs: Defender Operational events 5001, 5007 and 5013' line, so a reader cannot tell which channel to watch (detection). Lupovis: 'Defender's own log (Microsoft-Windows-Windows Defender/Operational) records the attempt: ... 5013 (tamper protection blocked a change)'. Fix, in the same Triage line: 'and Defender Operational event 5013 (tamper protection blocked a change) on a server means someone is trying to change protected settings'."
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/lupovis-crew-server-files-show-a-domain-admin-to-rhysida
  url_or_quote: "With tamper protection on, Defender ignores most of the preference and policy changes the crew made. Its vulnerable driver is the fallback, so enable the vulnerable driver block list on servers too"
  summary: "'Its' follows a sentence whose subject is Defender, so it reads as Defender's driver; the page means the crew's second layer ('The crew expected that, which is why the second layer exists'). Fix: 'The crew's fallback is a vulnerable driver, so enable ...'. Same paragraph pattern one line up: 'It then forced off virtual machines' follows a sentence about the uploader; write 'The crew then'."
```

## Retro

Both Lupovis posts are 35 to 50 KB, so the dealership body overflowed the console and had to be paged from a saved file; full-sentence passage windows per claim would have spared the whole read.
