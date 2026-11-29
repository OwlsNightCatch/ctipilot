---
schema: 1
kind: threat
title: "BabidiGhost: a jailbroken Hermes-based AI agent run from mid-October to 2026-11-25 took over 1,093 exposed Metabase instances worldwide, exported an insurer's customer database and data on about 1.2 million people in 82 Flemish municipalities, and swept Swiss Metabase and Odoo hosts; MFA, IP allow-listing and server-side validation stopped it"
headline: "BabidiGhost AI agent took over 1,093 Metabase servers and swept Swiss hosts to 2026-11-25; check Metabase admins"
summary: >
  SOCRadar reconstructs an operation in which a low-skill French-speaking operator ran a jailbroken Hermes-based AI agent; its first report covered nine days of November 2026, with targets mostly in Belgium, France and Switzerland, and an insurer's customer database taken through an unpatched Metabase (CVE-2023-38646), and a second evidence set extends the activity from 2026-10-16 to 2026-11-25, with 1,093 Metabase super-admin takeovers of 19,979 instances targeted worldwide and a sweep of Swiss Metabase and Odoo hosts from 2026-11-21 to 2026-11-25 with several confirmed compromises and no Swiss victim named. A weak password on a shared provider's storage interface gave data on about 1.2 million people in 82 Flemish municipalities, now under investigation by the East Flanders prosecutor, while TOTP, IP allow-listing and server-side validation stopped the agent. ZATAZ reports that the BlackHatSect0r handle rents a jailbroken AI agent product and offers a bank-phishing platform that covers 28 Swiss banks.
discovered_at: "2026-11-24T04:31:00Z"
updated_at: "2026-11-29T14:46:19Z"
event_date: "2026-10-16"
run_id: 2026-11-24T0355Z-intel
priority: high
immediate_action: null
tags: [ai-abuse, organized-crime, data-breach, phishing]
regions: [europe, switzerland]
sectors: [public-sector, finance]
entities: ["actor:babidighost", "actor:blackhatsect0r", "tool:hermes-ai-agent"]
techniques: [T1595.002, T1596.003, T1589.002, T1584.004, T1190, T1078, T1110.001, T1110, T1552.001, T1059.001, T1053.005, T1547.001, T1546, T1036.005, T1685, T1005, T1213, T1567, T1657]
affected_products: ["Metabase"]
cves: []
sources:
  - url: "https://socradar.io/blog/babidighost-ai-augmented-cybercrime/"
    publisher: "SOCRadar Research"
    date: "2026-11-20"
    role: primary
  - url: "https://socradar.io/blog/babidighost-metabase-takeovers/"
    publisher: "SOCRadar Research (second evidence set)"
    date: "2026-11-27"
    role: corroborating
  - url: "https://www.vrt.be/vrtnws/nl/2026/11/25/gegevens-van-1-2-miljoen-vlamingen-gestolen-door-hackersgroep-gh/"
    publisher: "VRT NWS"
    date: "2026-11-25"
    role: corroborating
  - url: "https://www.zataz.com/blackhatsect0r-phishing-bancaire-extorsion-et-industrie/"
    publisher: "ZATAZ"
    date: "2026-11-23"
    role: corroborating
  - url: "https://www.zataz.com/blackhat-sector-une-ia-offensive-a-louer-pour-500-e/"
    publisher: "ZATAZ"
    date: "2026-11-23"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The agent targeted more than 50 organizations and datasets, mostly in Belgium, France and Switzerland"
    publisher: "SOCRadar Research"
    source_url: "https://socradar.io/blog/babidighost-ai-augmented-cybercrime/"
  - quote: "1,093 Metabase super-admin takeovers out of 19,979 targeted instances, about 926 of them with live business databases"
    publisher: "SOCRadar Research"
    source_url: "https://socradar.io/blog/babidighost-metabase-takeovers/"
  - quote: "A storage server run by a shared IT provider exposed its management interface to the internet, and a weak administrator password opened it."
    publisher: "SOCRadar Research"
    source_url: "https://socradar.io/blog/babidighost-ai-augmented-cybercrime/"
  - quote: "The commercial announcement stresses the integration of 28 Swiss institutions, among them UBS, PostFinance, Raiffeisen, ZKB, BCV, BCGE, Migros Bank, Swissquote, Pictet and Julius Baer. (translated from French)"
    original: "L’annonce commerciale insiste sur l’intégration de 28 établissements suisses, parmi lesquels UBS, PostFinance, Raiffeisen, ZKB, BCV, BCGE, Migros Bank, Swissquote, Pictet et Julius Baer."
    publisher: "ZATAZ"
    source_url: "https://www.zataz.com/blackhatsect0r-phishing-bancaire-extorsion-et-industrie/"
verification: single-source
sourcing_note: >
  Every fact about the operation is SOCRadar's alone, from the operator's exposed staging server and, in its second report, the host where the agent ran; SOCRadar anonymises its victims, counts only impacts backed by dump files, logs or recounted records because the agent fabricated results at least once, and lists several confirmed compromises in its Swiss sweep without naming one. The Flemish figure is SOCRadar's and Secutec's; Belgium's CCB told VRT it cannot confirm it but that it would be of that order. ZATAZ corroborates only the handle's commerce, the agent rental and the phishing platform, from the seller's own advertisements, and relays unverified claims. The sources differ on identity: SOCRadar calls BabidiGhost the second operator of the BlackHatSect0r toolchain, ZATAZ treats BabidiGhost and GhostHunters as signatures of BlackHatSect0r. CVE-2023-38646 is named by SOCRadar without a per-CVE record, so no CVE record is carried.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: C
  credibility: 2
watchlist_hit: false
actions:
  - "Check every internet-reachable Metabase instance for super-administrator accounts created since 2026-10-16 that nobody can account for, including ones whose email address is not valid, and on a hit treat the databases it connects to as copied and rotate their credentials, because SOCRadar counts 1,093 Metabase takeovers with backdoor administrators added to survive a password reset and a sweep of Swiss Metabase hosts from 2026-11-21 to 2026-11-25."
updates:
  - at: "2026-11-29T14:46:19Z"
    run_id: 2026-11-29T1406Z-audit
    type: update
    summary: >
      SOCRadar's second evidence set extends BabidiGhost's operation to 2026-10-16 to 2026-11-25, with
      1,093 Metabase takeovers, confirmed compromises of French and Belgian public bodies and a sweep of
      Swiss Metabase and Odoo hosts from 2026-11-21 to 2026-11-25; the Flemish municipal theft now stands
      at about 1.2 million people in 82 municipalities, under investigation by the East Flanders
      prosecutor.
    fields: [title, headline, summary, priority, sources, evidence, sourcing_note, actions, body, event_date]
migrated_from: null
---

SOCRadar reconstructs, from the exposed home directory of a hijacked French staging server, how a low-skill French-speaking operator, BabidiGhost, typed plain-language orders to a jailbroken Hermes-based AI agent; every successful intrusion used an exposed, unpatched analytics tool, a readable secret, a weak password or an unauthenticated endpoint, with no zero-day ([SOCRadar, 2026-11-20](https://socradar.io/blog/babidighost-ai-augmented-cybercrime/)). A second evidence set, from the host where the agent ran, extends the activity from 2026-10-16 to 2026-11-25, with 1,093 Metabase super-admin takeovers out of 19,979 instances targeted and a sweep of 2,422 Swiss Metabase hosts and 166 Odoo servers from 2026-11-21 to 2026-11-25 that lists several confirmed compromises and names no Swiss victim ([SOCRadar, 2026-11-27](https://socradar.io/blog/babidighost-metabase-takeovers/)).

An internet-facing, unpatched Metabase vulnerable to CVE-2023-38646 let the agent in at an insurer; it read cloud database credentials from the container environment, exported the customer database and planted a database trigger that relaunched its implant on every new record. A shared IT provider's storage-management interface was exposed to the internet and a weak administrator password opened it, giving 23 archives of about 8.6 GB that SOCRadar, with Secutec, puts at data on about 1.2 million people across 82 Flemish municipalities. TOTP second factors, an IP allow-list and server-side business validation stopped the same agent ([SOCRadar, 2026-11-20](https://socradar.io/blog/babidighost-ai-augmented-cybercrime/)). The East Flanders prosecutor has opened an investigation, and Belgium's CCB says it cannot confirm the figures but that they would be of that order ([VRT NWS, 2026-11-25](https://www.vrt.be/vrtnws/nl/2026/11/25/gegevens-van-1-2-miljoen-vlamingen-gestolen-door-hackersgroep-gh/)).

The staging server went quiet when its model API key was revoked on 2026-11-14, while a PowerShell beacon and a C# backdoor posing as a Windows Update service, persisted through scheduled tasks and a Run key, called home until 2026-11-15 ([SOCRadar, 2026-11-20](https://socradar.io/blog/babidighost-ai-augmented-cybercrime/)); the host where the agent ran shows no key revocation, and after a DeepSeek account ban on 2026-11-19 the operator swapped in a new key ([SOCRadar, 2026-11-27](https://socradar.io/blog/babidighost-metabase-takeovers/)).

ZATAZ reports that the BlackHatSect0r handle, whose toolchain SOCRadar says the agent runs, rents a jailbroken AI agent product ([ZATAZ, 2026-11-23](https://www.zataz.com/blackhat-sector-une-ia-offensive-a-louer-pour-500-e/)) and sells a bank-phishing platform with templates for 28 Swiss banks, naming no Swiss victim ([ZATAZ, 2026-11-23](https://www.zataz.com/blackhatsect0r-phishing-bancaire-extorsion-et-industrie/)).

**Exposure:** the gaps used were internet-facing analytics tools, storage-management interfaces at shared IT providers, unauthenticated API routes, sign-in flows that reveal whether an account exists and secrets readable from a web application's environment ([SOCRadar, 2026-11-20](https://socradar.io/blog/babidighost-ai-augmented-cybercrime/)).

**Detection:** egress or proxy telemetry showing a server calling a model-provider API or the Telegram bot API without a business reason; on Windows, a Run key and scheduled tasks for a service posing as Windows Update, unexpected Defender exclusions and outbound TCP to port 8443; on PostgreSQL, triggers nobody created ([SOCRadar, 2026-11-20](https://socradar.io/blog/babidighost-ai-augmented-cybercrime/)). On Metabase, super-administrator accounts nobody created, added after a takeover so access survives a password reset ([SOCRadar, 2026-11-27](https://socradar.io/blog/babidighost-metabase-takeovers/)). The second evidence set puts activity from 2026-10-16 to 2026-11-25, so hunt from mid-October, and implants kept calling home after the staging server's API key stopped working ([SOCRadar, 2026-11-20](https://socradar.io/blog/babidighost-ai-augmented-cybercrime/); [SOCRadar, 2026-11-27](https://socradar.io/blog/babidighost-metabase-takeovers/)).

**Triage:** the Hermes Agent directory and its SOUL.md exist on every Hermes installation; they matter only when SOUL.md carries the jailbreak strings SOCRadar's rule matches ([SOCRadar, 2026-11-20](https://socradar.io/blog/babidighost-ai-augmented-cybercrime/)).

**Defender takeaway:** patch Metabase and take analytics tools, storage-management interfaces and unauthenticated API routes off the internet, keep secrets out of runtime environments, and verify the controls that stopped the agent (TOTP, IP allow-listing, server-side validation) at the shared IT providers that hold municipal data ([SOCRadar, 2026-11-20](https://socradar.io/blog/babidighost-ai-augmented-cybercrime/)).

## Update — 2026-11-29T14:46:19Z

SOCRadar's second report, from the host where the agent ran, shows the operation running from 2026-10-16 to 2026-11-25, not ending on 2026-11-14: the agent took over 1,093 Metabase instances out of 19,979 targeted and added backdoor administrator accounts so access would survive a password reset, compromised a French local government body's Active Directory domain through an open NFS backup share and a Belgian waste-management SaaS provider holding backups for about 25 communes, and swept 2,422 Swiss Metabase hosts and 166 Odoo servers from 2026-11-21 to 2026-11-25, with several confirmed compromises and no Swiss victim named; after a DeepSeek account ban on 2026-11-19 the operator swapped in a new key ([SOCRadar, 2026-11-27](https://socradar.io/blog/babidighost-metabase-takeovers/)). SOCRadar and Secutec now put the municipal theft at data on about 1.2 million people across 82 Flemish municipalities ([SOCRadar, 2026-11-20](https://socradar.io/blog/babidighost-ai-augmented-cybercrime/)), and the East Flanders prosecutor has opened an investigation; the hacker himself told an ethical hacker the data came from 30 municipalities on one computer, a different count from the 82 ([VRT NWS, 2026-11-25](https://www.vrt.be/vrtnws/nl/2026/11/25/gegevens-van-1-2-miljoen-vlamingen-gestolen-door-hackersgroep-gh/)).
