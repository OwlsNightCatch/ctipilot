**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:07:35Z · ended_at=2026-12-28T05:12:44Z · duration_seconds=309

## Verification report: 2026-12-28T0355Z-intel (iter1.s2, role first)

### F3 Citation does not support the claim

#1 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · claim dcb129a473 · ""MSPbots, whose triage and automation tools hold credentials to the systems managed service providers (MSPs) run for clients, asks current and past customers to revoke all API keys and access ([Hudu, 2026-12-25](https://community.hudu.com/discussions/post/mspbots-security-incident-what-hudu-customers-should-do-now-OoE3U75jzVbArEg))""
  The cited Hudu page says only 'MSPbots has disclosed a security breach and is asking current and past customers to revoke all API keys and access connected to its platform'; it says nothing of triage or automation tools, MSP clients or held credentials (no such words on the extract). SMTPedia carries that descriptor ('a vendor of ticket triage, reporting and automation tools for managed service providers (MSPs)'; 'MSPbots works by holding credentials to the systems MSPs run for their clients'). Fix: cite SMTPedia on that clause as well, or drop the descriptor.

#2 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · claim 12c23e9bd1 · "registry product:blackboard-lms: "Learning management system offered by Blackboard, used by schools and universities (Blackboard, 2026-12-27).""
  The cited Blackboard outage page contains neither 'school' nor 'universit' (grep of extract and raw copy: no match; it speaks of 'institutions', 'instructors and learners'). DHnet carries 'De nombreuses hautes écoles et universités utilisent la plateforme'. Fix: 'used by higher-education institutions (DHnet, 2026-12-27)', or 'used by institutions for teaching and learning (Blackboard, 2026-12-27)'.

### F7 Drop

#8 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · "body: "... Belgian universities' January exam preparation was disrupted ... **Defender takeaway:** treat unexpected messages about this incident ... as phishing""
  A breach with no Swiss nexus (no Swiss user is named or shown) must name its inclusion ground in one clause; the body names none, only the Belgian effect and phishing caution. The status page supports a global-significance clause ('This incident affects: Africa ..., Americas ..., Europe & Middle East ..., Asia Pacific ..., and Global'). Fix: add that the platform was taken offline for customers in every region, or drop the entry.

### F8 Needs more research

#3 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · "actions[0]: "Remove MSPbots enterprise applications and their consents ... revoke every API key it held (PSA, RMM, IT Glue, Hudu) and rotate the secrets it used, former integrations included.""
  Two decision-changing steps are lost, here and everywhere in the entry. (a) Do not reconnect: Hudu 'Do not create a replacement key until MSPbots confirms it's safe to reconnect', SMTPedia 'Keep integrations switched off until MSPbots says reconnecting is safe'. (b) Rotate the passwords stored in the documentation tools, not only the secrets MSPbots used: SMTPedia 'Rotate passwords that were stored in documentation tools reachable through MSPbots', Hudu 'rotate credentials stored in Hudu password records' (over 450 IT Glue passwords were read). Fix: '... revoke every API key and issue no new one until MSPbots says reconnecting is safe; rotate the secrets it used and the passwords stored in IT Glue or Hudu that those keys could read.'
  class: actions

#4 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · "actions[0]: "Remove MSPbots enterprise applications and their consents from every Microsoft 365 tenant""
  Removal as written is not enough and destroys evidence. Guardz (cited): 'Access tokens already minted can stay live until expiry, and the removal event tells you nothing about the scopes that just vanished'; 'Revoke sessions, reset the password, strip excess roles' for the consenting identity; 'Dump the grants before you delete the principal.' Fix: 'Export each MSPbots app's grants, then remove it and revoke the sessions of the admin who consented.'
  class: actions

#5 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · claim 77cfdb5578 · ""In one US tenant Guardz saw scheduled Microsoft Planner plan-list reads by the integration under an administrator identity until 25 December, and no task reads""
  The sentence sits in the attack narrative without Guardz's conclusion, so the reads look like attacker activity. Guardz: 'A sync worker asking one question forever is the signature of a reporting product'; 'We went hunting for post-exploitation and came up empty. The administrator gained no role, the app gained no secret or certificate ... no mailbox rule was planted'; 'The honest verdict is that it's exposed'. Fix: say that Guardz found only the scheduled reads, no new role, app secret or mailbox rule, and judged the tenant exposed, not compromised (it can replace 'and no task reads').

#6 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · claim 12bd0bb533 · "**Detection:** "Entra ID: sign-ins and changes by MSPbots applications and their consents." / "Exchange: ... unusual sends." / "PSA server: commands run through the MSPbots agent.""
  Not runnable as written: every legitimate MSPbots sign-in matches and no sign or baseline is named. Cited facts give it: Guardz 'Sweep for new app credentials, consent grants, role assignments, inbox rules and transport rules from December 23 onward'; compromise shows as 'drift in what it requests, where it egresses from or which client it claims to be'; pivot on 'UserId and application ID' because Entra reports the original token-issuance IP. Huntress via SMTPedia observed SQL queries to the agent and command execution being enabled. Fix the Entra bullet to 'new app credentials, consent grants or role assignments, and non-interactive or service-principal sign-ins by the app ID doing anything new'; the PSA bullet to 'SQL queries sent to the MSPbots agent and command execution newly enabled'; drop 'unusual'.

#7 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · claim 7cb5b20b8f · ""Blackboard says a single sign-on configuration issue let an unauthorised party into a limited number of customer LMS environments, where some institutions' data may have been affected.""
  An institution cannot tell from this whether it is exposed. The primary says 'we have reached out to all the institutions that we believe were directly impacted. Outside of these directly impacted institutions, no unauthorized access to data occurred.' Fix: add that Blackboard says it has contacted every institution it believes directly affected and that no unauthorised data access occurred elsewhere; it can replace the Defender takeaway's phishing sentence.
  class: scope

### F11 Editorial / less-is-more flags

#9 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · claim b05df044bc · "sourcing_note: "MSPbots' own statements are not read directly.""
  Composition wording in a reader-facing field. Fix: two provenance sentences, e.g. 'Attack details are Huntress's, relayed by SMTPedia, and MSPbots' request is relayed by Hudu and SMTPedia. Guardz reports its own telemetry.'

#10 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · claim 5f80ca53ca · "headline: "Blackboard took its learning platform offline after intruders used an SSO configuration issue""
  The page speaks of one 'unauthorized party' and the body says 'an unauthorised party'; the plural is not supported. Fix: 'after an intruder used' or 'after unauthorised access through an SSO configuration issue'.

#11 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · claim 21e05f8684 · ""a signed-assertion update previously scheduled for 12/31 ships with the restore release""
  US-style date without a month name in reader text. Fix: '31 December'.
  class: date

### Verdict

NEEDS_FIXES (truth: 2, editorial: 6, advisory: 3)

Coverage: no missed angle found in this shard (whole-run checks 19 and 20 belong to shard s1)
Claims: 34 in scope, 34 with a verdict row (F3 2, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  claim_id: dcb129a473
  url_or_quote: '"MSPbots, whose triage and automation tools hold credentials to the systems managed service providers (MSPs) run for clients, asks current and past customers to revoke all API keys and access ([Hudu, 2026-12-25](https://community.hudu.com/discussions/post/mspbots-security-incident-what-hudu-customers-should-do-now-OoE3U75jzVbArEg))"'
  summary: 'The cited Hudu page says only ''MSPbots has disclosed a security breach and is asking current and past customers to revoke all API keys and access connected to its platform''; it says nothing of triage or automation tools, MSP clients or held credentials (no such words on the extract). SMTPedia carries that descriptor (''a vendor of ticket triage, reporting and automation tools for managed service providers (MSPs)''; ''MSPbots works by holding credentials to the systems MSPs run for their clients''). Fix: cite SMTPedia on that clause as well, or drop the descriptor.'
- code: F3
  category: claim-not-supported
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  claim_id: 12c23e9bd1
  url_or_quote: 'registry product:blackboard-lms: "Learning management system offered by Blackboard, used by schools and universities (Blackboard, 2026-12-27)."'
  summary: 'The cited Blackboard outage page contains neither ''school'' nor ''universit'' (grep of extract and raw copy: no match; it speaks of ''institutions'', ''instructors and learners''). DHnet carries ''De nombreuses hautes écoles et universités utilisent la plateforme''. Fix: ''used by higher-education institutions (DHnet, 2026-12-27)'', or ''used by institutions for teaching and learning (Blackboard, 2026-12-27)''.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  url_or_quote: 'actions[0]: "Remove MSPbots enterprise applications and their consents ... revoke every API key it held (PSA, RMM, IT Glue, Hudu) and rotate the secrets it used, former integrations included."'
  summary: 'Two decision-changing steps are lost, here and everywhere in the entry. (a) Do not reconnect: Hudu ''Do not create a replacement key until MSPbots confirms it''s safe to reconnect'', SMTPedia ''Keep integrations switched off until MSPbots says reconnecting is safe''. (b) Rotate the passwords stored in the documentation tools, not only the secrets MSPbots used: SMTPedia ''Rotate passwords that were stored in documentation tools reachable through MSPbots'', Hudu ''rotate credentials stored in Hudu password records'' (over 450 IT Glue passwords were read). Fix: ''... revoke every API key and issue no new one until MSPbots says reconnecting is safe; rotate the secrets it used and the passwords stored in IT Glue or Hudu that those keys could read.'''
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  url_or_quote: 'actions[0]: "Remove MSPbots enterprise applications and their consents from every Microsoft 365 tenant"'
  summary: 'Removal as written is not enough and destroys evidence. Guardz (cited): ''Access tokens already minted can stay live until expiry, and the removal event tells you nothing about the scopes that just vanished''; ''Revoke sessions, reset the password, strip excess roles'' for the consenting identity; ''Dump the grants before you delete the principal.'' Fix: ''Export each MSPbots app''s grants, then remove it and revoke the sessions of the admin who consented.'''
- code: F8
  category: needs-more-research
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  claim_id: 77cfdb5578
  url_or_quote: '"In one US tenant Guardz saw scheduled Microsoft Planner plan-list reads by the integration under an administrator identity until 25 December, and no task reads"'
  summary: 'The sentence sits in the attack narrative without Guardz''s conclusion, so the reads look like attacker activity. Guardz: ''A sync worker asking one question forever is the signature of a reporting product''; ''We went hunting for post-exploitation and came up empty. The administrator gained no role, the app gained no secret or certificate ... no mailbox rule was planted''; ''The honest verdict is that it''s exposed''. Fix: say that Guardz found only the scheduled reads, no new role, app secret or mailbox rule, and judged the tenant exposed, not compromised (it can replace ''and no task reads'').'
- code: F8
  category: needs-more-research
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  claim_id: 12bd0bb533
  url_or_quote: '**Detection:** "Entra ID: sign-ins and changes by MSPbots applications and their consents." / "Exchange: ... unusual sends." / "PSA server: commands run through the MSPbots agent."'
  summary: 'Not runnable as written: every legitimate MSPbots sign-in matches and no sign or baseline is named. Cited facts give it: Guardz ''Sweep for new app credentials, consent grants, role assignments, inbox rules and transport rules from December 23 onward''; compromise shows as ''drift in what it requests, where it egresses from or which client it claims to be''; pivot on ''UserId and application ID'' because Entra reports the original token-issuance IP. Huntress via SMTPedia observed SQL queries to the agent and command execution being enabled. Fix the Entra bullet to ''new app credentials, consent grants or role assignments, and non-interactive or service-principal sign-ins by the app ID doing anything new''; the PSA bullet to ''SQL queries sent to the MSPbots agent and command execution newly enabled''; drop ''unusual''.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  claim_id: 7cb5b20b8f
  url_or_quote: '"Blackboard says a single sign-on configuration issue let an unauthorised party into a limited number of customer LMS environments, where some institutions'' data may have been affected."'
  summary: 'An institution cannot tell from this whether it is exposed. The primary says ''we have reached out to all the institutions that we believe were directly impacted. Outside of these directly impacted institutions, no unauthorized access to data occurred.'' Fix: add that Blackboard says it has contacted every institution it believes directly affected and that no unauthorised data access occurred elsewhere; it can replace the Defender takeaway''s phishing sentence.'
- code: F7
  category: drop
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  url_or_quote: 'body: "... Belgian universities'' January exam preparation was disrupted ... **Defender takeaway:** treat unexpected messages about this incident ... as phishing"'
  summary: 'A breach with no Swiss nexus (no Swiss user is named or shown) must name its inclusion ground in one clause; the body names none, only the Belgian effect and phishing caution. The status page supports a global-significance clause (''This incident affects: Africa ..., Americas ..., Europe & Middle East ..., Asia Pacific ..., and Global''). Fix: add that the platform was taken offline for customers in every region, or drop the entry.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  claim_id: b05df044bc
  url_or_quote: 'sourcing_note: "MSPbots'' own statements are not read directly."'
  summary: 'Composition wording in a reader-facing field. Fix: two provenance sentences, e.g. ''Attack details are Huntress''s, relayed by SMTPedia, and MSPbots'' request is relayed by Hudu and SMTPedia. Guardz reports its own telemetry.'''
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  claim_id: 5f80ca53ca
  url_or_quote: 'headline: "Blackboard took its learning platform offline after intruders used an SSO configuration issue"'
  summary: 'The page speaks of one ''unauthorized party'' and the body says ''an unauthorised party''; the plural is not supported. Fix: ''after an intruder used'' or ''after unauthorised access through an SSO configuration issue''.'
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  claim_id: 21e05f8684
  url_or_quote: '"a signed-assertion update previously scheduled for 12/31 ships with the restore release"'
  summary: 'US-style date without a month name in reader text. Fix: ''31 December''.'
```

## Retro

The six cached pages were small enough to read whole, which was cheaper than per-claim greps; the scope passages repeated the same text across many claims.
Searching for a Huntress post and the Blackboard SAML article cost calls and found nothing (article is HTTP 401); a findings note saying so up front in the brief would have saved them.
