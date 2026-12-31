# review entries/2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 11/13, evidence 6/6, updates 1/2, sections 0/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: >
    5    FSB Centre 16 (Static Tundra) router-hijacking campaign: 19-agency joint advisory, formal Poland
    6    energy-grid attribution and first joint EU/UK cyber sanctions
    7  headline: "19 agencies detail how FSB Centre 16 hijacks routers through weak SNMP; UK and EU attribute Poland's grid sabotage to it"
    8  summary: >
    9    A joint advisory from 19 agencies in 13 countries (2026-07-13) details how Russia's FSB Centre 16 (Static Tundra,
   10    Berserk Bear) compromises poorly configured internet-facing routers, mainly by scanning for SNMP agents that accept
   11    default community strings and copying the device configuration. It occasionally exploits Cisco flaws such as
   12    CVE-2018-0171 in Smart Install. The same day the UK and the EU attributed the attack of 29 December 2025 on Poland's
   13    energy grid to this unit and imposed joint cyber sanctions. Operators in Switzerland and Europe with exposed Cisco
   14    devices or legacy SNMP should fix their router hygiene now.
   15  discovered_at: "2026-07-13T12:40:00Z"
   16  updated_at: "2026-07-13T20:35:00Z"
   17  event_date: 2026-07-13
   18  run_id: 2026-07-13T1212Z-intel
   19  priority: high
   20  immediate_action: null
   21  tags:
   22    - nation-state
   23    - espionage
   24    - actively-exploited
   25    - cisa-kev
   26    - wiper
   27    - law-enforcement
   28    - ot-ics
   29    - russia-nexus
   30    - phishing
   31  regions:
   32    - global
   33    - europe
   34    - switzerland
   35  sectors:
   36    - energy
   37    - public-sector
   38    - telco
   39    - finance
   40    - healthcare
   41    - defense
   42  entities:
   43    - "actor:static-tundra"
   44    - "actor:secretblizzard"
   45    - "actor:sandworm"
   46    - "incident:poland-energy-grid-attack-2025-12-29"
   47    - "incident:france-eu-turla-fsb-attribution-2026-07"
   48  techniques:
   49    - T1595.001
   50    - T1595.002
   51    - T1027
   52    - T1602.001
   53    - T1602.002
   54    - T1003
   55    - T1583.003
   56    - T1090
   57    - T1071
   58    - T1048
   59    - T1584.008
   60    - T1588.005
   61    - T1190
   62    - T1068
   63    - T1078
   64    - T1601.001
   65    - T1485
   66    - T1566
   67    - T1189
   68    - T1204.002
   69    - T1584.004
   70  affected_products:
   71    - Cisco IOS
   72    - Cisco IOS XE
   73  cves:
   74    - id: CVE-2018-0171
   75      cvss: "9.8"
   76      epss: null
   77      type: rce
   78      vector: zero-click
   79      auth: pre-auth
   80      status:
   81        - exploited
   82        - cisa-kev
   83        - patch-available
   84      affected: Cisco IOS / IOS XE devices with the Smart Install (SMI) client feature enabled
   85      fixed: "Patched by Cisco in 2018; primary mitigation is disabling Smart Install (`no vstack`)"
   86    - id: CVE-2008-4128
   87      cvss: null
   88      epss: null
   89      type: rce
   90      vector: user-interaction
   91      auth: pre-auth
   92      status: [exploited, cisa-kev]
   93      affected: "End-of-life Cisco IOS devices only (cross-site request forgery)"
   94      fixed: "Replace the device"
   95  sources:
        … 7 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 96-123
  124    - url: "https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf"
  125      publisher: "CERT-FR (report of the French C4 agencies)"
  126      date: 2026-07-13
  127      role: primary
        … 4 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 128-143
  144    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  145      publisher: "CISA Known Exploited Vulnerabilities catalogue"
  146      date: "2026-07-13"
  147      role: corroborating
  148  closed_sources: []
  149  evidence:
        … 6 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 150-161
  162  verification: multi-source
  163  sourcing_note: "ESET attributed the wiper attack on Poland to Sandworm, a GRU unit, while the UK and the EU attribute it to FSB Centre 16 and CERT Polska found infrastructure overlap with the Static Tundra cluster; no source settles the difference. The router tradecraft comes from the joint advisory and from Cisco Talos."
  164  confidence: high
  165  references: []
  166  deep_dive: true
  167  deep_dive_category: apt-campaign
  168  org_triage: null
  169  classification:
  170    reliability: A
  171    credibility: 1
  172  watchlist_hit: false
  173  actions:
  174    - "Disable Cisco Smart Install (`no vstack`) and confirm CVE-2018-0171 is remediated on every internet-facing IOS/IOS XE device, and alert on inbound SNMP Set-Requests that carry the config-copy OIDs the advisory gives as examples (1.3.6.1.4.1.9.9.96.1.1 and 1.3.6.1.4.1.9.9.96.1.1.1.1.5)."
  175  updates:
  176  … 2026-07-13T20:35:00Z update: On 2026-07-13 France (ANSSI/C4) and the EU High Representative formally attributed the Turla intrusion set to Russia's FSB 16th Centre, publishing CERT-FR report CERTFR-2026-CTI-005 with French victimology (defence, diplomatic, justice and technology entities since 2017) and its spearphishing/watering-hole TTPs; the EU sanctioned 9 individuals and 4 organisations (incl. AO AST, NPP Gamma) and the UK sanctioned 24. Companion to the morning's Static Tundra router-hijacking advisory — the sibling FSB Centre 16 espionage cluster.
  195    - at: "2026-12-31T07:44:21Z"
  196      run_id: 2026-12-27T1406Z-audit
  197      type: correction
  198      summary: >
  199        The advisory names SNMP scanning as the main method and Cisco flaws as an occasional one, and it
  200        recommends disabling Smart Install on all devices. The attack on Poland is disputed between two
  201        Russian services, and France links its 2025 technology case to Turla only potentially.
  202      fields: [actions, body, cves, headline, sources, sourcing_note, summary]
  203  migrated_from: null
  204  ---
  205  
  206  **Background.** The FSB Centre 16 network-device cluster is not new — it has a decade-plus public record under the vendor labels Berserk Bear, Energetic Bear, Crouching Yeti, Dragonfly and Ghost Blizzard ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)), and Cisco Talos profiled it in August 2025 as "Static Tundra," documenting long-term compromise of unpatched and end-of-life network gear for configuration theft and persistent collection ([Cisco Talos, 2025-08-20](https://blog.talosintelligence.com/static-tundra/)). What is new is a same-day trio of actions on 2026-07-13: a much fuller TTP disclosure, a formal government attribution of a destructive attack, and the first coordinated EU/UK cyber-sanctions package.
  207  
  208  A joint Cybersecurity Advisory carrying 19 authoring and co-sealing agencies across 13 countries — NSA, CISA, FBI and DC3 (US) alongside the cyber and intelligence authorities of Australia, Canada, New Zealand, the UK, Czech Republic, Denmark, Estonia, Finland, France, Italy, Poland and Sweden — describes FSB Centre 16 opportunistically compromising poorly configured routers across communications, defense industrial base, energy, financial services, government (especially state/local), and healthcare sectors ([NSA/CISA/FBI joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF); [NCSC-UK, 2026-07-13](https://www.ncsc.gov.uk/news/uk-and-allies-urge-critical-sectors-to-improve-defences-against-russian-intelligence-targeting)). The advisory notes these TTPs overlap with Salt Typhoon activity, so the hardening below counters more than one actor.
  209  
  210  The primary access vector is not a novel exploit but weak SNMP hygiene. The actors scan internet IP ranges for SNMP agents that accept common or default community strings, then issue spoofed-source SNMP Set-Requests carrying object identifiers that instruct the device to copy its running configuration to a file and transfer it, usually over TFTP, to a leased VPS or a compromised FTP server ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). The advisory gives two example OIDs to watch: `1.3.6.1.4.1.9.9.96.1.1` (Cisco Config Copy) and `1.3.6.1.4.1.9.9.96.1.1.1.1.5` (where the copied config is sent) ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). A stolen configuration may reveal credentials and further community strings. Talos's profile records the actor guessing or reusing insecure read-write community strings such as `public` and `anonymous` ([Cisco Talos, 2025-08-20](https://blog.talosintelligence.com/static-tundra/)). Secondarily — "occasionally," per the advisory — the actors exploit known Cisco bugs and the Smart Install (SMI) feature, naming CVE-2018-0171 in Smart Install and CVE-2008-4128, which affects end-of-life devices only ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). CISA lists both as exploited, the first since 2021-11-03 and the second since 2026-07-13 ([CISA KEV catalogue, 2026-07-13](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). Persistence has historically included the SYNful Knock IOS firmware implant.
  211  
  212  **The Poland grid attribution.** On the same day, the UK together with EU member states formally attributed the destructive December 2025 attack on Poland's energy grid to FSB Centre 16 ([NCSC-UK, 2026-07-13](https://www.ncsc.gov.uk/news/uk-and-allies-urge-critical-sectors-to-improve-defences-against-russian-intelligence-targeting)). CERT Polska's own incident report describes coordinated destructive activity against 30-plus wind and photovoltaic grid-connection substations — RTU, HMI and protection-relay firmware damaged or system files deleted — and a combined heat-and-power plant serving roughly half a million people, where wiper malware was blocked by the operator's EDR before detonation; CERT Polska tied the activity to the Static Tundra / Berserk Bear / Ghost Blizzard / Dragonfly cluster via VPS, router and anonymizing-infrastructure overlap and called it "the first publicly described destructive activity attributed to this activity cluster" ([CERT Polska, 2026-01-30](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/)). The attribution is disputed between services, not only between names: earlier ESET reporting attributed the same DynoWiper attack to Sandworm, a unit of the GRU ([BleepingComputer, 2026-01-24](https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/)), and the EU Council statement names FSB Centre 16 as the parent controlling several groups including Turla — so treat "FSB Centre 16" as an umbrella unit rather than a single team.
  213  
  214  The sanctions package is the policy layer: the EU designated 9 individuals and 4 entities and the UK designated 24, covering senior GRU figures, the front company IMPULS accused of recruiting hackers for GRU Unit 29155, Lumma Stealer operators, and the disinformation outlet Rybar LLC ([UK Government, 2026-07-13](https://www.gov.uk/government/news/uk-and-eu-strike-russian-cyber-networks-with-new-sanctions); [BleepingComputer, 2026-07-13](https://www.bleepingcomputer.com/news/security/eu-and-uk-hit-russia-with-first-joint-cyber-sanctions-package/)).
  215  
  216  **Detection.** The telemetry classes to prioritise on network gear: network-flow and firewall logs for inbound SNMP Set-Requests (especially with spoofed or unfamiliar source addresses) and for outbound TFTP sessions initiated from a router/switch management interface to non-management destinations; device syslog and AAA/TACACS+ logs for unexpected "config copy" events, new local-account creation, and unexplained drops in logging volume — Talos documents the actor tampering with TACACS+ configuration to blind logging and standing up GRE tunnels to redirect victim traffic ([Cisco Talos, 2025-08-20](https://blog.talosintelligence.com/static-tundra/)); and IDS rules keyed to inbound SNMP Set-Requests carrying the config-copy OIDs above, as the advisory recommends ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). Baseline NetFlow for the new GRE tunnel endpoints Talos describes.
  217  
  218  **Defender takeaway.** For a Swiss or European CI operator this is a router-hygiene mandate with a live destructive precedent next door. Disable Smart Install on all devices, confirm CVE-2018-0171 is patched, migrate management SNMP to v3 with authPriv and disable SNMPv1/v2c (or, where legacy SNMP is unavoidable, replace every default/weak community string and enforce read-only), restrict all management protocols to known stations via out-of-band ACLs, use Cisco password hashing type 8 (never 0/4/7), and treat the device configuration held in your management system — not the device itself — as the source of truth so a tampered config is detectable.
  219  
  220  **Triage:** legitimate network-management stations poll SNMP on a predictable cadence from a known IP set, almost always read-only GET/GET-NEXT. The signal is a *write* (SNMP Set-Request) — particularly one carrying the config-copy OIDs — from a source outside the management range or with an inconsistent/spoofed source address, followed by an outbound TFTP transfer from the device; either alone is weak, the sequence config-write-then-TFTP-egress is the discriminator.
  221  
  222  ## Update — 2026-07-13T20:35:00Z
  223  
  224  France and the EU formally attributed **Turla**, a sibling FSB Centre 16 cluster, the same day. France's Cyber Crisis Coordination Centre (C4: ANSSI, COMCYBER, DGA, DGSE and DGSI) published the technical report CERTFR-2026-CTI-005 on 2026-07-13, the day on which the French foreign minister and the EU High Representative each formally attributed Turla activity to the FSB's 16th Centre ([CERT-FR, 2026-07-13](https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/); [ANSSI, 2026-07-13](https://cyber.gouv.fr/actualites/ciblage-et-compromission-dentites-francaises-par-le-fsb/)). France's COMCYBER describes Turla as an FSB 16th Centre attack mode (*mode opératoire*) used for intelligence-gathering since at least 2004 ([COMCYBER, 2026-07-13](https://www.defense.gouv.fr/comcyber/actualites/ciblage-compromission-dentites-francaises-au-moyen-du-mode-du-mode-operatoire-dattaque-turla)). The 16th Centre is the parent unit behind both this Turla/Secret Blizzard espionage set and the Static Tundra/Berserk Bear router-hijacking cluster covered this morning — the EU-sanctions reporting describes the 16th Centre as controlling groups including Turla ([heise online, 2026-07-13](https://www.heise.de/en/news/EU-sanctions-Russia-for-serious-cyberattacks-and-sabotage-11363418.html)).
  225  
  226  ANSSI documents French Turla victims including Ministry of Armed Forces webmail accounts compromised since 2017, the network of the French Embassy in Moscow (2018), a justice-sector personnel-training host (2019) and, in 2025, activity "potentially linked" to Turla against an entity working on advanced technologies, plus several intermediate victims between 2019 and 2025, whose systems serve as relays ([CERT-FR, 2026-07-13](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf)). The initial-access tradecraft combines spearphishing and watering-hole attacks that lure targets into downloading malicious files masquerading as legitimate software, plus exploitation of vulnerabilities in webmail/messaging services, browsers, business applications and web servers; the operators favour rented or previously-compromised infrastructure for camouflage ([ANSSI, 2026-07-13](https://cyber.gouv.fr/actualites/ciblage-et-compromission-dentites-francaises-par-le-fsb/)). In coordination, the EU sanctioned 9 individuals and 4 organisations (entry bans and asset freezes), including the enabler firms Advanced System Technology (AST) and NPP Gamma, and the UK sanctioned 24 individuals and organisations; the EU Council statement names Germany, Poland, Cyprus, the Netherlands, Austria, Slovakia, Romania and Finland among affected states ([heise online, 2026-07-13](https://www.heise.de/en/news/EU-sanctions-Russia-for-serious-cyberattacks-and-sabotage-11363418.html)).
  227  
  228  **Defender takeaway:** the operational surface for EU/Swiss government, diplomatic and defence entities is Turla's *access* tradecraft, not the diplomacy — hunt for trojanised "legitimate software" delivered via spearphishing or watering-holes, and for exploitation of exposed webmail, browser and web-server surfaces, which is where this set gets in. The relay-through-compromised-third-parties pattern (opportunistic intermediary victims used as infrastructure) means a Swiss or EU organisation may surface as *staging infrastructure* for onward targeting rather than as the final objective — outbound connections from your estate to other victims' networks, and inbound access that pivots onward, are as much the signal as data leaving toward Russia.
  229  
  230  ## Correction — 2026-12-31T07:44:21Z
  231  
  232  The advisory names SNMP scanning as the main method and Cisco flaws, CVE-2018-0171 among them, as an occasional one, and it recommends disabling Smart Install on all devices ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). The dispute about the attack on Poland is between two Russian services: ESET named the GRU's Sandworm ([BleepingComputer, 2026-01-24](https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/)), while CERT Polska found a high overlap with the FSB cluster ([CERT Polska, 2026-01-30](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/)). France calls the activity of 2025 against a technology entity only "potentially linked" to Turla ([CERT-FR, 2026-07-13](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,3 +7 @@ title: >
headline: [->-]
[-  19-agency advisory details-]{+"19 agencies detail how+} FSB Centre 16 [-router hijacking via SNMP and Cisco Smart Install as-]
[-  the-]{+hijacks routers through weak SNMP;+} UK and EU attribute Poland's[-Dec-2025-] grid sabotage {+to it"+}
@@ -11,9 +9,6 @@ summary: >
  A joint [-Cybersecurity Advisory-]{+advisory+} from 19 agencies [-across-]{+in+} 13 countries (2026-07-13) details how [-Russian-]{+Russia's+} FSB Centre 16 (Static [-Tundra /-]{+Tundra,+}
  Berserk Bear)[-opportunistically-] compromises {+poorly configured+} internet-facing [-routers across energy, government, telecom, finance and healthcare — chiefly-]{+routers, mainly+} by [-abusing default/weak-]{+scanning for+} SNMP {+agents that accept+}
{+  default+} community strings and {+copying+} the [-seven-year-old-]{+device configuration. It occasionally exploits+} Cisco [-Smart Install flaw-]{+flaws such as+}
  CVE-2018-0171 [-(CISA KEV) to exfiltrate device configurations. On the-]{+in Smart Install. The+} same day the UK and {+the+} EU[-formally-] attributed the [-destructive-]{+attack of+} 29 [-Dec-]{+December+} 2025[-attack-] on Poland's
  energy grid to this[-FSB-] unit and imposed[-their first-] joint [-cyber-sanctions package. Swiss-]{+cyber sanctions. Operators in Switzerland+} and [-European-]
[-  critical-infrastructure operators running-]{+Europe with exposed+} Cisco
  [-IOS/IOS XE-]{+devices+} or legacy SNMP[-on exposed network-]
[-  devices-] should [-treat-]{+fix their+} router hygiene [-as an active-exploitation priority.-]{+now.+}
@@ -90,0 +86,9 @@ cves:
  {+- id: CVE-2008-4128+}
{+    cvss: null+}
{+    epss: null+}
{+    type: rce+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status: [exploited, cisa-kev]+}
{+    affected: "End-of-life Cisco IOS devices only (cross-site request forgery)"+}
{+    fixed: "Replace the device"+}
@@ -119,0 +124,4 @@ sources:
  {+- url: "https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf"+}
{+    publisher: "CERT-FR (report of the French C4 agencies)"+}
{+    date: 2026-07-13+}
{+    role: primary+}
@@ -135,0 +144,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-07-13"+}
{+    role: corroborating+}
@@ -151,8 +163 @@ verification: multi-source
sourcing_note: [->-]
[-  The router-hygiene tradecraft is confirmed by the advisory's 19 authoring and co-sealing-]
[-  agencies across 13 countries. The cluster label for-]{+"ESET attributed+} the [-Poland grid-]{+wiper+} attack [-is contested across-]
[-  sources: CERT Polska (infrastructure overlap)-]{+on Poland to Sandworm, a GRU unit, while the UK+} and the [-UK/EU-]{+EU+} attribute it to {+FSB Centre 16 and CERT Polska found infrastructure overlap with+} the Static Tundra [-/-]
[-  Berserk Bear cluster under FSB Centre 16, while earlier ESET reporting (via BleepingComputer,-]
[-  2026-01-24) attributed-]{+cluster; no source settles+} the [-same DynoWiper attack to-]{+difference. The router tradecraft comes from+} the [-GRU-linked Sandworm cluster,-]{+joint advisory+} and [-the EU-]
[-  Council statement separately names FSB Centre 16 as also controlling Turla — i.e. FSB Centre 16-]
[-  is a parent unit spanning multiple tracked clusters, not a single group.-]{+from Cisco Talos."+}
@@ -169 +174 @@ actions:
… internet-facing IOS/IOS XE device, and alert on inbound SNMP Set-Requests [-carrying-]{+that carry+} the config-copy OIDs[-named in-] the advisory {+gives as examples+} (1.3.6.1.4.1.9.9.96.1.1[-Cisco Config Copy; 1.3.6.1.4.1.9.9.96.1.1.1.1.5 Config Copy Server Address) — both are in-use FSB Centre 16 access-] and [-config-exfiltration vectors."-]{+1.3.6.1.4.1.9.9.96.1.1.1.1.5)."+}
@@ -189,0 +195,8 @@ updates:
  {+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The advisory names SNMP scanning as the main method and Cisco flaws as an occasional one, and it+}
{+      recommends disabling Smart Install on all devices. The attack on Poland is disputed between two+}
{+      Russian services, and France links its 2025 technology case to Turla only potentially.+}
{+    fields: [actions, body, cves, headline, sources, sourcing_note, summary]+}
@@ -193 +206 @@ migrated_from: null
… labels Berserk Bear, Energetic Bear, Crouching Yeti, Dragonfly and Ghost [-Blizzard,-]{+Blizzard ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)),+} and Cisco Talos profiled it in August 2025 as "Static …
@@ -197 +210 @@ A joint Cybersecurity Advisory carrying 19 authoring and co-sealing agencies acr
… the device to copy its running configuration to a file[-(commonly `config.bkp` or `output.txt`)-] and transfer it, usually over TFTP, to a leased VPS or a compromised FTP server ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)). The advisory [-names the exact-]{+gives two example+} OIDs [-abused —-]{+to watch:+} `1.3.6.1.4.1.9.9.96.1.1` (Cisco Config Copy) and `1.3.6.1.4.1.9.9.96.1.1.1.1.5` [-(the destination address for-]{+(where+} the copied [-config).-]{+config is sent) ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)).+} A stolen configuration [-frequently discloses further-]{+may reveal+} credentials and [-additional-]{+further+} community [-strings, feeding lateral movement.-]{+strings.+} Talos's profile records the actor guessing or reusing insecure read-write … Cisco bugs and the Smart Install (SMI) feature, naming CVE-2018-0171 [-(the-]{+in+} Smart Install [-pre-auth RCE, in-]{+and CVE-2008-4128, which affects end-of-life devices only ([joint advisory, 2026-07-13](https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF)).+} CISA [-KEV-]{+lists both as exploited, the first+} since [-2021)-]{+2021-11-03+} and [-CVE-2008-4128 (end-of-life devices only, no patch).-]{+the second since 2026-07-13 ([CISA KEV catalogue, 2026-07-13](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+} Persistence has historically included the SYNful Knock IOS firmware implant.
@@ -199 +212 @@ The primary access vector is not a novel exploit but weak SNMP hygiene. The acto
… UK together with EU member states formally attributed the destructive[-29-] December 2025 attack on Poland's energy grid to FSB Centre … destructive activity attributed to this activity cluster" ([CERT Polska, 2026-01-30](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/)). [-Note the-]{+The+} attribution is [-contested at the cluster-label level:-]{+disputed between services, not only between names:+} earlier ESET reporting attributed the same DynoWiper attack to {+Sandworm, a unit of+} the [-GRU's Sandworm-]{+GRU+} ([BleepingComputer, 2026-01-24](https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/)), and the EU Council statement names FSB Centre …
@@ -205 +218 @@ The sanctions package is the policy layer: the EU designated 9 individuals and 4
… with a live destructive precedent next door. Disable Smart Install [-where it is not in active use,-]{+on all devices,+} confirm CVE-2018-0171 is patched, migrate management SNMP to v3 with …
@@ -211 +224 @@ The sanctions package is the policy layer: the EU designated 9 individuals and 4
[-The morning entry covered the 19-agency Static Tundra/Berserk Bear advisory (SNMP and Cisco Smart Install router hijacking) and the UK/EU attribution of the December 2025 Polish grid sabotage. This delta covers the **sibling FSB Centre 16 cluster** — Turla — which-]France and the EU formally attributed {+**Turla**, a sibling FSB Centre 16 cluster,+} the same day. France's Cyber Crisis Coordination Centre [-(C4 —-]{+(C4:+} ANSSI, COMCYBER, DGA, [-DGSE, DGSI-]{+DGSE+} and {+DGSI) published+} the [-Ministry for Europe and Foreign Affairs)-]{+technical report CERTFR-2026-CTI-005 on 2026-07-13, the day on which the French foreign minister+} and the EU High Representative [-jointly-]{+each formally+} attributed[-the-] Turla [-intrusion set-]{+activity+} to the FSB's 16th Centre[-on 2026-07-13, publishing CERT-FR's technical report CERTFR-2026-CTI-005 alongside formal French and EU attribution statements-] ([CERT-FR, 2026-07-13](https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/); [ANSSI, 2026-07-13](https://cyber.gouv.fr/actualites/ciblage-et-compromission-dentites-francaises-par-le-fsb/)). France's COMCYBER describes Turla as an …
@@ -213 +226 @@ The morning entry covered the 19-agency Static Tundra/Berserk Bear advisory (SNM
… French Embassy in Moscow (2018), a justice-sector personnel-training host (2019) [-and-]{+and, in 2025, activity "potentially linked" to Turla against+} an [-advanced-technology company (2025),-]{+entity working on advanced technologies,+} plus [-opportunistic intermediary compromises across varied sectors-]{+several intermediate victims+} between 2019 and [-2025 used-]{+2025, whose systems serve+} as [-relay infrastructure-]{+relays+} ([CERT-FR, [-2026-07-13](https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/)).-]{+2026-07-13](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf)).+} The initial-access tradecraft combines spearphishing and watering-hole attacks that lure …
@@ -215,0 +229,4 @@ ANSSI documents French Turla victims including Ministry of Armed Forces webmail

{+## Correction — 2026-12-31T07:44:21Z+}

{+The advisory names SNMP scanning as the main method and Cisco flaws, … (81 words, whole in the current state above) … 2025 against a technology entity only "potentially linked" to Turla ([CERT-FR, 2026-07-13](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf)).+}
