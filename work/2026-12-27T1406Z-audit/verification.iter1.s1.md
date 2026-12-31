**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-27T16:08:38Z · ended_at=2026-12-27T16:27:20Z · duration_seconds=1122

## Verification report: 2026-12-27T1406Z-audit (iter1.s1, role first)

### F3 Citation does not support the claim

#9 · 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited · claim 5ac0ab5880 · "Together the pair leads from no access to root on the appliance."
  Cited to SonicWall PSIRT, which says only that CVE-2026-15410 'in specific conditions could potentially enable a remote authenticated attacker as administrator to execute arbitrary OS commands': no root and no chain. Cite Volexity ('obtain root-level access') or end the sentence without root.
  class: modality

#10 · 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited · claim 326855ea33 · "Patching alone does not remove what the actor left behind ([Volexity, 2026-07-17])"
  The Volexity post says no such thing (its only patch wording is the hotfix versions). Cite Resecurity ('A patched appliance that still contains ROOTRUN or KNUCKLEBALL remains compromised') or Security Affairs ('Patching alone isn't sufficient if exploitation has already occurred').
  class: attribution

#14 · 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce · claim 611a66528b · "the vendor changelog confirms the fixed version and its date"
  control-webpanel.com/changelog lists 0.9.8.1225 of 06/05/2026 without any word on this flaw: only Karma says the vendor fixed it there. The same note says CCB 'relays the flaw without an assessment of its own', while CCB gives its own risk assessment ('no evidence of exploitation in the wild ... high-priority risk'). Say the changelog dates the release and drop the CCB clause.
  class: attribution

#15 · 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce · claim d4343c46c3 · "(CWE-89, CVSS 3.1 9.8 `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`; CVSS 4.0 9.3)"
  The only citation now covering this sentence is the Karma one added at the end of the next sentence, and that page carries no CWE or CVSS. CCB carries CWE-89 and 9.8, so put the CCB citation on this sentence. CVSS 4.0 9.3 is on neither cited page: cite the VulnCheck advisory for it or drop it.
  class: cvss

#21 · 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync · claim a906440463 · "so the blocklist now guards the sink directly ([Patchstack, 2026-08-27](https://patchstack.com/articles/critical-unauthenticated-file-upload-to-rce-in-elementor-pro-plugin/))."
  The page was published 2026-08-19 (modified 2026-08-28) and prints no 27 August date. The entry's other two citations of it say 2026-08-19: use that date.
  class: date

#22 · 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated · claim 22b47918af · "an instance on a listed build, or on Zurich Patch 10 Hot Fix 4b, Australia Patch 5 or Brazil Patch 1, already has the remediations ([ServiceNow, 2026-12-16])"
  KB3241765 lists none of the three builds, as this fire's own section says ('ServiceNow's own table does not list'). Cite the CCB advisory for them (its affected list reads 'versions prior to Patch 10 Hot Fix 4b', 'prior to Patch 5', 'prior to Patch 1').
  class: fix

### F4 Unsupported / hallucinated facts

#1 · docs/audits/2026-12-27-quality-audit.md · "'Lead' marks an entry of step 6a, where a pass re-read one claim and not the whole entry."
  Section 3 marks 16 rows 'lead'. 14 of them are not step 6a: truth-TH.yaml read them whole (step 6b) and graded 10 factual-error (F5 APM 94127, iCagenda, M365, Control Web Panel, Januscape, Johnson Controls, Ubiquiti, Retelit, CaptiveCrunch, DPRK) and 4 imprecision (BACS, TP-Link, FortiOS CAPWAP, GTG-20006). TH and TG carry no leads_6a row, and Claroty Danfoss and Xen Orchestra are in no truth file. So the table shows 20 factual-error rows against the 30 of section 2. Fix: give the 14 rows their truth-TH verdict (the table generator seems to have left TH out), and label the other two by what they came from.
  class: count

#2 · docs/audits/2026-12-27-quality-audit.md · "Two were lost by defects in our own tools, two by drops that gave no reason of their own, one under a rule that has changed since, and one because a fact came later."
  The LemonLDAP fact did not come later. The 12-24 fire's own finding (work/2026-12-24T0355Z-intel/findings.S1.yaml) already held the CPAN announcement of 12-23 with unsigned SAML responses from federation-loaded IdPs and one-time tokens 'predictable at the default tokenUseGlobalStorage=0', then dropped it as needing non-default settings. Fix: 'and one because the drop's reason overlooked a default path its own source stated' (also the section 4 row).
  class: attribution

#3 · docs/audits/2026-12-27-quality-audit.md · "65 such entries wait. At 30 a week that is two more audits."
  legacy_review.py --unaudited --stats prints 65 open, and step 6b takes 30 an audit: 65 needs three more audits (30, 30, 5), not two.
  class: count

#4 · docs/audits/2026-12-27-quality-audit.md · "The share of `high` and `critical` among the week's entries is about 35%, above the alarm line"
  window-review.md gives a `high` share of 34% (16 of 47) before this audit's two raises. With 18 high and 2 critical of the 47 entries of the window, the high and critical share is 43% (20 of 47), and `high` alone 38%. Fix the figure or say which share and when.
  class: count

#19 · 2026-07-10/cve-2026-48939-icagenda-joomla-unauth-file-upload-rce-kev · claim 71fe0930b1 · "SP Page Builder, Page Builder CK and Balbooa Forms had the same kind of unauthenticated upload flaw at about the same time"
  None of the entry's cited pages (mySites zero-day post, mySites 4.0.19 post, CISA alert of 07-10) names SP Page Builder or Page Builder CK. CISA names Balbooa only. Cite the pages on those two flaws or cut the names.
  class: uncited

### F8 Needs more research

#11 · 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited · "SonicWall tells customers to re-image an appliance when signs of compromise are present, not in every case."
  The record summary (2026-12-27T15:22:50Z) states only the re-image condition. Its section also reverses a detection: connections to internal systems and the directory server are normal for an SMA 1000, so look for /wsproxy without a session cookie. A team that used the earlier sign needs that in the summary.

### F11 Editorial / less-is-more flags

#8 · docs/audits/2026-12-27-quality-audit.md · "XWiki shows a limit of the audit as well: G1 was told to test the drop against its reopen condition, and let it stand."
  The paragraph sits under '### Correctly dropped', but XWiki was published by this audit. Move it under 'Published by this audit'.

#12 · 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited · "so a rollback outside a planned maintenance window needs an explanation."
  The sign is a rollback name with path-traversal sequences, which is hostile inside a window too. Say a traversal-named rollback needs a forensic check whenever it happens.

#13 · 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited · "so hunting for a fixed URL is the wrong shape"
  (pre-existing) SonicWall's cited PSIRT advisory lists two fixed request paths as indicators, and Volexity calls them a strong indicator. The sentence may lead a reader to skip the vendor's check.

#16 · 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce · "names the Roundcube logs directory as the place the web shell is written to, a detail first credited to CCB."
  Record-keeping narration that reads as if CCB had reported the directory. Say 'the discoverer, not CCB as first published, names the Roundcube logs directory', or cut the clause.

#17 · 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce · "Mapped to `T1190 Exploit Public-Facing Application` for the SQLi vector and `T1505.003 Server Software Component: Web Shell`"
  (pre-existing) Pipeline narration in reader text: cut the sentence, the frontmatter carries the ids.

#23 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · "## Correction — 2026-12-27T15:05:03Z (NCSC Switzerland's "Actively Exploited" status and watchTowr's report are one observation, not two)"
  The section only regrades source independence and changes nothing a responder does (check 10h): make the record internal.

#24 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · "Wiz Research has now published the exploitation pattern that the vendor had withheld."
  This fire dropped 'this entry previously said', so the entry now states as fact that JFrog withheld the pattern. No cached page says so. Say JFrog's advisory does not give it, or cut the clause.

#25 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · "The exploitation report comes from watchTowr and the detection detail from Wiz Research, and NCSC-CH relays both."
  Wiz also observed exploitation itself (the new section says so). Name it beside watchTowr for the exploitation report.

### F14 Quantifier without source

#5 · docs/audits/2026-12-27-quality-audit.md · "TB, TC and TF could not read 65 claims whose pages did not answer."
  The truth claim files hold 122 `unreadable` rows, not 65: TB 25, TC 17, TF 23, and also TA 40 (pkzh.ch 'connection reset and WebFetch 503', paywall and others, pages still not cached), TD 8 and TG 9. The Method section tells the operator that about half as many claims went unread as did.
  class: count

#6 · docs/audits/2026-12-27-quality-audit.md · "2 of 20 interactive commits carry no session trailer (v4.164, v4.165)."
  fire-changes.md lists 20 commits of other sessions, all with a trailer, and separately the 2 without one (v4.164, v4.165): 2 of 22, not 2 of 20.
  class: count

#7 · docs/audits/2026-12-27-quality-audit.md · "**Latency:** a median of 13.3 h from the source to the entry."
  fire-review.md: 13.3 h is from the CVE record's first publication to discovered_at, over 7 of 19 new critical and high entries. Over all 19 (day precision) it is 28.6 h. Name the start point and the 7 of 19.
  class: scope

#20 · 2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage · claim e81e480751 · "Any staff member who used hotel WiFi is therefore in scope for the device-code and device-registration checks above."
  Anthropic limits this to guests of hotels using the compromised vendors (at least three), and the lures there staged Windows, Android and iOS malware, which the device-code and registration checks do not cover. Scope it to those hotels and name a compromise check of the device.
  class: scope

### F18 Action-item discipline

#18 · 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce · "Hunt CWP/web-server access logs for SQL syntax (UNION, SLEEP(), INTO DUMPFILE/OUTFILE) in the userRes POST parameter"
  (pre-existing) Access logs do not record POST bodies, so the hunt as written cannot run. Name a source that records bodies (WAF or database query log) or reduce the action to the web shell check and the cwpsvc shell alert.

### Verdict

NEEDS_FIXES (truth: 15, editorial: 1, advisory: 9)

Coverage: no missed angle found (re-sweep items all published, dropped with a reopen condition or already covered. The Valais staff data release and the cantons restricting online services are in the store)
Claims: 107 in scope, 107 with a verdict row (F14 1, F3 6, F4 1, ok 99)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: count
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: '''Lead'' marks an entry of step 6a, where a pass re-read one claim and not the whole entry.'
  summary: 'Section 3 marks 16 rows ''lead''. 14 of them are not step 6a: truth-TH.yaml read them whole (step 6b) and graded 10 factual-error (F5 APM 94127, iCagenda, M365, Control Web Panel, Januscape, Johnson Controls, Ubiquiti, Retelit, CaptiveCrunch, DPRK) and 4 imprecision (BACS, TP-Link, FortiOS CAPWAP, GTG-20006). TH and TG carry no leads_6a row, and Claroty Danfoss and Xen Orchestra are in no truth file. So the table shows 20 factual-error rows against the 30 of section 2. Fix: give the 14 rows their truth-TH verdict (the table generator seems to have left TH out), and label the other two by what they came from.'
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: Two were lost by defects in our own tools, two by drops that gave no reason of their own, one under a rule that has changed since, and one because a fact came later.
  summary: 'The LemonLDAP fact did not come later. The 12-24 fire''s own finding (work/2026-12-24T0355Z-intel/findings.S1.yaml) already held the CPAN announcement of 12-23 with unsigned SAML responses from federation-loaded IdPs and one-time tokens ''predictable at the default tokenUseGlobalStorage=0'', then dropped it as needing non-default settings. Fix: ''and one because the drop''s reason overlooked a default path its own source stated'' (also the section 4 row).'
- code: F4
  category: hallucinated-fact
  class: count
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: 65 such entries wait. At 30 a week that is two more audits.
  summary: 'legacy_review.py --unaudited --stats prints 65 open, and step 6b takes 30 an audit: 65 needs three more audits (30, 30, 5), not two.'
- code: F4
  category: hallucinated-fact
  class: count
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: The share of `high` and `critical` among the week's entries is about 35%, above the alarm line
  summary: window-review.md gives a `high` share of 34% (16 of 47) before this audit's two raises. With 18 high and 2 critical of the 47 entries of the window, the high and critical share is 43% (20 of 47), and `high` alone 38%. Fix the figure or say which share and when.
- code: F14
  category: quantifier-without-source
  class: count
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: TB, TC and TF could not read 65 claims whose pages did not answer.
  summary: 'The truth claim files hold 122 `unreadable` rows, not 65: TB 25, TC 17, TF 23, and also TA 40 (pkzh.ch ''connection reset and WebFetch 503'', paywall and others, pages still not cached), TD 8 and TG 9. The Method section tells the operator that about half as many claims went unread as did.'
- code: F14
  category: quantifier-without-source
  class: count
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: 2 of 20 interactive commits carry no session trailer (v4.164, v4.165).
  summary: 'fire-changes.md lists 20 commits of other sessions, all with a trailer, and separately the 2 without one (v4.164, v4.165): 2 of 22, not 2 of 20.'
- code: F14
  category: quantifier-without-source
  class: scope
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: '**Latency:** a median of 13.3 h from the source to the entry.'
  summary: 'fire-review.md: 13.3 h is from the CVE record''s first publication to discovered_at, over 7 of 19 new critical and high entries. Over all 19 (day precision) it is 28.6 h. Name the start point and the 7 of 19.'
- code: F11
  category: editorial-advisory
  entry: docs/audits/2026-12-27-quality-audit.md
  url_or_quote: 'XWiki shows a limit of the audit as well: G1 was told to test the drop against its reopen condition, and let it stand.'
  summary: The paragraph sits under '### Correctly dropped', but XWiki was published by this audit. Move it under 'Published by this audit'.
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited
  claim_id: 5ac0ab5880
  url_or_quote: Together the pair leads from no access to root on the appliance.
  summary: 'Cited to SonicWall PSIRT, which says only that CVE-2026-15410 ''in specific conditions could potentially enable a remote authenticated attacker as administrator to execute arbitrary OS commands'': no root and no chain. Cite Volexity (''obtain root-level access'') or end the sentence without root.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited
  claim_id: 326855ea33
  url_or_quote: Patching alone does not remove what the actor left behind ([Volexity, 2026-07-17])
  summary: The Volexity post says no such thing (its only patch wording is the hotfix versions). Cite Resecurity ('A patched appliance that still contains ROOTRUN or KNUCKLEBALL remains compromised') or Security Affairs ('Patching alone isn't sufficient if exploitation has already occurred').
- code: F8
  category: needs-more-research
  entry: 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited
  url_or_quote: SonicWall tells customers to re-image an appliance when signs of compromise are present, not in every case.
  summary: 'The record summary (2026-12-27T15:22:50Z) states only the re-image condition. Its section also reverses a detection: connections to internal systems and the directory server are normal for an SMA 1000, so look for /wsproxy without a session cookie. A team that used the earlier sign needs that in the summary.'
- code: F11
  category: editorial-advisory
  entry: 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited
  url_or_quote: so a rollback outside a planned maintenance window needs an explanation.
  summary: The sign is a rollback name with path-traversal sequences, which is hostile inside a window too. Say a traversal-named rollback needs a forensic check whenever it happens.
- code: F11
  category: editorial-advisory
  entry: 2026-07-14/sonicwall-sma1000-ssrf-cve-2026-15409-actively-exploited
  url_or_quote: so hunting for a fixed URL is the wrong shape
  summary: (pre-existing) SonicWall's cited PSIRT advisory lists two fixed request paths as indicators, and Volexity calls them a strong indicator. The sentence may lead a reader to skip the vendor's check.
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce
  claim_id: 611a66528b
  url_or_quote: the vendor changelog confirms the fixed version and its date
  summary: 'control-webpanel.com/changelog lists 0.9.8.1225 of 06/05/2026 without any word on this flaw: only Karma says the vendor fixed it there. The same note says CCB ''relays the flaw without an assessment of its own'', while CCB gives its own risk assessment (''no evidence of exploitation in the wild ... high-priority risk''). Say the changelog dates the release and drop the CCB clause.'
- code: F3
  category: claim-not-supported
  class: cvss
  entry: 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce
  claim_id: d4343c46c3
  url_or_quote: (CWE-89, CVSS 3.1 9.8 `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`; CVSS 4.0 9.3)
  summary: 'The only citation now covering this sentence is the Karma one added at the end of the next sentence, and that page carries no CWE or CVSS. CCB carries CWE-89 and 9.8, so put the CCB citation on this sentence. CVSS 4.0 9.3 is on neither cited page: cite the VulnCheck advisory for it or drop it.'
- code: F11
  category: editorial-advisory
  entry: 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce
  url_or_quote: names the Roundcube logs directory as the place the web shell is written to, a detail first credited to CCB.
  summary: Record-keeping narration that reads as if CCB had reported the directory. Say 'the discoverer, not CCB as first published, names the Roundcube logs directory', or cut the clause.
- code: F11
  category: editorial-advisory
  entry: 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce
  url_or_quote: 'Mapped to `T1190 Exploit Public-Facing Application` for the SQLi vector and `T1505.003 Server Software Component: Web Shell`'
  summary: '(pre-existing) Pipeline narration in reader text: cut the sentence, the frontmatter carries the ids.'
- code: F18
  category: action-item-discipline
  entry: 2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce
  url_or_quote: Hunt CWP/web-server access logs for SQL syntax (UNION, SLEEP(), INTO DUMPFILE/OUTFILE) in the userRes POST parameter
  summary: (pre-existing) Access logs do not record POST bodies, so the hunt as written cannot run. Name a source that records bodies (WAF or database query log) or reduce the action to the web shell check and the cwpsvc shell alert.
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2026-07-10/cve-2026-48939-icagenda-joomla-unauth-file-upload-rce-kev
  claim_id: 71fe0930b1
  url_or_quote: SP Page Builder, Page Builder CK and Balbooa Forms had the same kind of unauthenticated upload flaw at about the same time
  summary: None of the entry's cited pages (mySites zero-day post, mySites 4.0.19 post, CISA alert of 07-10) names SP Page Builder or Page Builder CK. CISA names Balbooa only. Cite the pages on those two flaws or cut the names.
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage
  claim_id: e81e480751
  url_or_quote: Any staff member who used hotel WiFi is therefore in scope for the device-code and device-registration checks above.
  summary: Anthropic limits this to guests of hotels using the compromised vendors (at least three), and the lures there staged Windows, Android and iOS malware, which the device-code and registration checks do not cover. Scope it to those hotels and name a compromise check of the device.
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync
  claim_id: a906440463
  url_or_quote: so the blocklist now guards the sink directly ([Patchstack, 2026-08-27](https://patchstack.com/articles/critical-unauthenticated-file-upload-to-rce-in-elementor-pro-plugin/)).
  summary: 'The page was published 2026-08-19 (modified 2026-08-28) and prints no 27 August date. The entry''s other two citations of it say 2026-08-19: use that date.'
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated
  claim_id: 22b47918af
  url_or_quote: an instance on a listed build, or on Zurich Patch 10 Hot Fix 4b, Australia Patch 5 or Brazil Patch 1, already has the remediations ([ServiceNow, 2026-12-16])
  summary: KB3241765 lists none of the three builds, as this fire's own section says ('ServiceNow's own table does not list'). Cite the CCB advisory for them (its affected list reads 'versions prior to Patch 10 Hot Fix 4b', 'prior to Patch 5', 'prior to Patch 1').
- code: F11
  category: editorial-advisory
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  url_or_quote: '## Correction — 2026-12-27T15:05:03Z (NCSC Switzerland''s "Actively Exploited" status and watchTowr''s report are one observation, not two)'
  summary: 'The section only regrades source independence and changes nothing a responder does (check 10h): make the record internal.'
- code: F11
  category: editorial-advisory
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  url_or_quote: Wiz Research has now published the exploitation pattern that the vendor had withheld.
  summary: This fire dropped 'this entry previously said', so the entry now states as fact that JFrog withheld the pattern. No cached page says so. Say JFrog's advisory does not give it, or cut the clause.
- code: F11
  category: editorial-advisory
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  url_or_quote: The exploitation report comes from watchTowr and the detection detail from Wiz Research, and NCSC-CH relays both.
  summary: Wiz also observed exploitation itself (the new section says so). Name it beside watchTowr for the exploitation report.
```

## Retro

The audit report has no claim rows: checking its table and figures against truth-T*.yaml and the review files took most of the calls. A script that compares the findings table with the truth verdicts would have caught the missing batch.
The ServiceNow KB caches as one 6,000-character line, so presence and absence had to be grepped token by token.
Lines this fire rewrote in older sections and sourcing_note (JFrog) had no scope row. One row per changed line would close that.
