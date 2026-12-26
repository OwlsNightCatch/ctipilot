---
schema: 1
kind: incident
title: "ExtendThemes vendor feeds poisoned: Kubio ran attacker JavaScript in wp-admin and created hidden administrators, seven sibling plugins share the flaw"
headline: "Poisoned ExtendThemes feeds made Kubio create hidden WordPress administrators from 5 to 7 December; check for them"
summary: >
  Wordfence reports that attackers placed malicious notices on two vendor-operated feeds, one polled by Kubio (more than 80,000 active installations) and one by four older ExtendThemes plugins, and that all eight ExtendThemes plugins print a notice unescaped. On a site where Kubio showed it, an administrator's dashboard visit created rogue and hidden administrator accounts and sent their credentials to the attacker; no execution was observed through the other seven.
  ExtendThemes dates the exposure of Kubio sites from 5 December 20:25 UTC to 7 December 14:18 UTC and says WordPress.org pushed an automatic Kubio update that blocks the notice; at Wordfence's check of 9 December, One Page Express Companion 1.6.58, whose package Wordfence found with the notification code removed, and iConvert Email Marketer 1.2.2, whose changelog says the system was removed, were available and the other six listings were still closed.
discovered_at: "2026-12-07T04:16:13Z"
updated_at: "2026-12-13T15:28:04Z"
event_date: "2026-12-05"
run_id: 2026-12-07T0356Z-intel
priority: high
immediate_action: null
tags: [supply-chain, vulnerabilities, no-patch]
regions: [global]
sectors: [technology]
entities: ["incident:extendthemes-poisoned-notification-feeds-2026-12"]
techniques: [T1195.002, T1059.007, T1136.001, T1564, T1036]
affected_products: ["ExtendThemes Kubio AI Page Builder", "ExtendThemes Colibri Page Builder", "ExtendThemes Mesmerize Companion", "ExtendThemes One Page Express Companion", "ExtendThemes Materialis Companion", "ExtendThemes SiteLeads", "ExtendThemes iConvert Email Marketer", "ExtendThemes iConvert Promoter"]
cves: []
sources:
  - url: "https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/"
    publisher: "Wordfence"
    date: "2026-12-06"
    role: primary
  - url: "https://wordpress.org/plugins/kubio/"
    publisher: "WordPress.org Plugin Directory"
    date: "2026-12-06"
    role: corroborating
  - url: "https://kubiobuilder.com/security-incident-dec-5th/"
    publisher: "ExtendThemes (Kubio)"
    date: "2026-12-07"
    role: corroborating
closed_sources: []
evidence:
  - quote: "On sites where an administrator triggered it, the script created rogue administrator accounts, installed a fake plugin, created a hidden administrator account cloaked by a must-use plugin, and sent the new credentials to a command-and-control (C2) server."
    publisher: "Wordfence"
    source_url: "https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/"
  - quote: "someone with administrator access logged into the WordPress admin dashboard between 5 December, 20:25 UTC and 7 December, 14:18 UTC."
    publisher: "ExtendThemes (Kubio)"
    source_url: "https://kubiobuilder.com/security-incident-dec-5th/"
verification: multi-source
sourcing_note: >
  Wordfence's investigation of a compromise reported to it on 2026-12-06 carries the mechanics; ExtendThemes' own incident notice confirms that an attacker got into its notification server, without saying how, and gives the exposure window. The WordPress.org listing corroborates the plugin closure.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Inventory the eight ExtendThemes plugins (kubio, colibri-page-builder, mesmerize-companion, one-page-express-companion, materialis-companion, siteleads, iconvert-email-marketer, iconvert-promoter) on every WordPress site you run, update One Page Express Companion to 1.6.58 and iConvert Email Marketer to 1.2.2, deactivate the other six or block their vendor notification feeds, and on each Kubio or Kubio PRO site where an administrator opened wp-admin between 5 December 20:25 UTC and 7 December 14:18 UTC check the administrator accounts directly in the database for unknown or hidden ones."
updates:
  - at: "2026-12-13T15:28:04Z"
    run_id: 2026-12-13T1406Z-audit
    type: update
    summary: >
      ExtendThemes says the poisoned Kubio notification ran from 5 December 20:25 UTC until the last
      cached copies expired on 7 December 14:18 UTC, and WordPress.org pushed an automatic Kubio update;
      One Page Express Companion 1.6.58, whose package Wordfence found with the notification code removed,
      and iConvert Email Marketer 1.2.2, whose changelog says the system was removed, are available, six
      listings stay closed, and Wordfence now scores the flaw CVSS 3.1 4.7. Wordfence also relays an
      untested customer report that Colibri Page Builder PRO 1.0.432-pro has the same unescaped display
      and needs a verified fix from the vendor. The event date is now 5 December, when the poisoned notice
      began.
    fields: [actions, body, evidence, headline, sources, sourcing_note, summary, verification, event_date]
migrated_from: null
---

Wordfence reports a supply chain compromise of ExtendThemes, vendor of the Kubio AI Page Builder (more than 80,000 active installations) and seven other WordPress.org plugins: the attackers did not modify plugin code but placed malicious notices on two vendor-operated feeds, one that Kubio polls and one that four older plugins poll, and because all eight plugins print a notice's content unescaped, its JavaScript can run for any logged-in user who opens wp-admin ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

In the attack Wordfence examined, Kubio was the only plugin it observed executing the notice; the matching notice on the older plugins' feed was cached but failed their date check in its tests, and it did not observe the payload execute through SiteLeads or the two iConvert plugins ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Affected are Kubio up to 2.9.5, SiteLeads up to 1.3.0, iConvert Email Marketer up to 1.2.1, iConvert Promoter up to 1.3.0 and the four older plugins, Colibri Page Builder up to 1.0.392, Mesmerize Companion up to 1.6.179, Materialis Companion up to 1.3.61 and One Page Express Companion up to 1.6.55 ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

When an administrator loads a dashboard page, the loader checks in with its command server, creates a visible administrator account and reports the credentials back; in parallel it uploads a fake plugin that is never activated, calls a file in it that creates a second, backdated administrator, and writes a must-use plugin that hides that account from user queries and the Users screen ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
WordPress.org closed Kubio on 2026-12-06 ([WordPress.org, 2026-12-06](https://wordpress.org/plugins/kubio/)), its Plugins Team closed all eight affected directory plugins ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)) and, ExtendThemes says, pushed an automatic Kubio update that blocks the notice ([ExtendThemes, 2026-12-07](https://kubiobuilder.com/security-incident-dec-5th/)). No CVE is assigned, and Wordfence rates the flaw CVSS 3.1 4.7, medium ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

**Exposure:** any WordPress site running one of the eight plugins at those versions or earlier; harm needs an administrator to load a dashboard page while the notice is displayed ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)), which ExtendThemes bounds for Kubio and Kubio PRO sites to 5 December, 20:25 UTC to 7 December, 14:18 UTC ([ExtendThemes, 2026-12-07](https://kubiobuilder.com/security-incident-dec-5th/)).

**Detection:** delivery leaves the plugin files untouched, so file-integrity monitoring of the plugin does not see it ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). The plugin's cached notification transient in the options table shows whether the poisoned notice was delivered (Kubio's holds its script markup), and the administrator accounts must be checked directly in the users and user-metadata tables, since the hidden one is cloaked and backdated; also look for an inactive plugin folder, unexpected files in the must-use plugin directory and a non-autoloaded options row holding credentials ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Server logs resemble normal administration, since every request comes from the administrator's browser, but each display of the notice can produce a 404 for the wp-admin path x from an administrator session, followed by user-creation and plugin-upload requests ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

**Defender takeaway:** list the eight plugins on every WordPress site you run, update One Page Express Companion and iConvert Email Marketer and, while the other six stay closed, deactivate them or block their vendor feeds; on any sign of the chain treat the site as compromised, remove the rogue accounts, fake plugin and must-use plugin, rotate administrator passwords, invalidate sessions and regenerate keys and salts ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

## Update — 2026-12-13T15:28:04Z

ExtendThemes' incident notice says an attacker got into the server behind Kubio's dashboard notifications on 5 December at 20:25 UTC and replaced a notification with code that could add a hidden administrator account and install a fake plugin; WordPress.org pushed an automatic Kubio update that blocks the message, and the last cached copies on sites expired on 7 December at 14:18 UTC, so a Kubio site was exposed only if an administrator opened the dashboard in between ([ExtendThemes, 2026-12-07](https://kubiobuilder.com/security-incident-dec-5th/)). Wordfence's update of 9 December says the vendor has switched notifications off, that One Page Express Companion 1.6.58, whose package it found with the notification code removed, and iConvert Email Marketer 1.2.2, whose changelog says the system was removed, are available while the other six directory listings remained closed, and that it corrected its score to CVSS 3.1 4.7 ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Wordfence also relays a customer report, which it has not tested, that Colibri Page Builder PRO 1.0.432-pro fetches the legacy notification feed over HTTP with the same unescaped display; WordPress.org updates do not reach PRO builds, so PRO users need a verified fix from the vendor and, until then, keep the plugin deactivated or block its notification feed ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
