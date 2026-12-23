---
schema: 1
kind: vulnerability
title: "CVE-2026-109618 / CVE-2026-109619, PHP2Shell in Xerox AltaLink, EC81xx, VersaLink and WorkCentre printers and Fiery print controllers"
headline: "PHP2Shell: Xerox firmware and Fiery patches are out; some WorkCentre and AltaLink models are only mitigated"
summary: >
  Xerox's bulletin XRX26-016, revised 2026-12-21, lists the PHP flaws CVE-2026-109618 and CVE-2026-109619 as fixed on AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 with release 123.PPP.006.34400, and says Fiery has released patches for its print controllers. WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx, B80xx, EC8036 and EC8056 are still only mitigated. The PHP flaws are exploited in the wild; Xerox reports no known exploits against its products.
discovered_at: "2026-11-02T04:24:00Z"
updated_at: "2026-12-23T04:28:25Z"
event_date: "2026-10-23"
run_id: 2026-11-02T0256Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities, cisa-kev, patch-available]
regions: [global]
sectors: []
entities: ["tool:php2shell", "product:php", "product:xerox-altalink", "product:xerox-ec81xx", "product:xerox-versalink", "product:xerox-workcentre", "product:fiery-digital-front-end", "product:xerox-worldwide-ticketing-tool"]
techniques: [T1190]
affected_products: ["Xerox AltaLink", "Xerox EC81xx", "Xerox VersaLink", "Xerox WorkCentre", "Fiery Digital Front End", "Xerox Worldwide Ticketing Tool"]
cves:
  - id: CVE-2026-109618
    cvss: "9.2"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available, mitigation-only]
    affected: "Xerox AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.29800; EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.30100; AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056; WorkCentre 3655, EC7836 and EC7856; Fiery Digital Front End (bulletin XRX26-016 of 2026-11-06, with the 122.xxx build boundaries from bulletin XRX26-022 of 2026-12-10)"
    fixed: "AltaLink 82xx, 81xx and EC81xx and VersaLink C/B415, C/B625 and C/B620 release 123.PPP.006.34400 (bulletin XRX26-016 of 2026-12-21); WorkCentre 3655, EC7836 and EC7856 (bulletin XRX26-017) and AltaLink C80xx and B80xx, EC8036 and EC8056 (bulletin XRX26-018): a system software patch that reduces exposure, no fix; Fiery patches released for FS200 to FS800, Pro included (bulletin XRX26-016 of 2026-12-21); Worldwide Ticketing Tool remediated by Xerox, no customer action (bulletin XRX26-016 of 2026-11-13); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800 (bulletin XRX26-022 of 2026-12-10)"
  - id: CVE-2026-109619
    cvss: "9.2"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [exploited, cisa-kev, patch-available, mitigation-only]
    affected: "Xerox AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.29800; EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.30100; AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056; WorkCentre 3655, EC7836 and EC7856; Fiery Digital Front End (bulletin XRX26-016 of 2026-11-06, with the 122.xxx build boundaries from bulletin XRX26-022 of 2026-12-10)"
    fixed: "AltaLink 82xx, 81xx and EC81xx and VersaLink C/B415, C/B625 and C/B620 release 123.PPP.006.34400 (bulletin XRX26-016 of 2026-12-21); WorkCentre 3655, EC7836 and EC7856 (bulletin XRX26-017) and AltaLink C80xx and B80xx, EC8036 and EC8056 (bulletin XRX26-018): a system software patch that reduces exposure, no fix; Fiery patches released for FS200 to FS800, Pro included (bulletin XRX26-016 of 2026-12-21); Worldwide Ticketing Tool remediated by Xerox, no customer action (bulletin XRX26-016 of 2026-11-13); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800 (bulletin XRX26-022 of 2026-12-10)"
sources:
  - url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"
    publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-06)"
    date: "2026-11-06"
    role: primary
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA Known Exploited Vulnerabilities catalog (version 2026.10.30)"
    date: "2026-10-30"
    role: corroborating
  - url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf"
    publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-13)"
    date: "2026-11-13"
    role: primary
  - url: "https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf"
    publisher: "Xerox (XRX26-022)"
    date: "2026-12-10"
    role: corroborating
  - url: "https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf"
    publisher: "Xerox (XRX26-016 version 8.0)"
    date: "2026-12-21"
    role: primary
closed_sources: []
evidence:
  - quote: "Xerox is aware of the recently disclosed critical vulnerabilities in the PHP runtime"
    publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-06)"
    source_url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"
  - quote: "The vulnerable PHP component is used by a limited number of pages in the device’s Embedded Web Server."
    publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-06)"
    source_url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"
  - quote: "Disabling HTTP/HTTPS disables the Embedded Web Server, all authentication, authorization and accounting (AAA) solutions, and any features that rely on the Embedded Web Server"
    publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-06)"
    source_url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"
  - quote: "There are no known exploits of these vulnerabilities against Xerox products and services."
    publisher: "Xerox"
    source_url: "https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf"
verification: single-source
sourcing_note: >
  Xerox's bulletins are the first-party source: XRX26-016 scores each flaw 9.2 on CVSS v4 and, as revised on 2026-12-21, reports no known exploits against Xerox products; the exploitation it and CISA's catalogue state concerns the PHP runtime.
confidence: high
references:
  - 2026-10-21/php-critical-release-pre-announced-cve-2026-109618-109619
  - 2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release
  - 2026-10-23/netscaler-php2shell-management-gui-fixes-2026-10-27
  - 2026-10-25/qnap-synology-php2shell-qts-quts-hero-fixed-others-unfixed
  - 2026-10-27/php2shell-ot-products-netmodule-nrsw-no-fix-macmon-schneider
  - 2026-10-28/cisco-php2shell-expressway-urwb-duo-access-gateway-fixes
  - 2026-10-28/hpe-clearpass-php2shell-hotfixes-hpesbnw05171
  - 2026-10-29/check-point-php2shell-sk1000302-portal-and-vpn-gateways
  - 2026-10-29/f5-big-ip-php2shell-k000163821-critical-releases
  - 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap
  - 2026-10-31/php2shell-broadcom-sepm-carbon-black-app-control-casma
  - 2026-05-15/cve-2026-46300-linux-kernel-local-privilege-escalation-via-x
  - 2026-10-27/camping-care-tcs-camping-data-theft-php-flaw-whatsapp-fraud
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Install release 123.PPP.006.34400 on every Xerox AltaLink 82xx, 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 (or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx firmware) and Fiery's released patch on every Fiery controller; apply Xerox's exposure-reducing patch to WorkCentre 3655, EC7836 and EC7856 (XRX26-017) and to AltaLink C80xx and B80xx, EC8036 and EC8056 (XRX26-018), and keep the web interface of those models reachable only from trusted networks."
updates:
  - at: "2026-11-05T03:51:20Z"
    run_id: 2026-11-05T0255Z-intel
    type: update
    summary: >
      Xerox's bulletin of 2026-11-03 adds two interim measures for AltaLink, EC81xx, VersaLink and
      WorkCentre devices, restricting the web interface to trusted networks or management hosts or
      disabling HTTP/HTTPS, and says the vulnerable PHP component serves a limited number of pages of the
      embedded web server; fix dates are unchanged.
    fields: [summary, cves, sources, evidence, sourcing_note, actions, body]
  - at: "2026-11-08T13:57:15Z"
    run_id: 2026-11-08T1309Z-audit
    type: update
    summary: >
      Xerox's bulletin of 2026-11-06 marks AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and
      C/B620 as remediated by releases adding PHP 8.2.35, gives WorkCentre 3655, EC7836 and EC7856 and
      newly listed AltaLink C80xx and B80xx models an exposure-reducing patch, and keeps the Fiery dates
      of 9 to 23 November.
    fields: [actions, body, cves, headline, sources, sourcing_note, summary, tags, title]
  - at: "2026-12-11T04:47:25Z"
    run_id: 2026-12-11T0355Z-intel
    type: update
    summary: >
      Xerox bulletin XRX26-022 of 2026-12-10 releases SPAR 122.xxx.056.31800 for AltaLink and VersaLink
      printers that stay on the 122.xxx firmware, says release 123.xxx.006.29800 or later also carries the
      fix for CVE-2026-109618 and CVE-2026-109619, rates each flaw CVSS v4 9.2, states the flaws are
      exploitable by an unauthenticated remote attacker and reports no exploitation detected on Xerox
      devices. Xerox's revision of XRX26-016 dated 2026-11-13 marks the Worldwide Ticketing Tool
      remediated by Xerox, the review complete, and the WorkCentre and AltaLink C80xx and B80xx rows
      Mitigated rather than Affected.
    fields: [body, cves, sources, summary, sourcing_note, actions]
  - at: "2026-12-13T15:08:04Z"
    run_id: 2026-12-13T1406Z-audit
    type: correction
    summary: >
      Xerox no longer publishes the 2026-10-28 and 2026-11-03 versions of bulletin XRX26-016, so the
      mitigation guidance now rests on the version of 2026-11-06, the dating of the mitigation section to
      2026-11-03 is no longer stated, and the bulletin's publication date is given as 2026-10-23.
    fields: [body, event_date, evidence, sources]
  - at: "2026-12-23T04:28:25Z"
    run_id: 2026-12-23T0355Z-intel
    type: update
    summary: >
      Xerox revised its bulletin on 2026-12-21: Fiery patches are released and AltaLink 82xx and 81xx,
      EC81xx and VersaLink C/B415, C/B625 and C/B620 now point to release 123.PPP.006.34400, while
      WorkCentre 3655, EC7836, EC7856 and the AltaLink C80xx, B80xx, EC8036 and EC8056 remain mitigated
      only; the PHP flaws are exploited in the wild, with no known exploits against Xerox products.
    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, title]
migrated_from: null
---

Xerox's security bulletin XRX26-016, published 2026-10-23 and revised on 2026-12-21, marks AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 as remediated and now names release 123.PPP.006.34400 for them, which on VersaLink adds PHP 8.2.35 with the fixes for the PHP flaws CVE-2026-109618 and CVE-2026-109619 ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). WorkCentre 3655, EC7836 and EC7856 and the AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056 are mitigated, each with a system software patch that Xerox says reduces exposure (bulletins XRX26-017 and XRX26-018) ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). Fiery has released patches for FS200 to FS800, Pro editions included, delivered through System Update and Web Update ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). For those mitigated-only devices Xerox says the vulnerable PHP component is used by a limited number of pages in the embedded web server and names two interim measures: restricting the web interface to trusted networks or management hosts, and disabling HTTP/HTTPS, which also disables the embedded web server and all authentication, authorization and accounting solutions, and cannot be re-enabled remotely ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). The bulletin reports no known exploits against Xerox products ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)), while CISA added both PHP flaws to its Known Exploited Vulnerabilities catalog on 2026-10-26 and describes each as allowing unauthenticated remote code execution in PHP ([CISA KEV, 2026-10-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

**Exposure:** the models above before their remediating release, the patched-but-unfixed models, and the Fiery controllers in FS200 to FS800 releases; on AltaLink, EC81xx, VersaLink and WorkCentre the affected component sits behind the embedded web server's HTTP/HTTPS interface, so that interface is the surface to restrict. Xerox lists as not impacted, among others, Lexmark printer firmware, VersaLink B400, B405, B600, B605, B610, B615, C400, C405, C500, C505, C600 and C605, C8000, C9000 and the C/B70xx and C/B71xx series, WorkCentre 3335, 3345 and 6515, and the Phaser and PrimeLink models it names ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).

**Defender takeaway:** install release 123.PPP.006.34400 on AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 now, or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx firmware ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf); [Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)), and Fiery's released patches on Fiery controllers; on WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx and B80xx, EC8036 and EC8056 models apply Xerox's exposure-reducing patch and keep the web interface restricted to trusted networks or management hosts until a fix ships. Xerox warns not to disable HTTP/HTTPS on a device that runs an AAA solution or is managed remotely, because recovery requires manual action at each device ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).

## Update — 2026-11-05T03:51:20Z

Xerox's bulletin XRX26-016 carries a mitigation section for AltaLink, EC81xx, VersaLink and WorkCentre devices ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). It says the vulnerable PHP component is used by a limited number of pages in the device's Embedded Web Server, and that until the fix is installed customers can restrict the web interface (HTTP/HTTPS) to trusted networks or management hosts, for example with a firewall or network segmentation, or disable HTTP/HTTPS where appropriate, which disables the Embedded Web Server, all authentication, authorization and accounting (AAA) solutions and the features that rely on it, cannot be re-enabled remotely, and is not for devices that run an AAA solution or are managed remotely ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). The section does not cover the Fiery Digital Front End or the Worldwide Ticketing Tool.

## Update — 2026-11-08T13:57:15Z

Xerox updated bulletin XRX26-016 on 2026-11-06: AltaLink 82xx and 81xx and EC81xx (release 123.xxx.006.29800) and VersaLink C/B415, C/B625 and C/B620 (release 123.xxx.006.30100) are remediated by releases that add PHP 8.2.35 ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). WorkCentre 3655, EC7836 and EC7856 stay affected but now have a system software patch that Xerox says reduces exposure (bulletin XRX26-017), and the bulletin newly lists AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056 as affected, with the same kind of patch (bulletin XRX26-018) ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). The Fiery target dates are unchanged.

## Update — 2026-12-11T04:47:25Z

Xerox bulletin XRX26-022 of 2026-12-10 covers CVE-2026-109618 and CVE-2026-109619 in the Embedded Web Server of AltaLink and VersaLink multifunction printers running 122.xxx.xxx.xxx firmware ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)). It releases SPAR 122.xxx.056.31800 for customers who stay on the 122.xxx release, and says the new general release 123.xxx.006.29800 or later also contains the fix ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)). Xerox rates each flaw Critical at CVSS v4 9.2, says both can be exploited by an unauthenticated remote attacker, and says it is not aware of any malicious use of them against Xerox products and that exploitation is not detected on Xerox devices, while exploitation against internet-facing PHP web servers is publicly reported ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)). Earlier, Xerox's revision of XRX26-016 on 2026-11-13 marked the Worldwide Ticketing Tool remediated by Xerox, said its Product Security team had completed its review of Xerox products, relabelled the WorkCentre 3655, EC7836, EC7856 and AltaLink C80xx and B80xx rows from Affected to Mitigated, and kept the Fiery target dates of 2026-11-09 to 2026-11-23 ([Xerox, 2026-11-13](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf); [Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).

## Correction — 2026-12-13T15:08:04Z

Xerox no longer publishes the versions of bulletin XRX26-016 dated 2026-10-28 and 2026-11-03 that were cited earlier, so the date of the bulletin's mitigation section and the comparison between those versions can no longer be checked and are no longer stated. The mitigation guidance now rests on the version of 2026-11-06, which gives the bulletin's publication date as 2026-10-23 ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).

## Update — 2026-12-23T04:28:25Z

Xerox revised bulletin XRX26-016 on 2026-12-21: it now marks the Fiery Digital Front End patches as released for FS200 to FS800, Pro editions included, and names release 123.PPP.006.34400 as the remediating release for AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx, B80xx, EC8036 and EC8056 remain mitigated only, the PHP flaws are exploited in the wild and were added to CISA's Known Exploited Vulnerabilities catalogue on 2026-10-26, and the bulletin reports no known exploits of them against Xerox products and services ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)).
