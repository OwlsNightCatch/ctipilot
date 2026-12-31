# review entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 5/6, evidence 2/5, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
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
        … 5 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 60-79
   80    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   81      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   82      date: "2026-12-30"
   83      role: corroborating
   84  closed_sources: []
   85  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 86-92
   93    - quote: "Trellix HX Console Authentication Bypass by Spoofing Vulnerability"
   94      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   95      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   96    - quote: "Trellix HX Console Authentication Bypass Using an Alternate Path or Channel Vulnerability"
   97      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   98      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   99    - quote: "Trellix HX Console Server-Side Request Forgery Vulnerability"
  100      publisher: "CISA Known Exploited Vulnerabilities catalogue"
  101      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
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
  127    - at: "2026-12-31T04:51:01Z"
  128      run_id: 2026-12-31T0355Z-intel
  129      type: update
  130      summary: >
  131        CISA added CVE-2026-107101, CVE-2026-107105 and CVE-2026-13403 to its Known Exploited
  132        Vulnerabilities catalogue on 2026-12-30, so all three are listed as exploited.
  133      fields: [body, classification, cves, evidence, sources, sourcing_note, title]
  134  migrated_from: null
  135  ---
  136  
  137  NCSC-NL's advisory NCSC-2026-0568 of 2026-12-15 reports that Trellix fixed multiple flaws in HX Console 10.0.5 and released a hotfix for that version; it says the flaws can be exploited without authentication and that, according to reliable sources, they were exploited (translated from Dutch) ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)). Trellix, as CNA, lists 10.0.5 and all prior versions as affected. CVE-2026-13403 is an unauthenticated server-side request forgery in an exposed PDF generation endpoint that executes arbitrary commands through a crafted query parameter (CVSS 4.0 10.0) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155649)). CVE-2026-107105 lets an unauthenticated remote attacker bypass authorization controls and upload arbitrary files to the security content update directory (9.2) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155651)). CVE-2026-107101 is an authentication bypass through host header injection that exposes protected information (9.2) ([ENISA EUVD, 2026-12-14](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155652)). NCSC-NL names no actor, victim, date or technique ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)); Trellix has since confirmed the exploitation of a zero-day without naming its CVE ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)), and CISA added all three CVEs to its Known Exploited Vulnerabilities catalogue on 2026-12-30 ([CISA KEV, 2026-12-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
  138  
  139  **Exposure:** Trellix HX Console 10.0.5 and all prior versions; Trellix says exploitation needs network access to the controller's agent-facing web service, which is typically reachable when the appliance is exposed to the public internet ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)). NCSC-NL says internet reachability depends on network architecture and firewall rules, and that isolating the management interface and its endpoints on a separate management network limits external exposure ([NCSC-NL, 2026-12-15](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568)).
  140  
  141  **Detection:** web access logs on the console for requests to the PDF generation endpoint with unusual query parameters and for Host header values that do not match the console's own names; file creation in the security content update directory outside the vendor's update process; child processes or outbound connections from the console's web service. Review that directory after patching: Trellix says its additional security measures are designed to detect and remove malicious code and artifacts, but also that on-box checks may not be reliable on a compromised appliance and that a clean result is only confirmed after a reboot ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)).
  142  
  143  **Defender takeaway:** confirm the Security Content version Trellix lists for each appliance, HX-DMZ Hotfix 1 on HX-DMZ appliances, and shut the console off from networks that untrusted hosts reach ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)); treat an appliance that faced the internet before the update as a compromise suspect until Trellix's check says otherwise.
  144  
  145  ## Update — 2026-12-20T15:50:42Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 148 words, lines 145-148
  149  ## Update — 2026-12-31T04:51:01Z
  150  
  151  CISA added CVE-2026-107101, CVE-2026-107105 and CVE-2026-13403 to its Known Exploited Vulnerabilities catalogue on 2026-12-30, so all three are now listed as exploited ([CISA KEV, 2026-12-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -6 +6 @@ title: >
  10.0); [-Trellix confirms an-]{+CISA lists all three as+} exploited[-zero-day but not which CVE-]
@@ -20 +20 @@ discovered_at: "2026-12-16T04:36:30Z"
updated_at: [-"2026-12-20T15:50:42Z"-]{+"2026-12-31T04:51:01Z"+}
@@ -38 +38 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -47 +47 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -56 +56 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -80,11 +80,3 @@ sources:
  - url: [-"https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/13xxx/CVE-2026-13403.json"-]{+"https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
    publisher: "CISA [-ADP (vulnrichment record, CVE-2026-13403)"-]{+Known Exploited Vulnerabilities catalogue"+}
    date: [-"2026-12-15"-]
[-    role: corroborating-]
[-  - url: "https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107105.json"-]
[-    publisher: "CISA ADP (vulnrichment record, CVE-2026-107105)"-]
[-    date: "2026-12-15"-]
[-    role: corroborating-]
[-  - url: "https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107101.json"-]
[-    publisher: "CISA ADP (vulnrichment record, CVE-2026-107101)"-]
[-    date: "2026-12-15"-]{+"2026-12-30"+}
@@ -100,0 +93,9 @@ evidence:
  {+- quote: "Trellix HX Console Authentication Bypass by Spoofing Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+  - quote: "Trellix HX Console Authentication Bypass Using an Alternate Path or Channel Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+  - quote: "Trellix HX Console Server-Side Request Forgery Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -103 +104 @@ sourcing_note: >
… it was, NCSC-NL's statement rests on unnamed reliable sources, and [-the CISA-ADP SSVC assessment on the CVE records read exploitation none as of 2026-12-15.-]{+CISA's exploited-vulnerability catalogue lists all three since 2026-12-30.+} Trellix's support article is behind a sign-in, and its public …
@@ -111 +112 @@ classification:
  credibility: [-3-]{+1+}
@@ -125,0 +127,7 @@ updates:
  {+- at: "2026-12-31T04:51:01Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CISA added CVE-2026-107101, CVE-2026-107105 and CVE-2026-13403 to its Known Exploited+}
{+      Vulnerabilities catalogue on 2026-12-30, so all three are listed as exploited.+}
{+    fields: [body, classification, cves, evidence, sources, sourcing_note, title]+}
@@ -129 +137 @@ migrated_from: null
… exploitation of a zero-day without naming its CVE ([Trellix, 2026-12-14](https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/)), [-while CISA's ADP assessment-]{+and CISA added all three CVEs to its Known Exploited Vulnerabilities catalogue+} on [-the CVE records reads exploitation none as of 2026-12-15-]{+2026-12-30+} ([CISA [-ADP, 2026-12-15](https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/13xxx/CVE-2026-13403.json); [CISA ADP, 2026-12-15](https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107105.json); [CISA ADP, 2026-12-15](https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107101.json)).-]{+KEV, 2026-12-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+}
@@ -139,0 +148,4 @@ Trellix's own advisory, first posted on 2026-12-14 and last updated on 2026-12-1

{+## Update — 2026-12-31T04:51:01Z+}

{+CISA added CVE-2026-107101, CVE-2026-107105 and CVE-2026-13403 to its Known Exploited Vulnerabilities catalogue on 2026-12-30, so all three are now listed as exploited ([CISA KEV, 2026-12-30](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+}
