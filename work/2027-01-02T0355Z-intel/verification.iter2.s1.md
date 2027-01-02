**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:35:19Z · ended_at=2027-01-02T05:39:59Z · duration_seconds=280

## Verification report: 2027-01-02T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 1 (F3 cache@v3): confirmed fixed; both action names match StepSecurity's table.
- 2 (F4 triage): confirmed fixed; SafeDep lists environment variables, Docker configuration, API key and git authorization header.
- 3 (F3 takeaway 'public'): still wrong; 'what an affected job log held' still narrows rotation below every secret the job could read (F3).
- 4 (F8 scan results): confirmed fixed (SafeDep, StepSecurity).
- 5 (F8 record before delete): confirmed fixed.
- 6 (F8 templates/stats, setup/templateman): confirmed fixed, but the same rewrite made rotation conditional on seeing hex dumps (F9).
- 7 (F8 auto-update): confirmed fixed in the Exposure paragraph; the pronoun 'them' has no antecedent (F11).
- 8 (run note, Late coverage line): true. GHSA-275v published 2026-12-10, no CVE, patched lines below the entry's releases; the SAML and CAS advisories are dated 2026-12-28.
- 9 (F8 fixed_versions, declined): decline holds; entry_record.py refuses the keys on an entry first published without them.
- 10 (F3 headline, low confidence): confirmed fixed; 'Keycloak exploitation suspected' matches BleepingComputer.

### F3 Citation does not support the claim

#1 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · claim ea16eceab6 · "Defender takeaway: "Do not trust a signature check in Nuclei below v3.12.0, and rotate what an affected job log held.""
  Every cited page says to rotate more than the log held. Post-mortem: 'rotate every secret that job had access to'. StepSecurity: 'Every secret the affected job could read.' SafeDep: 'every other secret of that job'. The logs only printed some secrets (variables with token-like names, a few files), so a team following this leaves the rest live, against actions[1] ('every secret that job could read'). Fix: 'rotate every secret an affected job could read', or cut the takeaway, which repeats actions[0] and actions[1].
  class: scope

### F8 Needs more research

#3 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · claim 5997684d89, 4ee673cce9 · "Detection: "downloaded v10.5.6 templates in template directories, CI caches and container images" and "execution records showing v10.5.6 code templates run with `-code`""
  Both lines search only v10.5.6, while the Exposure line also covers `main` templates of 04:14 to 06:54 UTC. StepSecurity: 'If you synced `main` between 04:14 and 06:55, or downloaded `v10.5.6`: Delete the `code/probes/` folder'; post-mortem: 'templates `v10.5.6` or `main` with `-code`'. A team that pulled `main` is exposed and finds nothing. Decision/detection: widen both lines to 'v10.5.6, or `main` synced 04:14 to 06:54 UTC' (replaces 'downloaded v10.5.6 templates' / 'v10.5.6 code templates').
  class: scope

### F9 Surface contradiction

#2 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · claim 7fce6b9990 · "actions[1]: "If a log shows ProjectDiscovery's hex dumps, rotate every secret that job could read: `projectdiscovery/nuclei-action@v3` or `nuclei-action/cache@v3` (05:25 to 06:48 UTC), ...""
  Only ProjectDiscovery sets that condition. SafeDep: 'Replace every secret of a workflow that ran `nuclei-action@v3` from 05:57 to 06:49 UTC, or `projectdiscovery/actions@v1` from 04:30 to 05:17 UTC'. StepSecurity: 'if your workflows ran ... rotate the secrets available to those jobs' and 'Missing markers do not rule out exposure if your logs are incomplete.' The iteration-1 text ordered rotation 'if it ran ...' and named the limit as ProjectDiscovery's; the fix made that limit the instruction, so a team with expired or partial logs rotates nothing. The action refs also follow 'could read:', so they read as the secrets rather than the runs. Fix: 'Rotate every secret readable by a job that ran <those actions> in <those windows> on 1 January (ProjectDiscovery limits this to logs showing its markers; StepSecurity says missing markers do not clear incomplete logs)', keeping the record-first and delete clauses.
  class: actions

### F11 Editorial / less-is-more flags

#4 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · claim 88e1b38259 · ""Nuclei below v3.12.0 still trusts the old key (...). Templates update automatically, so a `-code` scan between 04:44 and 06:12 UTC may have run them""
  'them' has no antecedent: the sentence before is about the old key. StepSecurity also limits the automatic update: 'unless that check is turned off'. Fix: 'Templates update automatically unless turned off, so a `-code` scan between 04:44 and 06:12 UTC may have run the v10.5.6 test templates'.

#5 · 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · "updates[2027-01-02].summary: "... are affected with no fix available, while the Cloud service is fixed from 1 January.""
  The record summary states less than its section, which adds that Siemens advises disabling external identity providers, reviewing users created or linked through them and signing out all realm sessions (check 10d). The change line carries part of it. Optional: add one short clause.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 2, advisory: 2)

Coverage: not assessed on a post-fix pass (no whole-run checks); F10 count 0.
Claims: 35 in scope, 35 with a verdict row (F3 1, ok 34)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  claim_id: ea16eceab6
  url_or_quote: 'Defender takeaway: "Do not trust a signature check in Nuclei below v3.12.0, and rotate what an affected job log held."'
  summary: 'Every cited page says to rotate more than the log held. Post-mortem: ''rotate every secret that job had access to''. StepSecurity: ''Every secret the affected job could read.'' SafeDep: ''every other secret of that job''. The logs only printed some secrets (variables with token-like names, a few files), so a team following this leaves the rest live, against actions[1] (''every secret that job could read''). Fix: ''rotate every secret an affected job could read'', or cut the takeaway, which repeats actions[0] and actions[1].'
- code: F9
  category: surface-contradiction
  class: actions
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  claim_id: 7fce6b9990
  url_or_quote: 'actions[1]: "If a log shows ProjectDiscovery''s hex dumps, rotate every secret that job could read: `projectdiscovery/nuclei-action@v3` or `nuclei-action/cache@v3` (05:25 to 06:48 UTC), ..."'
  summary: 'Only ProjectDiscovery sets that condition. SafeDep: ''Replace every secret of a workflow that ran `nuclei-action@v3` from 05:57 to 06:49 UTC, or `projectdiscovery/actions@v1` from 04:30 to 05:17 UTC''. StepSecurity: ''if your workflows ran ... rotate the secrets available to those jobs'' and ''Missing markers do not rule out exposure if your logs are incomplete.'' The iteration-1 text ordered rotation ''if it ran ...'' and named the limit as ProjectDiscovery''s; the fix made that limit the instruction, so a team with expired or partial logs rotates nothing. The action refs also follow ''could read:'', so they read as the secrets rather than the runs. Fix: ''Rotate every secret readable by a job that ran <those actions> in <those windows> on 1 January (ProjectDiscovery limits this to logs showing its markers; StepSecurity says missing markers do not clear incomplete logs)'', keeping the record-first and delete clauses.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  claim_id: 5997684d89, 4ee673cce9
  url_or_quote: 'Detection: "downloaded v10.5.6 templates in template directories, CI caches and container images" and "execution records showing v10.5.6 code templates run with `-code`"'
  summary: 'Both lines search only v10.5.6, while the Exposure line also covers `main` templates of 04:14 to 06:54 UTC. StepSecurity: ''If you synced `main` between 04:14 and 06:55, or downloaded `v10.5.6`: Delete the `code/probes/` folder''; post-mortem: ''templates `v10.5.6` or `main` with `-code`''. A team that pulled `main` is exposed and finds nothing. Decision/detection: widen both lines to ''v10.5.6, or `main` synced 04:14 to 06:54 UTC'' (replaces ''downloaded v10.5.6 templates'' / ''v10.5.6 code templates'').'
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  claim_id: 88e1b38259
  url_or_quote: '"Nuclei below v3.12.0 still trusts the old key (...). Templates update automatically, so a `-code` scan between 04:44 and 06:12 UTC may have run them"'
  summary: '''them'' has no antecedent: the sentence before is about the old key. StepSecurity also limits the automatic update: ''unless that check is turned off''. Fix: ''Templates update automatically unless turned off, so a `-code` scan between 04:44 and 06:12 UTC may have run the v10.5.6 test templates''.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering
  url_or_quote: 'updates[2027-01-02].summary: "... are affected with no fix available, while the Cloud service is fixed from 1 January."'
  summary: 'The record summary states less than its section, which adds that Siemens advises disabling external identity providers, reviewing users created or linked through them and signing out all realm sessions (check 10d). The change line carries part of it. Optional: add one short clause.'
```

## Retro

The actions[1] regression showed only after reading claims.iter1.yaml; the scope file could print the pre-fix text beside each `why: changed` claim.
The SafeDep body (39 KB) overflowed the console and needed a second Read; the scope passages were otherwise good pointers.
