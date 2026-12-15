# S1#1
title: 'Popup Maker (600,000+ installs): vendor notice feed served malicious JavaScript to WordPress administrators;
  updating does not remove an installed backdoor'
sources:
- url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  publisher: Wordfence
  date: '2026-12-14'
  role: primary
- url: https://thehackernews.com/2026/12/recap-microsoft-iis-0-day-iphone.html
  publisher: The Hacker News
  date: '2026-12-14'
  role: corroborating
- url: https://wordpress.org/plugins/popup-maker/
  publisher: WordPress.org plugin directory (changelog)
  date: undated
  role: context
discovery_trace: 'first seen at: wordfence (S1 slice probe), URL https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  → primary (no pivot needed); relay: THN Monday recap https://thehackernews.com/2026/12/recap-microsoft-iis-0-day-iphone.html
  (reached from news-search); changelog context: https://wordpress.org/plugins/popup-maker/'
summary: 'Wordfence reports that a vendor-controlled admin-notice feed polled by older Popup Maker releases was
  compromised and served a malicious global notice to logged-in WordPress administrators. The plugin''s custom wp_kses
  allowlist permits script elements, so the notice''s inline script survived filtering and loaded a second stage
  from a look-alike domain. Wordfence''s static analysis of a recovered loader (the exact C2 reply delivered to
  the reporting site was not retained) shows code that, in an administrator session with plugin-management capability,
  fetches the plugin-upload token, uploads an attacker-selected package, activates it, and returns credentials and
  a passwordless-login URL to the attacker. The reporting site, a Blue Fox Marketing client on Core 1.20.5, saw
  six authenticated plugin-upload requests three to eight seconds after an administrator opened a wp-admin page,
  with no manual upload; the resulting plugin created hidden administrators and gave file-management and PHP-execution
  functions. Affected are Popup Maker Core 1.17.1 to 1.24.0; Wordfence says Core 1.25.0 removed the remote community-notice
  request. The WordPress.org changelog lists 1.25.0 as dated 2026-09-10, so exposed sites are ones that did not
  take a three-month-old release, and Wordfence notes the current requirement of WordPress 6.7 and PHP 7.4 may block
  updating. At Wordfence''s last check (2026-12-14 03:58 UTC) the official static feed still served the malicious
  notice with a 31-day cache lifetime. The first reported malicious upload was 2026-12-13 23:02 UTC and the start
  of the feed compromise is unknown. Wordfence says it has no evidence tying this to the ExtendThemes/Kubio feed
  compromise it reported days earlier, although the delivery technique closely resembles it (Wordfence''s assessment).
  THN''s recap relays the Wordfence post and is not an independent source.

  Hunt and hardening: do not open wp-admin to update (update from the hosting panel or WP-CLI with plugins and themes
  skipped), clear the cached-notices transient, then list administrators and installed plugins outside wp-admin,
  because the dropped backdoor hides both. In web logs look for authenticated plugin-upload POSTs in wp-admin seconds
  after an admin page view without a matching manual action, and for new cron events, plugin directories or PHP
  files under uploads. Rotate WordPress and hosting credentials, revoke sessions and regenerate keys and salts on
  any site where the notice reached an administrator.

  '
claims:
- text: Wordfence reports the vendor-controlled admin-notice feed used by older Popup Maker versions was compromised
    and served malicious JavaScript to logged-in administrators
  kind: claim
  owner: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  passage: was compromised and served malicious JavaScript to logged-in WordPress administrators
- text: plugin has more than 600,000 active installations
  kind: claim
  owner: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  passage: The plugin has more than 600,000 active installations.
- text: the notice's script survived the plugin's wp_kses filter because the custom allowlist permits script elements
  kind: claim
  owner: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  passage: but its custom allowlist permits
- text: browser execution required a user with manage_options opening a wp-admin page where the notice appeared
  kind: claim
  owner: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  passage: browser execution required a user with
- text: Core 1.25.0 is not affected by this delivery path because the remote community-notice request was removed
  kind: claim
  owner: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  passage: The remote community-notice request was removed.
- text: Blue Fox Marketing observed six authenticated plugin-upload requests on a Core 1.20.5 site, each three to
    eight seconds after an administrator opened a wp-admin page
  kind: claim
  owner: Wordfence (citing Blue Fox Marketing)
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  passage: Blue Fox Marketing observed six authenticated plugin-upload requests on a site running Popup Maker Core
    1.20.5.
- text: the first reported malicious plugin upload was 2026-12-13 23:02 UTC and the start of the feed compromise
    is unknown
  kind: claim
  owner: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  passage: The start of the feed compromise is not yet known.
- text: at Wordfence's last check on 2026-12-14 03:58 UTC the official static feed still served the malicious notice
  kind: claim
  owner: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  passage: the official static feed still served notice
- text: updating Popup Maker alone does not clean an already compromised site
  kind: claim
  owner: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  passage: Updating Popup Maker alone does not clean an already compromised site.
- text: Wordfence has no evidence attributing this and the ExtendThemes/Kubio feed compromise to the same actor
  kind: assessment
  owner: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
  passage: but we do not currently have evidence attributing both incidents to the same actor.
- text: WordPress.org changelog dates Popup Maker 1.25.0 to 2026-09-10
  kind: fact
  owner: WordPress.org plugin directory
  source_url: https://wordpress.org/plugins/popup-maker/
  passage: 1.25.0 – 2026-09-10
evidence:
- quote: was compromised and served malicious JavaScript to logged-in WordPress administrators
  attribution: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
- quote: Blue Fox Marketing observed six authenticated plugin-upload requests on a site running Popup Maker Core
    1.20.5.
  attribution: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
- quote: Updating Popup Maker alone does not clean an already compromised site.
  attribution: Wordfence
  source_url: https://www.wordfence.com/blog/2026/12/popup-maker-supply-chain-compromise/
region_nexus: global; WordPress sites run by Swiss public bodies are exposed if they run Popup Maker Core 1.17.1
  to 1.24.0, no Swiss victim reported
primary_sector_nexus: indirect (CMS-run public websites of administrations and communes)
sector: public-sector
cves: []
techniques:
- T1195.002
- T1059.007
- T1136.001
- T1505.003
affected_products:
- Popup Maker (WordPress plugin) Core 1.17.1 to 1.24.0
entity_keys:
- incident:extendthemes-poisoned-notification-feeds-2026-12
new_entities:
- key: incident:popup-maker-notification-feed-compromise-2026-12
  type: incident
  name: Popup Maker notification-feed compromise (December 2026)
  aliases: []
  summary: Wordfence reports (2026-12-14) that the vendor admin-notice feed polled by Popup Maker Core 1.17.1 to
    1.24.0 served malicious JavaScript to WordPress administrators, with a first reported malicious plugin upload
    on 2026-12-13 23:02 UTC.
relation_suggestions:
- subject: incident:popup-maker-notification-feed-compromise-2026-12
  object: incident:extendthemes-poisoned-notification-feeds-2026-12
  basis: Wordfence says the technique closely resembles the ExtendThemes/Kubio notification-feed compromise but
    it has no evidence attributing both to the same actor (Wordfence, 2026-12-14)
verification: SINGLE-SOURCE-OTHER
confidence: MEDIUM
novelty: new
extended_notes: 'Single source: Wordfence is the disclosing lab and holds the reporter''s evidence (Blue Fox Marketing)
  and a recovered loader; THN only relays it. The exact command-and-control reply was not retained, so the payload
  actually delivered is inferred from the loader (Wordfence says the loader strongly corroborates the mechanism).
  This is the second WordPress vendor-feed compromise in ten days (the ExtendThemes/Kubio entry carries the first);
  the common pattern is a plugin that renders remote notice content into wp-admin without escaping. Hardening lever
  beyond the patch: block outbound fetches of plugin notice feeds or restrict who holds manage_options, and alert
  on plugin installs not preceded by an admin-initiated update action.

  '

# S1#7
title: 'NemesIIS update: Etherscan confirms exploitation of both NemesIIS and IIS2Bleed on its servers; Siemens
  adds SENTRON Powermanager to its affected list'
sources:
- url: https://status.etherscan.io/incidents/q6ybsk24b2rw
  publisher: Etherscan
  date: '2026-12-14'
  role: primary
- url: https://thehackernews.com/2026/12/etherscan-says-attackers-exploited.html
  publisher: The Hacker News
  date: '2026-12-14'
  role: corroborating
- url: https://cert-portal.siemens.com/productcert/html/ssa-774070.html
  publisher: Siemens ProductCERT
  date: '2026-12-14'
  role: primary
discovery_trace: 'first seen at: revision-watch (previdian.com/CVE-2026-145705 quoting THN) and revision-watch row
  for https://cert-portal.siemens.com/productcert/html/ssa-774070.html → pivot: news-search (''Etherscan compromised
  servers NemesIIS'') → THN https://thehackernews.com/2026/12/etherscan-says-attackers-exploited.html → primary:
  https://status.etherscan.io/incidents/q6ybsk24b2rw; Siemens revision V1.2 read at https://cert-portal.siemens.com/productcert/html/ssa-774070.html'
summary: 'Two deltas on the NemesIIS entry (CVE-2026-142748, with IIS2Bleed CVE-2026-145705), neither in the store.
  First, Etherscan''s own incident page says that, after the NemesIIS and IIS2Bleed disclosures, a review of its
  infrastructure identified instances of exploitation on some of its servers; it has started remediation (patches,
  rotation of security keys and credentials, hardening) and says its investigation of scope and impact is ongoing.
  THN (2026-12-14) adds that the company did not say who was behind it or whether internal data was accessed. The
  statement names both CVEs, so it is a victim confirmation that the machine-key leak flaw and the code-injection
  flaw were used against the same operator''s servers; it does not say how they were chained. Second, Siemens revised
  SSA-774070 to V1.2 on 2026-12-14 to add SENTRON Powermanager V8, V9 and V10 to the affected products (V1.1 of
  2026-12-10 had added Desigo CC V10); the advisory''s remediation is to install the latest Windows and .NET security
  updates, restrict network access to the IIS server and, where secrets may have been exposed, assess for compromise
  and rotate ASP.NET machine keys and database credentials, because installing the update does not invalidate previously
  compromised credentials or keys. The advisory text read here does not map SENTRON Powermanager to one CVE or the
  other. Power-monitoring servers in buildings and hospitals that run Powermanager are therefore IIS hosts to patch
  and restart.

  '
claims:
- text: Etherscan says a review after the NemesIIS and IIS2Bleed disclosures identified instances of exploitation
    on some of its servers
  kind: claim
  owner: Etherscan
  source_url: https://status.etherscan.io/incidents/q6ybsk24b2rw
  passage: we conducted a review of our infrastructure and identified instances of exploitation on some of our servers.
- text: Etherscan's investigation of scope and impact is ongoing
  kind: claim
  owner: Etherscan
  source_url: https://status.etherscan.io/incidents/q6ybsk24b2rw
  passage: Our investigation into the scope and potential impact of the incident remains ongoing.
- text: Etherscan has applied patches, rotated security keys and credentials and is hardening infrastructure
  kind: claim
  owner: Etherscan
  source_url: https://status.etherscan.io/incidents/q6ybsk24b2rw
  passage: rotating security keys and credentials, and further strengthening infrastructure security
- text: the platform did not say who was behind the breach or whether internal data was accessed
  kind: claim
  owner: The Hacker News
  source_url: https://thehackernews.com/2026/12/etherscan-says-attackers-exploited.html
  passage: The platform also did not disclose who was behind it, and whether it led to the access of any internal
    data.
- text: Siemens SSA-774070 V1.2 of 2026-12-14 adds SENTRON Powermanager V8, V9 and V10 to the affected products
  kind: fact
  owner: Siemens ProductCERT
  source_url: https://cert-portal.siemens.com/productcert/html/ssa-774070.html
  passage: Added SENTRON Powermanager V8, V9, and V10 to the list of affected products
- text: 'Siemens remediation: install the latest Windows and .NET security updates via Windows Update'
  kind: fact
  owner: Siemens ProductCERT
  source_url: https://cert-portal.siemens.com/productcert/html/ssa-774070.html
  passage: Install the latest Windows and .NET security updates via Windows Update.
- text: installing the update does not invalidate previously compromised credentials or keys
  kind: fact
  owner: Siemens ProductCERT
  source_url: https://cert-portal.siemens.com/productcert/html/ssa-774070.html
  passage: Installing the security update does not invalidate previously compromised credentials or cryptographic
    keys.
evidence:
- quote: we conducted a review of our infrastructure and identified instances of exploitation on some of our servers.
  attribution: Etherscan
  source_url: https://status.etherscan.io/incidents/q6ybsk24b2rw
region_nexus: global; Etherscan is a non-Swiss private operator, the Siemens products run in Swiss buildings and
  infrastructure
primary_sector_nexus: direct for any administration running IIS or Siemens building and power software
sector: public-sector
cves:
- CVE-2026-142748
- CVE-2026-145705
techniques:
- T1190
affected_products:
- Microsoft ASP.NET on .NET Framework / IIS
- Microsoft Windows HTTP.sys
- Siemens SENTRON Powermanager V8, V9, V10
- Siemens Desigo CC V10
entity_keys:
- product:microsoft-iis
- product:microsoft-net-framework
- product:siemens-desigo-cc
new_entities:
- key: incident:etherscan-nemesiis-exploitation-2026-12
  type: incident
  name: Etherscan server compromise via NemesIIS and IIS2Bleed (December 2026)
  aliases: []
  summary: Etherscan said on 2026-12-14 that a review after the NemesIIS and IIS2Bleed disclosures found exploitation
    on some of its servers; scope, actor and data impact were not stated (Etherscan, THN).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
extended_notes: 'Etherscan''s statement carries no date of its own in the extract; THN dates the disclosure to Monday
  2026-12-14. The earlier NemesIIS victim reports in the entry are US government and ransomware cases; this adds
  a high-traffic public web property that rotated keys and credentials as part of the response.

  '

# S1#8
title: 'FortiWeb CVE-2026-142383: Fortinet''s 2026-12-14 revision adds 7.4.13 to the affected builds, so 7.4.13
  needs 7.4.14'
sources:
- url: https://fortiguard.fortinet.com/psirt/FG-IR-26-280
  publisher: Fortinet PSIRT
  date: '2026-12-14'
  role: primary
- url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097
  publisher: ENISA EUVD
  date: '2026-12-14'
  role: corroborating
discovery_trace: 'first seen at: revision-watch (changed page https://fortiguard.fortinet.com/psirt/FG-IR-26-280,
  entry 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path) → primary: same Fortinet PSIRT page,
  re-read this run; EUVD record https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097 updated the same day'
summary: 'Fortinet''s advisory FG-IR-26-280 for the FortiWeb GUI path-traversal authentication bypass (CVE-2026-142383)
  carries the timeline line "2026-12-14: updated affected version". The version table now lists FortiWeb 7.4.10
  through 7.4.13 as affected with the solution "Upgrade to 7.4.14 or above"; the store entry gives 7.4.10 through
  7.4.12. The other branches are unchanged: 8.0.2 through 8.0.5 (fix 8.0.6), 7.6.5 through 7.6.9 (fix 7.6.10) and
  7.2.12 (fix 7.2.13). The ENISA record, updated 2026-12-14, repeats the 7.4.10 to 7.4.13 range. The advisory also
  now states that the flaw was discovered internally by Fortinet''s Product Security team with the use of an AI
  model, and its Virtual Patch field reads No. Administrators who stopped at 7.4.13 believing it was fixed are exposed
  and must move to 7.4.14. The advisory still does not describe exploitation; the entry already carries the disagreement
  between Fortinet''s record and the NCSC-CH advisory.

  '
claims:
- text: FortiWeb 7.4.10 through 7.4.13 is affected, upgrade to 7.4.14 or above
  kind: fact
  owner: Fortinet PSIRT
  source_url: https://fortiguard.fortinet.com/psirt/FG-IR-26-280
  passage: FortiWeb 7.4 | 7.4.10 through 7.4.13 | Upgrade to 7.4.14 or above
- text: the advisory timeline records the 2026-12-14 revision as updated affected version
  kind: fact
  owner: Fortinet PSIRT
  source_url: https://fortiguard.fortinet.com/psirt/FG-IR-26-280
  passage: '2026-12-14: updated affected version'
- text: the advisory credits internal discovery by Fortinet Product Security using an AI model
  kind: claim
  owner: Fortinet PSIRT
  source_url: https://fortiguard.fortinet.com/psirt/FG-IR-26-280
  passage: 'Internally discovered and reported by Gwendal Guegniaud of the Fortinet Product Security team with the
    use of the frontier AI model: Claude Mythos.'
- text: ENISA record updated 2026-12-14 lists FortiWeb 7.4.10 through 7.4.13
  kind: fact
  owner: ENISA EUVD
  source_url: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152097
  passage: 'Affected products: Fortinet FortiWeb 7.4.10 ≤7.4.13'
evidence: []
region_nexus: global; Fortinet perimeter products are widely used in Swiss administrations
primary_sector_nexus: direct
sector: public-sector
cves:
- CVE-2026-142383
techniques:
- T1190
affected_products:
- Fortinet FortiWeb 8.0.2-8.0.5
- FortiWeb 7.6.5-7.6.9
- FortiWeb 7.4.10-7.4.13
- FortiWeb 7.2.12
entity_keys:
- product:fortinet-fortiweb
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-NATIONAL-CERT
confidence: HIGH
novelty: update-of:2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
cve_table:
- cve: CVE-2026-142383
  product: Fortinet FortiWeb
  cvss: '9.8'
  epss: n/a
  kev: false
  exploited: disputed in the entry (Fortinet record not known exploited; NCSC-CH says exploited); this revision
    does not change it
  affected: 8.0.2-8.0.5; 7.6.5-7.6.9; 7.4.10-7.4.13; 7.2.12
  fixed: 8.0.6; 7.6.10; 7.4.14; 7.2.13 or above
  type: path traversal in the GUI, authentication bypass (CWE-22)
  vector: n/a
  auth: none
  source: https://fortiguard.fortinet.com/psirt/FG-IR-26-280

# S1#9
title: 'PAN-OS CVE-2026-0342: Palo Alto Networks removed the last hotfix ETAs on 2026-12-14, fixed builds now listed
  for every branch'
sources:
- url: https://security.paloaltonetworks.com/json/CVE-2026-0342
  publisher: Palo Alto Networks PSIRT (CVE record JSON)
  date: '2026-12-14'
  role: primary
- url: https://security.paloaltonetworks.com/CVE-2026-0342
  publisher: Palo Alto Networks PSIRT
  date: '2026-12-14'
  role: primary
discovery_trace: 'first seen at: revision-watch (changed page https://security.paloaltonetworks.com/CVE-2026-0342,
  entry 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw) → primary: PAN PSIRT CVE JSON https://security.paloaltonetworks.com/json/CVE-2026-0342
  (carries the timestamped timeline that the HTML page drops)'
summary: 'The store entry says several PAN-OS branch hotfixes carry an ETA of 12/16. Palo Alto Networks'' CVE record
  timeline shows the ETAs were removed in steps: "Removed ETA for 11.1.6-h43 as the version is released" (2026-12-10
  17:30 UTC), further removals for some 12.1 and 11.1 versions and for 12.1.4 and 11.2.10 (2026-12-11), and "Remove
  ETA for remaining versions" at 2026-12-14 04:45 UTC. The solution table now lists a fixed build for every branch:
  12.2.4-h5, 12.1.11-h1, 12.1.10-h7, 12.1.7-h16, 12.1.4-h16, 11.2.16-h4, 11.2.13-h7, 11.2.10-h20, 11.2.7-h26, 11.2.4-h26,
  11.1.16-h8, 11.1.13-h19, 11.1.10-h39, 11.1.7-h15, 11.1.6-h43, 11.1.4-h41, 10.2.18-h16, 10.2.16-h15, 10.2.13-h30,
  10.2.10-h46 and 10.2.7-h42 (each "or later" within its row, with the later maintenance train as the alternative
  target), and Prisma Access 12.1.10-h7, 11.2.7-h26 and 10.2.10-h46. The advisory''s exploitation statement is unchanged:
  Palo Alto Networks is aware of exploit attempts on unpatched PAN-OS devices without mitigations applied. Where
  firewalls were left on a SAML-to-non-SAML profile switch because no hotfix existed for the branch, the hotfix
  can now be installed on every branch.

  '
claims:
- text: the advisory timeline records 'Remove ETA for remaining versions' at 2026-12-14 04:45 UTC
  kind: fact
  owner: Palo Alto Networks PSIRT
  source_url: https://security.paloaltonetworks.com/json/CVE-2026-0342
  passage: Remove ETA for remaining versions
- text: '2026-12-10 timeline: ETA for 11.1.6-h43 removed because the version is released'
  kind: fact
  owner: Palo Alto Networks PSIRT
  source_url: https://security.paloaltonetworks.com/json/CVE-2026-0342
  passage: Removed ETA for 11.1.6-h43 as the version is released
- text: 'fixed build for PAN-OS 11.2.0 through 11.2.4: 11.2.4-h26 or 11.2.16-h4 or later'
  kind: fact
  owner: Palo Alto Networks PSIRT
  source_url: https://security.paloaltonetworks.com/CVE-2026-0342
  passage: Upgrade to 11.2.4-h26 or 11.2.16-h4 or later.
- text: 'fixed build for PAN-OS 12.2.0 through 12.2.4: 12.2.4-h5 or later'
  kind: fact
  owner: Palo Alto Networks PSIRT
  source_url: https://security.paloaltonetworks.com/CVE-2026-0342
  passage: Upgrade to 12.2.4-h5 or later.
- text: Palo Alto Networks is aware of exploit attempts on unpatched PAN-OS devices without mitigations applied
  kind: claim
  owner: Palo Alto Networks PSIRT
  source_url: https://security.paloaltonetworks.com/CVE-2026-0342
  passage: Palo Alto Networks has become aware of exploit attempts on unpatched PAN-OS devices without mitigations
    applied.
evidence:
- quote: Palo Alto Networks has become aware of exploit attempts on unpatched PAN-OS devices without mitigations
    applied.
  attribution: Palo Alto Networks PSIRT
  source_url: https://security.paloaltonetworks.com/CVE-2026-0342
region_nexus: global; PAN-OS firewalls and GlobalProtect are common in Swiss federal and cantonal networks
primary_sector_nexus: direct
sector: public-sector
cves:
- CVE-2026-0342
techniques:
- T1190
affected_products:
- Palo Alto Networks PAN-OS 10.2, 11.1, 11.2, 12.1, 12.2
- Prisma Access 10.2, 11.2, 12.1
- Panorama
entity_keys:
- product:palo-alto-networks-pan-os
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: update-of:2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw
cve_table:
- cve: CVE-2026-0342
  product: Palo Alto Networks PAN-OS
  cvss: 8.3 (CVSS 4.0, PAN)
  epss: n/a
  kev: true
  exploited: 'yes, per PAN: exploit attempts on unpatched devices without mitigations; CISA KEV (carried by the
    entry)'
  affected: PAN-OS 10.2.0-10.2.18-h*, 11.1.0-11.1.16-h*, 11.2.0-11.2.16-h*, 12.1.2-12.1.11-h*, 12.2.0-12.2.4-h*
    with an active SAML authentication profile
  fixed: 10.2.18-h16, 10.2.16-h15, 10.2.13-h30, 10.2.10-h46, 10.2.7-h42; 11.1.16-h8, 11.1.13-h19, 11.1.10-h39, 11.1.7-h15,
    11.1.6-h43, 11.1.4-h41; 11.2.16-h4, 11.2.13-h7, 11.2.10-h20, 11.2.7-h26, 11.2.4-h26; 12.1.11-h1, 12.1.10-h7,
    12.1.7-h16, 12.1.4-h16; 12.2.4-h5
  type: improper SAML signature validation, DoS and unauthorized internal requests (CWE-347)
  vector: CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:N
  auth: none
  source: https://security.paloaltonetworks.com/CVE-2026-0342

