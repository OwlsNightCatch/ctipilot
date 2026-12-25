title: NetScaler bulletin CTX697390: four critical flaws, three with potential RCE through Gateway, AAA, load-balancing and datapath traffic (CVSS 4.0 up to 9.4)
headline: NetScaler CTX697390 fixes twelve flaws; update ADC and Gateway to 14.1-73.64 or 13.1-64.43
summary: NetScaler bulletin CTX697390 fixes twelve flaws. Four are critical: an authentication bypass on the SVM management interface and three memory overflows with potential remote code execution. The only exploitation report concerns a researcher's decoy.
action: Update every ADC and Gateway to 14.1-73.64 or 13.1-64.43 (FIPS and NDcPP: 14.1-73.64 FIPS or 13.1-37.296), SVM to the same builds and NetScaler Console to 14.1-74.36. Start with appliances whose Gateway, AAA, load-balancing or content-switching virtual servers face the internet.
sourcing_note: The vendor bulletins own scores, preconditions and builds. Defused Cyber's X post is the only report of exploitation, and no vendor or CERT confirms it.

Three groups of memory flaws need no privileges and carry potential remote code execution, each on its own configuration ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)): CVE-2026-141111 on a Gateway or AAA virtual server; CVE-2026-141112 on a load-balancing or content-switching virtual server, ADNS, or large-scale NAT with SIP or RTSP ALG; CVE-2026-141113 in feature datapaths such as CGNAT, NAT64, tunnels, DHCP client and HA.

CVE-2026-141110 lets an unauthenticated attacker who reaches the SVM management IP bypass authentication. Of the other eight flaws, CVE-2026-141120 sits in packet processing that every ADC and Gateway runs by default ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). NetScaler Console has its own critical bulletin, and its two flaws need access to the Console IP ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697402)).

**Exposure:** internet-facing Gateway and AAA virtual servers, and any appliance with load-balancing or content-switching virtual servers. The bulletin gives grep patterns to test a configuration. Secure Private Access Hybrid deployments need their NetScaler instances updated too ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)).

**Detection:** appliance crashes and restarts nobody scheduled, and access to SVM or Console management from outside the administrators' range. On an SVM that untrusted networks could reach, configuration reads and listeners the appliance does not normally run.

**Defender takeaway:** an urgent patch, not an emergency: the bulletin reports no exploitation ([Cloud Software Group, 2026-12-10](https://support.citrix.com/external/article/CTX697390)). Updating ADC and Gateway does not fix the SVM, so check the SVM build on each SDX appliance ([Field Effect, 2026-12-15](https://fieldeffect.com/blog/ai-driven-exploit-of-citrix-netscaler-vulnerability)).

## Update — 2026-12-16T04:48:55Z

Defused Cyber reports an AI agent that exploited the SVM bypass CVE-2026-141110 with the public proof of concept, then stole configuration and opened bind shells ([The Hacker News, 2026-12-15](https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html)). Check any SVM below 14.1-73.64 or 13.1-64.43 whose management interface untrusted networks could reach.

## Update — 2026-12-17T04:44:39Z

The attacked SVM was one of Defused Cyber's own decoys. The public proof of concept targets a root command service on TCP port 9771, and its author links it to CVE-2026-141110 with moderate confidence. Make the SVM management address and port 9771 unreachable from the internet, user subnets and VPN pools ([Field Effect, 2026-12-15](https://fieldeffect.com/blog/ai-driven-exploit-of-citrix-netscaler-vulnerability)).
