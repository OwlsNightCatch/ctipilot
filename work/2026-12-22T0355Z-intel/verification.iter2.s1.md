**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-22T04:49:37Z · ended_at=2026-12-22T04:54:35Z · duration_seconds=298

## Verification report: 2026-12-22T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 1. F3 database-access fact: fixed. Re-cited to Nomios UK ('a database containing credentials shared with Ivanti ITSM was accessed') and IT-Connect ('une base de données ... a été consultée'); THN kept for 'a handful' and the limited-number quote, both on the page; sourcing_note names all three relays.
- 2. F3 ITSM flaw link: fixed. Body now says the critical ITSM flaw disclosed 2026-12-08 and the cloud version patched since 2026-11-08 per Ivanti, matching IT-Connect ('dévoilée le 8 décembre ... patchée depuis le 8 novembre'); no new defect.
- 4. F8 Detection: partly fixed. Log table, discriminators, 30-day baseline and high-permission apps now match Nomios; benign lookalike moved to a Triage line that matches Nomios. The Graph activity log and MailItemsAccessed layer Nomios also gives is still absent, reported as a new F8.
- 5. F11 references: fixed. The ARTEX entry is in references[] and exists.
- 16. F3 first-version clause on the ARTEX section: fixed. The clause is gone from the section; the remaining CERT-FR sentences match the PDF text (21/12/2026, C4 members, NemesIIS 19h/8h30, isolate from the internet, marker sentence).

### F3 Citation does not support the claim

#2 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · claim d4ae330b78 · "Incident in which attackers accessed a database of credentials that customers had shared with Ivanti's cloud-hosted ITSM service, some of which were then used in a limited number of customer environments; Ivanti suspended the cloud service on 2026-12-21, and Microsoft links the credential abuse to Storm-3429 ... (Ivanti status page, 2026-12-21; The Hacker News, 2026-12-22)."
  (low confidence) The registry summary's parenthetical names the Ivanti status page and The Hacker News for the whole sentence, but neither carries the database-access fact: the status page says only 'To contain a security incident, Ivanti has proactively suspended ITSM service.' and THN (https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html) has no database statement (its only 'database' hit is the list item 'CMDB / Database imports'). The fact is on Nomios UK ('a database containing credentials shared with Ivanti ITSM was accessed') and IT-Connect, which the entry cites. Add 'Nomios UK, 2026-12-21' to the parenthetical. Low confidence because a registry summary is judged against the bound entry's cited pages, which do carry the fact.

### F8 Needs more research

#1 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · "**Detection:** the Entra ID service-principal sign-in log table (`AADServicePrincipalSignInLogs`) for the applications tied to Ivanti ITSM integrations ... IT-Connect advises reviewing these service principals and their Graph requests from 2026-12-17"
  The Detection line names only the sign-in table and says 'their Graph requests' with no telemetry class, though the entry's own finding is Graph reconnaissance and mailbox searches. The cited Nomios page (https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/) gives the next hunting layer: 'Where MicrosoftGraphActivityLogs are available, correlate suspicious service-principal authentication with API requests involving the same application identity' (/messages, /mailFolders, /directoryRoles, /users, /organization), 'The MailItemsAccessed operation can help establish which messages were accessed and when', and the non-obvious caveat 'Microsoft Graph access may appear in Exchange audit records using Microsoft infrastructure addresses rather than the original external source IP', so 'Filtering Exchange audit records solely against a suspicious external IP address may miss relevant activity'. Add the Graph activity log correlation and the MailItemsAccessed check (with the Microsoft-address caveat) to Detection, cited to Nomios UK.
  class: scope

### F11 Editorial / less-is-more flags

#4 · runs/2026-12-22/2026-12-22T0355Z-intel · "the vendor bulletin and Huntress's post could not be read, so Ivanti's statements come through Nomios UK, IT-Connect, The Hacker News and its status page"
  Advisory on the run-record Ivanti note: it names Huntress's post as unreadable, but no source of the Ivanti entry or cached page ties Huntress to the Ivanti incident (THN's two Ivanti articles do not mention Huntress); the Huntress post belongs to the ClickDimensions item and looks left over from the iteration 1 wording. Drop 'and Huntress's post' from the Ivanti note, and consider cutting the sentence to the decision (high, secrets to rotate).

### F14 Quantifier without source

#3 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · claim e170f5df27 · "**Exposure:** every organisation that runs Ivanti's cloud-hosted ITSM, and any whose ITSM integrations hold credentials for mail, directory, identity or other systems; the exposed secrets are those the organisation gave the service."
  (low confidence) IT-Connect (https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/) says of cloud users 'tous les secrets confiés à Ivanti ITSM doivent être considérés comme potentiellement exposés', and the body's own cited Ivanti statement is 'a handful of customers whose data may have been impacted'. The Exposure line drops 'potentially' and states every cloud customer's secrets as exposed. Reword to 'every organisation that runs Ivanti's cloud-hosted ITSM should treat the secrets it gave the service as potentially exposed'. Advisory: the Defender takeaway's 'treat ... as exposed' is a sound instruction.
  class: scope

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 3)

Coverage: no missed angle found (post-fix pass: whole-run checks 19 and 20 are not mine)
Claims: 33 in scope, 33 with a verdict row (F14 1, F3 1, ok 31)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer
  url_or_quote: "**Detection:** the Entra ID service-principal sign-in log table (`AADServicePrincipalSignInLogs`) for the applications tied to Ivanti ITSM integrations ... IT-Connect advises reviewing these service principals and their Graph requests from 2026-12-17"
  summary: "The Detection line names only the sign-in table and says 'their Graph requests' with no telemetry class, though the entry's own finding is Graph reconnaissance and mailbox searches. The cited Nomios page (https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/) gives the next hunting layer: 'Where MicrosoftGraphActivityLogs are available, correlate suspicious service-principal authentication with API requests involving the same application identity' (/messages, /mailFolders, /directoryRoles, /users, /organization), 'The MailItemsAccessed operation can help establish which messages were accessed and when', and the non-obvious caveat 'Microsoft Graph access may appear in Exchange audit records using Microsoft infrastructure addresses rather than the original external source IP', so 'Filtering Exchange audit records solely against a suspicious external IP address may miss relevant activity'. Add the Graph activity log correlation and the MailItemsAccessed check (with the Microsoft-address caveat) to Detection, cited to Nomios UK."
- code: F3
  category: claim-not-supported
  entry: 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer
  claim_id: "d4ae330b78"
  url_or_quote: "Incident in which attackers accessed a database of credentials that customers had shared with Ivanti's cloud-hosted ITSM service, some of which were then used in a limited number of customer environments; Ivanti suspended the cloud service on 2026-12-21, and Microsoft links the credential abuse to Storm-3429 ... (Ivanti status page, 2026-12-21; The Hacker News, 2026-12-22)."
  summary: "(low confidence) The registry summary's parenthetical names the Ivanti status page and The Hacker News for the whole sentence, but neither carries the database-access fact: the status page says only 'To contain a security incident, Ivanti has proactively suspended ITSM service.' and THN (https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html) has no database statement (its only 'database' hit is the list item 'CMDB / Database imports'). The fact is on Nomios UK ('a database containing credentials shared with Ivanti ITSM was accessed') and IT-Connect, which the entry cites. Add 'Nomios UK, 2026-12-21' to the parenthetical. Low confidence because a registry summary is judged against the bound entry's cited pages, which do carry the fact."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer
  claim_id: "e170f5df27"
  url_or_quote: "**Exposure:** every organisation that runs Ivanti's cloud-hosted ITSM, and any whose ITSM integrations hold credentials for mail, directory, identity or other systems; the exposed secrets are those the organisation gave the service."
  summary: "(low confidence) IT-Connect (https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/) says of cloud users 'tous les secrets confiés à Ivanti ITSM doivent être considérés comme potentiellement exposés', and the body's own cited Ivanti statement is 'a handful of customers whose data may have been impacted'. The Exposure line drops 'potentially' and states every cloud customer's secrets as exposed. Reword to 'every organisation that runs Ivanti's cloud-hosted ITSM should treat the secrets it gave the service as potentially exposed'. Advisory: the Defender takeaway's 'treat ... as exposed' is a sound instruction."
- code: F11
  category: editorial-advisory
  entry: runs/2026-12-22/2026-12-22T0355Z-intel
  url_or_quote: "the vendor bulletin and Huntress's post could not be read, so Ivanti's statements come through Nomios UK, IT-Connect, The Hacker News and its status page"
  summary: "Advisory on the run-record Ivanti note: it names Huntress's post as unreadable, but no source of the Ivanti entry or cached page ties Huntress to the Ivanti incident (THN's two Ivanti articles do not mention Huntress); the Huntress post belongs to the ClickDimensions item and looks left over from the iteration 1 wording. Drop 'and Huntress's post' from the Ivanti note, and consider cutting the sentence to the decision (high, secrets to rotate)."
```

## Retro

The Ivanti status page cache is raw HTML with 13 repeated update blocks; a tag-stripped extract would save a call.
none otherwise: the scope's page-by-page structure made the 33 claims a handful of reads.
