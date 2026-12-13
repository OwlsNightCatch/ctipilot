# review entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 4/4, evidence 0/3, updates 3/4, sections 1/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-109618 / CVE-2026-109619, Xerox AltaLink, EC81xx, VersaLink and WorkCentre printers and Fiery print controllers: AltaLink 82xx and 81xx, EC81xx and VersaLink remediated with PHP 8.2.35, exposure-reducing patches for WorkCentre and the AltaLink C80xx and B80xx models, Fiery patches due 2026-11-09 to 2026-11-23"
    5  headline: "PHP2Shell: Xerox fixes AltaLink 82xx/81xx, EC81xx and VersaLink; WorkCentre gets an interim patch, Fiery due 9-23 Nov"
    6  summary: >
    7    Xerox's security bulletin XRX26-016 marks AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620
    8    as remediated by releases that add PHP 8.2.35 against the PHP flaws CVE-2026-109618 and CVE-2026-109619, and XRX26-022 adds SPAR 122.xxx.056.31800 for AltaLink and VersaLink devices that stay on the 122.xxx firmware. WorkCentre 3655, EC7836 and
    9    EC7856 and the newly listed AltaLink C8030 to C8070, AltaLink B8045 to B8090, EC8036 and EC8056 are mitigated, not fixed, by a system software patch that Xerox says reduces exposure; Fiery patches are due between 2026-11-09 and 2026-11-23 as of Xerox's revision of 2026-11-13, which also marks the Worldwide Ticketing Tool remediated by Xerox with no customer action. Bulletin XRX26-016 gives no statement on exploitation of Xerox devices, while XRX26-022 says it is not detected on them, and CISA lists both PHP flaws as exploited.
   10  discovered_at: "2026-11-02T04:24:00Z"
   11  updated_at: "2026-12-11T04:47:25Z"
   12  event_date: "2026-10-23"
   13  run_id: 2026-11-02T0256Z-intel
   14  priority: notable
   15  immediate_action: null
   16  tags: [vulnerabilities, cisa-kev, patch-available]
   17  regions: [global]
   18  sectors: []
   19  entities: ["tool:php2shell", "product:php", "product:xerox-altalink", "product:xerox-ec81xx", "product:xerox-versalink", "product:xerox-workcentre", "product:fiery-digital-front-end", "product:xerox-worldwide-ticketing-tool"]
   20  techniques: [T1190]
   21  affected_products: ["Xerox AltaLink", "Xerox EC81xx", "Xerox VersaLink", "Xerox WorkCentre", "Fiery Digital Front End", "Xerox Worldwide Ticketing Tool"]
   22  cves:
   23    - id: CVE-2026-109618
   24      cvss: "9.2"
   25      epss: null
   26      type: memory-corruption
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [cisa-kev, patch-available, mitigation-only]
   30      affected: "Xerox AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.29800; EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.30100; AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056; WorkCentre 3655, EC7836 and EC7856; Fiery Digital Front End (bulletin XRX26-016 of 2026-11-06, with the 122.xxx build boundaries from bulletin XRX26-022 of 2026-12-10)"
   31      fixed: "AltaLink 82xx, 81xx and EC81xx release 123.xxx.006.29800 and VersaLink C/B415, C/B625 and C/B620 release 123.xxx.006.30100, each adding PHP 8.2.35; WorkCentre 3655, EC7836 and EC7856 (bulletin XRX26-017) and AltaLink C80xx and B80xx, EC8036 and EC8056 (bulletin XRX26-018): a system software patch that reduces exposure, no fix; Fiery patches by 2026-11-09 (FS500 to FS800, Pro included), 2026-11-16 (FS300 to FS400, Pro included) and 2026-11-23 (FS200, Pro included); Worldwide Ticketing Tool remediated by Xerox, no customer action (bulletin XRX26-016 of 2026-11-13); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800 (bulletin XRX26-022 of 2026-12-10)"
   32    - id: CVE-2026-109619
   33      cvss: "9.2"
   34      epss: null
   35      type: memory-corruption
   36      vector: zero-click
   37      auth: pre-auth
   38      status: [cisa-kev, patch-available, mitigation-only]
   39      affected: "Xerox AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.29800; EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.30100; AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056; WorkCentre 3655, EC7836 and EC7856; Fiery Digital Front End (bulletin XRX26-016 of 2026-11-06, with the 122.xxx build boundaries from bulletin XRX26-022 of 2026-12-10)"
   40      fixed: "AltaLink 82xx, 81xx and EC81xx release 123.xxx.006.29800 and VersaLink C/B415, C/B625 and C/B620 release 123.xxx.006.30100, each adding PHP 8.2.35; WorkCentre 3655, EC7836 and EC7856 (bulletin XRX26-017) and AltaLink C80xx and B80xx, EC8036 and EC8056 (bulletin XRX26-018): a system software patch that reduces exposure, no fix; Fiery patches by 2026-11-09 (FS500 to FS800, Pro included), 2026-11-16 (FS300 to FS400, Pro included) and 2026-11-23 (FS200, Pro included); Worldwide Ticketing Tool remediated by Xerox, no customer action (bulletin XRX26-016 of 2026-11-13); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800 (bulletin XRX26-022 of 2026-12-10)"
   41  sources:
        … 4 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 42-57
   58  closed_sources: []
   59  evidence:
   60    - quote: "Xerox is aware of the recently disclosed critical vulnerabilities in the PHP runtime"
   61      publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-06)"
   62      source_url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"
   63    - quote: "The vulnerable PHP component is used by a limited number of pages in the device’s Embedded Web Server."
   64      publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-06)"
   65      source_url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"
   66    - quote: "Disabling HTTP/HTTPS disables the Embedded Web Server, all authentication, authorization and accounting (AAA) solutions, and any features that rely on the Embedded Web Server"
   67      publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-06)"
   68      source_url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"
   69  verification: single-source
   70  sourcing_note: >
   71    Xerox's bulletins are the first-party source: XRX26-016 gives no CVSS score and no statement on exploitation of Xerox devices or on authentication, while XRX26-022 scores each flaw 9.2 on CVSS v4, calls them exploitable by an unauthenticated remote attacker and says exploitation is not detected on Xerox devices.
   72    CISA's catalogue listing concerns the PHP runtime, not these devices.
   73  confidence: high
   74  references:
   75    - 2026-10-21/php-critical-release-pre-announced-cve-2026-109618-109619
   76    - 2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release
   77    - 2026-10-23/netscaler-php2shell-management-gui-fixes-2026-10-27
   78    - 2026-10-25/qnap-synology-php2shell-qts-quts-hero-fixed-others-unfixed
   79    - 2026-10-27/php2shell-ot-products-netmodule-nrsw-no-fix-macmon-schneider
   80    - 2026-10-28/cisco-php2shell-expressway-urwb-duo-access-gateway-fixes
   81    - 2026-10-28/hpe-clearpass-php2shell-hotfixes-hpesbnw05171
   82    - 2026-10-29/check-point-php2shell-sk1000302-portal-and-vpn-gateways
   83    - 2026-10-29/f5-big-ip-php2shell-k000163821-critical-releases
   84    - 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap
   85    - 2026-10-31/php2shell-broadcom-sepm-carbon-black-app-control-casma
   86    - 2026-05-15/cve-2026-46300-linux-kernel-local-privilege-escalation-via-x
   87    - 2026-10-27/camping-care-tcs-camping-data-theft-php-flaw-whatsapp-fraud
   88  deep_dive: false
   89  deep_dive_category: null
   90  org_triage: null
   91  classification:
   92    reliability: A
   93    credibility: 2
   94  watchlist_hit: false
   95  actions:
   96    - "Install release 123.xxx.006.29800 on every Xerox AltaLink 82xx, 81xx and EC81xx and release 123.xxx.006.30100 on every VersaLink C/B415, C/B625 and C/B620 (or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx firmware); apply Xerox's exposure-reducing system software patch to WorkCentre 3655, EC7836 and EC7856 (XRX26-017) and to AltaLink C80xx and B80xx, EC8036 and EC8056 (XRX26-018), and keep the web interface of those models reachable only from trusted networks or management hosts until Xerox ships a fix."
   97  updates:
   98  … 2026-11-05T03:51:20Z update: Xerox's bulletin of 2026-11-03 adds two interim measures for AltaLink, EC81xx, VersaLink and WorkCentre devices, restricting the web interface to trusted networks or management hosts or disabling HTTP/HTTPS, and says the vulnerable PHP component serves a limited number of pages of the embedded web server; fix dates are unchanged.
  107  … 2026-11-08T13:57:15Z update: Xerox's bulletin of 2026-11-06 marks AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 as remediated by releases adding PHP 8.2.35, gives WorkCentre 3655, EC7836 and EC7856 and newly listed AltaLink C80xx and B80xx models an exposure-reducing patch, and keeps the Fiery dates of 9 to 23 November.
  116  … 2026-12-11T04:47:25Z update: Xerox bulletin XRX26-022 of 2026-12-10 releases SPAR 122.xxx.056.31800 for AltaLink and VersaLink printers that stay on the 122.xxx firmware, says release 123.xxx.006.29800 or later also carries the fix for CVE-2026-109618 and CVE-2026-109619, rates each flaw CVSS v4 9.2, states the flaws are exploitable by an unauthenticated remote attacker and reports no exploitation detected on Xerox devices. Xerox's revision of XRX26-016 dated 2026-11-13 marks the Worldwide Ticketing Tool remediated by Xerox, the review complete, and the WorkCentre and AltaLink C80xx and B80xx rows Mitigated rather than Affected.
  128    - at: "2026-12-13T15:08:04Z"
  129      run_id: 2026-12-13T1406Z-audit
  130      type: correction
  131      summary: >
  132        Xerox no longer publishes the 2026-10-28 and 2026-11-03 versions of bulletin XRX26-016, so the
  133        mitigation guidance now rests on the version of 2026-11-06, the dating of the mitigation section to
  134        2026-11-03 is no longer stated, and the bulletin's publication date is given as 2026-10-23.
  135      fields: [body, event_date, evidence, sources]
  136  migrated_from: null
  137  ---
  138  
  139  Xerox's security bulletin XRX26-016, published 2026-10-23, marks AltaLink 82xx and 81xx and EC81xx as remediated by release 123.xxx.006.29800 and VersaLink C/B415, C/B625 and C/B620 by release 123.xxx.006.30100, each of which adds PHP 8.2.35 with the fixes for the PHP flaws CVE-2026-109618 and CVE-2026-109619 ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). WorkCentre 3655, EC7836 and EC7856 and the newly listed AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056 stay affected, each with a system software patch that Xerox says reduces exposure (bulletins XRX26-017 and XRX26-018) ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). Fiery's target patch dates are by 2026-11-09 for FS800, FS700, FS600 and FS500, by 2026-11-16 for FS400, FS350 and FS300, and by 2026-11-23 for FS200, each including the Pro editions ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). For the affected AltaLink, EC81xx, VersaLink and WorkCentre devices Xerox says the vulnerable PHP component is used by a limited number of pages in the embedded web server and names two interim measures: restricting the web interface to trusted networks or management hosts, and disabling HTTP/HTTPS, which also disables the embedded web server and all authentication, authorization and accounting solutions, and cannot be re-enabled remotely ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). The bulletin gives no statement on exploitation of Xerox devices, while CISA added both PHP flaws to its Known Exploited Vulnerabilities catalog on 2026-10-26 and describes each as allowing unauthenticated remote code execution in PHP ([CISA KEV, 2026-10-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
  140  
  141  **Exposure:** the models above before their remediating release, the patched-but-unfixed models, and the Fiery controllers in FS200 to FS800 releases; on AltaLink, EC81xx, VersaLink and WorkCentre the affected component sits behind the embedded web server's HTTP/HTTPS interface, so that interface is the surface to restrict. Xerox lists as not impacted, among others, Lexmark printer firmware, VersaLink B400, B405, B600, B605, B610, B615, C400, C405, C500, C505, C600 and C605, C8000, C9000 and the C/B70xx and C/B71xx series, WorkCentre 3335, 3345 and 6515, and the Phaser and PrimeLink models it names ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).
  142  
  143  **Defender takeaway:** install the remediating releases on AltaLink 82xx and 81xx, EC81xx and VersaLink now, or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx firmware ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)); on WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx and B80xx models apply Xerox's exposure-reducing patch and keep the web interface restricted to trusted networks or management hosts until a fix ships, and, as Xerox names no interim measure for the Fiery controllers, treat network reachability as their lever until the Fiery patches land, which Xerox's revision of 2026-11-13 still lists as scheduled for 2026-11-09 to 2026-11-23 ([Xerox, 2026-11-13](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf)). Xerox warns not to disable HTTP/HTTPS on a device that runs an AAA solution or is managed remotely, because recovery requires manual action at each device ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).
  144  
  145  ## Update — 2026-11-05T03:51:20Z
  146  
  147  Xerox's bulletin XRX26-016 carries a mitigation section for AltaLink, EC81xx, VersaLink and WorkCentre devices ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). It says the vulnerable PHP component is used by a limited number of pages in the device's Embedded Web Server, and that until the fix is installed customers can restrict the web interface (HTTP/HTTPS) to trusted networks or management hosts, for example with a firewall or network segmentation, or disable HTTP/HTTPS where appropriate, which disables the Embedded Web Server, all authentication, authorization and accounting (AAA) solutions and the features that rely on it, cannot be re-enabled remotely, and is not for devices that run an AAA solution or are managed remotely ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). The section does not cover the Fiery Digital Front End or the Worldwide Ticketing Tool.
  148  
  149  ## Update — 2026-11-08T13:57:15Z
  150  
  151  Xerox updated bulletin XRX26-016 on 2026-11-06: AltaLink 82xx and 81xx and EC81xx (release 123.xxx.006.29800) and VersaLink C/B415, C/B625 and C/B620 (release 123.xxx.006.30100) are remediated by releases that add PHP 8.2.35 ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). WorkCentre 3655, EC7836 and EC7856 stay affected but now have a system software patch that Xerox says reduces exposure (bulletin XRX26-017), and the bulletin newly lists AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056 as affected, with the same kind of patch (bulletin XRX26-018) ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). The Fiery target dates are unchanged.
  152  
  153  ## Update — 2026-12-11T04:47:25Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 164 words, lines 153-156
  157  ## Correction — 2026-12-13T15:08:04Z
  158  
  159  Xerox no longer publishes the versions of bulletin XRX26-016 dated 2026-10-28 and 2026-11-03 that were cited earlier, so the date of the bulletin's mitigation section and the comparison between those versions can no longer be checked and are no longer stated. The mitigation guidance now rests on the version of 2026-11-06, which gives the bulletin's publication date as 2026-10-23 ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -12 +12 @@ updated_at: "2026-12-11T04:47:25Z"
event_date: [-"2026-10-28"-]{+"2026-10-23"+}
@@ -42,3 +42,3 @@ sources:
  - url: [-"https://securitydocs.business.xerox.com/wp-content/uploads/2026/10/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v4.pdf"-]{+"https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"+}
    publisher: "Xerox (Security Bulletin XRX26-016, version of [-2026-10-28)"-]{+2026-11-06)"+}
    date: [-"2026-10-28"-]{+"2026-11-06"+}
@@ -50,8 +49,0 @@ sources:
[-  - url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/10/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v5.pdf"-]
[-    publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-03)"-]
[-    date: "2026-11-03"-]
[-    role: primary-]
[-  - url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"-]
[-    publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-06)"-]
[-    date: "2026-11-06"-]
[-    role: primary-]
@@ -69,5 +61,2 @@ evidence:
    publisher: "Xerox (Security Bulletin XRX26-016, version of [-2026-10-28)"-]{+2026-11-06)"+}
    source_url: [-"https://securitydocs.business.xerox.com/wp-content/uploads/2026/10/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v4.pdf"-]
[-  - quote: "Fix being tested. Expected to post to web November 6, 2026."-]
[-    publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-10-28)"-]
[-    source_url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/10/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v4.pdf"-]{+"https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"+}
@@ -75,5 +64,5 @@ evidence:
    publisher: "Xerox (Security Bulletin XRX26-016, version of [-2026-11-03)"-]{+2026-11-06)"+}
    source_url: [-"https://securitydocs.business.xerox.com/wp-content/uploads/2026/10/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v5.pdf"-]{+"https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"+}
  - quote: "Disabling HTTP/HTTPS[-also-] disables the Embedded Web [-Server-]{+Server, all authentication, authorization and accounting (AAA) solutions,+} and any features that [-depend-]{+rely+} on [-it."-]{+the Embedded Web Server"+}
    publisher: "Xerox (Security Bulletin XRX26-016, version of [-2026-11-03)"-]{+2026-11-06)"+}
    source_url: [-"https://securitydocs.business.xerox.com/wp-content/uploads/2026/10/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v5.pdf"-]{+"https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf"+}
@@ -138,0 +128,8 @@ updates:
  {+- at: "2026-12-13T15:08:04Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Xerox no longer publishes the 2026-10-28 and 2026-11-03 versions of bulletin XRX26-016, so the+}
{+      mitigation guidance now rests on the version of 2026-11-06, the dating of the mitigation section to+}
{+      2026-11-03 is no longer stated, and the bulletin's publication date is given as 2026-10-23.+}
{+    fields: [body, event_date, evidence, sources]+}
@@ -150 +147 @@ Xerox's security bulletin XRX26-016, published 2026-10-23, marks AltaLink 82xx a
[-Xerox revised-]{+Xerox's+} bulletin XRX26-016 [-on 2026-11-03 and added-]{+carries+} a mitigation section for AltaLink, EC81xx, VersaLink and WorkCentre [-devices, which the version of 2026-10-28 did not carry-]{+devices+} ([Xerox, [-2026-11-03](https://securitydocs.business.xerox.com/wp-content/uploads/2026/10/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v5.pdf); [Xerox, 2026-10-28](https://securitydocs.business.xerox.com/wp-content/uploads/2026/10/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v4.pdf)).-]{+2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).+} It says the vulnerable PHP component is used by a limited number of pages in the device's [-embedded web server,-]{+Embedded Web Server,+} and that until the fix is installed customers can restrict … networks or management hosts, for example with a firewall or {+network+} segmentation, or disable HTTP/HTTPS [-if remote web administration is not required,-]{+where appropriate,+} which[-also-] disables the [-embedded web server-]{+Embedded Web Server, all authentication, authorization and accounting (AAA) solutions+} and the features that [-depend-]{+rely+} on [-it-]{+it, cannot be re-enabled remotely, and is not for devices that run an AAA solution or are managed remotely+} ([Xerox, [-2026-11-03](https://securitydocs.business.xerox.com/wp-content/uploads/2026/10/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v5.pdf)).-]{+2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).+} The section does not cover the Fiery Digital Front End or the Worldwide Ticketing [-Tool, and the affected table and the fix dates are unchanged.-]{+Tool.+}
@@ -154 +151 @@ Xerox revised bulletin XRX26-016 on 2026-11-03 and added a mitigation section fo
… with the same kind of patch (bulletin XRX26-018) ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).[-It now also warns that HTTP/HTTPS, once disabled, cannot be re-enabled remotely and should not be disabled on a device that runs an AAA solution or is managed remotely ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).-] The Fiery target dates are unchanged.
@@ -158,0 +156,4 @@ Xerox bulletin XRX26-022 of 2026-12-10 covers CVE-2026-109618 and CVE-2026-10961

{+## Correction — 2026-12-13T15:08:04Z+}

{+Xerox no longer publishes the versions of bulletin XRX26-016 dated 2026-10-28 and … (61 words, whole in the current state above) … of 2026-11-06, which gives the bulletin's publication date as 2026-10-23 ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).+}
