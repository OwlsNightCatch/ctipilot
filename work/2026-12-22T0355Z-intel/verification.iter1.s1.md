**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-22T04:36:52Z · ended_at=2026-12-22T04:44:42Z · duration_seconds=470

## Verification report: 2026-12-22T0355Z-intel (iter1.s1, role first)

### Deltas

- first pass, no deltas

### F3 Citation does not support the claim

#1 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · claim f4717f0c85 · "Ivanti's bulletin, as The Hacker News quotes it, says attackers accessed a database holding credentials that customers had shared with Ivanti ITSM"
  The Hacker News page (https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html) states no database access; its only 'database' hit is the list item 'CMDB / Database imports (Database passwords, connection-string credentials, connectors)'. It carries the limited-number quote ('credentials harvested during the attack have been used on a limited number of customers' environments') and 'a handful of customers', not the database statement. The database statement is on Nomios ('a database containing credentials shared with Ivanti ITSM was accessed') and IT-Connect ('Ivanti confirme qu'une base de données où étaient stockés des identifiants partagés par ses clients a été consultée'). Cite Nomios or IT-Connect for that fact and keep The Hacker News for the limited-number and handful statements; sourcing_note says Ivanti's bulletin is read through The Hacker News's quotations, so name the other two relays there too.
  class: attribution

#2 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · claim 1bab0a0a47 · "nothing links the incident to the on-premises ITSM deserialization flaw fixed earlier in December"
  IT-Connect (https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/) says: 'CVE-2026-126124, une vulnérabilité critique (CVSS de 10 sur 10) dévoilée le 8 décembre dans Ivanti ITSM, mais rien ne permet de faire le lien : d'après l'éditeur, la version Cloud était d'ailleurs patchée depuis le 8 novembre', and for self-hosters 'le correctif de novembre 2026'. The page never says 'deserialization' or 'on-premises' and dates the cloud patch to 8 November, not December. Re-word to what the page carries (the critical ITSM flaw disclosed 2026-12-08, cloud version patched since 2026-11-08 per Ivanti) or cite the stored CVE entry for the deserialization detail.
  class: fix

#3 · 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access · claim e5aae59c95 · "Drupal publishes no indicators and says sensitive data may be exposed even behind Drupal Steward, so a site that ran a vulnerable release with a web services module enabled should check its logs for exposed secret data after the update, config entities and config overrides made available to JSON:API or another web services module included ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21))"
  The sentence now ends in the PSA-2026-12-21 citation, but that page has no Drupal Steward statement (its only 'Steward' hits are the site-menu link 'Drupal Steward') and says nothing about indicators. 'Sensitive data may be exposed even for sites with Drupal Steward' and the absence of indicators are on the 2026-12-16 advisory (https://classic.drupal.org/sa-core-2026-020: 'Drupal Steward blocks some but not all known attack vectors', 'sensitive data may be exposed even where Steward is in use'). Split the sentence: cite the 2026-12-16 advisory for the Steward and no-indicators clauses, the PSA for the web-services-module log check and config-entity wording.
  class: fix

### F8 Needs more research

#4 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · "**Detection:** Entra ID service-principal sign-ins for the applications tied to Ivanti ITSM integrations, especially from network ranges Ivanti's applications do not normally use, and unauthorised credential additions to applications"
  The Detection line drops the telemetry and discriminators the cited Nomios page gives (https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/): 'Using AADServicePrincipalSignInLogs, investigate: Successful authentication from previously unseen IP addresses ... Failed authentication attempts involving invalid client secrets. Successful authentication shortly after failed attempts. Multiple source addresses attempting to authenticate against the same application', a baseline of 'at least 30 days of historical authentication', the benign lookalike 'An unfamiliar geographical location does not necessarily indicate malicious activity', and the permissions to prioritise (Mail.ReadWrite, Mail.Send, User.Read.All, Directory.Read.All, also in IT-Connect). The Hacker News adds the sign-in geography ('suspicious login activity from Hong Kong, China, and Singapore'). Add the log table, the failed-then-successful and multi-source discriminators, the 30-day baseline and the high-permission apps to review first.

### F11 Editorial / less-is-more flags

#5 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · "references: ["2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated"]"
  Advisory: the body names ARTEX as the tooling Ivanti attributes the attack to, but references[] lists only the Ivanti ITSM CVE entry; the store's ARTEX entry (2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse, updated this run, no mention of Ivanti) is not linked. Consider adding it to references[].

### Verdict

NEEDS_FIXES (truth: 3, editorial: 1, advisory: 1)

Coverage: no missed angle found
Claims: 32 in scope, 32 with a verdict row (F3 3, ok 29)

### Findings summary (machine-readable)

```yaml
- code: "F3"
  category: "claim-not-supported"
  class: "attribution"
  entry: "2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer"
  claim_id: "f4717f0c85"
  url_or_quote: "Ivanti's bulletin, as The Hacker News quotes it, says attackers accessed a database holding credentials that customers had shared with Ivanti ITSM"
  summary: "The Hacker News page (https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html) states no database access; its only 'database' hit is the list item 'CMDB / Database imports (Database passwords, connection-string credentials, connectors)'. It carries the limited-number quote ('credentials harvested during the attack have been used on a limited number of customers' environments') and 'a handful of customers', not the database statement. The database statement is on Nomios ('a database containing credentials shared with Ivanti ITSM was accessed') and IT-Connect ('Ivanti confirme qu'une base de données où étaient stockés des identifiants partagés par ses clients a été consultée'). Cite Nomios or IT-Connect for that fact and keep The Hacker News for the limited-number and handful statements; sourcing_note says Ivanti's bulletin is read through The Hacker News's quotations, so name the other two relays there too."
- code: "F3"
  category: "claim-not-supported"
  class: "fix"
  entry: "2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer"
  claim_id: "1bab0a0a47"
  url_or_quote: "nothing links the incident to the on-premises ITSM deserialization flaw fixed earlier in December"
  summary: "IT-Connect (https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/) says: 'CVE-2026-126124, une vulnérabilité critique (CVSS de 10 sur 10) dévoilée le 8 décembre dans Ivanti ITSM, mais rien ne permet de faire le lien : d'après l'éditeur, la version Cloud était d'ailleurs patchée depuis le 8 novembre', and for self-hosters 'le correctif de novembre 2026'. The page never says 'deserialization' or 'on-premises' and dates the cloud patch to 8 November, not December. Re-word to what the page carries (the critical ITSM flaw disclosed 2026-12-08, cloud version patched since 2026-11-08 per Ivanti) or cite the stored CVE entry for the deserialization detail."
- code: "F3"
  category: "claim-not-supported"
  class: "fix"
  entry: "2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access"
  claim_id: "e5aae59c95"
  url_or_quote: "Drupal publishes no indicators and says sensitive data may be exposed even behind Drupal Steward, so a site that ran a vulnerable release with a web services module enabled should check its logs for exposed secret data after the update, config entities and config overrides made available to JSON:API or another web services module included ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21))"
  summary: "The sentence now ends in the PSA-2026-12-21 citation, but that page has no Drupal Steward statement (its only 'Steward' hits are the site-menu link 'Drupal Steward') and says nothing about indicators. 'Sensitive data may be exposed even for sites with Drupal Steward' and the absence of indicators are on the 2026-12-16 advisory (https://classic.drupal.org/sa-core-2026-020: 'Drupal Steward blocks some but not all known attack vectors', 'sensitive data may be exposed even where Steward is in use'). Split the sentence: cite the 2026-12-16 advisory for the Steward and no-indicators clauses, the PSA for the web-services-module log check and config-entity wording."
- code: "F8"
  category: "needs-more-research"
  entry: "2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer"
  url_or_quote: "**Detection:** Entra ID service-principal sign-ins for the applications tied to Ivanti ITSM integrations, especially from network ranges Ivanti's applications do not normally use, and unauthorised credential additions to applications"
  summary: "The Detection line drops the telemetry and discriminators the cited Nomios page gives (https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/): 'Using AADServicePrincipalSignInLogs, investigate: Successful authentication from previously unseen IP addresses ... Failed authentication attempts involving invalid client secrets. Successful authentication shortly after failed attempts. Multiple source addresses attempting to authenticate against the same application', a baseline of 'at least 30 days of historical authentication', the benign lookalike 'An unfamiliar geographical location does not necessarily indicate malicious activity', and the permissions to prioritise (Mail.ReadWrite, Mail.Send, User.Read.All, Directory.Read.All, also in IT-Connect). The Hacker News adds the sign-in geography ('suspicious login activity from Hong Kong, China, and Singapore'). Add the log table, the failed-then-successful and multi-source discriminators, the 30-day baseline and the high-permission apps to review first."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer"
  url_or_quote: "references: [\"2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated\"]"
  summary: "Advisory: the body names ARTEX as the tooling Ivanti attributes the attack to, but references[] lists only the Ivanti ITSM CVE entry; the store's ARTEX entry (2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse, updated this run, no mention of Ivanti) is not linked. Consider adding it to references[]."
```

## Retro

Client-rendered status page and the drupal.org SA page (anti-bot shell in cache) needed WebFetch; a pre-cached readable copy of the SA via classic.drupal.org would save two calls.
Scope header shows 121 claims for four shards; the shard's 32 rows were enough, no change needed.
none
