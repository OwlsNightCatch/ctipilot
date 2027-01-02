**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:18:59Z · ended_at=2027-01-02T05:25:13Z · duration_seconds=374

## Verification report: 2027-01-02T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · claim 322d6c9086 · "actions[1]: "Replace every secret a job could read if it ran `nuclei-action@v3` or `cache@v3` (05:25 to 06:48 UTC)""
  No cited page names a bare `cache@v3`. StepSecurity names `nuclei-action@v3` and `nuclei-action/cache@v3` (table of affected actions, 05:25 to 06:48, secrets logged from 05:57); the post-mortem names only `nuclei-action@v3`. As written a reader takes `cache@v3` for GitHub's own `actions/cache@v3` and either rotates every secret of unrelated workflows or misses the ProjectDiscovery sub-action. Fix: write `projectdiscovery/nuclei-action/cache@v3` and rest it on StepSecurity.
  class: actions

#3 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · claim f2aff99d8d · "Defender takeaway: "Do not trust a signature check in Nuclei below v3.12.0, and rotate what a public job log held.""
  The condition 'public' is on no cited page as a limit on rotation. The post-mortem: 'If a workflow log has any of the markers listed above, rotate every secret that job had access to.' SafeDep: 'Replace every secret of a workflow that ran' the actions, and 'anyone who can read the log can read them'; StepSecurity mentions public repositories only to say who else could read. A team with private repositories reads that it need not rotate, against actions[1]. Fix: 'rotate what an affected job log held', public or private.
  class: scope

#10 · 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · claim 1d78d14d8e · "headline: "Keycloak flaw also hits Siemens Industrial Edge Management Pro: no fix as of 2 January, exploitation suspected""
  (low confidence) 'exploitation suspected' follows the Siemens clause and reads as suspected exploitation of Siemens IEM. The Siemens advisory reports none; the suspicion is BleepingComputer's 2026-12-20 report on Keycloak in general, from unnamed incident responders, before the Siemens advisory. Fix: drop the tail, or name whose suspicion it is ('Keycloak exploitation suspected').
  class: exploitation

### F4 Unsupported / hallucinated facts

#2 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · claim 9cfb4d2313 · "Triage: "A hexadecimal log block counts when it decodes to environment variables.""
  No cited page limits a hit to environment variables. SafeDep says the actions@v1 code printed `PDCP_API_KEY`, the git authorization header, the job environment and the Docker configuration file as hexadecimal text, and StepSecurity says goreleaser printed 'the environment and Docker config'. A triager who follows the rule discards a dump of registry credentials or the git header. Fix: cut the sentence, or say any such block in a run of the window counts, whether it decodes to environment variables, a Docker configuration, an API key or a git credential header (SafeDep).
  class: uncited

### F8 Needs more research

#4 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · "actions[2]: "remove that template copy and rotate the secrets on that machine.""
  Missing decision: the scan results themselves hold the secrets. SafeDep: 'The results file therefore contains the user’s own secrets, and each saved or uploaded copy exposes them again.' StepSecurity: 'rotate the secrets on that machine and treat the scan results as sensitive.' A team that rotates but leaves result files, CI artifacts or uploaded reports in place keeps the values readable. Fix: add to actions[2] to delete or restrict the results of those -code scans and every uploaded copy; the clause 'ProjectDiscovery says that server is its own, ...' can be shortened to pay for it.
  class: actions

#5 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · "actions[1]: "Delete those logs and pin the actions to full commit SHAs.""
  Dropped condition that changes what an IR team does. StepSecurity: 'Before deleting logs that contain secrets, record the run and job IDs, timestamps and resolved commits, and keep any copy under restricted access.' The action orders deletion first and destroys the evidence of which commit each job ran. Fix: 'Record run and job IDs, times and resolved commits, then delete those logs'.
  class: actions

#6 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · "actions[1]: "or `projectdiscovery/actions@v1` `setup/go` or `goreleaser` (04:30 to 05:19 UTC)""
  Narrows who must act. The post-mortem's row is any workflow 'using projectdiscovery/actions@v1', and StepSecurity says 'Some actions in `projectdiscovery/actions`, such as `templates/stats` and `setup/templateman`, call `setup/go@v1` internally'. A workflow that calls only those would not be rotated. Fix: 'any `projectdiscovery/actions@v1` step, including `templates/stats` and `setup/templateman`, which call `setup/go@v1`'.
  class: scope

#7 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · "Exposure: "Nuclei runs with `-code` (off by default) on release v10.5.6 or on `main` templates of 04:14 to 06:54 UTC""
  Missing how to tell who is exposed: v10.5.6 arrived by itself. StepSecurity: 'Nuclei checks for newer templates when it runs and updates them unless that check is turned off. An install that ran a scan between 04:44 and 06:12 UTC may have pulled `v10.5.6`.' A reader who never updated templates by hand concludes he is not affected. Fix: add that templates update automatically, so any -code scan between 04:44 and 06:12 UTC on 1 January may have run them.
  class: scope

#8 · 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated · "Whole-run check 19: the entry's actions[1] and Detection check accounts only; the run note says "Rocket.Chat's 10 December pre-authentication code execution advisory (GHSA-275v-8m8g-q3wq, no CVE) ... never covered""
  The fire surfaced a Critical unauthenticated RCE chain on the same product and ships nothing about it to readers. https://github.com/RocketChat/Rocket.Chat/security/advisories/GHSA-275v-8m8g-q3wq (2026-12-10): 'Two security issues form a complete pre-auth RCE chain', 'requires no credentials or victim interaction', affected >= 7.9.0, <= 9.1.0-rc.4, patched 9.1.0, 9.0.1, 8.9.2, 8.8.3, 8.7.3, 8.6.5, 8.5.6. A server still below those needs a host compromise check, not only the account review this entry asks for. Fix: one cited sentence under Exposure or the takeaway.
  class: exploitation

#9 · 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · "cves[CVE-2026-127227] (and cves[CVE-2026-114461]): no fixed_versions list on the row"
  The fire rewrote the row (`cves` is a declared field) and the cited Censys page states the fixed releases ('Fixed in Keycloak 26.8.3 (December 15, 2026), Red Hat build of Keycloak 26.4.19 and 26.6.10, and Red Hat Single Sign-On 7.6.15'), yet the row carries no fixed_versions, unlike the fire's new vulnerability entries. Values to write on both rows: fixed_versions ["26.8.3", "26.4.19", "26.6.10", "7.6.15"]; no affected_ranges, since the pages state no start beyond a branch.
  class: version

### Verdict

NEEDS_FIXES (truth: 3, editorial: 6, advisory: 1)

Coverage: no missed angle found (F10 count 0); one item the fire surfaced but did not carry is filed as F8 on the Rocket.Chat entry. Run notes: facts line, tool-change note (50 rowless lines), actions@v1 window and candidate source checked against disk and pages.
Claims: 35 in scope, 35 with a verdict row (F3 3, F4 1, ok 31)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  claim_id: 322d6c9086
  url_or_quote: 'actions[1]: "Replace every secret a job could read if it ran `nuclei-action@v3` or `cache@v3` (05:25 to 06:48 UTC)"'
  summary: 'No cited page names a bare `cache@v3`. StepSecurity names `nuclei-action@v3` and `nuclei-action/cache@v3` (table of affected actions, 05:25 to 06:48, secrets logged from 05:57); the post-mortem names only `nuclei-action@v3`. As written a reader takes `cache@v3` for GitHub''s own `actions/cache@v3` and either rotates every secret of unrelated workflows or misses the ProjectDiscovery sub-action. Fix: write `projectdiscovery/nuclei-action/cache@v3` and rest it on StepSecurity.'
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  claim_id: 9cfb4d2313
  url_or_quote: 'Triage: "A hexadecimal log block counts when it decodes to environment variables."'
  summary: 'No cited page limits a hit to environment variables. SafeDep says the actions@v1 code printed `PDCP_API_KEY`, the git authorization header, the job environment and the Docker configuration file as hexadecimal text, and StepSecurity says goreleaser printed ''the environment and Docker config''. A triager who follows the rule discards a dump of registry credentials or the git header. Fix: cut the sentence, or say any such block in a run of the window counts, whether it decodes to environment variables, a Docker configuration, an API key or a git credential header (SafeDep).'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  claim_id: f2aff99d8d
  url_or_quote: 'Defender takeaway: "Do not trust a signature check in Nuclei below v3.12.0, and rotate what a public job log held."'
  summary: 'The condition ''public'' is on no cited page as a limit on rotation. The post-mortem: ''If a workflow log has any of the markers listed above, rotate every secret that job had access to.'' SafeDep: ''Replace every secret of a workflow that ran'' the actions, and ''anyone who can read the log can read them''; StepSecurity mentions public repositories only to say who else could read. A team with private repositories reads that it need not rotate, against actions[1]. Fix: ''rotate what an affected job log held'', public or private.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  url_or_quote: 'actions[2]: "remove that template copy and rotate the secrets on that machine."'
  summary: 'Missing decision: the scan results themselves hold the secrets. SafeDep: ''The results file therefore contains the user’s own secrets, and each saved or uploaded copy exposes them again.'' StepSecurity: ''rotate the secrets on that machine and treat the scan results as sensitive.'' A team that rotates but leaves result files, CI artifacts or uploaded reports in place keeps the values readable. Fix: add to actions[2] to delete or restrict the results of those -code scans and every uploaded copy; the clause ''ProjectDiscovery says that server is its own, ...'' can be shortened to pay for it.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  url_or_quote: 'actions[1]: "Delete those logs and pin the actions to full commit SHAs."'
  summary: 'Dropped condition that changes what an IR team does. StepSecurity: ''Before deleting logs that contain secrets, record the run and job IDs, timestamps and resolved commits, and keep any copy under restricted access.'' The action orders deletion first and destroys the evidence of which commit each job ran. Fix: ''Record run and job IDs, times and resolved commits, then delete those logs''.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  url_or_quote: 'actions[1]: "or `projectdiscovery/actions@v1` `setup/go` or `goreleaser` (04:30 to 05:19 UTC)"'
  summary: 'Narrows who must act. The post-mortem''s row is any workflow ''using projectdiscovery/actions@v1'', and StepSecurity says ''Some actions in `projectdiscovery/actions`, such as `templates/stats` and `setup/templateman`, call `setup/go@v1` internally''. A workflow that calls only those would not be rotated. Fix: ''any `projectdiscovery/actions@v1` step, including `templates/stats` and `setup/templateman`, which call `setup/go@v1`''.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  url_or_quote: 'Exposure: "Nuclei runs with `-code` (off by default) on release v10.5.6 or on `main` templates of 04:14 to 06:54 UTC"'
  summary: 'Missing how to tell who is exposed: v10.5.6 arrived by itself. StepSecurity: ''Nuclei checks for newer templates when it runs and updates them unless that check is turned off. An install that ran a scan between 04:44 and 06:12 UTC may have pulled `v10.5.6`.'' A reader who never updated templates by hand concludes he is not affected. Fix: add that templates update automatically, so any -code scan between 04:44 and 06:12 UTC on 1 January may have run them.'
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated
  url_or_quote: 'Whole-run check 19: the entry''s actions[1] and Detection check accounts only; the run note says "Rocket.Chat''s 10 December pre-authentication code execution advisory (GHSA-275v-8m8g-q3wq, no CVE) ... never covered"'
  summary: 'The fire surfaced a Critical unauthenticated RCE chain on the same product and ships nothing about it to readers. https://github.com/RocketChat/Rocket.Chat/security/advisories/GHSA-275v-8m8g-q3wq (2026-12-10): ''Two security issues form a complete pre-auth RCE chain'', ''requires no credentials or victim interaction'', affected >= 7.9.0, <= 9.1.0-rc.4, patched 9.1.0, 9.0.1, 8.9.2, 8.8.3, 8.7.3, 8.6.5, 8.5.6. A server still below those needs a host compromise check, not only the account review this entry asks for. Fix: one cited sentence under Exposure or the takeaway.'
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering
  url_or_quote: 'cves[CVE-2026-127227] (and cves[CVE-2026-114461]): no fixed_versions list on the row'
  summary: 'The fire rewrote the row (`cves` is a declared field) and the cited Censys page states the fixed releases (''Fixed in Keycloak 26.8.3 (December 15, 2026), Red Hat build of Keycloak 26.4.19 and 26.6.10, and Red Hat Single Sign-On 7.6.15''), yet the row carries no fixed_versions, unlike the fire''s new vulnerability entries. Values to write on both rows: fixed_versions ["26.8.3", "26.4.19", "26.6.10", "7.6.15"]; no affected_ranges, since the pages state no start beyond a branch.'
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering
  claim_id: 1d78d14d8e
  url_or_quote: 'headline: "Keycloak flaw also hits Siemens Industrial Edge Management Pro: no fix as of 2 January, exploitation suspected"'
  summary: '(low confidence) ''exploitation suspected'' follows the Siemens clause and reads as suspected exploitation of Siemens IEM. The Siemens advisory reports none; the suspicion is BleepingComputer''s 2026-12-20 report on Keycloak in general, from unnamed incident responders, before the Siemens advisory. Fix: drop the tail, or name whose suspicion it is (''Keycloak exploitation suspected'').'
```

## Retro

The three ProjectDiscovery pages had to be read whole, since a dozen claims and all the F8 candidates turn on conditions the matched passages did not show.
The scope pointed the Siemens summary quote at an extract that drops the SUMMARY block; only the raw page copy carried it. Keeping the summary section in the extract would save the extra grep.
