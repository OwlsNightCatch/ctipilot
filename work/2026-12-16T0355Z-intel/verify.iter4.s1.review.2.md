# review entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md against 29bd48b087c2e1f368deedca9c6a7c31cc1e1817 for 2026-12-16T0355Z-intel: current state and every change whole; collapsed: sources 4/6, evidence 0/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "NetScaler bulletin CTX697390: four critical flaws, three with potential RCE through Gateway, AAA, load-balancing and datapath traffic (CVSS 4.0 up to 9.4)"
    5  headline: "NetScaler CTX697390 fixes twelve flaws; update ADC and Gateway to 14.1-73.64 or 13.1-64.43"
    6  summary: >
    7    Cloud Software Group's critical bulletin CTX697390 of 2026-12-10 lists twelve NetScaler flaws, four of them critical (CVSS 4.0 9.3 to 9.4): an SVM authentication bypass and three memory-overflow families with potential remote code execution in Gateway and AAA, load-balancing and content-switching, and feature datapaths. The bulletin states no exploitation, proof of concept or workaround, and none of the four is in CISA's KEV catalogue as of its 2026-12-15 release; a single unconfirmed report of 2026-12-15 says Defused Cyber detected an AI agent exploiting the SVM bypass; fixed builds are 14.1-73.64 and 13.1-64.43.
    8  discovered_at: "2026-12-12T04:24:30Z"
    9  updated_at: "2026-12-16T04:48:55Z"
   10  event_date: "2026-12-10"
   11  run_id: 2026-12-12T0356Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, auth-bypass, patch-available]
   15  regions: [global]
   16  sectors: [technology, public-sector]
   17  entities: [product:citrix-netscaler, product:citrix-netscaler-svm, product:citrix-netscaler-console]
   18  techniques: [T1190]
   19  affected_products: ["Citrix NetScaler ADC", "Citrix NetScaler Gateway", "Citrix NetScaler SVM", "Citrix NetScaler Console"]
   20  cves:
   21    - id: CVE-2026-141110
   22      cvss: "9.4"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [patch-available]
   28      affected: "NetScaler SVM before 14.1-73.64 and before 13.1-64.43"
   29      fixed: "14.1-73.64, 13.1-64.43"
   30    - id: CVE-2026-141111
   31      cvss: "9.3"
   32      epss: null
   33      type: memory-corruption
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available]
   37      affected: "ADC and Gateway 13.1 before 13.1-64.43 and 14.1 before 14.1-73.64, configured as Gateway or AAA virtual server; ADC 14.1-FIPS before 14.1-73.64 FIPS and 13.1-FIPS and NDcPP before 13.1-37.296"
   38      fixed: "14.1-73.64, 13.1-64.43; 14.1-73.64 FIPS, 13.1-37.296"
   39    - id: CVE-2026-141112
   40      cvss: "9.3"
   41      epss: null
   42      type: memory-corruption
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available]
   46      affected: "ADC and Gateway 13.1 before 13.1-64.43 and 14.1 before 14.1-73.64, with lb or cs vserver, ADNS service or large-scale NAT with SIP or RTSP ALG; ADC 14.1-FIPS before 14.1-73.64 FIPS and 13.1-FIPS and NDcPP before 13.1-37.296"
   47      fixed: "14.1-73.64, 13.1-64.43; 14.1-73.64 FIPS, 13.1-37.296"
   48    - id: CVE-2026-141113
   49      cvss: "9.3"
   50      epss: null
   51      type: memory-corruption
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "ADC and Gateway 13.1 before 13.1-64.43 and 14.1 before 14.1-73.64, with one of the affected datapath features configured; ADC 14.1-FIPS before 14.1-73.64 FIPS and 13.1-FIPS and NDcPP before 13.1-37.296"
   56      fixed: "14.1-73.64, 13.1-64.43; 14.1-73.64 FIPS, 13.1-37.296"
   57    - id: CVE-2026-141122
   58      cvss: "9.4"
   59      epss: null
   60      type: memory-corruption
   61      vector: zero-click
   62      auth: pre-auth
   63      status: [patch-available]
   64      affected: "NetScaler Console 14.1 before 14.1-74.36 (Console and Console Agent)"
   65      fixed: "14.1-74.36"
   66    - id: CVE-2026-141123
   67      cvss: "9.4"
   68      epss: null
   69      type: priv-esc
   70      vector: zero-click
   71      auth: post-auth
   72      status: [patch-available]
   73      affected: "NetScaler Console 14.1 before 14.1-74.36 (Console and Console Agent)"
   74      fixed: "14.1-74.36"
   75  sources:
        … 4 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 76-91
   92    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   93      publisher: "CISA KEV catalog"
   94      date: "2026-12-15"
   95      role: corroborating
   96    - url: "https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html"
   97      publisher: "The Hacker News (reporting Defused Cyber)"
   98      date: "2026-12-15"
   99      role: corroborating
  100  closed_sources: []
  101  evidence:
  102    - quote: "A single AI pentest agent, rotating across three IPs ran the public CVE-2026-141110 PoC, then spent six hours on recon, config theft, egress tests, bind shells, and tampering"
  103      publisher: "The Hacker News (reporting Defused Cyber)"
  104      source_url: "https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html"
  105  verification: single-source
  106  sourcing_note: "The vendor bulletins own every score, precondition and fixed build; the national CERTs restate them. The only report of exploitation is Defused Cyber's X post, relayed by The Hacker News, which no vendor or national CERT source confirms."
  107  confidence: high
  108  references: ["2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart"]
  109  deep_dive: false
  110  deep_dive_category: null
  111  org_triage: null
  112  classification:
  113    reliability: A
  114    credibility: 2
  115  watchlist_hit: false
  116  actions:
  117    - "Update every NetScaler ADC and Gateway to 14.1-73.64 or 13.1-64.43 (FIPS and NDcPP builds to 14.1-73.64 FIPS or 13.1-37.296), SVM to the same builds and NetScaler Console to 14.1-74.36, appliances whose Gateway, AAA, load-balancing or content-switching virtual servers are reachable from the Internet first."
  118  updates:
  119    - at: "2026-12-16T04:48:55Z"
  120      run_id: 2026-12-16T0355Z-intel
  121      type: update
  122      summary: >
  123        Defused Cyber says it detected an AI pentest agent exploiting the NetScaler SVM authentication
  124        bypass CVE-2026-141110 from rotating addresses; the report is a single X post relayed by The Hacker
  125        News, and neither Citrix nor a national CERT reports exploitation.
  126      fields: [body, evidence, sources, sourcing_note, summary]
  127  migrated_from: null
  128  ---
  129  
  130  Cloud Software Group's bulletin CTX697390, rated "Critical" and first published on 2026-12-10, covers NetScaler ADC, Gateway and SVM and lists twelve CVEs ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). Four are critical. CVE-2026-141110 (CVSS 4.0 9.4, adjacent attack vector) lets an unauthenticated attacker with access to the SVM management IP bypass authentication to restricted resources on the appliance. CVE-2026-141111 (9.3) covers memory-overflow flaws in Gateway and AAA virtual-server handling with potential remote code execution, for a NetScaler configured as a Gateway (SSL VPN, ICA Proxy, CVPN, RDP Proxy) or an AAA virtual server. CVE-2026-141112 (9.3) covers memory-overflow flaws in load-balancing and content-switching virtual-server traffic with potential remote code execution, for a NetScaler with an lb or cs vserver, ADNS services, or a large-scale NAT deployment with SIP or RTSP ALG enabled. CVE-2026-141113 (9.3) covers memory-safety flaws in feature datapaths (LSN/CGNAT, stateful NAT64, IP-in-IP, GRE, VXLAN and Geneve tunnels, DHCP client, LLDP, SASP, HA, cluster net profiles) ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). The 9.3 rows are scored network-reachable with no privileges required in the bulletin's CVSS 4.0 vectors; the bulletin's descriptions say "unpredictable or erroneous behavior including Denial of Service and potential remote code execution" ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). The other eight flaws score 7.7 to 8.8 and include core IPv6, ICMP and L3 packet processing that every ADC and Gateway deployment runs by default, CVE-2026-141120 ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). The bulletin names no exploitation, proof of concept or workaround. None of the four critical CVEs was in CISA's KEV catalogue as of its 2026-12-15 release ([CISA KEV catalogue, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). ADC and Gateway need 14.1-73.64 or 13.1-64.43 or later, ADC 14.1-FIPS 14.1-73.64 FIPS, 13.1-FIPS and 13.1-NDcPP 13.1-37.296, and SVM 14.1-73.64 or 13.1-64.43 ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). A separate critical bulletin of the same day, CTX697402, covers NetScaler Console and Console Agent: CVE-2026-141122 (CVSS 4.0 9.4, adjacent attack vector, memory overflow with potential remote code execution) and CVE-2026-141123 (9.4, injection that lets a low-privileged user escalate to root), both needing access to the Console IP and fixed in NetScaler Console 14.1-74.36 ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697402)).
  131  
  132  **Exposure:** Internet-facing Gateway (SSL VPN, ICA Proxy, CVPN, RDP Proxy) and AAA virtual servers, and any appliance with lb or cs virtual servers; the vendor's bulletin gives grep patterns for the configuration to test the configuration-dependent preconditions. The SVM flaw needs access to the management IP ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)), and CERT-FR lists remote arbitrary code execution among the risks ([CERT-FR, 2026-12-11](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1724/)). Secure Private Access Hybrid deployments that use NetScaler instances are also affected and need those instances upgraded to the recommended builds ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)); NetScaler Console owners must apply the separate Console update.
  133  
  134  **Detection:** Appliance crashes and unexpected restarts (the flaws can cause denial of service, per the bulletin) and management-plane access to the SVM or Console from addresses outside the administrators' range.
  135  
  136  **Defender takeaway:** Update the appliances whose Gateway, AAA, load-balancing or content-switching virtual servers are reachable from the Internet first and the rest in the same window; neither the bulletin nor NCSC Switzerland's advisory reports exploitation ([NCSC Switzerland, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13354)), and the only report of exploitation, of the SVM bypass, is one unconfirmed post ([The Hacker News, 2026-12-15](https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html)); check SVMs whose management interface was reachable from untrusted networks, and treat the rest as an urgent patch, not an emergency.
  137  
  138  ## Update — 2026-12-16T04:48:55Z
  139  
  140  The Hacker News relays an X post by Defused Cyber saying it detected an AI or agentic threat actor exploiting CVE-2026-141110, the SVM authentication bypass, from rotating addresses. Defused Cyber says a single AI pentest agent running across three addresses used the public proof of concept for the flaw and then spent six hours on reconnaissance, configuration theft, egress tests, bind shells and tampering ([The Hacker News, 2026-12-15](https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html)). No other source corroborates the activity, the bulletin still names no exploitation, and the post does not say how many appliances were involved or whether any belonged to a victim. An SVM whose management interface has been reachable from untrusted networks since the 2026-12-10 patch is the exposed class, and it is the one to check for configuration reads and unexpected listeners.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 29bd48b087c2e1f368deedca9c6a7c31cc1e1817: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… the four is in CISA's KEV catalogue as of its [-2026-12-11-]{+2026-12-15+} release; {+a single unconfirmed report of 2026-12-15 says Defused Cyber detected an AI agent exploiting the SVM bypass;+} fixed builds are 14.1-73.64 and 13.1-64.43.[-A separate critical bulletin of the same day, CTX697402, fixes two 9.4 flaws in NetScaler Console in 14.1-74.36.-]
@@ -9 +9 @@ discovered_at: "2026-12-12T04:24:30Z"
updated_at: [-null-]{+"2026-12-16T04:48:55Z"+}
@@ -94 +94,5 @@ sources:
    date: [-"2026-12-11"-]{+"2026-12-15"+}
{+    role: corroborating+}
{+  - url: "https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html"+}
{+    publisher: "The Hacker News (reporting Defused Cyber)"+}
{+    date: "2026-12-15"+}
@@ -97 +101,4 @@ closed_sources: []
evidence:
  [-[]-]{+- quote: "A single AI pentest agent, rotating across three IPs ran the public CVE-2026-141110 PoC, then spent six hours on recon, config theft, egress tests, bind shells, and tampering"+}
{+    publisher: "The Hacker News (reporting Defused Cyber)"+}
{+    source_url: "https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html"+}
@@ -99 +106 @@ verification: single-source
… score, precondition and fixed build; the national CERTs restate them. [-No source states-]{+The only report of+} exploitation {+is Defused Cyber's X post, relayed by The Hacker News, which no vendor+} or [-a public proof of concept."-]{+national CERT source confirms."+}
@@ -111 +118,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-16T04:48:55Z"+}
{+    run_id: 2026-12-16T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Defused Cyber says it detected an AI pentest agent exploiting the NetScaler SVM authentication+}
{+      bypass CVE-2026-141110 from rotating addresses; the report is a single X post relayed by The Hacker+}
{+      News, and neither Citrix nor a national CERT reports exploitation.+}
{+    fields: [body, evidence, sources, sourcing_note, summary]+}
@@ -115 +130 @@ migrated_from: null
… critical CVEs was in CISA's KEV catalogue as of its [-2026-12-11-]{+2026-12-15+} release ([CISA KEV catalogue, [-2026-12-11](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).-]{+2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+} ADC and Gateway need 14.1-73.64 or 13.1-64.43 or later, ADC …
@@ -121 +136,5 @@ Cloud Software Group's bulletin CTX697390, rated "Critical" and first published
… bulletin nor NCSC Switzerland's advisory reports exploitation ([NCSC Switzerland, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13354)), [-so this-]{+and the only report of exploitation, of the SVM bypass,+} is {+one unconfirmed post ([The Hacker News, 2026-12-15](https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html)); check SVMs whose management interface was reachable from untrusted networks, and treat the rest as+} an urgent [-patch for an edge class the constituency runs,-]{+patch,+} not an emergency.

{+##+} Update [-NetScaler Console in the same window, because-]{+— 2026-12-16T04:48:55Z+}

{+The Hacker News relays an X post by Defused Cyber saying+} it {+detected an AI or agentic threat actor exploiting CVE-2026-141110, the SVM authentication … (91 words, whole in the current state above) … or whether any belonged to a victim. An SVM whose management interface+} has [-its own bulletin.-]{+been reachable from untrusted networks since the 2026-12-10 patch is the exposed class, and it is the one to check for configuration reads and unexpected listeners.+}
