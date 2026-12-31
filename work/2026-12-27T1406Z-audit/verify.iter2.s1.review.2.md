# review entries/2026-08-28/johnson-controls-ccure9000-victor-unauth-rce.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Johnson Controls C-CURE 9000 / victor: unauthenticated adjacent-network flaw in access-control servers and connected clients (CVE-2026-21655, CVSS 9.6)"
    5  headline: "CISA publishes an unauthenticated deserialization RCE that can 'impact physical security controls' on a widely deployed access-control platform"
    6  summary: >
    7    CISA's ICSA-26-204-01 (Update A, 2026-08-11) covers three CVEs in Johnson Controls C-CURE 9000
    8    and victor. CVE-2026-21655 (CVSS 9.6) could let an unauthenticated, adjacent-network attacker run
    9    arbitrary code on the C-CURE 9000/victor application server, on victor itself, and on connected
   10    clients including physical-security-personnel workstations. No known public exploitation. CISA
   11    lists no vendor fix for the two victor Web flaws, only mitigations.
   12  discovered_at: "2026-08-28T05:38:00Z"
   13  updated_at: null
   14  event_date: "2026-08-11"
   15  run_id: 2026-08-28T0409Z-intel
   16  priority: high
   17  immediate_action: null
   18  tags: [vulnerabilities, rce, patch-available, ot-ics]
   19  regions: [global, europe]
   20  sectors: [public-sector, energy, water, transport, healthcare, finance]
   21  entities: []
   22  techniques: [T1210]
   23  affected_products: ["Johnson Controls C-CURE 9000", "Johnson Controls victor Application Server", "Johnson Controls victor", "Johnson Controls victor Web"]
   24  cves:
   25    - id: CVE-2026-21655
   26      cvss: "9.6"
   27      epss: null
   28      type: deserialization
   29      vector: zero-click
   30      auth: pre-auth
   31      status: [patch-available]
   32      affected: "C-CURE 9000 ≤v3.10.1; victor Application Server ≤v4.10; victor ≤v7.0"
   33      fixed: "C-CURE 9000 v3.20+; victor Application Server v4.20+; victor v8.0+"
   34    - id: CVE-2026-21653
   35      cvss: "9.6"
   36      epss: null
   37      type: ssrf
   38      vector: zero-click
   39      auth: pre-auth
   40      status: [mitigation-only]
   41      affected: "victor Web <v7.0"
   42      fixed: "no vendor fix listed for victor Web, mitigations only"
   43    - id: CVE-2026-34496
   44      cvss: "8.0"
   45      epss: null
   46      type: priv-esc
   47      vector: zero-click
   48      auth: post-auth
   49      status: [mitigation-only]
   50      affected: "victor Web ≤v7.1"
   51      fixed: "no vendor fix listed for victor Web, mitigations only"
   52  sources:
        … 2 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 53-60
   61  closed_sources: []
   62  evidence:
        … 2 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 63-66
   67  verification: single-source
   68  sourcing_note: >
   69    CISA's structured advisory is the one source, and ISSSource republishes its first version. The
   70    advisory tags CVE-2026-21655 as CWE-918 (SSRF) while its remediation text names a deserialization
   71    path.
   72  confidence: high
   73  references: []
   74  deep_dive: false
   75  deep_dive_category: null
   76  org_triage: null
   77  classification:
   78    reliability: A
   79    credibility: 2
   80  watchlist_hit: false
   81  actions:
   82    - "Block inbound connections to port 8999 from untrusted network segments on every C-CURE 9000 / victor server, then upgrade to C-CURE 9000 v3.20+ / victor Application Server v4.20+ / victor v8.0+. Keep the block in front of victor Web after the upgrade, because the advisory lists no vendor fix for it."
   83    - "Monitor for .NET deserialization exploit signatures (patterns resembling ysoserial.net gadget chains) in traffic to TCP/8999 on C-CURE 9000/victor application servers, and log SoftwareHouse.CrossFire.Server.exe process activity in detail as a compromise-assessment baseline for any instance that was reachable on an adjacent network before patching."
   84  updates:
   85    - at: "2026-12-27T14:57:31Z"
   86      run_id: 2026-12-27T1406Z-audit
   87      type: correction
   88      summary: >
   89        CISA's advisory lists no vendor fix for the two victor Web flaws, CVE-2026-21653 and CVE-2026-34496,
   90        only mitigations.
   91      fields: [actions, body, classification, cves, sourcing_note, summary, title, verification]
   92  migrated_from: null
   93  ---
   94  
   95  CISA's ICSA-26-204-01 (Update A, released 2026-08-11, tracking an initial release of 2026-07-23) covers three CVEs in Johnson Controls' physical access-control platform. CVE-2026-21655 (CVSS 3.1: 9.6 Critical, `AV:A/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`) affects C-CURE 9000 ≤v3.10.1, victor Application Server ≤v4.10, and victor ≤v7.0. Per Johnson Controls' own remediation text, exploitation of "the vulnerable deserialization path" by an unauthenticated, adjacent-network attacker can achieve arbitrary code execution — and the blast radius extends past the server itself: "successful exploitation of this vulnerability could allow an unauthenticated attacker on an adjacent network to achieve arbitrary code execution on the C-CURE 9000, victor application server and victor, as well as connected clients (e.g., workstations of physical security personnel). Such attack could impact physical security controls" ([CISA / Johnson Controls, ICSA-26-204-01, 2026-08-11](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json)). Fixed by upgrading to C-CURE 9000 v3.20+ / victor Application Server v4.20+ / victor v8.0+.
   96  
   97  CVE-2026-21653 (CVSS 3.1: 9.6) affects victor Web <v7.0 and could let an attacker forge server-side HTTP requests to reach internal services. CVE-2026-34496 (CVSS 3.1: 8.0, CWE-250 Execution with Unnecessary Privileges) affects victor Web ≤v7.1 and could let low-privilege users reach unauthorized pages such as Users and Logs. For both victor Web flaws the advisory lists mitigations and no vendor fix: the v8.0 upgrade is named for victor itself. The mitigations are strict firewall rules that block unnecessary inbound connections to port 8999 from untrusted segments, intrusion-prevention signatures for .NET deserialization payloads on that port, application allow-listing on the server and least privilege for the server process ([CISA / Johnson Controls, ICSA-26-204-01, 2026-08-11](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json)). The advisory's exploitation field reads "none" for all three.
   98  
   99  Worth flagging rather than silently resolving: CISA's own structured advisory data tags both CVE-2026-21655 and CVE-2026-21653 with CWE-918 (Server-Side Request Forgery), even though the remediation text for CVE-2026-21655 speaks of "the vulnerable deserialization path" — a CWE-502-class mechanism under a CWE-918 label. This is CISA's own document disagreeing with itself rather than a summarisation error introduced downstream, and it means a triage process filtering advisories by CWE class alone could misclassify this flaw's actual mechanism.
  100  
  101  Physical access-control systems sit at the boundary between IT and physical security across government and critical-infrastructure facilities, so an unauthenticated code-execution path that names "connected clients" as reachable — explicitly including the workstations physical-security staff use — is a case where a network intrusion has a stated potential to become a physical-security failure. **Triage:** the detection anchor is unexpected inbound connections to TCP/8999 on any C-CURE 9000/victor application server, and process activity for `SoftwareHouse.CrossFire.Server.exe` that deviates from its normal service-account behaviour — a deserialization exploit against this component would manifest as that process spawning child processes or making outbound connections it does not make during ordinary operation.
  102  
  103  ## Correction — 2026-12-27T14:57:31Z
  104  
  105  CISA's advisory lists no vendor fix for the two victor Web flaws, CVE-2026-21653 and CVE-2026-34496, only mitigations. The upgrade to v8.0 first given for them is the fix for victor itself, against CVE-2026-21655 ([CISA / Johnson Controls, ICSA-26-204-01, 2026-08-11](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json)). A site that runs victor Web keeps the firewall block on port 8999 after the upgrade and asks Johnson Controls for the fixed victor Web version. ISSSource republished CISA's first version of the advisory, so the assessment rests on one source.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: vulnerability
title: "Johnson Controls C-CURE 9000 / victor: unauthenticated adjacent-network [-deserialization RCE on physical-]{+flaw in+} access-control[-application-] servers [-reaches-]{+and+} connected[-security-workstation-] clients[-too-] (CVE-2026-21655, CVSS 9.6)"
@@ -8,5 +8,4 @@ summary: >
  and victor. CVE-2026-21655 (CVSS 9.6) [-lets-]{+could let+} an unauthenticated, adjacent-network attacker [-exploit-]
[-  a deserialization path to achieve-]{+run+}
  arbitrary code[-execution-] on the C-CURE 9000/victor application server, on victor itself, and …
  clients including physical-security-personnel workstations. No known public exploitation. [-CISA's own structured advisory tags this CVE with-]
[-  an SSRF-class CWE that contradicts its own deserialization-based description.-]{+CISA+}
{+  lists no vendor fix for the two victor Web flaws, only mitigations.+}
@@ -41 +40 @@ cves:
    status: [-[patch-available]-]{+[mitigation-only]+}
@@ -43 +42 @@ cves:
    fixed: [-"victor v8.0+"-]{+"no vendor fix listed for victor Web, mitigations only"+}
@@ -50 +49 @@ cves:
    status: [-[patch-available]-]{+[mitigation-only]+}
@@ -52 +51 @@ cves:
    fixed: [-"victor v8.0+"-]{+"no vendor fix listed for victor Web, mitigations only"+}
@@ -68 +67 @@ evidence:
verification: [-multi-source-]{+single-source+}
@@ -70,12 +69,3 @@ sourcing_note: >
[-Primary is-]  CISA's[-own-] structured[-CSAF-] advisory [-data (fetched directly from the agency's GitHub-]
[-  mirror after cisa.gov's HTML page returned HTTP 403 to every transport this run) — a national-]
[-  authority publishing on a vendor's advisory it coordinated. ISSSource independently reported-]
[-  Johnson Controls' own initial patch release on 2026-07-23, ahead of and separate from CISA's-]
[-  coordinated advisory, corroborating the existence and timeline of-]{+is+} the[-vulnerability from a-]
[-  second origin rather than merely republishing CISA's text. Flagging-] one [-internal inconsistency-]
[-  rather than silently resolving-]
[-  it: CISA's own CSAF vulnerabilities block-]{+source, and ISSSource republishes its first version. The+}
{+  advisory+} tags[-both-] CVE-2026-21655 [-and CVE-2026-21653 with-]{+as+} CWE-918 [-(Server-Side Request Forgery), even though CVE-2026-21655's own summary and-]{+(SSRF) while its+} remediation text [-describe it as reaching code execution through "the vulnerable deserialization path" — a-]
[-  CWE-502-class description under-]{+names+} a [-CWE-918 tag. This is CISA's own document disagreeing with-]
[-  itself, not a third-party summarisation error.-]{+deserialization+}
{+  path.+}
@@ -89 +79 @@ classification:
  credibility: [-1-]{+2+}
@@ -92 +82 @@ actions:
  - [-"Isolate-]{+"Block inbound connections to port 8999 from untrusted network segments on+} every C-CURE 9000 / victor [-application server on a dedicated network segment and restrict access to TCP/8999 to authorized systems only,-]{+server,+} then upgrade to C-CURE 9000 v3.20+ / victor Application Server v4.20+ / victor [-v8.0+ — this is an unauthenticated path to code execution that CISA states can propagate to connected physical-security-personnel workstations, not just-]{+v8.0+. Keep the block in front of victor Web after the upgrade, because+} the [-server."-]{+advisory lists no vendor fix for it."+}
@@ -94 +84,8 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-27T14:57:31Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      CISA's advisory lists no vendor fix for the two victor Web flaws, CVE-2026-21653 and CVE-2026-34496,+}
{+      only mitigations.+}
{+    fields: [actions, body, classification, cves, sourcing_note, summary, title, verification]+}
@@ -98 +95,5 @@ migrated_from: null
… Johnson Controls' physical access-control platform. CVE-2026-21655 (CVSS 3.1: 9.6 Critical, [-`AV:A/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`; CVSS 4.0: 9.4)-]{+`AV:A/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`)+} affects C-CURE 9000 ≤v3.10.1, victor Application Server ≤v4.10, and victor …

{+CVE-2026-21653 (CVSS 3.1: 9.6) affects victor Web <v7.0 and could let an … (121 words, whole in the current state above) … Controls, ICSA-26-204-01, 2026-08-11](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json)). The advisory's exploitation field reads "none" for all three.+}

{+Worth flagging rather than silently resolving: CISA's own structured advisory data tags … (75 words, whole in the current state above) … filtering advisories by CWE class alone could misclassify this flaw's actual mechanism.+}
@@ -100 +101 @@ CISA's ICSA-26-204-01 (Update A, released 2026-08-11, tracking an initial releas
[-CVE-2026-21653 (same 9.6/9.4 CVSS) affects victor Web <v7.0-]{+Physical access-control systems sit at the boundary between IT+} and [-lets-]{+physical security across government and critical-infrastructure facilities, so+} an [-attacker forge server-side HTTP requests-]{+unauthenticated code-execution path that names "connected clients" as reachable — explicitly including the workstations physical-security staff use — is a case where a network intrusion has a stated potential+} to [-reach internal services. CVE-2026-34496 (8.0/8.7, CWE-250 Execution with Unnecessary Privileges) affects victor Web ≤v7.1 and lets low-privilege users reach unauthorized admin pages (Users, Logs). No known public exploitation-]{+become a physical-security failure. **Triage:** the detection anchor+} is [-reported for-]{+unexpected inbound connections to TCP/8999 on+} any[-of the three. Mitigations Johnson Controls names: isolate-] C-CURE 9000/victor application [-servers on a dedicated network segment,-]{+server,+} and [-restrict access to TCP/8999 to authorized systems only.-]{+process activity for `SoftwareHouse.CrossFire.Server.exe` that deviates from its normal service-account behaviour — a deserialization exploit against this component would manifest as that process spawning child processes or making outbound connections it does not make during ordinary operation.+}
@@ -102 +103 @@ CVE-2026-21653 (same 9.6/9.4 CVSS) affects victor Web <v7.0 and lets an attacker
[-Worth flagging rather than silently resolving: CISA's own structured advisory data tags both CVE-2026-21655 and CVE-2026-21653 with CWE-918 (Server-Side Request Forgery), even though CVE-2026-21655's own summary and remediation both describe it as reaching code execution through a deserialization path-]{+## Correction+} — [-a CWE-502-class mechanism under a CWE-918 label. This is CISA's own document disagreeing with itself rather than a summarisation error introduced downstream, and it means a triage process filtering advisories by CWE class alone could misclassify this flaw's actual mechanism.-]{+2026-12-27T14:57:31Z+}
@@ -104 +105 @@ Worth flagging rather than silently resolving: CISA's own structured advisory da
[-Physical access-control systems sit at-]{+CISA's advisory lists no vendor fix for+} the [-boundary between IT and physical security across government-]{+two victor Web flaws, CVE-2026-21653+} and [-critical-infrastructure facilities, so an unauthenticated code-execution path that names "connected clients" as reachable — explicitly including the workstations physical-security staff use — is a case where a network intrusion has a stated potential-]{+CVE-2026-34496, only mitigations. The upgrade+} to [-become a physical-security failure. **Triage:** the detection anchor-]{+v8.0 first given for them+} is [-unexpected inbound connections to TCP/8999 on any C-CURE 9000/victor application server, and process activity-]{+the fix+} for [-`SoftwareHouse.CrossFire.Server.exe` that deviates from its normal service-account behaviour — a deserialization exploit-]{+victor itself,+} against [-this component would manifest as-]{+CVE-2026-21655 ([CISA / Johnson Controls, ICSA-26-204-01, 2026-08-11](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json)). A site+} that [-process spawning child processes or making outbound connections it does not make during ordinary operation, which has no benign equivalent-]{+runs victor Web keeps the firewall block on port 8999 after the upgrade and asks Johnson Controls for the fixed victor Web version. ISSSource republished CISA's first version of the advisory, so the assessment rests+} on [-an access-control application server.-]{+one source.+}
