# review entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 4/6, evidence 4/4, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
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
   12  event_date: "2026-10-28"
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
        … 4 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 42-57
   58    - url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf"
   59      publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-13)"
   60      date: "2026-11-13"
   61      role: primary
   62    - url: "https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf"
   63      publisher: "Xerox (XRX26-022)"
   64      date: "2026-12-10"
   65      role: corroborating
   66  closed_sources: []
   67  evidence:
        … 4 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 68-79
   80  verification: single-source
   81  sourcing_note: >
   82    Xerox's bulletins are the first-party source: XRX26-016 gives no CVSS score and no statement on exploitation of Xerox devices or on authentication, while XRX26-022 scores each flaw 9.2 on CVSS v4, calls them exploitable by an unauthenticated remote attacker and says exploitation is not detected on Xerox devices.
   83    CISA's catalogue listing concerns the PHP runtime, not these devices.
   84  confidence: high
   85  references:
   86    - 2026-10-21/php-critical-release-pre-announced-cve-2026-109618-109619
   87    - 2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release
   88    - 2026-10-23/netscaler-php2shell-management-gui-fixes-2026-10-27
   89    - 2026-10-25/qnap-synology-php2shell-qts-quts-hero-fixed-others-unfixed
   90    - 2026-10-27/php2shell-ot-products-netmodule-nrsw-no-fix-macmon-schneider
   91    - 2026-10-28/cisco-php2shell-expressway-urwb-duo-access-gateway-fixes
   92    - 2026-10-28/hpe-clearpass-php2shell-hotfixes-hpesbnw05171
   93    - 2026-10-29/check-point-php2shell-sk1000302-portal-and-vpn-gateways
   94    - 2026-10-29/f5-big-ip-php2shell-k000163821-critical-releases
   95    - 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap
   96    - 2026-10-31/php2shell-broadcom-sepm-carbon-black-app-control-casma
   97    - 2026-05-15/cve-2026-46300-linux-kernel-local-privilege-escalation-via-x
   98    - 2026-10-27/camping-care-tcs-camping-data-theft-php-flaw-whatsapp-fraud
   99  deep_dive: false
  100  deep_dive_category: null
  101  org_triage: null
  102  classification:
  103    reliability: A
  104    credibility: 2
  105  watchlist_hit: false
  106  actions:
  107    - "Install release 123.xxx.006.29800 on every Xerox AltaLink 82xx, 81xx and EC81xx and release 123.xxx.006.30100 on every VersaLink C/B415, C/B625 and C/B620 (or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx firmware); apply Xerox's exposure-reducing system software patch to WorkCentre 3655, EC7836 and EC7856 (XRX26-017) and to AltaLink C80xx and B80xx, EC8036 and EC8056 (XRX26-018), and keep the web interface of those models reachable only from trusted networks or management hosts until Xerox ships a fix."
  108  updates:
  109  … 2026-11-05T03:51:20Z update: Xerox's bulletin of 2026-11-03 adds two interim measures for AltaLink, EC81xx, VersaLink and WorkCentre devices, restricting the web interface to trusted networks or management hosts or disabling HTTP/HTTPS, and says the vulnerable PHP component serves a limited number of pages of the embedded web server; fix dates are unchanged.
  118  … 2026-11-08T13:57:15Z update: Xerox's bulletin of 2026-11-06 marks AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 as remediated by releases adding PHP 8.2.35, gives WorkCentre 3655, EC7836 and EC7856 and newly listed AltaLink C80xx and B80xx models an exposure-reducing patch, and keeps the Fiery dates of 9 to 23 November.
  127    - at: "2026-12-11T04:47:25Z"
  128      run_id: 2026-12-11T0355Z-intel
  129      type: update
  130      summary: >
  131        Xerox bulletin XRX26-022 of 2026-12-10 releases SPAR 122.xxx.056.31800 for AltaLink and VersaLink
  132        printers that stay on the 122.xxx firmware, says release 123.xxx.006.29800 or later also carries the
  133        fix for CVE-2026-109618 and CVE-2026-109619, rates each flaw CVSS v4 9.2, states the flaws are
  134        exploitable by an unauthenticated remote attacker and reports no exploitation detected on Xerox
  135        devices. Xerox's revision of XRX26-016 dated 2026-11-13 marks the Worldwide Ticketing Tool
  136        remediated by Xerox, the review complete, and the WorkCentre and AltaLink C80xx and B80xx rows
  137        Mitigated rather than Affected.
  138      fields: [body, cves, sources, summary, sourcing_note, actions]
  139  migrated_from: null
  140  ---
  141  
  142  Xerox's security bulletin XRX26-016, published 2026-10-23, marks AltaLink 82xx and 81xx and EC81xx as remediated by release 123.xxx.006.29800 and VersaLink C/B415, C/B625 and C/B620 by release 123.xxx.006.30100, each of which adds PHP 8.2.35 with the fixes for the PHP flaws CVE-2026-109618 and CVE-2026-109619 ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). WorkCentre 3655, EC7836 and EC7856 and the newly listed AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056 stay affected, each with a system software patch that Xerox says reduces exposure (bulletins XRX26-017 and XRX26-018) ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). Fiery's target patch dates are by 2026-11-09 for FS800, FS700, FS600 and FS500, by 2026-11-16 for FS400, FS350 and FS300, and by 2026-11-23 for FS200, each including the Pro editions ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). For the affected AltaLink, EC81xx, VersaLink and WorkCentre devices Xerox says the vulnerable PHP component is used by a limited number of pages in the embedded web server and names two interim measures: restricting the web interface to trusted networks or management hosts, and disabling HTTP/HTTPS, which also disables the embedded web server and all authentication, authorization and accounting solutions, and cannot be re-enabled remotely ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). The bulletin gives no statement on exploitation of Xerox devices, while CISA added both PHP flaws to its Known Exploited Vulnerabilities catalog on 2026-10-26 and describes each as allowing unauthenticated remote code execution in PHP ([CISA KEV, 2026-10-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
  143  
  144  **Exposure:** the models above before their remediating release, the patched-but-unfixed models, and the Fiery controllers in FS200 to FS800 releases; on AltaLink, EC81xx, VersaLink and WorkCentre the affected component sits behind the embedded web server's HTTP/HTTPS interface, so that interface is the surface to restrict. Xerox lists as not impacted, among others, Lexmark printer firmware, VersaLink B400, B405, B600, B605, B610, B615, C400, C405, C500, C505, C600 and C605, C8000, C9000 and the C/B70xx and C/B71xx series, WorkCentre 3335, 3345 and 6515, and the Phaser and PrimeLink models it names ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).
  145  
  146  **Defender takeaway:** install the remediating releases on AltaLink 82xx and 81xx, EC81xx and VersaLink now, or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx firmware ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)); on WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx and B80xx models apply Xerox's exposure-reducing patch and keep the web interface restricted to trusted networks or management hosts until a fix ships, and, as Xerox names no interim measure for the Fiery controllers, treat network reachability as their lever until the Fiery patches land, which Xerox's revision of 2026-11-13 still lists as scheduled for 2026-11-09 to 2026-11-23 ([Xerox, 2026-11-13](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf)). Xerox warns not to disable HTTP/HTTPS on a device that runs an AAA solution or is managed remotely, because recovery requires manual action at each device ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).
  147  
  148  ## Update — 2026-11-05T03:51:20Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 128 words, lines 148-151
  152  ## Update — 2026-11-08T13:57:15Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 119 words, lines 152-155
  156  ## Update — 2026-12-11T04:47:25Z
  157  
  158  Xerox bulletin XRX26-022 of 2026-12-10 covers CVE-2026-109618 and CVE-2026-109619 in the Embedded Web Server of AltaLink and VersaLink multifunction printers running 122.xxx.xxx.xxx firmware ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)). It releases SPAR 122.xxx.056.31800 for customers who stay on the 122.xxx release, and says the new general release 123.xxx.006.29800 or later also contains the fix ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)). Xerox rates each flaw Critical at CVSS v4 9.2, says both can be exploited by an unauthenticated remote attacker, and says it is not aware of any malicious use of them against Xerox products and that exploitation is not detected on Xerox devices, while exploitation against internet-facing PHP web servers is publicly reported ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)). Earlier, Xerox's revision of XRX26-016 on 2026-11-13 marked the Worldwide Ticketing Tool remediated by Xerox, said its Product Security team had completed its review of Xerox products, relabelled the WorkCentre 3655, EC7836, EC7856 and AltaLink C80xx and B80xx rows from Affected to Mitigated, and kept the Fiery target dates of 2026-11-09 to 2026-11-23 ([Xerox, 2026-11-13](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf); [Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,5 +7,3 @@ summary: >
  Xerox's security bulletin [-XRX26-016, updated on 2026-11-06,-]{+XRX26-016+} marks AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 …
… that add PHP 8.2.35 against the PHP flaws CVE-2026-109618 and [-CVE-2026-109619.-]{+CVE-2026-109619, and XRX26-022 adds SPAR 122.xxx.056.31800 for AltaLink and VersaLink devices that stay on the 122.xxx firmware.+} WorkCentre 3655, EC7836 and
… C8030 to C8070, AltaLink B8045 to B8090, EC8036 and EC8056 [-stay affected with-]{+are mitigated, not fixed, by+} a system software patch that Xerox says reduces exposure; Fiery patches are due between 2026-11-09 and 2026-11-23 [-and-]{+as of Xerox's revision of 2026-11-13, which also marks+} the Worldwide Ticketing Tool [-fix is in-]
[-  development. The bulletin-]{+remediated by Xerox with no customer action. Bulletin XRX26-016+} gives no statement on exploitation of Xerox devices, {+while XRX26-022 says it is not detected on them,+} and CISA lists both PHP flaws as exploited.
@@ -13 +11 @@ discovered_at: "2026-11-02T04:24:00Z"
updated_at: [-"2026-11-08T13:57:15Z"-]{+"2026-12-11T04:47:25Z"+}
@@ -26 +24 @@ cves:
    cvss: [-null-]{+"9.2"+}
@@ -32,2 +30,2 @@ cves:
    affected: "Xerox AltaLink 82xx and 81xx {+on 122.xxx builds up to 122.xxx.036.21800+} and {+on 123.xxx builds before 123.xxx.006.29800;+} EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 {+on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds+} before[-release-] 123.xxx.006.30100; AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, … and EC8056; WorkCentre 3655, EC7836 and EC7856; Fiery Digital Front [-End; Worldwide Ticketing Tool-]{+End+} (bulletin XRX26-016 of [-2026-11-06)"-]{+2026-11-06, with the 122.xxx build boundaries from bulletin XRX26-022 of 2026-12-10)"+}
… Pro included) and 2026-11-23 (FS200, Pro included); Worldwide Ticketing Tool [-fix in development-]{+remediated by Xerox, no customer action (bulletin XRX26-016 of 2026-11-13); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800+} (bulletin {+XRX26-022+} of [-2026-11-06)"-]{+2026-12-10)"+}
@@ -35 +33 @@ cves:
    cvss: [-null-]{+"9.2"+}
@@ -41,2 +39,2 @@ cves:
    affected: "Xerox AltaLink 82xx and 81xx {+on 122.xxx builds up to 122.xxx.036.21800+} and {+on 123.xxx builds before 123.xxx.006.29800;+} EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 {+on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds+} before[-release-] 123.xxx.006.30100; AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, … and EC8056; WorkCentre 3655, EC7836 and EC7856; Fiery Digital Front [-End; Worldwide Ticketing Tool-]{+End+} (bulletin XRX26-016 of [-2026-11-06)"-]{+2026-11-06, with the 122.xxx build boundaries from bulletin XRX26-022 of 2026-12-10)"+}
… Pro included) and 2026-11-23 (FS200, Pro included); Worldwide Ticketing Tool [-fix in development-]{+remediated by Xerox, no customer action (bulletin XRX26-016 of 2026-11-13); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800+} (bulletin {+XRX26-022+} of [-2026-11-06)"-]{+2026-12-10)"+}
@@ -59,0 +58,8 @@ sources:
  {+- url: "https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf"+}
{+    publisher: "Xerox (Security Bulletin XRX26-016, version of 2026-11-13)"+}
{+    date: "2026-11-13"+}
{+    role: primary+}
{+  - url: "https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf"+}
{+    publisher: "Xerox (XRX26-022)"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -76,5 +82,2 @@ sourcing_note: >
  Xerox's [-own bulletin is-]{+bulletins are+} the first-party [-source for its products; it-]{+source: XRX26-016+} gives no CVSS [-score, names PHP 8.2.35 as the runtime in its remediating releases, says the vulnerable PHP component-]
[-  is used by a limited number of pages in the embedded web server of AltaLink, EC81xx, VersaLink-]{+score+} and[-WorkCentre devices, gives-] no statement on exploitation of Xerox [-devices,-]{+devices or on authentication, while XRX26-022 scores each flaw 9.2 on CVSS v4, calls them exploitable by an unauthenticated remote attacker+} and says [-its review of the remaining products-]{+exploitation+} is [-still underway. The listing of both flaws in-]{+not detected on Xerox devices.+}
  CISA's [-Known Exploited-]
[-  Vulnerabilities catalog comes from the catalog and-]{+catalogue listing+} concerns the PHP runtime, not these [-devices; the pre-authentication, remote nature recorded-]
[-  for the CVEs is CISA's description of the PHP flaws, since Xerox does not state an authentication requirement.-]{+devices.+}
@@ -104 +107 @@ actions:
… EC81xx and release 123.xxx.006.30100 on every VersaLink C/B415, C/B625 and [-C/B620;-]{+C/B620 (or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx firmware);+} apply Xerox's exposure-reducing system software patch to WorkCentre 3655, EC7836 …
@@ -123,0 +127,12 @@ updates:
  {+- at: "2026-12-11T04:47:25Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Xerox bulletin XRX26-022 of 2026-12-10 releases SPAR 122.xxx.056.31800 for AltaLink and VersaLink+}
{+      printers that stay on the 122.xxx firmware, says release 123.xxx.006.29800 or later also carries the+}
{+      fix for CVE-2026-109618 and CVE-2026-109619, rates each flaw CVSS v4 9.2, states the flaws are+}
{+      exploitable by an unauthenticated remote attacker and reports no exploitation detected on Xerox+}
{+      devices. Xerox's revision of XRX26-016 dated 2026-11-13 marks the Worldwide Ticketing Tool+}
{+      remediated by Xerox, the review complete, and the WorkCentre and AltaLink C80xx and B80xx rows+}
{+      Mitigated rather than Affected.+}
{+    fields: [body, cves, sources, summary, sourcing_note, actions]+}
@@ -127 +142 @@ migrated_from: null
Xerox's security bulletin XRX26-016, published [-2026-10-23 and updated on 2026-11-06,-]{+2026-10-23,+} marks AltaLink 82xx and 81xx and EC81xx as remediated by … FS300, and by 2026-11-23 for FS200, each including the Pro [-editions, and the Worldwide Ticketing Tool fix is in development-]{+editions+} ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). For the affected AltaLink, EC81xx, VersaLink and WorkCentre …
@@ -129 +144 @@ Xerox's security bulletin XRX26-016, published 2026-10-23 and updated on 2026-11
… 3345 and 6515, and the Phaser and PrimeLink models it [-names, and says its review of other products is still underway-]{+names+} ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).
@@ -131 +146 @@ Xerox's security bulletin XRX26-016, published 2026-10-23 and updated on 2026-11
… remediating releases on AltaLink 82xx and 81xx, EC81xx and VersaLink [-now;-]{+now, or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx firmware ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf));+} on WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx … and, as Xerox names no interim measure for the Fiery [-controllers or the Ticketing Tool,-]{+controllers,+} treat network reachability as their lever until the Fiery patches [-land between-]{+land, which Xerox's revision of 2026-11-13 still lists as scheduled for+} 2026-11-09 [-and-]{+to+} 2026-11-23 ([Xerox, [-2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).-]{+2026-11-13](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf)).+} Xerox warns not to disable HTTP/HTTPS on a device that …
@@ -139,0 +155,4 @@ Xerox updated bulletin XRX26-016 on 2026-11-06: AltaLink 82xx and 81xx and EC81x

{+## Update — 2026-12-11T04:47:25Z+}

{+Xerox bulletin XRX26-022 of 2026-12-10 covers CVE-2026-109618 and CVE-2026-109619 in the Embedded … (164 words, whole in the current state above) … the Fiery target dates of 2026-11-09 to 2026-11-23 ([Xerox, 2026-11-13](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf); [Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).+}
