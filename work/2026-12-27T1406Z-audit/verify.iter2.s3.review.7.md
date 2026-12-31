# review entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 6/6, evidence 5/5, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: >
    5    Trellix HX Console 10.0.5 and earlier: three unauthenticated flaws (CVE-2026-13403, CVSS 4.0
    6    10.0); CISA lists all three as exploited
    7  headline: >
    8    Trellix confirms exploited HX zero-day that could hand over internet-facing appliances; check
    9    Security Content 999.108
   10  summary: >
   11    Trellix says it remediated a zero-day in its HX appliances that could let an unauthenticated user
   12    gain control of an internet-facing appliance, after reports of exploitation from a small number of
   13    customers that its Threat Research confirmed on 2026-12-05. Its fixes cover CVE-2026-13403, an
   14    SSRF that executes commands (CVSS 4.0 10.0), the authorization bypass CVE-2026-107105, which
   15    uploads files to the security content update directory, and the host-header authentication bypass
   16    CVE-2026-107101 (9.2 each). Trellix deployed automatic hotfixes from 2026-12-12; customers confirm
   17    Security Content 999.108 (999.208 for Managed Defense) or higher, disconnect HX-DMZ appliances and
   18    apply HX-DMZ Hotfix 1.
   19  discovered_at: "2026-12-16T04:36:30Z"
   20  updated_at: "2026-12-31T04:51:01Z"
   21  event_date: "2026-12-14"
   22  run_id: 2026-12-16T0355Z-intel
   23  priority: high
   24  immediate_action: null
   25  tags: [vulnerabilities, rce, pre-auth, auth-bypass, actively-exploited, patch-available]
   26  regions: [global]
   27  sectors: [technology]
   28  entities: ["product:trellix-hx-console"]
   29  techniques: [T1190]
   30  affected_products: ["Trellix HX Console"]
   31  cves:
   32    - id: CVE-2026-13403
   33      cvss: "10.0"
   34      epss: null
   35      type: rce
   36      vector: zero-click
   37      auth: pre-auth
   38      status: [exploited, patch-available, cisa-kev]
   39      affected: "10.0.5 and all prior versions"
   40      fixed: "Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"
   41    - id: CVE-2026-107105
   42      cvss: "9.2"
   43      epss: null
   44      type: auth-bypass
   45      vector: zero-click
   46      auth: pre-auth
   47      status: [exploited, patch-available, cisa-kev]
   48      affected: "10.0.5 and all prior versions"
   49      fixed: "Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"
   50    - id: CVE-2026-107101
   51      cvss: "9.2"
   52      epss: null
   53      type: auth-bypass
   54      vector: zero-click
   55      auth: pre-auth
   56      status: [exploited, patch-available, cisa-kev]
   57      affected: "10.0.5 and all prior versions"
   58      fixed: "Security Content 999.108/999.208 or higher (999.109/999.209 on HX 5.3.0 to 5.3.2); HX-DMZ Hotfix 1 with 999.110/999.210"
   59  sources:
        … 6 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 60-83
   84  closed_sources: []
   85  evidence:
        … 5 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 86-101
  102  verification: multi-source
  103  sourcing_note: >
  104    Trellix confirms the exploitation of a zero-day but does not say which of the three CVEs it was, NCSC-NL's statement rests on unnamed reliable sources, and CISA's exploited-vulnerability catalogue lists all three since 2026-12-30. Trellix's support article is behind a sign-in, and its public advisory gives the Security Content versions instead of build numbers.
  105  confidence: medium
  106  references: []
  107  deep_dive: false
  108  deep_dive_category: null
  109  org_triage: null
  110  classification:
  111    reliability: A
  112    credibility: 1
  113  watchlist_hit: false
  114  actions:
  115    - "Confirm every HX appliance runs the Security Content version Trellix lists for its release (999.108/999.208 or higher on HX Primary 10.0.x and 5.3.3), disconnect HX-DMZ appliances and apply HX-DMZ Hotfix 1, and limit direct internet access to the controller and restrict management port 3000, as Trellix advises, because Trellix confirms reports of an exploited zero-day that could let an unauthenticated user take control of an internet-facing appliance."
  116    - "Ask Trellix for its indicators of compromise and check every appliance that faced the internet with Trellix's check or an offline disk image, accepting a clean result only after a reboot, and rotate PKI keys and redeploy agents on any hit, because Trellix says on-box checks may not be reliable on a compromised appliance."
  117  updates:
  118  … 2026-12-20T15:50:42Z update: Trellix's own advisory reports exploitation of a zero-day from a small number of HX customers, says the zero-day could let an unauthenticated user gain control of an internet-facing appliance, deployed automatic hotfixes from 2026-12-12 and requires Security Content 999.108 or higher and HX-DMZ Hotfix 1, and tells customers how to check for compromise.
  127  … 2026-12-31T04:51:01Z update: CISA added CVE-2026-107101, CVE-2026-107105 and CVE-2026-13403 to its Known Exploited Vulnerabilities catalogue on 2026-12-30, so all three are listed as exploited.
  134    - at: "2026-12-31T07:44:21Z"
  135      run_id: 2026-12-27T1406Z-audit
  136      type: correction
  137      summary: >
  138        Trellix does not ask customers to cut the console off from every untrusted network.
  139      fields: [body]
  140  migrated_from: null
  141  ---
  142  
  143  NCSC-NL's advisory NCSC-2026-0568 of 2026-12-15 reports that Trellix fixed multiple flaws in HX Console 10.0.5 and released a hotfix for that version; it says the flaws can be exploited without authentication and that, according to reliable sources, they were exploited (translated from Dutch) ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)). Trellix, as CNA, lists 10.0.5 and all prior versions as affected. CVE-2026-13403 is an unauthenticated server-side request forgery in an exposed PDF generation endpoint that executes arbitrary commands through a crafted query parameter (CVSS 4.0 10.0) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155649)). CVE-2026-107105 lets an unauthenticated remote attacker bypass authorization controls and upload arbitrary files to the security content update directory (9.2) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155651)). CVE-2026-107101 is an authentication bypass through host header injection that exposes protected information (9.2) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155652)). NCSC-NL names no actor, victim, date or technique ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)); Trellix has since confirmed the exploitation of a zero-day without naming its CVE ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)), and CISA added all three CVEs to its Known Exploited Vulnerabilities catalogue on 2026-12-30 ([CISA KEV, 2026-12-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
  144  
  145  **Exposure:** Trellix HX Console 10.0.5 and all prior versions; Trellix says exploitation needs network access to the controller's agent-facing web service, which is typically reachable when the appliance is exposed to the public internet ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)). NCSC-NL says internet reachability depends on network architecture and firewall rules, and that isolating the management interface and its endpoints on a separate management network limits external exposure ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)).
  146  
  147  **Detection:** web access logs on the console for requests to the PDF generation endpoint with unusual query parameters and for Host header values that do not match the console's own names; file creation in the security content update directory outside the vendor's update process; child processes or outbound connections from the console's web service. Review that directory after patching: Trellix says its additional security measures are designed to detect and remove malicious code and artifacts, but also that on-box checks may not be reliable on a compromised appliance and that a clean result is only confirmed after a reboot ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).
  148  
  149  **Defender takeaway:** confirm the Security Content version Trellix lists for each appliance, HX-DMZ Hotfix 1 on HX-DMZ appliances, and limit direct internet access to the controller ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)); treat an appliance that faced the internet before the update as a compromise suspect until Trellix's check says otherwise.
  150  
  151  ## Update — 2026-12-20T15:50:42Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 148 words, lines 151-154
  155  ## Update — 2026-12-31T04:51:01Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 22 words, lines 155-158
  159  ## Correction — 2026-12-31T07:44:21Z
  160  
  161  Trellix does not ask customers to cut the console off from every untrusted network. It asks them to limit direct internet access to the controller, and to take DMZ appliances and agent addresses off the internet or put an inspecting proxy in front of them ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -133,0 +134,6 @@ updates:
  {+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Trellix does not ask customers to cut the console off from every untrusted network.+}
{+    fields: [body]+}
@@ -143 +149 @@ NCSC-NL's advisory NCSC-2026-0568 of 2026-12-15 reports that Trellix fixed multi
… for each appliance, HX-DMZ Hotfix 1 on HX-DMZ appliances, and [-shut-]{+limit direct internet access to+} the [-console off from networks that untrusted hosts reach-]{+controller+} ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)); treat an appliance that faced the internet before …
@@ -151,0 +158,4 @@ CISA added CVE-2026-107101, CVE-2026-107105 and CVE-2026-13403 to its Known Expl

{+## Correction — 2026-12-31T07:44:21Z+}

{+Trellix does not ask customers to cut the console off from every … (47 words, whole in the current state above) … internet or put an inspecting proxy in front of them ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).+}
