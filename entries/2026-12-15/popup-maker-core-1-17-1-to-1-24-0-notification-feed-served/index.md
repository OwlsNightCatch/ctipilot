---
schema: 1
kind: incident
title: "Popup Maker (600,000+ installs): vendor notice feed served malicious JavaScript to WordPress administrators, updating does not remove an installed backdoor"
headline: "Popup Maker feed compromise: script served to WordPress administrators, update outside wp-admin, check for backdoors"
summary: >
  Wordfence reports that a vendor-controlled admin-notice feed polled by Popup Maker Core 1.17.1 through 1.24.0 was compromised and served malicious JavaScript to logged-in WordPress administrators; on the Core 1.20.5 site Blue Fox Marketing investigated the result was a plugin that created hidden administrators.
  Core 1.25.0 removed the remote notice request, but Wordfence says updating alone does not clean an already compromised site and advises updating without opening wp-admin. The start of the feed compromise is not known.
discovered_at: "2026-12-15T04:28:12Z"
updated_at: null
event_date: "2026-12-13"
run_id: 2026-12-15T0355Z-intel
priority: high
immediate_action: null
tags: [supply-chain]
regions: [global]
sectors: [technology]
entities: ["incident:popup-maker-notification-feed-compromise-2026-12"]
techniques: [T1195.002, T1059.007, T1136.001, T1505.003]
affected_products: ["Popup Maker Core"]
cves: []
sources:
  - url: "https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/"
    publisher: "Wordfence"
    date: "2026-12-14"
    role: primary
closed_sources: []
evidence:
  - quote: "was compromised and served malicious JavaScript to logged-in WordPress administrators"
    publisher: "Wordfence"
    source_url: "https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/"
  - quote: "Updating Popup Maker alone does not clean an already compromised site."
    publisher: "Wordfence"
    source_url: "https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/"
verification: single-source
sourcing_note: >
  Wordfence is the disclosing lab and rests on a victim report from Blue Fox Marketing and its static analysis of a recovered copy of the loader; no second independent source has reported the compromise, and the start of the feed compromise is unknown.
confidence: medium
references: ["2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Update Popup Maker Core to 1.25.0 from the hosting panel or with WP-CLI (plugins and themes skipped), never through wp-admin, delete the cached pum_plugin_notices transient, and list administrators and installed plugins outside wp-admin on every site that ran Core 1.17.1 through 1.24.0; where an unexplained administrator or plugin turns up, rotate WordPress and hosting credentials, revoke sessions and regenerate the authentication keys and salts."
updates: []
migrated_from: null
---

Wordfence reports that a vendor-controlled admin-notice feed used by older versions of Popup Maker, a WordPress plugin with more than 600,000 installations, was compromised and served malicious JavaScript to logged-in WordPress administrators ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)). The notice was marked global so it appeared throughout wp-admin; the plugin's custom `wp_kses()` allowlist permits script elements, so the notice's inline script survived and loaded a second stage from a look-alike of the vendor's domain ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)). Only Core 1.17.1 through 1.24.0 preserved the script, and execution needed a user with the `manage_options` capability to open a wp-admin page where the notice appeared ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)).

Wordfence's static analysis of a recovered copy of the loader shows code that uses an administrator's active session to obtain WordPress's plugin-upload token, upload and try to activate an attacker-selected plugin, and send the credentials and passwordless login URL the plugin returns to the attacker ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)). Blue Fox Marketing, which reported the compromise, observed six authenticated plugin-upload requests on a Core 1.20.5 site, each three to eight seconds after an administrator opened a wp-admin page, and found that the resulting plugin created hidden administrators and provided passwordless login, file management and PHP execution ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)). The first reported malicious upload was on 2026-12-13 at 23:02 UTC and the start of the feed compromise is not known; at Wordfence's latest check, 2026-12-14 at 03:58 UTC, the feed still served the notice with a cache lifetime of 31 days ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)). Wordfence has no evidence tying this to the actor behind the ExtendThemes/Kubio notification-feed compromise, though the technique closely resembles it ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)).

**Exposure:** WordPress sites running Popup Maker Core 1.17.1 through 1.24.0 where a user holding `manage_options` opened wp-admin while the notice was cached; Core 1.17.0 retrieves the feed but its filtering strips this campaign's script, and Core 1.25.0 is not affected by this delivery path because the remote community-notice request was removed ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)). Finding the malicious notice in the plugin's cached-notices transient shows the feed reached the site, not that the script ran or the installation succeeded ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)).

**Detection:** web server access logs for authenticated plugin-upload requests seconds after an administrator's wp-admin page view with no manual upload behind them, the WordPress user and plugin inventories read outside wp-admin because the reported backdoor hides both; Wordfence's listed persistence (a scheduled (cron) event, option rows and PHP probe files under the uploads directory) is a further place to look, and missing plugin artifacts do not rule out compromise because the loader accepts attacker-selected package details ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)).

**Triage:** upload requests an administrator starts are the benign lookalike; the pattern Wordfence's reporting site saw is an upload three to eight seconds after a wp-admin page load with no manual upload by that administrator ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)).

**Defender takeaway:** update Popup Maker Core to 1.25.0 without opening wp-admin (hosting control panel or WP-CLI with plugins and themes skipped), or deactivate it outside wp-admin where the site cannot meet the plugin's WordPress 6.7 and PHP 7.4 minimums, then clear the cached notice and check administrators and plugins outside wp-admin; updating stops this delivery path but removes no account, plugin or file already planted, so any malicious persistence means rotating WordPress and hosting credentials, revoking sessions and regenerating the authentication keys and salts ([Wordfence, 2026-12-14](https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/)).
