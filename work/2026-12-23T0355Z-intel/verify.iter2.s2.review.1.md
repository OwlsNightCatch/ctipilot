# review entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md against adcdeb6cef262eae102234c20298d2624c0c14fc for 2026-12-23T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 3/4, updates 4/5, sections 4/5 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-109618 / CVE-2026-109619, PHP2Shell in Xerox AltaLink, EC81xx, VersaLink and WorkCentre printers and Fiery print controllers"
    5  headline: "PHP2Shell: Xerox firmware and Fiery patches are out; some WorkCentre and AltaLink models are only mitigated"
    6  summary: >
    7    Xerox's bulletin XRX26-016, revised 2026-12-21, lists the PHP flaws CVE-2026-109618 and CVE-2026-109619 as fixed on AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 with release 123.PPP.006.34400, and says Fiery has released patches for its print controllers. WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx, B80xx, EC8036 and EC8056 are still only mitigated. The PHP flaws are exploited in the wild; Xerox reports no known exploits against its products.
    8  discovered_at: "2026-11-02T04:24:00Z"
    9  updated_at: "2026-12-23T04:28:25Z"
   10  event_date: "2026-10-23"
   11  run_id: 2026-11-02T0256Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, cisa-kev, patch-available]
   15  regions: [global]
   16  sectors: []
   17  entities: ["tool:php2shell", "product:php", "product:xerox-altalink", "product:xerox-ec81xx", "product:xerox-versalink", "product:xerox-workcentre", "product:fiery-digital-front-end", "product:xerox-worldwide-ticketing-tool"]
   18  techniques: [T1190]
   19  affected_products: ["Xerox AltaLink", "Xerox EC81xx", "Xerox VersaLink", "Xerox WorkCentre", "Fiery Digital Front End", "Xerox Worldwide Ticketing Tool"]
   20  cves:
   21    - id: CVE-2026-109618
   22      cvss: "9.2"
   23      epss: null
   24      type: memory-corruption
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, cisa-kev, patch-available, mitigation-only]
   28      affected: "Xerox AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.29800; EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.30100; AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056; WorkCentre 3655, EC7836 and EC7856; Fiery Digital Front End (bulletin XRX26-016 of 2026-11-06, with the 122.xxx build boundaries from bulletin XRX26-022 of 2026-12-10)"
   29      fixed: "AltaLink 82xx, 81xx and EC81xx and VersaLink C/B415, C/B625 and C/B620 release 123.PPP.006.34400 (bulletin XRX26-016 of 2026-12-21); WorkCentre 3655, EC7836 and EC7856 (bulletin XRX26-017) and AltaLink C80xx and B80xx, EC8036 and EC8056 (bulletin XRX26-018): a system software patch that reduces exposure, no fix; Fiery patches released for FS200 to FS800, Pro included (bulletin XRX26-016 of 2026-12-21); Worldwide Ticketing Tool remediated by Xerox, no customer action (bulletin XRX26-016 of 2026-11-13); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800 (bulletin XRX26-022 of 2026-12-10)"
   30    - id: CVE-2026-109619
   31      cvss: "9.2"
   32      epss: null
   33      type: memory-corruption
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [exploited, cisa-kev, patch-available, mitigation-only]
   37      affected: "Xerox AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.29800; EC81xx before release 123.xxx.006.29800; VersaLink C/B415, C/B625 and C/B620 on 122.xxx builds up to 122.xxx.036.21800 and on 123.xxx builds before 123.xxx.006.30100; AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056; WorkCentre 3655, EC7836 and EC7856; Fiery Digital Front End (bulletin XRX26-016 of 2026-11-06, with the 122.xxx build boundaries from bulletin XRX26-022 of 2026-12-10)"
   38      fixed: "AltaLink 82xx, 81xx and EC81xx and VersaLink C/B415, C/B625 and C/B620 release 123.PPP.006.34400 (bulletin XRX26-016 of 2026-12-21); WorkCentre 3655, EC7836 and EC7856 (bulletin XRX26-017) and AltaLink C80xx and B80xx, EC8036 and EC8056 (bulletin XRX26-018): a system software patch that reduces exposure, no fix; Fiery patches released for FS200 to FS800, Pro included (bulletin XRX26-016 of 2026-12-21); Worldwide Ticketing Tool remediated by Xerox, no customer action (bulletin XRX26-016 of 2026-11-13); AltaLink and VersaLink devices that stay on the 122.xxx firmware branch: SPAR 122.xxx.056.31800 (bulletin XRX26-022 of 2026-12-10)"
   39  sources:
        … 4 sources record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 40-55
   56    - url: "https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf"
   57      publisher: "Xerox (XRX26-016 version 8.0)"
   58      date: "2026-12-21"
   59      role: primary
   60  closed_sources: []
   61  evidence:
        … 3 evidence record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 62-70
   71    - quote: "There are no known exploits of these vulnerabilities against Xerox products and services."
   72      publisher: "Xerox"
   73      source_url: "https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf"
   74  verification: single-source
   75  sourcing_note: >
   76    Xerox's bulletins are the first-party source: XRX26-016 scores each flaw 9.2 on CVSS v4 and, as revised on 2026-12-21, reports no known exploits against Xerox products; the exploitation it and CISA's catalogue state concerns the PHP runtime.
   77  confidence: high
   78  references:
   79    - 2026-10-21/php-critical-release-pre-announced-cve-2026-109618-109619
   80    - 2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release
   81    - 2026-10-23/netscaler-php2shell-management-gui-fixes-2026-10-27
   82    - 2026-10-25/qnap-synology-php2shell-qts-quts-hero-fixed-others-unfixed
   83    - 2026-10-27/php2shell-ot-products-netmodule-nrsw-no-fix-macmon-schneider
   84    - 2026-10-28/cisco-php2shell-expressway-urwb-duo-access-gateway-fixes
   85    - 2026-10-28/hpe-clearpass-php2shell-hotfixes-hpesbnw05171
   86    - 2026-10-29/check-point-php2shell-sk1000302-portal-and-vpn-gateways
   87    - 2026-10-29/f5-big-ip-php2shell-k000163821-critical-releases
   88    - 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap
   89    - 2026-10-31/php2shell-broadcom-sepm-carbon-black-app-control-casma
   90    - 2026-05-15/cve-2026-46300-linux-kernel-local-privilege-escalation-via-x
   91    - 2026-10-27/camping-care-tcs-camping-data-theft-php-flaw-whatsapp-fraud
   92  deep_dive: false
   93  deep_dive_category: null
   94  org_triage: null
   95  classification:
   96    reliability: A
   97    credibility: 2
   98  watchlist_hit: false
   99  actions:
  100    - "Install release 123.PPP.006.34400 on every Xerox AltaLink 82xx, 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 (or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx firmware) and Fiery's released patch on every Fiery controller; apply Xerox's exposure-reducing patch to WorkCentre 3655, EC7836 and EC7856 (XRX26-017) and to AltaLink C80xx and B80xx, EC8036 and EC8056 (XRX26-018), and keep the web interface of those models reachable only from trusted networks."
  101  updates:
  102  … 2026-11-05T03:51:20Z update: Xerox's bulletin of 2026-11-03 adds two interim measures for AltaLink, EC81xx, VersaLink and WorkCentre devices, restricting the web interface to trusted networks or management hosts or disabling HTTP/HTTPS, and says the vulnerable PHP component serves a limited number of pages of the embedded web server; fix dates are unchanged.
  111  … 2026-11-08T13:57:15Z update: Xerox's bulletin of 2026-11-06 marks AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 as remediated by releases adding PHP 8.2.35, gives WorkCentre 3655, EC7836 and EC7856 and newly listed AltaLink C80xx and B80xx models an exposure-reducing patch, and keeps the Fiery dates of 9 to 23 November.
  120  … 2026-12-11T04:47:25Z update: Xerox bulletin XRX26-022 of 2026-12-10 releases SPAR 122.xxx.056.31800 for AltaLink and VersaLink printers that stay on the 122.xxx firmware, says release 123.xxx.006.29800 or later also carries the fix for CVE-2026-109618 and CVE-2026-109619, rates each flaw CVSS v4 9.2, states the flaws are exploitable by an unauthenticated remote attacker and reports no exploitation detected on Xerox devices. Xerox's revision of XRX26-016 dated 2026-11-13 marks the Worldwide Ticketing Tool remediated by Xerox, the review complete, and the WorkCentre and AltaLink C80xx and B80xx rows Mitigated rather than Affected.
  132  … 2026-12-13T15:08:04Z correction: Xerox no longer publishes the 2026-10-28 and 2026-11-03 versions of bulletin XRX26-016, so the mitigation guidance now rests on the version of 2026-11-06, the dating of the mitigation section to 2026-11-03 is no longer stated, and the bulletin's publication date is given as 2026-10-23.
  140    - at: "2026-12-23T04:28:25Z"
  141      run_id: 2026-12-23T0355Z-intel
  142      type: update
  143      summary: >
  144        Xerox revised its bulletin on 2026-12-21: Fiery patches are released and AltaLink 82xx and 81xx,
  145        EC81xx and VersaLink now point to release 123.PPP.006.34400, while WorkCentre 3655, EC7836, EC7856
  146        and the AltaLink C80xx, B80xx, EC8036 and EC8056 remain mitigated only; the PHP flaws are exploited
  147        in the wild, with no known exploits against Xerox products.
  148      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, title]
  149  migrated_from: null
  150  ---
  151  
  152  Xerox's security bulletin XRX26-016, published 2026-10-23 and revised on 2026-12-21, marks AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 as remediated and now names release 123.PPP.006.34400 for them, which on VersaLink adds PHP 8.2.35 with the fixes for the PHP flaws CVE-2026-109618 and CVE-2026-109619 ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). WorkCentre 3655, EC7836 and EC7856 and the AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056 are mitigated, each with a system software patch that Xerox says reduces exposure (bulletins XRX26-017 and XRX26-018) ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). Fiery has released patches for FS200 to FS800, Pro editions included, delivered through System Update and Web Update ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). For those mitigated-only devices Xerox says the vulnerable PHP component is used by a limited number of pages in the embedded web server and names two interim measures: restricting the web interface to trusted networks or management hosts, and disabling HTTP/HTTPS, which also disables the embedded web server and all authentication, authorization and accounting solutions, and cannot be re-enabled remotely ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). The bulletin reports no known exploits against Xerox products ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)), while CISA added both PHP flaws to its Known Exploited Vulnerabilities catalog on 2026-10-26 and describes each as allowing unauthenticated remote code execution in PHP ([CISA KEV, 2026-10-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
  153  
  154  **Exposure:** the models above before their remediating release, the patched-but-unfixed models, and the Fiery controllers in FS200 to FS800 releases; on AltaLink, EC81xx, VersaLink and WorkCentre the affected component sits behind the embedded web server's HTTP/HTTPS interface, so that interface is the surface to restrict. Xerox lists as not impacted, among others, Lexmark printer firmware, VersaLink B400, B405, B600, B605, B610, B615, C400, C405, C500, C505, C600 and C605, C8000, C9000 and the C/B70xx and C/B71xx series, WorkCentre 3335, 3345 and 6515, and the Phaser and PrimeLink models it names ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).
  155  
  156  **Defender takeaway:** install release 123.PPP.006.34400 on AltaLink 82xx and 81xx, EC81xx and VersaLink now, or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx firmware ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf); [Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)), and Fiery's released patches on Fiery controllers; on WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx and B80xx, EC8036 and EC8056 models apply Xerox's exposure-reducing patch and keep the web interface restricted to trusted networks or management hosts until a fix ships. Xerox warns not to disable HTTP/HTTPS on a device that runs an AAA solution or is managed remotely, because recovery requires manual action at each device ([Xerox, 2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).
  157  
  158  ## Update — 2026-11-05T03:51:20Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 124 words, lines 158-161
  162  ## Update — 2026-11-08T13:57:15Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 88 words, lines 162-165
  166  ## Update — 2026-12-11T04:47:25Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 164 words, lines 166-169
  170  ## Correction — 2026-12-13T15:08:04Z   … unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, 61 words, lines 170-173
  174  ## Update — 2026-12-23T04:28:25Z
  175  
  176  Xerox revised bulletin XRX26-016 on 2026-12-21: it now marks the Fiery Digital Front End patches as released for FS200 to FS800, Pro editions included, and names release 123.PPP.006.34400 as the remediating release for AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx, B80xx, EC8036 and EC8056 remain mitigated only, the PHP flaws are exploited in the wild and were added to CISA's Known Exploited Vulnerabilities catalogue on 2026-10-26, and the bulletin reports no known exploits of them against Xerox products and services ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain adcdeb6cef262eae102234c20298d2624c0c14fc: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2026-109618 / CVE-2026-109619, {+PHP2Shell in+} Xerox AltaLink, EC81xx, VersaLink and WorkCentre printers and Fiery print [-controllers: AltaLink 82xx and 81xx, EC81xx and VersaLink remediated with PHP 8.2.35, exposure-reducing patches for WorkCentre and the AltaLink C80xx and B80xx models, Fiery patches due 2026-11-09 to 2026-11-23"-]{+controllers"+}
headline: "PHP2Shell: Xerox [-fixes AltaLink 82xx/81xx, EC81xx-]{+firmware+} and[-VersaLink; WorkCentre gets an interim patch,-] Fiery [-due 9-23 Nov"-]{+patches are out; some WorkCentre and AltaLink models are only mitigated"+}
@@ -7,3 +7 @@ summary: >
  Xerox's[-security-] bulletin [-XRX26-016 marks-]{+XRX26-016, revised 2026-12-21, lists the PHP flaws CVE-2026-109618 and CVE-2026-109619 as fixed on+} AltaLink 82xx and 81xx, EC81xx and VersaLink C/B415, C/B625 and C/B620 [-as remediated by releases that add PHP 8.2.35 against the PHP flaws CVE-2026-109618 and CVE-2026-109619,-]{+with release 123.PPP.006.34400,+} and [-XRX26-022 adds SPAR 122.xxx.056.31800-]{+says Fiery has released patches+} for [-AltaLink and VersaLink devices that stay on the 122.xxx firmware.-]{+its print controllers.+} WorkCentre 3655, EC7836 and EC7856 and the[-newly listed AltaLink C8030 to C8070,-] AltaLink [-B8045 to B8090,-]{+C80xx, B80xx,+} EC8036 and EC8056 are [-mitigated, not fixed, by a system software patch that Xerox says reduces exposure; Fiery patches-]{+still only mitigated. The PHP flaws+} are [-due between 2026-11-09 and 2026-11-23 as of Xerox's revision of 2026-11-13, which also marks-]{+exploited in+} the [-Worldwide Ticketing Tool remediated by-]{+wild;+} Xerox [-with-]{+reports+} no [-customer action. Bulletin XRX26-016 gives no statement on exploitation of Xerox devices, while XRX26-022 says it is not detected on them, and CISA lists both PHP flaws as exploited.-]{+known exploits against its products.+}
@@ -11 +9 @@ discovered_at: "2026-11-02T04:24:00Z"
updated_at: [-"2026-12-11T04:47:25Z"-]{+"2026-12-23T04:28:25Z"+}
@@ -29 +27 @@ cves:
    status: [-[cisa-kev,-]{+[exploited, cisa-kev,+} patch-available, mitigation-only]
@@ -31 +29 @@ cves:
    fixed: "AltaLink 82xx, 81xx and EC81xx[-release 123.xxx.006.29800-] and VersaLink C/B415, C/B625 and C/B620 release [-123.xxx.006.30100, each adding PHP 8.2.35;-]{+123.PPP.006.34400 (bulletin XRX26-016 of 2026-12-21);+} WorkCentre 3655, EC7836 and EC7856 (bulletin XRX26-017) and AltaLink C80xx … system software patch that reduces exposure, no fix; Fiery patches [-by 2026-11-09 (FS500-]{+released for FS200+} to FS800, Pro [-included), 2026-11-16 (FS300 to FS400, Pro included) and 2026-11-23 (FS200, Pro included);-]{+included (bulletin XRX26-016 of 2026-12-21);+} Worldwide Ticketing Tool remediated by Xerox, no customer action (bulletin …
@@ -38 +36 @@ cves:
    status: [-[cisa-kev,-]{+[exploited, cisa-kev,+} patch-available, mitigation-only]
@@ -40 +38 @@ cves:
    fixed: "AltaLink 82xx, 81xx and EC81xx[-release 123.xxx.006.29800-] and VersaLink C/B415, C/B625 and C/B620 release [-123.xxx.006.30100, each adding PHP 8.2.35;-]{+123.PPP.006.34400 (bulletin XRX26-016 of 2026-12-21);+} WorkCentre 3655, EC7836 and EC7856 (bulletin XRX26-017) and AltaLink C80xx … system software patch that reduces exposure, no fix; Fiery patches [-by 2026-11-09 (FS500-]{+released for FS200+} to FS800, Pro [-included), 2026-11-16 (FS300 to FS400, Pro included) and 2026-11-23 (FS200, Pro included);-]{+included (bulletin XRX26-016 of 2026-12-21);+} Worldwide Ticketing Tool remediated by Xerox, no customer action (bulletin …
@@ -57,0 +56,4 @@ sources:
  {+- url: "https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf"+}
{+    publisher: "Xerox (XRX26-016 version 8.0)"+}
{+    date: "2026-12-21"+}
{+    role: primary+}
@@ -68,0 +71,3 @@ evidence:
  {+- quote: "There are no known exploits of these vulnerabilities against Xerox products and services."+}
{+    publisher: "Xerox"+}
{+    source_url: "https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf"+}
@@ -71,2 +76 @@ sourcing_note: >
  Xerox's bulletins are the first-party source: XRX26-016[-gives no CVSS score and no statement on exploitation of Xerox devices or on authentication, while XRX26-022-] scores each flaw 9.2 on CVSS [-v4, calls them exploitable by an unauthenticated remote attacker and says exploitation is not detected-]{+v4 and, as revised+} on {+2026-12-21, reports no known exploits against+} Xerox [-devices.-]{+products; the exploitation it and+} CISA's catalogue [-listing-]{+state+} concerns the PHP [-runtime, not these devices.-]{+runtime.+}
@@ -96 +100 @@ actions:
  - "Install release [-123.xxx.006.29800-]{+123.PPP.006.34400+} on every Xerox AltaLink 82xx, [-81xx and-]{+81xx,+} EC81xx and[-release 123.xxx.006.30100 on every-] VersaLink C/B415, C/B625 and C/B620 (or SPAR 122.xxx.056.31800 on AltaLink and VersaLink devices that stay on the 122.xxx [-firmware);-]{+firmware) and Fiery's released patch on every Fiery controller;+} apply Xerox's exposure-reducing[-system software-] patch to WorkCentre 3655, EC7836 and EC7856 (XRX26-017) and to … the web interface of those models reachable only from trusted [-networks or management hosts until Xerox ships a fix."-]{+networks."+}
@@ -135,0 +140,9 @@ updates:
  {+- at: "2026-12-23T04:28:25Z"+}
{+    run_id: 2026-12-23T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Xerox revised its bulletin on 2026-12-21: Fiery patches are released and AltaLink 82xx and 81xx,+}
{+      EC81xx and VersaLink now point to release 123.PPP.006.34400, while WorkCentre 3655, EC7836, EC7856+}
{+      and the AltaLink C80xx, B80xx, EC8036 and EC8056 remain mitigated only; the PHP flaws are exploited+}
{+      in the wild, with no known exploits against Xerox products.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, title]+}
@@ -139 +152 @@ migrated_from: null
Xerox's security bulletin XRX26-016, published [-2026-10-23,-]{+2026-10-23 and revised on 2026-12-21,+} marks AltaLink 82xx and [-81xx and-]{+81xx,+} EC81xx[-as remediated by release 123.xxx.006.29800-] and VersaLink C/B415, C/B625 and C/B620 [-by-]{+as remediated and now names+} release [-123.xxx.006.30100, each of-]{+123.PPP.006.34400 for them,+} which {+on VersaLink+} adds PHP 8.2.35 with the fixes for the PHP flaws CVE-2026-109618 and CVE-2026-109619 ([Xerox, [-2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).-]{+2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)).+} WorkCentre 3655, EC7836 and EC7856 and the[-newly listed-] AltaLink C8030/C8035, C8045/C8055 and C8070, AltaLink B8045/B8055 and B8065/B8075/B8090, EC8036 and EC8056 [-stay affected,-]{+are mitigated,+} each with a system software patch that Xerox says reduces exposure (bulletins XRX26-017 and XRX26-018) ([Xerox, [-2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)). Fiery's target patch dates are by 2026-11-09-]{+2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)). Fiery has released patches+} for {+FS200 to+} FS800,[-FS700, FS600 and FS500, by 2026-11-16 for FS400, FS350 and FS300, and by 2026-11-23 for FS200, each including the-] Pro editions {+included, delivered through System Update and Web Update+} ([Xerox, [-2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).-]{+2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)).+} For [-the affected AltaLink, EC81xx, VersaLink and WorkCentre-]{+those mitigated-only+} devices Xerox says the vulnerable PHP component is used by … authorization and accounting solutions, and cannot be re-enabled remotely ([Xerox, [-2026-11-06](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v6.pdf)).-]{+2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)).+} The bulletin [-gives-]{+reports+} no [-statement on exploitation of-]{+known exploits against+} Xerox [-devices,-]{+products ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)),+} while CISA added both PHP flaws to its Known Exploited …
@@ -143 +156 @@ Xerox's security bulletin XRX26-016, published 2026-10-23, marks AltaLink 82xx a
**Defender takeaway:** install [-the remediating releases-]{+release 123.PPP.006.34400+} on AltaLink 82xx and 81xx, EC81xx and VersaLink now, or … and VersaLink devices that stay on the 122.xxx firmware ([Xerox, [-2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf));-]{+2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf); [Xerox, 2026-12-10](https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf)), and Fiery's released patches on Fiery controllers;+} on WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx and [-B80xx-]{+B80xx, EC8036 and EC8056+} models apply Xerox's exposure-reducing patch and keep the web interface restricted to trusted networks or management hosts until a fix [-ships, and, as Xerox names no interim measure for the Fiery controllers, treat network reachability as their lever until the Fiery patches land, which Xerox's revision of 2026-11-13 still lists as scheduled for 2026-11-09 to 2026-11-23 ([Xerox, 2026-11-13](https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf)).-]{+ships.+} Xerox warns not to disable HTTP/HTTPS on a device that …
@@ -159,0 +173,4 @@ Xerox no longer publishes the versions of bulletin XRX26-016 dated 2026-10-28 an

{+## Update — 2026-12-23T04:28:25Z+}

{+Xerox revised bulletin XRX26-016 on 2026-12-21: it now marks the Fiery Digital … (97 words, whole in the current state above) … no known exploits of them against Xerox products and services ([Xerox, 2026-12-21](https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf)).+}
