**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T16:19:16Z · ended_at=2026-12-13T16:30:47Z · duration_seconds=691

## Verification report: 2026-12-13T1406Z-audit (iter1.s3, role first)

### F3 Citation does not support the claim

#1 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · claim 7d2b2c1793 · "WordPress.org closed all eight plugins on 2026-12-06 ([WordPress.org, 2026-12-06](https://wordpress.org/plugins/kubio/))"
  the cited Kubio listing carries only its own closure ("This plugin has been closed as of December 6, 2026 and is not available for download. This closure is temporary, pending a full review.") and names no sibling plugin; "all eight" is on the Wordfence page ("The Plugins Team closed all eight affected directory plugins"). Cite the Kubio listing for Kubio's closure and Wordfence for the eight, or drop the count from the WordPress.org clause.
  class: count

#2 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · claim 6c651bfa42 · "deactivate them or block their vendor feeds and delete the cached notices; on any sign of the chain treat the site as compromised ... ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/))"
  Wordfence's recommendations tell owners to update the two fixed plugins, deactivate or block the feeds, check accounts and clean up; none says to delete the cached notices (its transients appear only as indicators, and it says "Updating a plugin or waiting for a cached notice to expire does not remove an account or file already installed by the attacker"). Remove "and delete the cached notices" or state it as the entry's own step without the Wordfence citation.
  class: fix

#3 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · claim 1d30464356 · "At Wordfence's check of 9 December, One Page Express Companion 1.6.58 and iConvert Email Marketer 1.2.2 were available with the notification code removed, while six listings remained closed"
  (low confidence) Wordfence reviewed only the One Page Express Companion package ("found its remote notification fetch and display code removed"); for iConvert it says only "the iConvert Email Marketer 1.2.2 changelog also says the system was removed" and advises "its changelog says remote notifications were removed". The entry states the removal for both as Wordfence's finding. The same wording is in summary (2b4d9e4cf2), section (c327fc7930) and record (037cb469b0). Attribute the iConvert removal to its changelog.
  class: modality

#5 · 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center · claim 23bcc1011c · "affected: "Jira Software Data Center 10.3.26 and 11.3.12; Atlassian's bulletin also lists Jira Service Management Data Center (JSDSERVER-16937) without builds""
  the bulletin's "Jira Service Management Data Center and Server" row (raw page) carries builds at product level: Affected Versions 11.3.0 to 11.3.12 (LTS), 11.2.0 to 11.2.1, ... 10.3.0 to 10.3.26 (LTS), 10.2.0 to 10.2.1, fixed 11.3.13 (LTS) recommended and 10.3.27 (LTS). "Without builds" is wrong; say the bulletin gives product-level builds for JSM but no per-CVE builds, and state them. Same wording on CVE-2026-21607 (e0265851d7).
  class: version

#6 · 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center · claim e0265851d7 · "affected: "Jira Software Data Center 10.3.26 and 11.3.12; Atlassian's bulletin also lists Jira Service Management Data Center (JSDSERVER-16938) without builds""
  same defect as 23bcc1011c: the bulletin's JSM Data Center and Server row lists affected builds up to 10.3.26 and 11.3.12 and fixed 10.3.27 and 11.3.13 at product level, so "without builds" contradicts the page.
  class: version

### F8 Needs more research

#7 · 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center · claim 954e88e651 · "The bulletin gives no per-CVE builds for that product, so the affected and fixed builds stated for Jira Software Data Center do not settle a Jira Service Management instance. ... Check Jira Service Management Data Center builds against JSDSERVER-16937 and JSDSERVER-16938"
  the two cited pages already give JSM builds the entry withholds: the Atlassian bulletin's JSM row (affected 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12, fixed 10.3.27 and 11.3.13) and the Canadian Cyber Centre list ("Jira Service Management Data Center and Server - Versions prior to 10.3.27 - Versions prior to 11.3.13 - Versions 5.12.16 to 5.12.42"). State them with their per-product (not per-CVE) caveat in the Exposure line, the correction section and the action instead of sending the reader to tickets.
  class: version

### F11 Editorial / less-is-more flags

#10 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · claim eb23cd7748 · "type: correction ... "Splunk's advisory, revised on 2026-12-10, gives AppDynamics Events Service a fix in 26.7.2, not 26.7.4; Fortinet now lists seven products under investigation, not dozens.""
  all four deltas are publisher revisions after the entry's last update (Splunk changelog "2026-12-10: Updated Events Service fix version from 26.7.4 to 26.7.2", Fortinet timeline "2026-12-02: Products under investigation list updated", Broadcom 2026-12-10, Citrix 2026-12-09), not errors in what the entry said when written, so the record fits `update`. The correction also rewrote the dated 2026-11-29 section to say Splunk listed Events Service 26.7.2 then, while the new section says the advisory "listed [26.7.4] before": the entry now disagrees with itself about 2026-11-29. (low confidence on the typing, the self-disagreement is verbatim).

#11 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · claim 037cb469b0 · "record summary: "...six listings stay closed, and Wordfence now scores the flaw CVSS 3.1 4.7.""
  the section also reports Wordfence's relay of a customer report that Colibri Page Builder PRO 1.0.432-pro has the same unescaped display and needs a vendor fix; the record summary omits it, so it states less than the section (check 10d, no more and no less).

#12 · 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes · claim 5aa992588b · "Length-only trim ... cut the Strix scan statistics, the Hermes model and persona sentence, ... the further-websites count"
  every cut named in the record matches the diff and the cost, access-list and safety-control material survives in the 2026-09-30 correction, but the trimmed body no longer says what Strix or Hermes do (the only body mention of Strix is the 2026-12-07 update) and the "more than 100 further websites" count now lives only in the frontmatter summary. Keep one clause naming the three roles and the count, with its Gambit citation, so title, summary and body agree.

### F13 Analytical link as fact

#9 · 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template · claim 7e533858a9 · "Magnolia 6.4.12 already includes the 6.4.11-sp1 fix for CVE-2026-141170 and is outside the CVE's range"
  the 6.4.12 release notes say only "The Mail module renders FreeMarker mail templates without `ctx`, the current context. Magnolia 6.4.11-sp1 introduced this change, and 6.4.12 includes it." and never mention the CVE; the 6.4.11 notes tie the CVE to 6.4.11-sp1 but do not describe its change. Equating the ctx change with the CVE fix is the entry's inference. The body sentence ("mail-template change", plus the EUVD range) is hedged correctly; word the record summary and the frontmatter summary ("whose change 6.4.12 already includes") the same way, or say it is inferred.
  class: fix

### F14 Quantifier without source

#4 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · claim 55e9f576ca · "**Exposure:** any WordPress site running one of the eight plugins at those versions or earlier; harm needs an administrator to load a dashboard page while the notice is displayed (...), which ExtendThemes bounds to 5 December, 20:25 UTC to 7 December, 14:18 UTC"
  the vendor page states the window for Kubio only ("Only if both of these are true: your site uses the **Kubio** plugin; someone with administrator access logged into the WordPress admin dashboard between 5 December, 20:25 UTC and 7 December, 14:18 UTC", plus a Kubio PRO paragraph). Wordfence says the matching notice on the legacy feed was cached but not displayed, so the vendor bound does not describe the other seven. Scope the bound to Kubio and Kubio PRO; actions[0] applies the same window to every site running any of the eight.
  class: scope

### F18 Action-item discipline

#8 · 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center · claim aa46dca005 · "check Jira Service Management Data Center builds against Atlassian's JSDSERVER-16937 and JSDSERVER-16938 tickets."
  (low confidence) the action is not executable from the entry: both tickets answer an anonymous read with a login redirect (jira.atlassian.com/login.jsp?permissionViolation=true&os_destination=%2Fbrowse%2FJSDSERVER-16937), and the entry cites neither, so the checker cannot know what to compare. Replace the second half with the product-level builds the bulletin and the Cyber Centre give (JSM Data Center before 10.3.27 or 11.3.13).
  class: actions

### Verdict

NEEDS_FIXES (truth: 6, editorial: 1, advisory: 5)

Coverage: no missed angle found within shard s3 (whole-run checks 19 and 20 belong to shard s1)
Claims: 64 in scope, 64 with a verdict row (F13 1, F14 1, F18 1, F3 5, ok 56)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  claim_id: 7d2b2c1793
  url_or_quote: "WordPress.org closed all eight plugins on 2026-12-06 ([WordPress.org, 2026-12-06](https://wordpress.org/plugins/kubio/))"
  summary: "the cited Kubio listing carries only its own closure (\"This plugin has been closed as of December 6, 2026 and is not available for download. This closure is temporary, pending a full review.\") and names no sibling plugin; \"all eight\" is on the Wordfence page (\"The Plugins Team closed all eight affected directory plugins\"). Cite the Kubio listing for Kubio's closure and Wordfence for the eight, or drop the count from the WordPress.org clause."
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  claim_id: 6c651bfa42
  url_or_quote: "deactivate them or block their vendor feeds and delete the cached notices; on any sign of the chain treat the site as compromised ... ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/))"
  summary: "Wordfence's recommendations tell owners to update the two fixed plugins, deactivate or block the feeds, check accounts and clean up; none says to delete the cached notices (its transients appear only as indicators, and it says \"Updating a plugin or waiting for a cached notice to expire does not remove an account or file already installed by the attacker\"). Remove \"and delete the cached notices\" or state it as the entry's own step without the Wordfence citation."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  claim_id: 1d30464356
  url_or_quote: "At Wordfence's check of 9 December, One Page Express Companion 1.6.58 and iConvert Email Marketer 1.2.2 were available with the notification code removed, while six listings remained closed"
  summary: "(low confidence) Wordfence reviewed only the One Page Express Companion package (\"found its remote notification fetch and display code removed\"); for iConvert it says only \"the iConvert Email Marketer 1.2.2 changelog also says the system was removed\" and advises \"its changelog says remote notifications were removed\". The entry states the removal for both as Wordfence's finding. The same wording is in summary (2b4d9e4cf2), section (c327fc7930) and record (037cb469b0). Attribute the iConvert removal to its changelog."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  claim_id: 55e9f576ca
  url_or_quote: "**Exposure:** any WordPress site running one of the eight plugins at those versions or earlier; harm needs an administrator to load a dashboard page while the notice is displayed (...), which ExtendThemes bounds to 5 December, 20:25 UTC to 7 December, 14:18 UTC"
  summary: "the vendor page states the window for Kubio only (\"Only if both of these are true: your site uses the **Kubio** plugin; someone with administrator access logged into the WordPress admin dashboard between 5 December, 20:25 UTC and 7 December, 14:18 UTC\", plus a Kubio PRO paragraph). Wordfence says the matching notice on the legacy feed was cached but not displayed, so the vendor bound does not describe the other seven. Scope the bound to Kubio and Kubio PRO; actions[0] applies the same window to every site running any of the eight."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center
  claim_id: 23bcc1011c
  url_or_quote: "affected: \"Jira Software Data Center 10.3.26 and 11.3.12; Atlassian's bulletin also lists Jira Service Management Data Center (JSDSERVER-16937) without builds\""
  summary: "the bulletin's \"Jira Service Management Data Center and Server\" row (raw page) carries builds at product level: Affected Versions 11.3.0 to 11.3.12 (LTS), 11.2.0 to 11.2.1, ... 10.3.0 to 10.3.26 (LTS), 10.2.0 to 10.2.1, fixed 11.3.13 (LTS) recommended and 10.3.27 (LTS). \"Without builds\" is wrong; say the bulletin gives product-level builds for JSM but no per-CVE builds, and state them. Same wording on CVE-2026-21607 (e0265851d7)."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center
  claim_id: e0265851d7
  url_or_quote: "affected: \"Jira Software Data Center 10.3.26 and 11.3.12; Atlassian's bulletin also lists Jira Service Management Data Center (JSDSERVER-16938) without builds\""
  summary: "same defect as 23bcc1011c: the bulletin's JSM Data Center and Server row lists affected builds up to 10.3.26 and 11.3.12 and fixed 10.3.27 and 11.3.13 at product level, so \"without builds\" contradicts the page."
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center
  claim_id: 954e88e651
  url_or_quote: "The bulletin gives no per-CVE builds for that product, so the affected and fixed builds stated for Jira Software Data Center do not settle a Jira Service Management instance. ... Check Jira Service Management Data Center builds against JSDSERVER-16937 and JSDSERVER-16938"
  summary: "the two cited pages already give JSM builds the entry withholds: the Atlassian bulletin's JSM row (affected 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12, fixed 10.3.27 and 11.3.13) and the Canadian Cyber Centre list (\"Jira Service Management Data Center and Server - Versions prior to 10.3.27 - Versions prior to 11.3.13 - Versions 5.12.16 to 5.12.42\"). State them with their per-product (not per-CVE) caveat in the Exposure line, the correction section and the action instead of sending the reader to tickets."
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center
  claim_id: aa46dca005
  url_or_quote: "check Jira Service Management Data Center builds against Atlassian's JSDSERVER-16937 and JSDSERVER-16938 tickets."
  summary: "(low confidence) the action is not executable from the entry: both tickets answer an anonymous read with a login redirect (jira.atlassian.com/login.jsp?permissionViolation=true&os_destination=%2Fbrowse%2FJSDSERVER-16937), and the entry cites neither, so the checker cannot know what to compare. Replace the second half with the product-level builds the bulletin and the Cyber Centre give (JSM Data Center before 10.3.27 or 11.3.13)."
- code: F13
  category: analytical-link-as-fact
  class: fix
  entry: 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template
  claim_id: 7e533858a9
  url_or_quote: "Magnolia 6.4.12 already includes the 6.4.11-sp1 fix for CVE-2026-141170 and is outside the CVE's range"
  summary: "the 6.4.12 release notes say only \"The Mail module renders FreeMarker mail templates without `ctx`, the current context. Magnolia 6.4.11-sp1 introduced this change, and 6.4.12 includes it.\" and never mention the CVE; the 6.4.11 notes tie the CVE to 6.4.11-sp1 but do not describe its change. Equating the ctx change with the CVE fix is the entry's inference. The body sentence (\"mail-template change\", plus the EUVD range) is hedged correctly; word the record summary and the frontmatter summary (\"whose change 6.4.12 already includes\") the same way, or say it is inferred."
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  claim_id: eb23cd7748
  url_or_quote: "type: correction ... \"Splunk's advisory, revised on 2026-12-10, gives AppDynamics Events Service a fix in 26.7.2, not 26.7.4; Fortinet now lists seven products under investigation, not dozens.\""
  summary: "all four deltas are publisher revisions after the entry's last update (Splunk changelog \"2026-12-10: Updated Events Service fix version from 26.7.4 to 26.7.2\", Fortinet timeline \"2026-12-02: Products under investigation list updated\", Broadcom 2026-12-10, Citrix 2026-12-09), not errors in what the entry said when written, so the record fits `update`. The correction also rewrote the dated 2026-11-29 section to say Splunk listed Events Service 26.7.2 then, while the new section says the advisory \"listed [26.7.4] before\": the entry now disagrees with itself about 2026-11-29. (low confidence on the typing, the self-disagreement is verbatim)."
- code: F11
  category: editorial-advisory
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  claim_id: 037cb469b0
  url_or_quote: "record summary: \"...six listings stay closed, and Wordfence now scores the flaw CVSS 3.1 4.7.\""
  summary: "the section also reports Wordfence's relay of a customer report that Colibri Page Builder PRO 1.0.432-pro has the same unescaped display and needs a vendor fix; the record summary omits it, so it states less than the section (check 10d, no more and no less)."
- code: F11
  category: editorial-advisory
  entry: 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes
  claim_id: 5aa992588b
  url_or_quote: "Length-only trim ... cut the Strix scan statistics, the Hermes model and persona sentence, ... the further-websites count"
  summary: "every cut named in the record matches the diff and the cost, access-list and safety-control material survives in the 2026-09-30 correction, but the trimmed body no longer says what Strix or Hermes do (the only body mention of Strix is the 2026-12-07 update) and the \"more than 100 further websites\" count now lives only in the frontmatter summary. Keep one clause naming the three roles and the count, with its Gambit citation, so title, summary and body agree."
```

## Retro

Raw HTML of vendor tables (Atlassian bulletin) was the only place the product-level fixed builds sat; the extract dropped the rowspan cells, so the claim passages could not show them. A scope hint listing 'other' raw bodies for table claims would save a step.
Fixed internal KEV-tag records are cheap with one cisa-kev call for all CVEs; a ledger row per KEV tag could carry that result.
Tickets behind a login (JSDSERVER-*) look like pages to the ledger; a 'login-walled' mark on a cited or action-named URL would help.
