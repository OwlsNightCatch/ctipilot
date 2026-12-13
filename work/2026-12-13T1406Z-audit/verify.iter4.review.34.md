# review entries/2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 2/3, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "ExtendThemes vendor feeds poisoned: Kubio ran attacker JavaScript in wp-admin and created hidden administrators, seven sibling plugins share the flaw"
    5  headline: "Poisoned ExtendThemes feeds made Kubio create hidden WordPress administrators from 5 to 7 December; check for them"
    6  summary: >
    7    Wordfence reports that attackers placed malicious notices on two vendor-operated feeds, one polled by Kubio (more than 80,000 active installations) and one by four older ExtendThemes plugins, and that all eight ExtendThemes plugins print a notice unescaped. On a site where Kubio showed it, an administrator's dashboard visit created rogue and hidden administrator accounts and sent their credentials to the attacker; no execution was observed through the other seven.
    8    ExtendThemes dates the exposure of Kubio sites from 5 December 20:25 UTC to 7 December 14:18 UTC and says WordPress.org pushed an automatic Kubio update that blocks the notice; at Wordfence's check of 9 December, One Page Express Companion 1.6.58, whose package Wordfence found with the notification code removed, and iConvert Email Marketer 1.2.2, whose changelog says the system was removed, were available and the other six listings were still closed.
    9  discovered_at: "2026-12-07T04:16:13Z"
   10  updated_at: "2026-12-13T15:28:04Z"
   11  event_date: "2026-12-05"
   12  run_id: 2026-12-07T0356Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [supply-chain, vulnerabilities, no-patch]
   16  regions: [global]
   17  sectors: [technology]
   18  entities: ["incident:extendthemes-poisoned-notification-feeds-2026-12"]
   19  techniques: [T1195.002, T1059.007, T1136.001, T1564, T1036]
   20  affected_products: ["ExtendThemes Kubio AI Page Builder", "ExtendThemes Colibri Page Builder", "ExtendThemes Mesmerize Companion", "ExtendThemes One Page Express Companion", "ExtendThemes Materialis Companion", "ExtendThemes SiteLeads", "ExtendThemes iConvert Email Marketer", "ExtendThemes iConvert Promoter"]
   21  cves: []
   22  sources:
        … 2 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 23-30
   31    - url: "https://kubiobuilder.com/security-incident-dec-5th/"
   32      publisher: "ExtendThemes (Kubio)"
   33      date: "2026-12-07"
   34      role: corroborating
   35  closed_sources: []
   36  evidence:
        … 1 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 37-39
   40    - quote: "someone with administrator access logged into the WordPress admin dashboard between 5 December, 20:25 UTC and 7 December, 14:18 UTC."
   41      publisher: "ExtendThemes (Kubio)"
   42      source_url: "https://kubiobuilder.com/security-incident-dec-5th/"
   43  verification: multi-source
   44  sourcing_note: >
   45    Wordfence's investigation of a compromise reported to it on 2026-12-06 carries the mechanics; ExtendThemes' own incident notice confirms that an attacker got into its notification server, without saying how, and gives the exposure window. The WordPress.org listing corroborates the plugin closure.
   46  confidence: medium
   47  references: []
   48  deep_dive: false
   49  deep_dive_category: null
   50  org_triage: null
   51  classification:
   52    reliability: B
   53    credibility: 2
   54  watchlist_hit: false
   55  actions:
   56    - "Inventory the eight ExtendThemes plugins (kubio, colibri-page-builder, mesmerize-companion, one-page-express-companion, materialis-companion, siteleads, iconvert-email-marketer, iconvert-promoter) on every WordPress site you run, update One Page Express Companion to 1.6.58 and iConvert Email Marketer to 1.2.2, deactivate the other six or block their vendor notification feeds, and on each Kubio or Kubio PRO site where an administrator opened wp-admin between 5 December 20:25 UTC and 7 December 14:18 UTC check the administrator accounts directly in the database for unknown or hidden ones."
   57  updates:
   58    - at: "2026-12-13T15:28:04Z"
   59      run_id: 2026-12-13T1406Z-audit
   60      type: update
   61      summary: >
   62        ExtendThemes says the poisoned Kubio notification ran from 5 December 20:25 UTC until the last
   63        cached copies expired on 7 December 14:18 UTC, and WordPress.org pushed an automatic Kubio update;
   64        One Page Express Companion 1.6.58, whose package Wordfence found with the notification code removed,
   65        and iConvert Email Marketer 1.2.2, whose changelog says the system was removed, are available, six
   66        listings stay closed, and Wordfence now scores the flaw CVSS 3.1 4.7. Wordfence also relays an
   67        untested customer report that Colibri Page Builder PRO 1.0.432-pro has the same unescaped display
   68        and needs a verified fix from the vendor. The event date is now 5 December, when the poisoned notice
   69        began.
   70      fields: [actions, body, evidence, headline, sources, sourcing_note, summary, verification, event_date]
   71  migrated_from: null
   72  ---
   73  
   74  Wordfence reports a supply chain compromise of ExtendThemes, vendor of the Kubio AI Page Builder (more than 80,000 active installations) and seven other WordPress.org plugins: the attackers did not modify plugin code but placed malicious notices on two vendor-operated feeds, one that Kubio polls and one that four older plugins poll, and because all eight plugins print a notice's content unescaped, its JavaScript can run for any logged-in user who opens wp-admin ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
   75  
   76  In the attack Wordfence examined, Kubio was the only plugin it observed executing the notice; the matching notice on the older plugins' feed was cached but failed their date check in its tests, and it did not observe the payload execute through SiteLeads or the two iConvert plugins ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Affected are Kubio up to 2.9.5, SiteLeads up to 1.3.0, iConvert Email Marketer up to 1.2.1, iConvert Promoter up to 1.3.0 and the four older plugins, Colibri Page Builder up to 1.0.392, Mesmerize Companion up to 1.6.179, Materialis Companion up to 1.3.61 and One Page Express Companion up to 1.6.55 ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
   77  
   78  When an administrator loads a dashboard page, the loader checks in with its command server, creates a visible administrator account and reports the credentials back; in parallel it uploads a fake plugin that is never activated, calls a file in it that creates a second, backdated administrator, and writes a must-use plugin that hides that account from user queries and the Users screen ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
   79  WordPress.org closed Kubio on 2026-12-06 ([WordPress.org, 2026-12-06](https://wordpress.org/plugins/kubio/)), its Plugins Team closed all eight affected directory plugins ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)) and, ExtendThemes says, pushed an automatic Kubio update that blocks the notice ([ExtendThemes, 2026-12-07](https://kubiobuilder.com/security-incident-dec-5th/)). No CVE is assigned, and Wordfence rates the flaw CVSS 3.1 4.7, medium ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
   80  
   81  **Exposure:** any WordPress site running one of the eight plugins at those versions or earlier; harm needs an administrator to load a dashboard page while the notice is displayed ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)), which ExtendThemes bounds for Kubio and Kubio PRO sites to 5 December, 20:25 UTC to 7 December, 14:18 UTC ([ExtendThemes, 2026-12-07](https://kubiobuilder.com/security-incident-dec-5th/)).
   82  
   83  **Detection:** delivery leaves the plugin files untouched, so file-integrity monitoring of the plugin does not see it ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). The plugin's cached notification transient in the options table shows whether the poisoned notice was delivered (Kubio's holds its script markup), and the administrator accounts must be checked directly in the users and user-metadata tables, since the hidden one is cloaked and backdated; also look for an inactive plugin folder, unexpected files in the must-use plugin directory and a non-autoloaded options row holding credentials ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Server logs resemble normal administration, since every request comes from the administrator's browser, but each display of the notice can produce a 404 for the wp-admin path x from an administrator session, followed by user-creation and plugin-upload requests ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
   84  
   85  **Defender takeaway:** list the eight plugins on every WordPress site you run, update One Page Express Companion and iConvert Email Marketer and, while the other six stay closed, deactivate them or block their vendor feeds; on any sign of the chain treat the site as compromised, remove the rogue accounts, fake plugin and must-use plugin, rotate administrator passwords, invalidate sessions and regenerate keys and salts ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
   86  
   87  ## Update — 2026-12-13T15:28:04Z
   88  
   89  ExtendThemes' incident notice says an attacker got into the server behind Kubio's dashboard notifications on 5 December at 20:25 UTC and replaced a notification with code that could add a hidden administrator account and install a fake plugin; WordPress.org pushed an automatic Kubio update that blocks the message, and the last cached copies on sites expired on 7 December at 14:18 UTC, so a Kubio site was exposed only if an administrator opened the dashboard in between ([ExtendThemes, 2026-12-07](https://kubiobuilder.com/security-incident-dec-5th/)). Wordfence's update of 9 December says the vendor has switched notifications off, that One Page Express Companion 1.6.58, whose package it found with the notification code removed, and iConvert Email Marketer 1.2.2, whose changelog says the system was removed, are available while the other six directory listings remained closed, and that it corrected its score to CVSS 3.1 4.7 ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Wordfence also relays a customer report, which it has not tested, that Colibri Page Builder PRO 1.0.432-pro fetches the legacy notification feed over HTTP with the same unescaped display; WordPress.org updates do not reach PRO builds, so PRO users need a verified fix from the vendor and, until then, keep the plugin deactivated or block its notification feed ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "ExtendThemes vendor feeds poisoned: Kubio ran attacker JavaScript in wp-
headline: "Poisoned ExtendThemes feeds [-make-]{+made+} Kubio create hidden WordPress [-administrators; plugins closed, no fix-]{+administrators from 5+} to [-download"-]{+7 December; check for them"+}
@@ -8 +8 @@ summary: >
  {+ExtendThemes dates the exposure of Kubio sites from 5 December 20:25 UTC to 7 December 14:18 UTC and says+} WordPress.org [-closed all eight plugins on 2026-12-06;-]{+pushed an automatic+} Kubio [-has a listed fix-]{+update+} that [-cannot be downloaded, and-]{+blocks+} the [-patch status-]{+notice; at Wordfence's check+} of {+9 December, One Page Express Companion 1.6.58, whose package Wordfence found with the notification code removed, and iConvert Email Marketer 1.2.2, whose changelog says the system was removed, were available and+} the other [-seven is unconfirmed.-]{+six listings were still closed.+}
@@ -10,2 +10,2 @@ discovered_at: "2026-12-07T04:16:13Z"
updated_at: [-null-]{+"2026-12-13T15:28:04Z"+}
event_date: [-"2026-12-06"-]{+"2026-12-05"+}
@@ -30,0 +31,4 @@ sources:
  {+- url: "https://kubiobuilder.com/security-incident-dec-5th/"+}
{+    publisher: "ExtendThemes (Kubio)"+}
{+    date: "2026-12-07"+}
{+    role: corroborating+}
@@ -36 +40,4 @@ evidence:
  {+- quote: "someone with administrator access logged into the WordPress admin dashboard between 5 December, 20:25 UTC and 7 December, 14:18 UTC."+}
{+    publisher: "ExtendThemes (Kubio)"+}
{+    source_url: "https://kubiobuilder.com/security-incident-dec-5th/"+}
verification: [-single-source-]{+multi-source+}
@@ -38 +45 @@ sourcing_note: >
  Wordfence's[-own-] investigation of a compromise reported to it on 2026-12-06 [-is the only account of-]{+carries+} the [-attack;-]{+mechanics; ExtendThemes' own incident notice confirms that an attacker got into its notification server, without saying how, and gives+} the {+exposure window. The+} WordPress.org listing corroborates the plugin [-closure, not the mechanics. Wordfence has not established how the attacker gained control of the feeds.-]{+closure.+}
@@ -49,2 +56,15 @@ actions:
… materialis-companion, siteleads, iconvert-email-marketer, iconvert-promoter) on every WordPress site you run, {+update One Page Express Companion to 1.6.58 and iConvert Email Marketer to 1.2.2,+} deactivate [-them-]{+the other six+} or block their vendor notification feeds, and [-check-]{+on+} each [-affected site's-]{+Kubio or Kubio PRO site where an administrator opened wp-admin between 5 December 20:25 UTC and 7 December 14:18 UTC check the+} administrator accounts directly in the database for unknown or hidden …
updates:
  [-[]-]{+- at: "2026-12-13T15:28:04Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      ExtendThemes says the poisoned Kubio notification ran from 5 December 20:25 UTC until the last+}
{+      cached copies expired on 7 December 14:18 UTC, and WordPress.org pushed an automatic Kubio update;+}
{+      One Page Express Companion 1.6.58, whose package Wordfence found with the notification code removed,+}
{+      and iConvert Email Marketer 1.2.2, whose changelog says the system was removed, are available, six+}
{+      listings stay closed, and Wordfence now scores the flaw CVSS 3.1 4.7. Wordfence also relays an+}
{+      untested customer report that Colibri Page Builder PRO 1.0.432-pro has the same unescaped display+}
{+      and needs a verified fix from the vendor. The event date is now 5 December, when the poisoned notice+}
{+      began.+}
{+    fields: [actions, body, evidence, headline, sources, sourcing_note, summary, verification, event_date]+}
@@ -54 +74,6 @@ migrated_from: null
Wordfence reports [-an active-]{+a+} supply chain compromise of ExtendThemes, vendor of the Kubio AI Page Builder (more than 80,000 active installations) and seven other [-WordPress plugins distributed through WordPress.org:-]{+WordPress.org plugins:+} the attackers did not modify plugin code but placed malicious …

{+In the attack Wordfence examined, Kubio was the only plugin it observed … (102 words, whole in the current state above) … to 1.3.61 and One Page Express Companion up to 1.6.55 ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).+}

{+When an administrator loads a dashboard page, the loader checks in with … (65 words, whole in the current state above) … hides that account from user queries and the Users screen ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).+}
{+WordPress.org closed Kubio on 2026-12-06 ([WordPress.org, 2026-12-06](https://wordpress.org/plugins/kubio/)), its Plugins Team closed all … (47 words, whole in the current state above) … assigned, and Wordfence rates the flaw CVSS 3.1 4.7, medium ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).+}
@@ -56 +81 @@ Wordfence reports an active supply chain compromise of ExtendThemes, vendor of t
[-In-]{+**Exposure:** any WordPress site running one of+} the [-attack Wordfence examined, Kubio was the only plugin it observed executing the notice; the matching notice on the older plugins' feed was cached but failed their date check in its tests, and the SiteLeads and iConvert feeds were clean when checked, but all seven siblings stay vulnerable to-]{+eight plugins at those versions or earlier; harm needs an administrator to load+} a [-correctly dated-]{+dashboard page while the+} notice {+is displayed+} ([Wordfence, [-2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Affected are-]{+2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)), which ExtendThemes bounds for+} Kubio[-up to 2.9.5, SiteLeads up to 1.3.0, iConvert Email Marketer up to 1.2.1, iConvert Promoter up to 1.3.0-] and [-the four older plugins, Colibri Page Builder up to 1.0.392, Mesmerize Companion up to 1.6.179, Materialis Companion up to 1.3.61 and One Page Express Companion up to 1.6.55 ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).-]{+Kubio PRO sites to 5 December, 20:25 UTC to 7 December, 14:18 UTC ([ExtendThemes, 2026-12-07](https://kubiobuilder.com/security-incident-dec-5th/)).+}
@@ -58,2 +83 @@ In the attack Wordfence examined, Kubio was the only plugin it observed executin
[-When an administrator loads a dashboard page,-]{+**Detection:** delivery leaves the plugin files untouched, so file-integrity monitoring of+} the [-loader checks-]{+plugin does not see it ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). The plugin's cached notification transient+} in [-with-]{+the options table shows whether the poisoned notice was delivered (Kubio's holds+} its [-command server, creates a visible administrator account-]{+script markup),+} and[-reports-] the[-credentials back; in parallel it uploads a fake plugin that is never activated, calls a file in it that creates a second-] administrator [-with a service-like name-]{+accounts must be checked directly in the users+} and [-a backdated registration date,-]{+user-metadata tables, since the hidden one is cloaked+} and [-writes a must-use-]{+backdated; also look for an inactive+} plugin [-that hides that account from user queries,-]{+folder, unexpected files in+} the [-Users screen count-]{+must-use plugin directory+} and [-Wordfence's administrator list-]{+a non-autoloaded options row holding credentials+} ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). [-WordPress.org closed all eight plugins on 2026-12-06 and committed a Kubio patch; Wordfence says the Kubio listing shows 2.9.5.1 with a fix, unavailable while the plugin is closed, and that-]{+Server logs resemble normal administration, since every request comes from+} the [-patch status-]{+administrator's browser, but each display+} of the [-others is unconfirmed ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). The Kubio listing states-]{+notice can produce a 404 for+} the [-closure ([WordPress.org, 2026-12-06](https://wordpress.org/plugins/kubio/)). No CVE is assigned,-]{+wp-admin path x from an administrator session, followed by user-creation+} and [-Wordfence rates the flaw CVSS 3.1 5.4, medium-]{+plugin-upload requests+} ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
@@ -61 +85 @@ WordPress.org closed all eight plugins on 2026-12-06 and committed a Kubio patch
[-**Exposure:** any WordPress site running one of-]{+**Defender takeaway:** list+} the eight plugins [-at those versions or earlier; harm needs an administrator to load a dashboard page-]{+on every WordPress site you run, update One Page Express Companion and iConvert Email Marketer and,+} while the [-notice is displayed-]{+other six stay closed, deactivate them or block their vendor feeds; on … (41 words, whole in the current state above) … must-use plugin, rotate administrator passwords, invalidate sessions and regenerate keys and salts+} ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
@@ -63 +87 @@ WordPress.org closed all eight plugins on 2026-12-06 and committed a Kubio patch
[-**Detection:** delivery leaves the plugin files untouched, so file-integrity monitoring of the plugin does not see it ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). The plugin's cached notification transient in the options table shows whether the poisoned notice was delivered (Kubio's holds its script markup), and the administrator accounts must be checked directly in the users and user-metadata tables, since the hidden one is cloaked and backdated; also look for an inactive plugin folder, unexpected files in the must-use plugin directory and a non-autoloaded options row holding credentials ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Every request comes from the administrator's own browser and IP address, so server logs resemble normal administration, but each display of the notice can produce a 404 for the wp-admin path x from an administrator session, followed by user-creation and plugin-upload requests ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).-]{+## Update — 2026-12-13T15:28:04Z+}
@@ -65 +89 @@ WordPress.org closed all eight plugins on 2026-12-06 and committed a Kubio patch
[-**Defender takeaway:** list-]{+ExtendThemes' incident notice says an attacker got into+} the [-eight plugins-]{+server behind Kubio's dashboard notifications+} on [-every WordPress site you run and, while they stay closed-]{+5 December at 20:25 UTC+} and [-unfixed, deactivate them or block their vendor feeds-]{+replaced a notification with code that could add a hidden administrator account and install a fake plugin; WordPress.org pushed an automatic Kubio update that blocks the message,+} and[-delete-] the {+last+} cached [-notices;-]{+copies+} on [-any sign of-]{+sites expired on 7 December at 14:18 UTC, so a Kubio site was exposed only if an administrator opened+} the [-chain treat-]{+dashboard in between ([ExtendThemes, 2026-12-07](https://kubiobuilder.com/security-incident-dec-5th/)). Wordfence's update of 9 December says+} the [-site as compromised, remove-]{+vendor has switched notifications off, that One Page Express Companion 1.6.58, whose package it found with+} the [-rogue accounts, fake plugin and must-use plugin, rotate administrator passwords, invalidate sessions-]{+notification code removed,+} and [-regenerate keys-]{+iConvert Email Marketer 1.2.2, whose changelog says the system was removed, are available while the other six directory listings remained closed,+} and [-salts-]{+that it corrected its score to CVSS 3.1 4.7 ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)). Wordfence … (69 words, whole in the current state above) … and, until then, keep the plugin deactivated or block its notification feed+} ([Wordfence, 2026-12-06](https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/)).
