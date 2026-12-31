# review entries/2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 3/3, evidence 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Ubiquiti UniFi ecosystem: 22 CVEs in one bulletin, three at CVSS 10.0 — unauthenticated CRLF-injection auth bypass, and unauthenticated command injection in UniFi Protect and UniFi Talk"
    5  headline: "Ubiquiti's August bulletin carries three separate unauthenticated maximum-severity flaws across its OS, video and telephony product lines in one release"
    6  summary: >
    7    Ubiquiti's Security Advisory Bulletin 067 (2026-08-27) fixes 22 CVEs across the UniFi
    8    OS/Protect/Talk/Access/Network/Connect ecosystem. Three score CVSS 10.0: an authentication
    9    bypass via CRLF injection in UniFi OS devices, and unauthenticated command injection each in
   10    UniFi Protect and UniFi Talk. A further ten score 9.9–9.8. Vendor patches are available for the
   11    full set. NCSC-CH records the exploitation status as unknown. Heise recalls that criminals attacked
   12    UniFi OS flaws in late June 2026 that Ubiquiti had fixed in late May.
   13  discovered_at: "2026-08-28T05:55:00Z"
   14  updated_at: null
   15  event_date: "2026-08-27"
   16  run_id: 2026-08-28T0409Z-intel
   17  priority: high
   18  immediate_action: null
   19  tags: [vulnerabilities, rce, auth-bypass, patch-available]
   20  regions: [global, europe]
   21  sectors: [public-sector, energy, water, transport, healthcare, finance, telco]
   22  entities: []
   23  techniques: [T1190]
   24  affected_products: ["Ubiquiti UniFi OS Server", "Ubiquiti UniFi Protect", "Ubiquiti UniFi Talk", "Ubiquiti UniFi Access", "Ubiquiti UniFi Network", "Ubiquiti UniFi Connect", "Ubiquiti UniFi Enterprise Audio/Video Bridge"]
   25  cves:
   26    - id: CVE-2026-77550
   27      cvss: "10.0"
   28      epss: null
   29      type: auth-bypass
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [patch-available]
   33      affected: "UniFi OS Server before 5.1.37; Cloud Keys, NVRs, Enterprise NVRs, Enterprise Network Attached Storage, Dream Machines, Dream Routers, Enterprise Firewall Core, Enterprise Fortress Gateway, Cloud Gateways, Dream Wall and Express 7 before 5.1.31; Network Attached Storage before 5.1.32; Express before 4.0.17"
   34      fixed: "UniFi OS Server 5.1.37; consoles and gateways 5.1.31; Network Attached Storage 5.1.32; Express 4.0.17"
   35    - id: CVE-2026-77537
   36      cvss: "10.0"
   37      epss: null
   38      type: rce
   39      vector: zero-click
   40      auth: pre-auth
   41      status: [patch-available]
   42      affected: "UniFi Protect — see Ubiquiti Security Advisory Bulletin 067"
   43      fixed: "UniFi Protect 7.2.105"
   44    - id: CVE-2026-77554
   45      cvss: "10.0"
   46      epss: null
   47      type: rce
   48      vector: zero-click
   49      auth: pre-auth
   50      status: [patch-available]
   51      affected: "UniFi Talk — see Ubiquiti Security Advisory Bulletin 067"
   52      fixed: "UniFi Talk 5.3.2"
   53  sources:
        … 3 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 54-65
   66  closed_sources: []
   67  evidence:
        … 1 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 68-69
   70  verification: single-source
   71  sourcing_note: >
   72    Ubiquiti's bulletin could not be read directly. NCSC Switzerland and Heise Security each relay it:
   73    the CVE descriptions come from NCSC Switzerland, the fixed versions from Heise.
   74  confidence: high
   75  references: []
   76  deep_dive: false
   77  deep_dive_category: null
   78  org_triage: null
   79  classification:
   80    reliability: A
   81    credibility: 2
   82  watchlist_hit: false
   83  actions:
   84    - "Patch every UniFi OS Server, Protect, Talk, Access, Network and Connect deployment to the fixed releases now: UniFi OS Server 5.1.37, UniFi OS consoles and gateways 5.1.31 (Network Attached Storage 5.1.32, Express 4.0.17), UniFi Protect 7.2.105, UniFi Talk 5.3.2, UniFi Access 4.3.5, UniFi Network 10.5.67, UniFi Connect 3.24.22 and Enterprise Audio/Video Bridge 1.0.11. Three of the 22 flaws are unauthenticated and score CVSS 10.0."
   85  updates:
   86    - at: "2026-12-31T07:44:21Z"
   87      run_id: 2026-12-27T1406Z-audit
   88      type: correction
   89      summary: >
   90        The hardware consoles, the Enterprise Audio/Video Bridge and other products have their own fixed
   91        versions, which the first version left out. The remark that criminals attacked earlier UniFi OS
   92        flaws is Heise's, not NCSC Switzerland's.
   93      fields: [actions, body, classification, cves, sourcing_note, summary, techniques, verification]
   94  migrated_from: null
   95  ---
   96  
   97  NCSC Switzerland's Cyber Security Hub relays Ubiquiti's Security Advisory Bulletin 067 ([NCSC Switzerland Cyber Security Hub, 2026-08-27](https://security-hub.ncsc.admin.ch/#/posts/12880); [Ubiquiti, 2026-08-27](https://community.ui.com/releases/Security-Advisory-Bulletin-067/fc4a3488-7c43-4628-8bab-f715e96dbfc9)): 22 CVEs across the UniFi OS/Protect/Talk/Access/Network/Connect ecosystem, many at maximum severity. The three CVSS 10.0 entries are CVE-2026-77550 (authentication bypass via CRLF injection in UniFi OS devices), CVE-2026-77537 (unauthenticated command injection in UniFi Protect), and CVE-2026-77554 (unauthenticated command injection in UniFi Talk). In NCSC Switzerland's list a further ten CVEs score 9.9–9.8 (CVSS 3.1), spanning authenticated command injection in UniFi Access/Protect, privilege escalation via improper access control in UniFi OS/UniFi Protect AI Key, and unauthenticated command injection in the UniFi Enterprise Audio/Video Bridge. All require only network access to UniFi OS management interfaces or applications; the unauthenticated entries need no privilege at all, while the authenticated command-injection entries need low or high privilege depending on the flaw ([NCSC Switzerland Cyber Security Hub, 2026-08-27](https://security-hub.ncsc.admin.ch/#/posts/12880)).
   98  
   99  Vendor patches are available for the full set — per Heise Security's reporting: UniFi OS Server 5.1.37, UniFi OS consoles and gateways 5.1.31, Network Attached Storage 5.1.32, Express 4.0.17, UniFi Protect 7.2.105, UniFi Talk 5.3.2, UniFi Access 4.3.5, UniFi Network 10.5.67, UniFi Connect 3.24.22, Connect Display Cast Pro 1.0.111, Enterprise Audio/Video Bridge 1.0.11, Protect AI Key 2.2.6 and UID Enterprise Agent 1.62.1 ([Heise Security, 2026-08-27](https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html)). NCSC-CH records current exploitation status as unknown for this batch: "successful exploitation could allow network-adjacent attackers to completely compromise affected devices, leading to full system takeover via authentication bypass, command injection, or privilege escalation" ([NCSC Switzerland Cyber Security Hub, 2026-08-27](https://security-hub.ncsc.admin.ch/#/posts/12880)). Heise recalls that criminals attacked UniFi OS flaws at the end of June 2026 that Ubiquiti had fixed at the end of May ([Heise Security, 2026-08-27](https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html)), so "unknown" is no reason to wait.
  100  
  101  UniFi's product breadth — OS management plane, physical access control, video surveillance, telephony — means this single bulletin touches several distinct functional surfaces in the same estate at once. **Triage:** in the absence of a published exploitation narrative, the defensible detection posture is process- and configuration-anomaly monitoring on UniFi OS management interfaces — unexpected administrative session creation not tied to a known operator login, and command-execution telemetry on the underlying host that does not correspond to a documented UniFi OS operation — since neither NCSC Switzerland nor Heise describes the requests an exploit would use.
  102  
  103  ## Correction — 2026-12-31T07:44:21Z
  104  
  105  The hardware consoles and several other products have their own fixed versions, which the first version left out. For the CVSS 10.0 authentication bypass CVE-2026-77550 it is 5.1.31 for Cloud Keys, video recorders, Enterprise Network Attached Storage, Dream Machines, Dream Routers, Enterprise Firewall Core, gateways, Dream Wall and Express 7, 5.1.32 for Network Attached Storage and 4.0.17 for Express. The Enterprise Audio/Video Bridge, open to unauthenticated command injection, needs 1.0.11 ([Heise Security, 2026-08-27](https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html)). The remark that criminals attacked an earlier set of UniFi OS flaws is Heise's, not NCSC Switzerland's.

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -11,2 +11,2 @@ summary: >
  full [-set;-]{+set.+} NCSC-CH records [-current-]{+the+} exploitation status as [-unknown, but notes a prior-]{+unknown. Heise recalls that criminals attacked+}
  UniFi [-patch-]
[-  cycle was under criminal attack within weeks.-]{+OS flaws in late June 2026 that Ubiquiti had fixed in late May.+}
@@ -23 +23 @@ entities: []
techniques: [-[T1190, T1078.001]-]{+[T1190]+}
@@ -33,2 +33,2 @@ cves:
    affected: "UniFi OS [-devices — see Ubiquiti Security Advisory Bulletin 067"-]{+Server before 5.1.37; Cloud Keys, NVRs, Enterprise NVRs, Enterprise Network Attached Storage, Dream Machines, Dream Routers, Enterprise Firewall Core, Enterprise Fortress Gateway, Cloud Gateways, Dream Wall and Express 7 before 5.1.31; Network Attached Storage before 5.1.32; Express before 4.0.17"+}
    fixed: "UniFi OS Server [-5.1.37"-]{+5.1.37; consoles and gateways 5.1.31; Network Attached Storage 5.1.32; Express 4.0.17"+}
@@ -70 +70 @@ evidence:
verification: [-multi-source-]{+single-source+}
@@ -72,6 +72,2 @@ sourcing_note: >
  Ubiquiti's[-own advisory-hosting platform (community.ui.com) is a JavaScript SPA that returned-]
[-  only a loading shell to every direct/trafilatura/WebFetch transport this run. The structured-]
[-  CVE-to-description table above is transcribed from NCSC Switzerland's own Cyber Security Hub-]
[-  post — a national authority that independently parsed the vendor-] bulletin [-— corroborated by-]{+could not be read directly. NCSC Switzerland and+} Heise [-Security's own independent reporting for-]{+Security each relay it:+}
  the [-patched-version numbers: two parties reading-]
[-  Ubiquiti's primary bulletin separately, not one outlet republishing-]{+CVE descriptions come from NCSC Switzerland,+} the [-other's assessment.-]{+fixed versions from Heise.+}
@@ -85 +81 @@ classification:
  credibility: [-1-]{+2+}
@@ -88,2 +84,10 @@ actions:
… Talk, Access, Network and Connect deployment to the fixed releases [-now (UniFi-]{+now: UniFi+} OS Server 5.1.37, UniFi {+OS consoles and gateways 5.1.31 (Network Attached Storage 5.1.32, Express 4.0.17), UniFi+} Protect 7.2.105, UniFi Talk 5.3.2, UniFi Access 4.3.5, UniFi Network [-10.5.67 per Heise's reporting) — three-]{+10.5.67, UniFi Connect 3.24.22 and Enterprise Audio/Video Bridge 1.0.11. Three+} of the 22 flaws are [-unauthenticated, maximum-severity paths to full device takeover,-]{+unauthenticated and score CVSS 10.0."+}
{+updates:+}
{+  - at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The hardware consoles, the Enterprise Audio/Video Bridge+} and [-Ubiquiti's-]{+other products have their+} own [-May patch cycle was under criminal attack within roughly six weeks, so this batch should not be assumed safe on-]{+fixed+}
{+      versions, which+} the [-strength of exploitation currently reading 'unknown'."-]
[-updates: []-]{+first version left out. The remark that criminals attacked earlier UniFi OS+}
{+      flaws is Heise's, not NCSC Switzerland's.+}
{+    fields: [actions, body, classification, cves, sourcing_note, summary, techniques, verification]+}
@@ -93 +97 @@ migrated_from: null
NCSC Switzerland's Cyber Security Hub [-published an advisory on 2026-08-27 transcribing-]{+relays+} Ubiquiti's Security Advisory Bulletin [-067:-]{+067 ([NCSC Switzerland Cyber Security Hub, 2026-08-27](https://security-hub.ncsc.admin.ch/#/posts/12880); [Ubiquiti, 2026-08-27](https://community.ui.com/releases/Security-Advisory-Bulletin-067/fc4a3488-7c43-4628-8bab-f715e96dbfc9)):+} 22 CVEs across the UniFi OS/Protect/Talk/Access/Network/Connect ecosystem, many at maximum … UniFi Protect), and CVE-2026-77554 (unauthenticated command injection in UniFi Talk). [-A-]{+In NCSC Switzerland's list a+} further ten CVEs score 9.9–9.8 (CVSS 3.1), spanning authenticated command … command-injection entries need low or high privilege depending on the [-flaw.-]{+flaw ([NCSC Switzerland Cyber Security Hub, 2026-08-27](https://security-hub.ncsc.admin.ch/#/posts/12880)).+}
@@ -95 +99 @@ NCSC Switzerland's Cyber Security Hub published an advisory on 2026-08-27 transc
… — per Heise Security's reporting: UniFi OS Server 5.1.37, UniFi {+OS consoles and gateways 5.1.31, Network Attached Storage 5.1.32, Express 4.0.17, UniFi+} Protect 7.2.105, UniFi Talk 5.3.2, UniFi Access 4.3.5, UniFi Network [-10.5.67-]{+10.5.67, UniFi Connect 3.24.22, Connect Display Cast Pro 1.0.111, Enterprise Audio/Video Bridge 1.0.11, Protect AI Key 2.2.6 and UID Enterprise Agent 1.62.1+} ([Heise Security, 2026-08-27](https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html)). NCSC-CH records current exploitation status as unknown … command injection, or privilege escalation" ([NCSC Switzerland Cyber Security Hub, [-2026-08-27](https://community.ui.com/releases/Security-Advisory-Bulletin-067/fc4a3488-7c43-4628-8bab-f715e96dbfc9)) — but-]{+2026-08-27](https://security-hub.ncsc.admin.ch/#/posts/12880)).+} Heise [-notes historical context-]{+recalls+} that [-argues against reading "unknown" as "safe": Ubiquiti-]{+criminals attacked+} UniFi OS [-vulnerabilities from a May 2026 patch cycle were already under criminal attack by-]{+flaws at+} the end of June [-2026,-]{+2026 that Ubiquiti had fixed at the end of May ([Heise Security, 2026-08-27](https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html)),+} so [-a comparably fast exploitation timeline for this batch should be actively watched for rather than assumed absent.-]{+"unknown" is no reason to wait.+}
@@ -97 +101,5 @@ Vendor patches are available for the full set — per Heise Security's reporting
[-UniFi is heavily deployed in SME and public-sector network, access-control and video-surveillance infrastructure across Europe, and its-]{+UniFi's+} product breadth — OS management plane, physical access control, video … not correspond to a documented UniFi OS operation — since {+neither NCSC Switzerland nor Heise describes+} the [-vendor has not yet published the specific request patterns-]{+requests+} an exploit would use.

{+## Correction — 2026-12-31T07:44:21Z+}

{+The hardware consoles and several other products have their own fixed versions, … (90 words, whole in the current state above) … an earlier set of UniFi OS flaws is Heise's, not NCSC Switzerland's.+}
