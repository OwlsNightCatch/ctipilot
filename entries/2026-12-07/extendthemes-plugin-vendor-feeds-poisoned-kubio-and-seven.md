---
schema: 1
kind: incident
title: "ExtendThemes vendor feeds poisoned: Kubio ran attacker JavaScript in wp-admin and created hidden administrators, seven sibling plugins share the flaw"
headline: "Poisoned ExtendThemes feeds make Kubio create hidden WordPress administrators; plugins closed, no fix to download"
summary: >
  Wordfence reports that attackers placed malicious notices on two vendor-operated feeds, one polled by Kubio (more than 80,000 active installations) and one by four older ExtendThemes plugins, and that all eight ExtendThemes plugins print a notice unescaped. On a site where Kubio showed it, an administrator's dashboard visit created rogue and hidden administrator accounts and sent their credentials to the attacker; no execution was observed through the other seven.
  WordPress.org closed all eight plugins on 2026-12-06; Kubio has a listed fix that cannot be downloaded, and the patch status of the other seven is unconfirmed.
discovered_at: "2026-12-07T04:16:13Z"
updated_at: null
event_date: "2026-12-06"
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
closed_sources: []
evidence:
  - quote: "On sites where an administrator triggered it, the script created rogue administrator accounts, installed a fake plugin, created a hidden administrator account cloaked by a must-use plugin, and sent the new credentials to a command-and-control (C2) server."
    publisher: "Wordfence"
    source_url: "https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/"
verification: single-source
sourcing_note: >
  Wordfence's own investigation of a compromise reported to it on 2026-12-06 is the only account of the attack; the WordPress.org listing corroborates the plugin closure, not the mechanics. Wordfence has not established how the attacker gained control of the feeds.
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
  - "Inventory the eight ExtendThemes plugins (kubio, colibri-page-builder, mesmerize-companion, one-page-express-companion, materialis-companion, siteleads, iconvert-email-marketer, iconvert-promoter) on every WordPress site you run, deactivate them or block their vendor notification feeds, and check each affected site's administrator accounts directly in the database for unknown or hidden ones."
updates: []
migrated_from: null
---

Wordfence reports an active supply chain compromise of ExtendThemes, vendor of the Kubio AI Page Builder (more than 80,000 active installations) and seven other WordPress plugins distributed through WordPress.org: the attackers did not modify plugin code but placed malicious notices on two vendor-operated feeds, one that Kubio polls and one that four older plugins poll, and because all eight plugins print a notice's content unescaped, its JavaScript can run for any logged-in user who opens wp-admin ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

In the attack Wordfence examined, Kubio was the only plugin it observed executing the notice; the matching notice on the older plugins' feed was cached but failed their date check in its tests, and the SiteLeads and iConvert feeds were clean when checked, but all seven siblings stay vulnerable to a correctly dated notice ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Affected are Kubio up to 2.9.5, SiteLeads up to 1.3.0, iConvert Email Marketer up to 1.2.1, iConvert Promoter up to 1.3.0 and the four older plugins, Colibri Page Builder up to 1.0.392, Mesmerize Companion up to 1.6.179, Materialis Companion up to 1.3.61 and One Page Express Companion up to 1.6.55 ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

When an administrator loads a dashboard page, the loader checks in with its command server, creates a visible administrator account and reports the credentials back; in parallel it uploads a fake plugin that is never activated, calls a file in it that creates a second administrator with a service-like name and a backdated registration date, and writes a must-use plugin that hides that account from user queries, the Users screen count and Wordfence's administrator list ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
WordPress.org closed all eight plugins on 2026-12-06 and committed a Kubio patch; Wordfence says the Kubio listing shows 2.9.5.1 with a fix, unavailable while the plugin is closed, and that the patch status of the others is unconfirmed ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). The Kubio listing states the closure ([WordPress.org, 2026-12-06](https://wordpress.org/plugins/kubio/)). No CVE is assigned, and Wordfence rates the flaw CVSS 3.1 5.4, medium ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

**Exposure:** any WordPress site running one of the eight plugins at those versions or earlier; harm needs an administrator to load a dashboard page while the notice is displayed ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

**Detection:** delivery leaves the plugin files untouched, so file-integrity monitoring of the plugin does not see it ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). The plugin's cached notification transient in the options table shows whether the poisoned notice was delivered (Kubio's holds its script markup), and the administrator accounts must be checked directly in the users and user-metadata tables, since the hidden one is cloaked and backdated; also look for an inactive plugin folder, unexpected files in the must-use plugin directory and a non-autoloaded options row holding credentials ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Every request comes from the administrator's own browser and IP address, so server logs resemble normal administration, but each display of the notice can produce a 404 for the wp-admin path x from an administrator session, followed by user-creation and plugin-upload requests ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

**Defender takeaway:** list the eight plugins on every WordPress site you run and, while they stay closed and unfixed, deactivate them or block their vendor feeds and delete the cached notices; on any sign of the chain treat the site as compromised, remove the rogue accounts, fake plugin and must-use plugin, rotate administrator passwords, invalidate sessions and regenerate keys and salts ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
