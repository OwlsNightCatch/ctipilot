---
schema: 1
kind: vulnerability
title: "NetScaler bulletin CTX697390: four critical flaws, three with potential RCE through Gateway, AAA, load-balancing and datapath traffic (CVSS 4.0 up to 9.4)"
headline: "NetScaler CTX697390 fixes twelve flaws; update ADC and Gateway to 14.1-73.64 or 13.1-64.43"
summary: >
  Cloud Software Group's critical bulletin CTX697390 of 2026-12-10 lists twelve NetScaler flaws, four of them critical (CVSS 4.0 9.3 to 9.4): an SVM authentication bypass and three memory-overflow families with potential remote code execution in Gateway and AAA, load-balancing and content-switching, and feature datapaths. The bulletin states no exploitation, proof of concept or workaround, and none of the four is in CISA's KEV catalogue as of 2026-12-15; Defused Cyber reported an AI agent exploiting the SVM bypass on one of its own decoys, which no vendor or independent source confirms; fixed builds are 14.1-73.64 and 13.1-64.43.
discovered_at: "2026-12-12T04:24:30Z"
updated_at: "2026-12-17T04:44:39Z"
event_date: "2026-12-10"
run_id: 2026-12-12T0356Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, rce, auth-bypass, patch-available]
regions: [global]
sectors: [technology, public-sector]
entities: [product:citrix-netscaler, product:citrix-netscaler-svm, product:citrix-netscaler-console]
techniques: [T1190]
affected_products: ["Citrix NetScaler ADC", "Citrix NetScaler Gateway", "Citrix NetScaler SVM", "Citrix NetScaler Console"]
cves:
  - id: CVE-2026-141110
    cvss: "9.4"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NetScaler SVM before 14.1-73.64 and before 13.1-64.43"
    fixed: "14.1-73.64, 13.1-64.43"
  - id: CVE-2026-141111
    cvss: "9.3"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "ADC and Gateway 13.1 before 13.1-64.43 and 14.1 before 14.1-73.64, configured as Gateway or AAA virtual server; ADC 14.1-FIPS before 14.1-73.64 FIPS and 13.1-FIPS and NDcPP before 13.1-37.296"
    fixed: "14.1-73.64, 13.1-64.43; 14.1-73.64 FIPS, 13.1-37.296"
  - id: CVE-2026-141112
    cvss: "9.3"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "ADC and Gateway 13.1 before 13.1-64.43 and 14.1 before 14.1-73.64, with lb or cs vserver, ADNS service or large-scale NAT with SIP or RTSP ALG; ADC 14.1-FIPS before 14.1-73.64 FIPS and 13.1-FIPS and NDcPP before 13.1-37.296"
    fixed: "14.1-73.64, 13.1-64.43; 14.1-73.64 FIPS, 13.1-37.296"
  - id: CVE-2026-141113
    cvss: "9.3"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "ADC and Gateway 13.1 before 13.1-64.43 and 14.1 before 14.1-73.64, with one of the affected datapath features configured; ADC 14.1-FIPS before 14.1-73.64 FIPS and 13.1-FIPS and NDcPP before 13.1-37.296"
    fixed: "14.1-73.64, 13.1-64.43; 14.1-73.64 FIPS, 13.1-37.296"
  - id: CVE-2026-141122
    cvss: "9.4"
    epss: null
    type: memory-corruption
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "NetScaler Console 14.1 before 14.1-74.36 (Console and Console Agent)"
    fixed: "14.1-74.36"
  - id: CVE-2026-141123
    cvss: "9.4"
    epss: null
    type: priv-esc
    vector: zero-click
    auth: post-auth
    status: [patch-available]
    affected: "NetScaler Console 14.1 before 14.1-74.36 (Console and Console Agent)"
    fixed: "14.1-74.36"
sources:
  - url: "https://support.citrix.com/external/article/CTX697390"
    publisher: "Cloud Software Group (Citrix)"
    date: "2026-12-10"
    role: primary
  - url: "https://support.citrix.com/external/article/CTX697402"
    publisher: "Cloud Software Group (Citrix)"
    date: "2026-12-10"
    role: corroborating
  - url: "https://security-hub.ncsc.admin.ch/#/posts/13354"
    publisher: "NCSC Switzerland (Cyber Security Hub)"
    date: "2026-12-10"
    role: corroborating
  - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1724/"
    publisher: "CERT-FR (ANSSI)"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    publisher: "CISA KEV catalog"
    date: "2026-12-15"
    role: corroborating
  - url: "https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html"
    publisher: "The Hacker News (reporting Defused Cyber)"
    date: "2026-12-15"
    role: corroborating
  - url: "https://fieldeffect.com/blog/ai-driven-exploit-of-citrix-netscaler-vulnerability"
    publisher: "Field Effect"
    date: "2026-12-15"
    role: corroborating
  - url: "https://labs.cloudsecurityalliance.org/research/csa-research-note-netscaler-svm-cve-2026-141110-agentic-expl/"
    publisher: "Cloud Security Alliance (AI Safety Initiative)"
    date: "2026-12-16"
    role: corroborating
closed_sources: []
evidence:
  - quote: "A single AI pentest agent, rotating across three IPs ran the public CVE-2026-141110 PoC, then spent six hours on recon, config theft, egress tests, bind shells, and tampering"
    publisher: "The Hacker News (reporting Defused Cyber)"
    source_url: "https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html"
  - quote: "The activity targeted one of the firm's NetScaler decoys."
    publisher: "Field Effect"
    source_url: "https://fieldeffect.com/blog/ai-driven-exploit-of-citrix-netscaler-vulnerability"
  - quote: "Defused has not published the evidence behind the AI attribution, and no independent party has confirmed it"
    publisher: "Cloud Security Alliance (AI Safety Initiative)"
    source_url: "https://labs.cloudsecurityalliance.org/research/csa-research-note-netscaler-svm-cve-2026-141110-agentic-expl/"
verification: single-source
sourcing_note: "The vendor bulletins own every score, precondition and fixed build; the national CERTs restate them. The only report of exploitation is Defused Cyber's X post, relayed by The Hacker News, which no vendor or national CERT source confirms; Field Effect and the Cloud Security Alliance restate it without independent evidence, and Field Effect says the target was a Defused decoy."
confidence: high
references: ["2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Update every NetScaler ADC and Gateway to 14.1-73.64 or 13.1-64.43 (FIPS and NDcPP builds to 14.1-73.64 FIPS or 13.1-37.296), SVM to the same builds and NetScaler Console to 14.1-74.36, appliances whose Gateway, AAA, load-balancing or content-switching virtual servers are reachable from the Internet first."
updates:
  - at: "2026-12-16T04:48:55Z"
    run_id: 2026-12-16T0355Z-intel
    type: update
    summary: >
      Defused Cyber says it detected an AI pentest agent exploiting the NetScaler SVM authentication
      bypass CVE-2026-141110 from rotating addresses; the report is a single X post relayed by The Hacker
      News, and neither Citrix nor a national CERT reports exploitation.
    fields: [body, evidence, sources, sourcing_note, summary]
  - at: "2026-12-17T04:44:39Z"
    run_id: 2026-12-17T0355Z-intel
    type: update
    summary: >
      Field Effect and the Cloud Security Alliance restate Defused Cyber's report but say the target was
      one of Defused's own decoys and that a public PoC of 2026-12-13 is linked to CVE-2026-141110 only
      with moderate confidence by its author; the Cloud Security Alliance adds that, as of 2026-12-15, the
      flaw was not in CISA's KEV catalogue and that no independent party has confirmed the AI attribution.
    fields: [body, evidence, sources, sourcing_note, summary]
  - at: "2026-12-20T15:50:14Z"
    run_id: 2026-12-20T1406Z-audit
    type: correction
    internal: true
    summary: >
      The CVE-2026-141123 clause takes the bulletin's own modality, could let instead of lets.
    fields: [body]
migrated_from: null
---

Cloud Software Group's bulletin CTX697390, rated "Critical" and first published on 2026-12-10, covers NetScaler ADC, Gateway and SVM and lists twelve CVEs ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). Four are critical. CVE-2026-141110 (CVSS 4.0 9.4, adjacent attack vector) lets an unauthenticated attacker with access to the SVM management IP bypass authentication to restricted resources on the appliance. CVE-2026-141111 (9.3) covers memory-overflow flaws in Gateway and AAA virtual-server handling with potential remote code execution, for a NetScaler configured as a Gateway (SSL VPN, ICA Proxy, CVPN, RDP Proxy) or an AAA virtual server. CVE-2026-141112 (9.3) covers memory-overflow flaws in load-balancing and content-switching virtual-server traffic with potential remote code execution, for a NetScaler with an lb or cs vserver, ADNS services, or a large-scale NAT deployment with SIP or RTSP ALG enabled. CVE-2026-141113 (9.3) covers memory-safety flaws in feature datapaths (LSN/CGNAT, stateful NAT64, IP-in-IP, GRE, VXLAN and Geneve tunnels, DHCP client, LLDP, SASP, HA, cluster net profiles) ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). The 9.3 rows are scored network-reachable with no privileges required in the bulletin's CVSS 4.0 vectors; the bulletin's descriptions say "unpredictable or erroneous behavior including Denial of Service and potential remote code execution" ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). The other eight flaws score 7.7 to 8.8 and include core IPv6, ICMP and L3 packet processing that every ADC and Gateway deployment runs by default, CVE-2026-141120 ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). The bulletin names no exploitation, proof of concept or workaround. None of the four critical CVEs was in CISA's KEV catalogue as of its 2026-12-15 release ([CISA KEV catalogue, 2026-12-15](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). ADC and Gateway need 14.1-73.64 or 13.1-64.43 or later, ADC 14.1-FIPS 14.1-73.64 FIPS, 13.1-FIPS and 13.1-NDcPP 13.1-37.296, and SVM 14.1-73.64 or 13.1-64.43 ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). A separate critical bulletin of the same day, CTX697402, covers NetScaler Console and Console Agent: CVE-2026-141122 (CVSS 4.0 9.4, adjacent attack vector, memory overflow with potential remote code execution) and CVE-2026-141123 (9.4, injection that could let a low-privileged user escalate to root), both needing access to the Console IP and fixed in NetScaler Console 14.1-74.36 ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697402)).

**Exposure:** Internet-facing Gateway (SSL VPN, ICA Proxy, CVPN, RDP Proxy) and AAA virtual servers, and any appliance with lb or cs virtual servers; the vendor's bulletin gives grep patterns for the configuration to test the configuration-dependent preconditions. The SVM flaw needs access to the management IP ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)), and CERT-FR lists remote arbitrary code execution among the risks ([CERT-FR, 2026-12-11](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1724/)). Secure Private Access Hybrid deployments that use NetScaler instances are also affected and need those instances upgraded to the recommended builds ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)); NetScaler Console owners must apply the separate Console update.

**Detection:** Appliance crashes and unexpected restarts (the flaws can cause denial of service, per the bulletin) and management-plane access to the SVM or Console from addresses outside the administrators' range.

**Defender takeaway:** Update the appliances whose Gateway, AAA, load-balancing or content-switching virtual servers are reachable from the Internet first and the rest in the same window; neither the bulletin nor NCSC Switzerland's advisory reports exploitation ([NCSC Switzerland, 2026-12-10](https://security-hub.ncsc.admin.ch/#/posts/13354)), and the only report of exploitation, of the SVM bypass, is one unconfirmed post ([The Hacker News, 2026-12-15](https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html)); check SVMs whose management interface was reachable from untrusted networks, and treat the rest as an urgent patch, not an emergency.

## Update — 2026-12-16T04:48:55Z

The Hacker News relays an X post by Defused Cyber saying it detected an AI or agentic threat actor exploiting CVE-2026-141110, the SVM authentication bypass, from rotating addresses. Defused Cyber says a single AI pentest agent running across three addresses used the public proof of concept for the flaw and then spent six hours on reconnaissance, configuration theft, egress tests, bind shells and tampering ([The Hacker News, 2026-12-15](https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html)). No other source corroborates the activity and the bulletin still names no exploitation. An SVM on a build before 14.1-73.64 or 13.1-64.43 whose management interface is reachable from untrusted networks is the exposed class ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)), and it is the one to check for configuration reads and unexpected listeners.

## Update — 2026-12-17T04:44:39Z

Field Effect, restating Defused Cyber's report of 2026-12-15, says the activity targeted one of Defused Cyber's NetScaler decoys, and that a public proof-of-concept repository appeared on GitHub on 2026-12-13, roughly 54 hours before the report ([Field Effect, 2026-12-15](https://fieldeffect.com/blog/ai-driven-exploit-of-citrix-netscaler-vulnerability)). The PoC's author links it to CVE-2026-141110 with moderate confidence and Citrix has not confirmed the link. According to the author, it targets an internal command service on TCP port 9771 that runs as root and trusts requests carrying a localhost Host header, and Field Effect says the request Defused captured differed from the PoC in format and parameter names, suggesting the attacker adapted the exploit ([Field Effect, 2026-12-15](https://fieldeffect.com/blog/ai-driven-exploit-of-citrix-netscaler-vulnerability)). The Cloud Security Alliance's research note adds that, as of 2026-12-15, the flaw was not in CISA's KEV catalogue and CISA's SSVC enrichment recorded exploitation as none, that Defused has not published the evidence behind the AI attribution and that no independent party has confirmed it; the decoy context limits what can be concluded about real-world victims ([Cloud Security Alliance, 2026-12-16](https://labs.cloudsecurityalliance.org/research/csa-research-note-netscaler-svm-cve-2026-141110-agentic-expl/)). Patching ADC and Gateway instances does not fix the SVM, so the SVM build on each SDX appliance needs its own check, and Field Effect advises confirming that the SVM management address and TCP port 9771 are unreachable from the internet, user subnets and VPN address pools ([Field Effect, 2026-12-15](https://fieldeffect.com/blog/ai-driven-exploit-of-citrix-netscaler-vulnerability)).
