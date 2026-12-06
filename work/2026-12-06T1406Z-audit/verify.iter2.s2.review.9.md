# review entries/2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "Unit 42: TGR-STA-1128 (CyberAv3ngers, Storm-0784) staged multi-vendor OT access from rented European VPS hosts, one in Switzerland, to reach internet-exposed PLCs, likely with standard engineering software; Unit 42 and Siemens call it exposure, not a product flaw, and no Swiss victim is named"
    5  headline: "CyberAv3ngers staged multi-vendor PLC access from rented VPS hosts, one in Switzerland; remove PLCs from the internet"
    6  summary: >
    7    Unit 42, with Siemens ProductCERT, describes TGR-STA-1128, which it equates with CyberAv3ngers and
    8    Storm-0784, reaching internet-exposed PLCs at US water and UK energy organisations, likely with standard
    9    engineering software, and staging the work from rented European VPS hosts, one of them in Switzerland.
   10    Unit 42 and Siemens call it exposure, not a product flaw, and no Swiss victim is named.
   11  discovered_at: "2026-12-01T04:41:00Z"
   12  updated_at: null
   13  event_date: "2026-11-30"
   14  run_id: 2026-12-01T0356Z-intel
   15  priority: notable
   16  immediate_action: null
   17  tags: [nation-state, ot-ics]
   18  regions: [global, us, uk, europe, switzerland]
   19  sectors: [water, energy, public-sector]
   20  entities: ["actor:cyberav3ngers"]
   21  techniques: [T1595.001, T1583.003]
   22  affected_products: []
   23  cves: []
   24  sources:
   25    - url: "https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/"
   26      publisher: "Unit 42 (Palo Alto Networks)"
   27      date: "2026-11-30"
   28      role: primary
   29  closed_sources: []
   30  evidence:
        … 3 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 31-39
   40  verification: single-source
   41  sourcing_note: "Unit 42's infrastructure telemetry is one lab's account, produced with Siemens ProductCERT."
   42  confidence: medium
   43  references:
   44    - 2026-07-24/cyberav3ngers-plc-aa26-097a-schneider-siemens-expansion
   45    - 2026-07-29/minnesota-30-water-utilities-coordinated-ot-attack
   46  deep_dive: false
   47  deep_dive_category: null
   48  org_triage: null
   49  classification:
   50    reliability: B
   51    credibility: 2
   52  watchlist_hit: false
   53  actions: []
   54  updates:
   55    - at: "2026-12-06T14:57:08Z"
   56      run_id: 2026-12-06T1406Z-audit
   57      type: correction
   58      summary: >
   59        Siemens' position, as quoted by Unit 42, now keeps its hedge: the attackers exploit potential
   60        misconfigurations or insecure operations, not established ones.
   61      fields: [body]
   62  migrated_from: null
   63  ---
   64  
   65  Unit 42, working with Siemens ProductCERT, reports on a group it tracks as TGR-STA-1128 and equates with CyberAv3ngers and Storm-0784 ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). The activity targeted internet-exposed industrial control systems at US water and wastewater and UK energy organisations and has moved from HMI defacement to hands-on interference with control and safety logic; Unit 42 says it relies only on controllers being internet-facing and is not a product flaw ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). Once connected, the actor could extract device project files, change or delete logic including add-on instructions, and alter values shown on HMI and SCADA displays ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). Siemens, quoted by Unit 42, has identified no unknown vulnerabilities and points to potential misconfigurations or insecure operations ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)).
   66  
   67  What Unit 42 adds is the actor's staging. Over 18 months it counts more than 65 hosts in the actor's infrastructure that run engineering-workstation software, licensing and administrative services and industrial protocols, which could connect to exposed OT devices over legitimate protocols and resemble authorised engineering activity ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). One host in Switzerland was built up as an engineering workbench, one vendor ecosystem a month from March to July 2026 (OPC UA discovery, a vendor administrator console with ISO-TSAP on TCP 102, EtherNet/IP on TCP 44818, then a SCADA gateway), and closed its administration ports on 2026-07-24 ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). The hosts were cloned from shared Windows images, so their self-signed RDP certificates reuse one subject name, which Unit 42 counts at 11 on the internet and recommends watching through certificate transparency ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). On 2025-11-24 nine hosts sent 4,423 probes across 2,268 ports to 16 organisations, among them US state and local government and healthcare, spreading the work across source addresses to stay under per-source scan thresholds ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). Unit 42 reads the pre-positioned infrastructure as access waiting for the next flashpoint and names no Swiss victim.
   68  
   69  **Exposure:** any PLC, HMI or engineering workstation reachable from the internet; TCP 44818 (EtherNet/IP) and TCP 102 (ISO-TSAP) are the ports Unit 42 ties to the actor's tooling, and an external scan of the organisation's own address space shows whether they answer ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). Swiss communal and cantonal water, wastewater and energy operators with that exposure are in scope.
   70  
   71  **Detection:** in industrial network telemetry, EtherNet/IP and ISO-TSAP connections to a controller from any source that is not an engineering workstation or gateway, rented hosting addresses first, including explicit CIP messages such as list-identity discovery and SendRRData transactions; scan detection aggregated per target organisation rather than per source address, because the actor spread probes to stay under per-source thresholds; and running controller logic and add-on instructions compared with a known-good copy, because Unit 42 says the actor could change and delete them ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)).
   72  
   73  **Triage:** such connections can resemble authorised engineering activity ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)); the discriminator is whether the source is a known engineering host and the project change was expected.
   74  
   75  **Defender takeaway:** no patch applies, because Unit 42 and Siemens describe exposure, not a product flaw. Unit 42 recommends removing PLCs, HMIs and engineering workstations from public internet routing and using out-of-band management with multi-factor authentication ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)); because the actor could change and delete controller logic, also confirm that controller logic matches a known-good copy. An estate with no internet-reachable controller changes nothing.
   76  
   77  ## Correction — 2026-12-06T14:57:08Z
   78  
   79  Siemens' statement, as Unit 42 quotes it, is hedged: the attackers exploit "potential misconfigurations or insecure operations" that Siemens identified in SSB-104599, and Siemens has not identified increased attack levels or unknown vulnerabilities in its ICS products ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -54 +54,8 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-06T14:57:08Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Siemens' position, as quoted by Unit 42, now keeps its hedge: the attackers exploit potential+}
{+      misconfigurations or insecure operations, not established ones.+}
{+    fields: [body]+}
@@ -58 +65 @@ migrated_from: null
Unit 42, working with Siemens ProductCERT, reports on a group it tracks as TGR-STA-1128 and equates with CyberAv3ngers and Storm-0784 ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). The activity targeted internet-exposed industrial control systems at US water and wastewater and UK energy organisations and has moved from HMI defacement to hands-on interference with control and safety logic; Unit 42 says it relies only on controllers being internet-facing and is not a product flaw ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). Once connected, the actor could extract device project files, change or delete logic including add-on instructions, and alter values shown on HMI and SCADA displays ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)). Siemens, quoted by Unit 42, has identified no unknown vulnerabilities and points to [-misconfiguration-]{+potential misconfigurations+} or insecure [-operation-]{+operations+} ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)).
@@ -68,0 +76,4 @@ What Unit 42 adds is the actor's staging. Over 18 months it counts more than 65

{+## Correction — 2026-12-06T14:57:08Z+}

{+Siemens' statement, as Unit 42 quotes it, is hedged: the attackers exploit "potential misconfigurations or insecure operations" that Siemens identified in SSB-104599, and Siemens has not identified increased attack levels or unknown vulnerabilities in its ICS products ([Unit 42, 2026-11-30](https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/)).+}
