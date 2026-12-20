# review entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 6/8, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Trellix HX Console 10.0.5 and earlier: three unauthenticated flaws, among them SSRF command execution (CVE-2026-13403, CVSS 4.0 10.0), exploited as a zero-day"
    5  headline: "Trellix HX: vendor confirms an exploited zero-day against internet-facing appliances; check Security Content 999.108"
    6  summary: >
    7    Trellix says it remediated a zero-day in its HX appliances that could let an unauthenticated user gain control of an internet-facing appliance, after reports of exploitation from a small number of customers that its Threat Research confirmed on 2026-12-05. Its fixes cover CVE-2026-13403, an SSRF that executes commands (CVSS 4.0 10.0), and the authentication bypasses CVE-2026-107105 and CVE-2026-107101 (9.2 each). Trellix deployed automatic hotfixes from 2026-12-12 and asks customers to confirm Security Content 999.108 (999.208 for Managed Defense) or higher, and to disconnect HX-DMZ appliances and apply HX-DMZ Hotfix 1.
    8  discovered_at: "2026-12-16T04:36:30Z"
    9  updated_at: "2026-12-20T15:50:42Z"
   10  event_date: "2026-12-14"
   11  run_id: 2026-12-16T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, auth-bypass, actively-exploited, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:trellix-hx-console"]
   18  techniques: [T1190]
   19  affected_products: ["Trellix HX Console"]
   20  cves:
   21    - id: CVE-2026-13403
   22      cvss: "10.0"
   23      epss: null
   24      type: rce
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available]
   28      affected: "10.0.5 and all prior versions"
   29      fixed: "Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"
   30    - id: CVE-2026-107105
   31      cvss: "9.2"
   32      epss: null
   33      type: auth-bypass
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [exploited, patch-available]
   37      affected: "10.0.5 and all prior versions"
   38      fixed: "Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"
   39    - id: CVE-2026-107101
   40      cvss: "9.2"
   41      epss: null
   42      type: auth-bypass
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [exploited, patch-available]
   46      affected: "10.0.5 and all prior versions"
   47      fixed: "Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"
   48  sources:
   49    - url: "https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/"
   50      publisher: "Trellix (Security Update for Trellix HX Appliances)"
   51      date: "2026-12-14"
   52      role: primary
   53    - url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568"
   54      publisher: "NCSC-NL (NCSC-2026-0568)"
   55      date: "2026-12-15"
   56      role: corroborating
        … 6 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 57-80
   81  closed_sources: []
   82  evidence:
   83    - quote: "Trellix has released updates to HX appliances to remediate a zero-day vulnerability for which we had received reports of exploitation from a small number of HX customers."
   84      publisher: "Trellix"
   85      source_url: "https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/"
        … 1 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 86-89
   90  verification: multi-source
   91  sourcing_note: >
   92    Trellix confirms the exploitation of a zero-day but does not say which of the three CVEs it was, NCSC-NL's statement rests on unnamed reliable sources, and the CISA-ADP SSVC assessment on the CVE records read exploitation none as of 2026-12-15. Trellix's support article is behind a sign-in, and its public advisory gives the Security Content versions instead of build numbers.
   93  confidence: medium
   94  references: []
   95  deep_dive: false
   96  deep_dive_category: null
   97  org_triage: null
   98  classification:
   99    reliability: A
  100    credibility: 3
  101  watchlist_hit: false
  102  actions:
  103    - "Confirm every HX appliance runs the Security Content version Trellix lists for its release (999.108/999.208 or higher on 10.0.x and 5.3.3), disconnect HX-DMZ appliances and apply HX-DMZ Hotfix 1, and keep the controller and management port 3000 off the internet, because Trellix confirms a zero-day exploited against internet-facing appliances."
  104    - "Ask Trellix for its indicators of compromise and check every appliance that faced the internet with Trellix's check or an offline disk image, accepting a clean result only after a reboot, and rotate PKI keys and redeploy agents on any hit, because Trellix says on-box checks may not be reliable on a compromised appliance."
  105  updates:
  106    - at: "2026-12-20T15:50:42Z"
  107      run_id: 2026-12-20T1406Z-audit
  108      type: update
  109      summary: >
  110        Trellix's own advisory confirms a zero-day exploited against a small number of internet-facing HX
  111        appliances, deployed automatic hotfixes from 2026-12-12 and requires Security Content 999.108 or
  112        higher and HX-DMZ Hotfix 1, with hunting guidance for appliances that faced the internet.
  113      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, title, verification]
  114  migrated_from: null
  115  ---
  116  
  117  NCSC-NL's advisory NCSC-2026-0568 of 2026-12-15 reports that Trellix fixed multiple flaws in HX Console 10.0.5 and released a hotfix for that version; it says the flaws can be exploited without authentication and that, according to reliable sources, they were exploited (translated from Dutch) ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)). Trellix, as CNA, lists 10.0.5 and all prior versions as affected. CVE-2026-13403 is an unauthenticated server-side request forgery in an exposed PDF generation endpoint that executes arbitrary commands through a crafted query parameter (CVSS 4.0 10.0) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155649)). CVE-2026-107105 lets an unauthenticated remote attacker bypass authorization controls and upload arbitrary files to the security content update directory (9.2) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155651)). CVE-2026-107101 is an authentication bypass through host header injection that exposes protected information (9.2) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155652)). NCSC-NL names no actor, victim, date or technique ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)); Trellix has since confirmed the exploitation of a zero-day among them, while CISA's ADP assessment on the CVE records reads exploitation none as of 2026-12-15 ([CISA ADP, 2026-12-15](https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/13xxx/CVE-2026-13403.json); [CISA ADP, 2026-12-15](https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107105.json); [CISA ADP, 2026-12-15](https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107101.json)).
  118  
  119  **Exposure:** Trellix HX Console 10.0.5 and all prior versions; Trellix says exploitation needs network access to the controller's agent-facing web service, which is typically reachable when the appliance is exposed to the public internet ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)). NCSC-NL says internet reachability depends on network architecture and firewall rules, and that isolating the management interface and its endpoints on a separate management network limits external exposure ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)).
  120  
  121  **Detection:** web access logs on the console for requests to the PDF generation endpoint with unusual query parameters and for Host header values that do not match the console's own names; file creation in the security content update directory outside the vendor's update process; child processes or outbound connections from the console's web service. A hotfix does not remove files already written, so review that directory after patching; Trellix says on-box checks may not be reliable on a compromised appliance and that a clean result is only confirmed after a reboot ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).
  122  
  123  **Defender takeaway:** confirm the Security Content version Trellix lists for each appliance, HX-DMZ Hotfix 1 on HX-DMZ appliances, and shut the console off from networks that untrusted hosts reach ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)); treat an appliance that faced the internet before the update as a compromise suspect until Trellix's check says otherwise.
  124  
  125  ## Update — 2026-12-20T15:50:42Z
  126  
  127  Trellix's own advisory, first posted on 2026-12-14 and last updated on 2026-12-16, says it remediated a zero-day in its HX appliances after reports of exploitation from a small number of HX customers, and that the zero-day could let an unauthenticated user gain control of an internet-facing appliance; it does not say which of CVE-2026-13403, CVE-2026-107105 and CVE-2026-107101 was exploited ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)). Trellix Threat Research confirmed exploitation on 2026-12-05, Trellix released a fix on 2026-12-07, and from 2026-12-12 it deployed an automatic update (5.3.x HF2 / 10.0.x HF3) that also disables and uninstalls the HX Host Remediation Module; Security Content 999.108 and 999.208 followed on 2026-12-14, and HX-DMZ appliances need HX-DMZ Hotfix 1 and should be disconnected from the network immediately ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)). Trellix tells customers to request its indicators of compromise, to check with its own tool or offline disk images, and to rotate PKI keys and redeploy agents where indicators are found ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
… unauthenticated flaws, among them SSRF command execution (CVE-2026-13403, CVSS 4.0 [-10.0)"-]{+10.0), exploited as a zero-day"+}
headline: "Trellix [-HX Console: three unauthenticated flaws, NCSC-NL says exploited; hotfix for 10.0.5"-]{+HX: vendor confirms an exploited zero-day against internet-facing appliances; check Security Content 999.108"+}
@@ -7 +7 @@ summary: >
[-NCSC-NL's advisory of 2026-12-15 says-]  Trellix [-fixed multiple flaws-]{+says it remediated a zero-day+} in {+its+} HX [-Console 10.0.5 with a hotfix and that, according to reliable sources, they were exploited; Trellix's CNA records list 10.0.5 and all prior versions as affected and describe three-]{+appliances that could let an+} unauthenticated [-flaws:-]{+user gain control of an internet-facing appliance, after reports of exploitation from a small number of customers that its Threat Research confirmed on 2026-12-05. Its fixes cover CVE-2026-13403,+} an SSRF that executes commands (CVSS 4.0 10.0),[-an authorization bypass that uploads files to the security content update directory (9.2)-] and[-a host-header authentication bypass (9.2). CISA's SSVC assessment on-] the [-records reads exploitation none as of 2026-12-15.-]{+authentication bypasses CVE-2026-107105 and CVE-2026-107101 (9.2 each). Trellix deployed automatic hotfixes from 2026-12-12 and asks customers to confirm Security Content 999.108 (999.208 for Managed Defense) or higher, and to disconnect HX-DMZ appliances and apply HX-DMZ Hotfix 1.+}
@@ -9 +9 @@ discovered_at: "2026-12-16T04:36:30Z"
updated_at: [-null-]{+"2026-12-20T15:50:42Z"+}
@@ -29 +29 @@ cves:
    fixed: [-"hotfix for 10.0.5 (no build number in the cited advisory)"-]{+"Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"+}
@@ -38 +38 @@ cves:
    fixed: [-"hotfix for 10.0.5 (no build number in the cited advisory)"-]{+"Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"+}
@@ -47 +47 @@ cves:
    fixed: [-"hotfix for 10.0.5 (no build number in the cited advisory)"-]{+"Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"+}
@@ -48,0 +49,4 @@ sources:
  {+- url: "https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/"+}
{+    publisher: "Trellix (Security Update for Trellix HX Appliances)"+}
{+    date: "2026-12-14"+}
{+    role: primary+}
@@ -52 +56 @@ sources:
    role: [-primary-]{+corroborating+}
@@ -78,0 +83,3 @@ evidence:
  {+- quote: "Trellix has released updates to HX appliances to remediate a zero-day vulnerability for which we had received reports of exploitation from a small number of HX customers."+}
{+    publisher: "Trellix"+}
{+    source_url: "https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/"+}
@@ -83 +90 @@ evidence:
verification: [-single-source-national-cert-]{+multi-source+}
@@ -85 +92 @@ sourcing_note: >
  [-The-]{+Trellix confirms the+} exploitation [-claim is-]{+of a zero-day but does not say which of the three CVEs it was,+} NCSC-NL's [-alone, from-]{+statement rests on+} unnamed reliable sources, and the CISA-ADP SSVC assessment on the CVE records [-reads-]{+read+} exploitation none as of [-2026-12-15;-]{+2026-12-15.+} Trellix's[-own-] support article is behind a [-sign-in.-]{+sign-in, and its public advisory gives the Security Content versions instead of build numbers.+}
@@ -96,2 +103,11 @@ actions:
  - [-"Apply Trellix's hotfix for-]{+"Confirm every+} HX [-Console 10.0.5 now-]{+appliance runs the Security Content version Trellix lists for its release (999.108/999.208 or higher on 10.0.x and 5.3.3), disconnect HX-DMZ appliances+} and [-confirm-]{+apply HX-DMZ Hotfix 1, and keep+} the [-console's-]{+controller and+} management [-interface is reachable only from-]{+port 3000 off the internet, because Trellix confirms+} a [-separate management network; review-]{+zero-day exploited against internet-facing appliances."+}
{+  - "Ask Trellix for its indicators of compromise and check every appliance that faced+} the [-console's security content-]{+internet with Trellix's check or an offline disk image, accepting a clean result only after a reboot, and rotate PKI keys and redeploy agents on any hit, because Trellix says on-box checks may not be reliable on a compromised appliance."+}
{+updates:+}
{+  - at: "2026-12-20T15:50:42Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type:+} update
    [-directory-]{+summary: >+}
{+      Trellix's own advisory confirms a zero-day exploited against a small number of internet-facing HX+}
{+      appliances, deployed automatic hotfixes from 2026-12-12 and requires Security Content 999.108 or+}
{+      higher and HX-DMZ Hotfix 1, with hunting guidance+} for [-files-]{+appliances+} that [-no vendor update wrote."-]
[-updates: []-]{+faced the internet.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, title, verification]+}
@@ -101 +117,5 @@ migrated_from: null
… NCSC-NL names no actor, victim, date or technique ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)); {+Trellix has since confirmed+} the exploitation [-statement is single-source, and-]{+of a zero-day among them, while+} CISA's ADP assessment on the CVE records reads exploitation none …

{+**Exposure:** Trellix HX Console 10.0.5 and all prior versions; Trellix says exploitation … (66 words, whole in the current state above) … its endpoints on a separate management network limits external exposure ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)).+}

{+**Detection:** web access logs on the console for requests to the PDF … (93 words, whole in the current state above) … that a clean result is only confirmed after a reboot ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).+}
@@ -103 +123 @@ NCSC-NL's advisory NCSC-2026-0568 of 2026-12-15 reports that Trellix fixed multi
[-**Exposure:**-]{+**Defender takeaway:** confirm the Security Content version+} Trellix [-HX Console 10.0.5 and all prior versions. NCSC-NL says internet reachability depends-]{+lists for each appliance, HX-DMZ Hotfix 1+} on [-network architecture and firewall rules,-]{+HX-DMZ appliances,+} and {+shut the console off from networks+} that [-isolating-]{+untrusted hosts reach ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)); treat an appliance that faced+} the [-management interface and its endpoints on-]{+internet before the update as+} a [-separate management network limits external exposure ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)).-]{+compromise suspect until Trellix's check says otherwise.+}
@@ -105 +125 @@ NCSC-NL's advisory NCSC-2026-0568 of 2026-12-15 reports that Trellix fixed multi
[-**Detection:** web access logs on the console for requests to the PDF generation endpoint with unusual query parameters and for Host header values that do not match the console's own names; file creation in the security content update directory outside the vendor's update process; child processes or outbound connections from the console's web service. A hotfix does not remove files already written, so review that directory after patching.-]{+## Update — 2026-12-20T15:50:42Z+}
@@ -107 +127 @@ NCSC-NL's advisory NCSC-2026-0568 of 2026-12-15 reports that Trellix fixed multi
[-**Defender takeaway:** apply the hotfix now-]{+Trellix's own advisory, first posted on 2026-12-14 and last updated on 2026-12-16, says it remediated a zero-day in its HX appliances after reports of exploitation from a small number of HX customers,+} and [-shut-]{+that+} the [-console off-]{+zero-day could let an unauthenticated user gain control of an internet-facing appliance; it does not say which of CVE-2026-13403, CVE-2026-107105 and CVE-2026-107101 was exploited ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)). Trellix Threat Research confirmed exploitation on 2026-12-05, Trellix released a fix on 2026-12-07, and+} from [-networks-]{+2026-12-12 it deployed an automatic update (5.3.x HF2 / 10.0.x HF3)+} that [-untrusted hosts reach;-]{+also disables and uninstalls+} the [-advisory gives no fixed build number, so confirm-]{+HX Host Remediation Module; Security Content 999.108 and 999.208 followed on 2026-12-14, and HX-DMZ appliances need HX-DMZ Hotfix 1 and should be disconnected from+} the [-hotfix against Trellix's support article 000015975 ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)).-]{+network immediately ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)). Trellix tells customers to request its indicators of compromise, to check with its own tool or offline disk images, and to rotate PKI keys and redeploy agents where indicators are found ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).+}
