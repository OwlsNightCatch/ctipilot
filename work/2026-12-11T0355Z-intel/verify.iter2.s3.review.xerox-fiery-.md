# review entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 4/4, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-109618 / CVE-2026-109619, Xerox AltaLink, EC81xx, VersaLink and WorkCentre printers and Fiery print controllers: AltaLink 82xx and 81xx, EC81xx and VersaLink remediated with PHP 8.2.35, exposure-reducing patches for WorkCentre and the AltaLink C80xx and B80xx models, Fiery patches due 2026-11-09 to 2026-11-23"
    5  headline: "PHP2Shell: Xerox fixes AltaLink 82xx/81xx, EC81xx and VersaLink; WorkCentre gets an interim patch, Fiery due 9-23 Nov"
    6  summary: >
    7    Xerox's security bulletin XRX26-016, updated on 2026-11-06, marks AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620
    8    as remediated by releases that add PHP 8.2.35 against the PHP flaws CVE-2026-109618 and CVE-2026-109619. WorkCentre 3655, EC7836 and
    9    EC7856 and the newly listed AltaLink C8030 to C8070, AltaLink B8045 to B8090, EC8036 and EC8056 stay affected with a system software patch
   10    that Xerox says reduces exposure; Fiery patches are due between 2026-11-09 and 2026-11-23 and the Worldwide Ticketing Tool fix is in
   11    development. Bulletin XRX26-016 gives no statement on exploitation of Xerox devices, while XRX26-022 says it is not detected on them, and CISA lists both PHP flaws as exploited.
   12  discovered_at: "2026-11-02T04:24:00Z"
   13  updated_at: "2026-12-11T04:47:25Z"
   14  event_date: "2026-10-28"
   15  run_id: 2026-11-02T0256Z-intel
   16  priority: notable
   17  immediate_action: null
   18  tags: [vulnerabilities, cisa-kev, patch-available]
   19  regions: [global]
   20  sectors: []
   21  entities: ["tool:php2shell", "product:php", "product:xerox-altalink", "product:xerox-ec81xx", "product:xerox-versalink", "product:xerox-workcentre", "product:fiery-digital-front-end", "product:xerox-worldwide-ticketing-tool"]
   22  techniques: [T1190]
   23  affected_products: ["Xerox AltaLink", "Xerox EC81xx", "Xerox VersaLink", "Xerox WorkCentre", "Fiery Digital Front End", "Xerox Worldwide Ticketing Tool"]
   24  cves:
   25    - id: CVE-2026-109618
   26      cvss: "9.2"
   27      epss: null
   28      type: memory-corruption
   29      vector: zero-click
   30      auth: pre-auth
   31      status: [cisa-kev, patch-available, mitigation-only]
   32      affected: "Xerox AltaLink 82xx and 81xx and EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 before release 123.xxx.006.30100; AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056; WorkCentre 3655, EC7836 and EC7856; Fiery Digital Front End; Worldwide Ticketing Tool (bulletin XRX26-016 of 2026-11-06)"
   33      fixed: "AltaLink 82xx, 81xx and EC81xx release 123.xxx.006.29800 and VersaLink C/B415, C/B625 and C/B620 release 123.xxx.006.30100, each adding PHP 8.2.35; WorkCentre 3655, EC7836 and EC7856 (bulletin XRX26-017) and AltaLink C80xx and B80xx, EC8036 and EC8056 (bulletin XRX26-018): a system software patch that reduces exposure, no fix; Fiery patches by 2026-11-09 (FS500 to FS800, Pro included), 2026-11-16 (FS300 to FS400, Pro included) and 2026-11-23 (FS200, Pro included); Worldwide Ticketing Tool fix in development (bulletin of 2026-11-06); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800 (bulletin XRX26-022 of 2026-12-10)"
   34    - id: CVE-2026-109619
   35      cvss: "9.2"
   36      epss: null
   37      type: memory-corruption
   38      vector: zero-click
   39      auth: pre-auth
   40      status: [cisa-kev, patch-available, mitigation-only]
   41      affected: "Xerox AltaLink 82xx and 81xx and EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 before release 123.xxx.006.30100; AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056; WorkCentre 3655, EC7836 and EC7856; Fiery Digital Front End; Worldwide Ticketing Tool (bulletin XRX26-016 of 2026-11-06)"
   42      fixed: "AltaLink 82xx, 81xx and EC81xx release 123.xxx.006.29800 and VersaLink C/B415, C/B625 and C/B620 release 123.xxx.006.30100, each adding PHP 8.2.35; WorkCentre 3655, EC7836 and EC7856 (bulletin XRX26-017) and AltaLink C80xx and B80xx, EC8036 and EC8056 (bulletin XRX26-018): a system software patch that reduces exposure, no fix; Fiery patches by 2026-11-09 (FS500 to FS800, Pro included), 2026-11-16 (FS300 to FS400, Pro included) and 2026-11-23 (FS200, Pro included); Worldwide Ticketing Tool fix in development (bulletin of 2026-11-06); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800 (bulletin XRX26-022 of 2026-12-10)"
   43  sources:
        … 4 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 44-59
   60    - url: "https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf"
   61      publisher: "Xerox (XRX26-022)"
   62      date: "2026-12-10"
   63      role: corroborating
   64  closed_sources: []
   65  evidence:
        … 4 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 66-77
   78  verification: single-source
   79  sourcing_note: >
   80    Xerox's bulletins are the first-party source: XRX26-016 gives no CVSS score and no statement on exploitation of Xerox devices, while XRX26-022 scores each flaw 9.2 on CVSS v4 and says exploitation is not detected on Xerox devices.
   81    CISA's catalogue listing concerns the PHP runtime, not these devices, and the pre-authentication, remote nature recorded for the CVEs is CISA's description of the PHP flaws, since Xerox does not state an authentication requirement.
   82  confidence: high
   83  references:
   84    - 2026-10-21/php-critical-release-pre-announced-cve-2026-109618-109619
   85    - 2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release
   86    - 2026-10-23/netscaler-php2shell-management-gui-fixes-2026-10-27
   87    - 2026-10-25/qnap-synology-php2shell-qts-quts-hero-fixed-others-unfixed
   88    - 2026-10-27/php2shell-ot-products-netmodule-nrsw-no-fix-macmon-schneider
   89    - 2026-10-28/cisco-php2shell-expressway-urwb-duo-access-gateway-fixes
   90    - 2026-10-28/hpe-clearpass-php2shell-hotfixes-hpesbnw05171
   91    - 2026-10-29/check-point-php2shell-sk1000302-portal-and-vpn-gateways
   92    - 2026-10-29/f5-big-ip-php2shell-k000163821-critical-releases
   93    - 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap
   94    - 2026-10-31/php2shell-broadcom-sepm-carbon-black-app-control-casma
   95    - 2026-05-15/cve-2026-46300-linux-kernel-local-privilege-escalation-via-x
   96    - 2026-10-27/camping-care-tcs-camping-data-theft-php-flaw-whatsapp-fraud
   97  deep_dive: false
   98  deep_dive_category: null
   99  org_triage: null
  100  classification:
  101    reliability: A
  102    credibility: 2
  103  watchlist_hit: false
  104  actions:
  105    - "Install release 123.xxx.006.29800 on every Xerox AltaLink 82xx, 81xx and EC81xx and release 123.xxx.006.30100 on every VersaLink C/B415, C/B625 and C/B620; apply Xerox's exposure-reducing system software patch to WorkCentre 3655, EC7836 and EC7856 (XRX26-017) and to AltaLink C80xx and B80xx, EC8036 and EC8056 (XRX26-018), and keep the web interface of those models reachable only from trusted networks or management hosts until Xerox ships a fix."
  106  updates:
  107  … 2026-11-05T03:51:20Z update: Xerox's bulletin of 2026-11-03 adds two interim measures for AltaLink, EC81xx, VersaLink and WorkCentre devices, restricting the web interface to trusted networks or management hosts or disabling HTTP/HTTPS, and says the vulnerable PHP component serves a limited number of pages of the embedded web server; fix dates are unchanged.
  116  … 2026-11-08T13:57:15Z update: Xerox's bulletin of 2026-11-06 marks AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 as remediated by releases adding PHP 8.2.35, gives WorkCentre 3655, EC7836 and EC7856 and newly listed AltaLink C80xx and B80xx models an exposure-reducing patch, and keeps the Fiery dates of 9 to 23 November.
  125    - at: "2026-12-11T04:47:25Z"
  126      run_id: 2026-12-11T0355Z-intel
  127      type: update
  128      summary: >
  129        Xerox bulletin XRX26-022 of 2026-12-10 releases SPAR 122.xxx.056.31800 for AltaLink and VersaLink
  130        printers that stay on the 122.xxx firmware, says release 123.xxx.006.29800 or later also carries the
  131        fix for CVE-2026-109618 and CVE-2026-109619, rates each flaw CVSS v4 9.2 and reports no exploitation
  132        detected on Xerox devices.
  133      fields: [body, cves, sources, summary, sourcing_note]
  134  migrated_from: null
  135  ---
  136  
  137  Xerox's security bulletin XRX26-016, published 2026-10-23 and updated on 2026-11-06, marks AltaLink 82xx and 81xx and EC81xx as remediated by release 123.xxx.006.29800 and VersaLink C/B415, C/B625 and C/B620 by release 123.xxx.006.30100, each of which adds PHP 8.2.35 with the fixes for the PHP flaws CVE-2026-109618 and CVE-2026-109619 ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). WorkCentre 3655, EC7836 and EC7856 and the newly listed AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056 stay affected, each with a system software patch that Xerox says reduces exposure (bulletins XRX26-017 and XRX26-018) ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). Fiery's target patch dates are by 2026-11-09 for FS800, FS700, FS600 and FS500, by 2026-11-16 for FS400, FS350 and FS300, and by 2026-11-23 for FS200, each including the Pro editions, and the Worldwide Ticketing Tool fix is in development ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). For the affected AltaLink, EC81xx, VersaLink and WorkCentre devices Xerox says the vulnerable PHP component is used by a limited number of pages in the embedded web server and names two interim measures: restricting the web interface to trusted networks or management hosts, and disabling HTTP/HTTPS, which also disables the embedded web server and all authentication, authorization and accounting solutions, and cannot be re-enabled remotely ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). The bulletin gives no statement on exploitation of Xerox devices, while CISA added both PHP flaws to its Known Exploited Vulnerabilities catalog on 2026-10-26 and describes each as allowing unauthenticated remote code execution in PHP ([CISA KEV, 2026-10-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
  138  
  139  **Exposure:** the models above before their remediating release, the patched-but-unfixed models, and the Fiery controllers in FS200 to FS800 releases; on AltaLink, EC81xx, VersaLink and WorkCentre the affected component sits behind the embedded web server's HTTP/HTTPS interface, so that interface is the surface to restrict. Xerox lists as not impacted, among others, Lexmark printer firmware, VersaLink B400, B405, B600, B605, B610, B615, C400, C405, C500, C505, C600 and C605, C8000, C9000 and the C/B70xx and C/B71xx series, WorkCentre 3335, 3345 and 6515, and the Phaser and PrimeLink models it names, and says its review of other products is still underway ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).
  140  
  141  **Defender takeaway:** install the remediating releases on AltaLink 82xx and 81xx, EC81xx and VersaLink now; on WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx and B80xx models apply Xerox's exposure-reducing patch and keep the web interface restricted to trusted networks or management hosts until a fix ships, and, as Xerox names no interim measure for the Fiery controllers or the Ticketing Tool, treat network reachability as their lever until the Fiery patches land between 2026-11-09 and 2026-11-23 ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). Xerox warns not to disable HTTP/HTTPS on a device that runs an AAA solution or is managed remotely, because recovery requires manual action at each device ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).
  142  
  143  ## Update — 2026-11-05T03:51:20Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 128 words, lines 143-146
  147  ## Update — 2026-11-08T13:57:15Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 119 words, lines 147-150
  151  ## Update — 2026-12-11T04:47:25Z
  152  
  153  Xerox bulletin XRX26-022 of 2026-12-10 covers CVE-2026-109618 and CVE-2026-109619 in the Embedded Web Server of AltaLink and VersaLink multifunction printers running 122.xxx.xxx.xxx firmware ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)). It releases SPAR 122.xxx.056.31800 for customers who stay on the 122.xxx release, and says the new general release 123.xxx.006.29800 or later also contains the fix ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)). Xerox rates each flaw Critical at CVSS v4 9.2 and says it is not aware of any malicious use of them against Xerox products and that exploitation is not detected on Xerox devices, while exploitation against internet-facing PHP web servers is publicly reported ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -11 +11 @@ summary: >
  development. [-The bulletin-]{+Bulletin XRX26-016+} gives no statement on exploitation of Xerox devices, {+while XRX26-022 says it is not detected on them,+} and CISA lists both PHP flaws as exploited.
@@ -13 +13 @@ discovered_at: "2026-11-02T04:24:00Z"
updated_at: [-"2026-11-08T13:57:15Z"-]{+"2026-12-11T04:47:25Z"+}
@@ -26 +26 @@ cves:
    cvss: [-null-]{+"9.2"+}
@@ -33 +33 @@ cves:
… Pro included); Worldwide Ticketing Tool fix in development (bulletin of [-2026-11-06)"-]{+2026-11-06); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800 (bulletin XRX26-022 of 2026-12-10)"+}
@@ -35 +35 @@ cves:
    cvss: [-null-]{+"9.2"+}
@@ -42 +42 @@ cves:
… Pro included); Worldwide Ticketing Tool fix in development (bulletin of [-2026-11-06)"-]{+2026-11-06); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800 (bulletin XRX26-022 of 2026-12-10)"+}
@@ -59,0 +60,4 @@ sources:
  {+- url: "https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf"+}
{+    publisher: "Xerox (XRX26-022)"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -76,5 +80,2 @@ sourcing_note: >
  Xerox's [-own bulletin is-]{+bulletins are+} the first-party [-source for its products; it-]{+source: XRX26-016+} gives no CVSS [-score, names PHP 8.2.35 as the runtime in its remediating releases, says the vulnerable PHP component-]
[-  is used by a limited number of pages in the embedded web server of AltaLink, EC81xx, VersaLink-]{+score+} and[-WorkCentre devices, gives-] no statement on exploitation of Xerox devices, {+while XRX26-022 scores each flaw 9.2 on CVSS v4+} and says [-its review of the remaining products-]{+exploitation+} is [-still underway. The listing of both flaws in-]{+not detected on Xerox devices.+}
  CISA's [-Known Exploited-]
[-  Vulnerabilities catalog comes from the catalog and-]{+catalogue listing+} concerns the PHP runtime, not these [-devices;-]{+devices, and+} the pre-authentication, remote nature recorded for the CVEs is CISA's …
@@ -123,0 +125,9 @@ updates:
  {+- at: "2026-12-11T04:47:25Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Xerox bulletin XRX26-022 of 2026-12-10 releases SPAR 122.xxx.056.31800 for AltaLink and VersaLink+}
{+      printers that stay on the 122.xxx firmware, says release 123.xxx.006.29800 or later also carries the+}
{+      fix for CVE-2026-109618 and CVE-2026-109619, rates each flaw CVSS v4 9.2 and reports no exploitation+}
{+      detected on Xerox devices.+}
{+    fields: [body, cves, sources, summary, sourcing_note]+}
@@ -139,0 +150,4 @@ Xerox updated bulletin XRX26-016 on 2026-11-06: AltaLink 82xx and 81xx and EC81x

{+## Update — 2026-12-11T04:47:25Z+}

{+Xerox bulletin XRX26-022 of 2026-12-10 covers CVE-2026-109618 and CVE-2026-109619 in the Embedded … (97 words, whole in the current state above) … while exploitation against internet-facing PHP web servers is publicly reported ([Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)).+}
