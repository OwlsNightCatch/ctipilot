# review entries/2026-08-06/veeam-service-provider-console-veeam-one-ten-cves.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 6/7, evidence 3/4, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Veeam Service Provider Console and Veeam ONE: eleven CVEs, headed by an unauthenticated CVSS 10.0 remote code execution on the Veeam ONE agent host"
    5  headline: "Veeam fixes eleven flaws in its backup console and monitoring platform; CISA lists two console flaws as exploited"
    6  summary: >
    7    Veeam's security bulletins of 2026-08-04 list eleven vulnerabilities in Veeam ONE and Service Provider Console,
    8    headed by CVE-2026-64633, an unauthenticated remote code execution on the Veeam ONE agent host (CVSS v4.0 10.0),
    9    while in the console CVE-2026-58073 (9.5) lets an unauthenticated attacker impersonate a managed agent and
   10    CVE-2026-58072 (9.0) allows arbitrary file write that can lead to code execution. Fixed builds are Veeam ONE 13.1.0.7034,
   11    13.0.2.7159 and, on version 12, 12.3.0.7165, and Service Provider Console 9.3.0.35057. CISA added the two console
   12    flaws to its Known Exploited Vulnerabilities catalogue on 2026-12-16.
   13  discovered_at: "2026-08-06T04:11:48Z"
   14  updated_at: "2026-12-17T04:35:42Z"
   15  event_date: "2026-08-04"
   16  run_id: 2026-08-06T0411Z-intel
   17  priority: high
   18  immediate_action: null
   19  tags: [vulnerabilities, rce, pre-auth, auth-bypass, sqli, patch-available, actively-exploited, cisa-kev]
   20  regions: [global]
   21  sectors: [technology, public-sector, healthcare, finance]
   22  entities: []
   23  techniques: [T1190, T1068]
   24  affected_products: ["Veeam Service Provider Console", "Veeam ONE"]
   25  cves:
   26    - id: CVE-2026-64633
   27      cvss: "10.0"
   28      epss: null
   29      type: rce
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [patch-available]
   33      affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds"
   34      fixed: "13.1.0.7034 and 13.0.2.7159"
   35    - id: CVE-2026-58073
   36      cvss: "9.5"
   37      epss: null
   38      type: auth-bypass
   39      vector: zero-click
   40      auth: pre-auth
   41      status: [exploited, cisa-kev, patch-available]
   42      affected: "Veeam Service Provider Console 9.2.1.33875 and all earlier version 9 builds"
   43      fixed: "9.3.0.35057"
   44    - id: CVE-2026-58072
   45      cvss: "9.0"
   46      epss: null
   47      type: rce
   48      vector: zero-click
   49      auth: post-auth
   50      status: [exploited, cisa-kev, patch-available]
   51      affected: "Veeam Service Provider Console 9.2.1.33875 and all earlier version 9 builds"
   52      fixed: "9.3.0.35057"
   53    - id: CVE-2026-58075
   54      cvss: "8.7"
   55      epss: null
   56      type: info-disclosure
   57      vector: zero-click
   58      auth: pre-auth
   59      status: [patch-available]
   60      affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds"
   61      fixed: "13.1.0.7034 and 13.0.2.7159"
   62    - id: CVE-2026-58067
   63      cvss: "8.7"
   64      epss: null
   65      type: dos
   66      vector: zero-click
   67      auth: pre-auth
   68      status: [patch-available]
   69      affected: "Veeam Service Provider Console 9.2.1.33875 and all earlier version 9 builds"
   70      fixed: "9.3.0.35057"
   71    - id: CVE-2026-58074
   72      cvss: "8.6"
   73      epss: null
   74      type: rce
   75      vector: zero-click
   76      auth: admin-required
   77      status: [patch-available]
   78      affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds and Veeam ONE 12.3.0.4670 and all earlier version 12 builds"
   79      fixed: "13.1.0.7034, 13.0.2.7159 and 12.3.0.7165"
   80    - id: CVE-2026-64631
   81      cvss: "8.6"
   82      epss: null
   83      type: sqli
   84      vector: zero-click
   85      auth: post-auth
   86      status: [patch-available]
   87      affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds and Veeam ONE 12.3.0.4670 and all earlier version 12 builds"
   88      fixed: "13.1.0.7034, 13.0.2.7159 and 12.3.0.7165"
   89    - id: CVE-2026-64632
   90      cvss: "8.5"
   91      epss: null
   92      type: info-disclosure
   93      vector: zero-click
   94      auth: post-auth
   95      status: [patch-available]
   96      affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds and Veeam ONE 12.3.0.4670 and all earlier version 12 builds"
   97      fixed: "13.1.0.7034, 13.0.2.7159 and 12.3.0.7165"
   98    - id: CVE-2026-64634
   99      cvss: "8.4"
  100      epss: null
  101      type: priv-esc
  102      vector: local
  103      auth: admin-required
  104      status: [patch-available]
  105      affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds"
  106      fixed: "13.1.0.7034 and 13.0.2.7159"
  107    - id: CVE-2026-58071
  108      cvss: "8.2"
  109      epss: null
  110      type: auth-bypass
  111      vector: zero-click
  112      auth: pre-auth
  113      status: [patch-available]
  114      affected: "Veeam Service Provider Console 9.2.1.33875 and all earlier version 9 builds"
  115      fixed: "9.3.0.35057"
  116    - id: CVE-2026-64630
  117      cvss: "5.3"
  118      epss: null
  119      type: info-disclosure
  120      vector: zero-click
  121      auth: post-auth
  122      status: [patch-available]
  123      affected: "Veeam ONE 13.0.2.6723 and all earlier version 13 builds"
  124      fixed: "13.1.0.7034 and 13.0.2.7159"
  125  sources:
        … 6 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 126-149
  150    - url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"
  151      publisher: "CISA"
  152      date: "2026-12-16"
  153      role: corroborating
  154  closed_sources: []
  155  evidence:
        … 3 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 156-162
  163    - quote: "Veeam Service Provider Console Authentication Bypass Using an Alternate Path or Channel Vulnerability"
  164      publisher: "CISA"
  165      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"
  166  verification: multi-source
  167  sourcing_note: "Veeam's two KB articles carry the CVSS v4.0 scores and the affected and fixed builds; CERT-FR restates the affected versions and NCSC-NL the vulnerability descriptions, neither with independent assessment. The exploitation of the two console flaws rests on CISA's catalogue listing of 2026-12-16, which gives no evidence, and on the Canadian Centre's statement of 2026-12-02 citing unnamed open-source reporting; where CERT-FR dates the Veeam ONE bulletin 29 July 2026 and Veeam's page prints 2026-08-04, Veeam's page is followed."
  168  confidence: high
  169  references: []
  170  deep_dive: false
  171  deep_dive_category: null
  172  org_triage: null
  173  classification:
  174    reliability: A
  175    credibility: 2
  176  watchlist_hit: false
  177  actions:
  178    - "Upgrade Veeam Service Provider Console to 9.3.0.35057 now (no 9.2.x backport), because CISA lists CVE-2026-58072 and CVE-2026-58073 as exploited, then search the console's agent-communication logs for a certificate validation failure followed within seconds by a channel replacement for the same agent and a certificate issuance, and open a Veeam support case on a hit."
  179    - "Upgrade Veeam ONE to 13.1.0.7034, 13.0.2.7159 or, on version 12, 12.3.0.7165."
  180  updates:
  181  … 2026-12-02T21:12:25Z update: The Canadian Centre for Cyber Security says open-source reporting indicates exploitation of CVE-2026-58072 and CVE-2026-58073 in Veeam Service Provider Console and names no source. Bishop Fox shows that the two console flaws chain into unauthenticated code execution and that the fix has no 9.2.x backport, and Veeam's Veeam ONE bulletin lists seven CVEs including CVE-2026-64632 and fixed builds for versions 13.0.2 and 12.3.
  191    - at: "2026-12-17T04:35:42Z"
  192      run_id: 2026-12-17T0355Z-intel
  193      type: update
  194      summary: >
  195        CISA added Veeam Service Provider Console CVE-2026-58072 and CVE-2026-58073 to its Known Exploited
  196        Vulnerabilities catalogue on 2026-12-16, a second authority for the exploitation the Canadian Centre
  197        for Cyber Security reported on 2026-12-02; upgrading the console is now the first task.
  198      fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags]
  199  migrated_from: null
  200  ---
  201  
  202  Veeam's two security bulletins of 2026-08-04 list eleven vulnerabilities as of 2026-08-25, the Veeam ONE page's last modification: seven in Veeam ONE and four in Service Provider Console ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)) ([Veeam, 2026-08-04](https://www.veeam.com/kb4893)). CERT-FR carried both products ([CERT-FR, 2026-08-05](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-0968/)), NCSC-NL only Service Provider Console ([NCSC-NL, 2026-08-05](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0276)). In Veeam ONE, CVE-2026-64633 allows remote unauthenticated code execution on the agent host and is scored CVSS v4.0 10.0 ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)). Its six siblings score 8.7 to 5.3: an unauthenticated arbitrary file read (CVE-2026-58075), SQL injection (CVE-2026-64631) and capture of the Reporter service account's NTLM credentials (CVE-2026-64632) by a low-privileged user, code execution by a high-privileged user (CVE-2026-58074), local privilege escalation (CVE-2026-64634) and report data retrieved outside a shared link's scope (CVE-2026-64630) ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)). All affect Veeam ONE 13.0.2.6723 and all earlier version 13 builds, with first fixed builds 13.1.0.7034 and 13.0.2.7159, and CVE-2026-58074, CVE-2026-64631 and CVE-2026-64632 also affect 12.3.0.4670 and all earlier version 12 builds, fixed in 12.3.0.7165 ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)).
  203  
  204  In Veeam Service Provider Console, CVE-2026-58073 (CVSS v4.0 9.5) allows an unauthenticated attacker to impersonate a managed agent and obtain that agent's credentials, though the vendor's own vector records high attack complexity ([Veeam, 2026-08-04](https://www.veeam.com/kb4893)). CVE-2026-58072 (9.0) permits arbitrary file write on the management server, which can lead to remote code execution; CVE-2026-58067 (8.7) is an unauthenticated memory-exhaustion denial of service; and CVE-2026-58071 (8.2) gives unauthenticated access to the proxied appliance API as Portal Administrator in a short window after an administrator session begins ([Veeam, 2026-08-04](https://www.veeam.com/kb4893)). These affect Service Provider Console 9.2.1.33875 and all earlier version 9 builds, resolved in 9.3.0.35057 ([Veeam, 2026-08-04](https://www.veeam.com/kb4893)).
  205  
  206  The Canadian Centre for Cyber Security revised its advisory AV26-777 on 2026-12-02 to say that open-source reporting indicates CVE-2026-58072 and CVE-2026-58073, both in Service Provider Console, are being exploited in the wild, and names no source or victim ([CCCS, 2026-08-04](https://cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777)). Service Provider Console is the multi-tenant console that managed service providers use to run backups across all of their customers ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)).
  207  
  208  **Exposure:** the agent channel is TCP/9999, usually internal, while the agents of a provider's customers reach the console through a Veeam Cloud Connect gateway on TCP/6180, internet-facing by design, and the impersonation also needs a currently logged-in agent whose GUID the attacker knows ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)).
  209  
  210  **Detection:** on an unpatched console the impersonation leaves a certificate validation failure in the console's logs, then a channel replacement for the same agent and a certificate issuance, all inside a second or two, and a 9.3.0 console logs write guards at error level, one of which Bishop Fox treats as the signature of an attempted CVE-2026-58072 exploit ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)). Patching does not revoke an agent certificate the console already issued, which Bishop Fox read from the code without reproducing it in the lab, so a hit is a case for Veeam support ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)).
  211  
  212  **Defender takeaway:** establish which Veeam ONE agent hosts and Service Provider Console instances are reachable from outside the management segment at all, since the unauthenticated flaws decide your risk. Above all these are CVE-2026-64633 on the Veeam ONE agent host ([Veeam, 2026-08-04](https://www.veeam.com/kb4892)) and CVE-2026-58073, which chains with CVE-2026-58072 into unauthenticated code execution on the console ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)). CISA lists both console flaws as exploited, so upgrade that console first ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)). After upgrading, run the log check above.
  213  
  214  ## Update — 2026-12-02T21:12:25Z   … unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, 123 words, lines 214-221
  222  ## Update — 2026-12-17T04:35:42Z
  223  
  224  CISA added CVE-2026-58072, listed as Veeam Service Provider Console Path Traversal, and CVE-2026-58073, listed as Veeam Service Provider Console Authentication Bypass Using an Alternate Path or Channel, to its Known Exploited Vulnerabilities catalogue on 2026-12-16, on evidence of active exploitation ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)). The alert names no actor or victim. It is a second authority for the exploitation the Canadian Centre for Cyber Security reported on 2026-12-02 from unnamed open-source reporting ([CCCS, 2026-08-04](https://cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Veeam Service Provider Console and Veeam ONE: eleven CVEs, headed by an
headline: "Veeam fixes eleven flaws in [-the-]{+its+} backup console and[-its-] monitoring [-platform, CCCS says-]{+platform; CISA lists+} two console flaws [-are-]{+as+} exploited"
@@ -10,4 +10,3 @@ summary: >
  CVE-2026-58072 (9.0) [-gives-]{+allows+} arbitrary file write [-leading-]{+that can lead+} to code execution. Fixed builds are Veeam ONE 13.1.0.7034,
… and, on version 12, 12.3.0.7165, and Service Provider Console 9.3.0.35057. [-As of 2026-12-02 the Canadian-]
[-  Centre for Cyber Security says open-source reporting indicates-]{+CISA added+} the two console
  flaws [-are exploited in the wild and-]
[-  names no source.-]{+to its Known Exploited Vulnerabilities catalogue on 2026-12-16.+}
@@ -15 +14 @@ discovered_at: "2026-08-06T04:11:48Z"
updated_at: [-"2026-12-02T21:12:25Z"-]{+"2026-12-17T04:35:42Z"+}
@@ -18 +17 @@ run_id: 2026-08-06T0411Z-intel
priority: [-notable-]{+high+}
@@ -20 +19 @@ immediate_action: null
tags: [vulnerabilities, rce, pre-auth, auth-bypass, sqli, [-patch-available]-]{+patch-available, actively-exploited, cisa-kev]+}
@@ -42 +41 @@ cves:
    status: [-[patch-available]-]{+[exploited, cisa-kev, patch-available]+}
@@ -51 +50 @@ cves:
    status: [-[patch-available]-]{+[exploited, cisa-kev, patch-available]+}
@@ -150,0 +150,4 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -159,0 +163,3 @@ evidence:
  {+- quote: "Veeam Service Provider Console Authentication Bypass Using an Alternate Path or Channel Vulnerability"+}
{+    publisher: "CISA"+}
{+    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"+}
@@ -161,6 +167 @@ verification: multi-source
sourcing_note: [->-]
[-  Veeam's-]{+"Veeam's+} two KB articles carry the CVSS v4.0 scores and the affected and fixed [-builds, and the-]{+builds;+} CERT-FR {+restates the affected versions+} and NCSC-NL[-advisories restate them for their own constituencies rather than assessing-] the [-flaws independently.-]{+vulnerability descriptions, neither with independent assessment.+} The {+exploitation of the two console flaws rests on CISA's catalogue listing of 2026-12-16, which gives no evidence, and on the+} Canadian Centre's[-exploitation-] statement [-is a single national authority's claim that cites-]{+of 2026-12-02 citing+} unnamed open-source [-reporting and-]
[-  is not carried as an exploited status on-]{+reporting; where CERT-FR dates+} the[-CVE records. Its-] Veeam ONE[-range ends at the build Veeam lists as fixed-]
[-  and CERT-FR dates that-] bulletin 29 July 2026 [-where-]{+and+} Veeam's page prints 2026-08-04,[-so-] Veeam's page is [-followed.-]{+followed."+}
@@ -177 +178,2 @@ actions:
  - "Upgrade Veeam[-ONE to 13.1.0.7034, 13.0.2.7159 or, on version 12, 12.3.0.7165, and Veeam-] Service Provider Console to 9.3.0.35057 {+now+} (no 9.2.x backport), {+because CISA lists CVE-2026-58072 and CVE-2026-58073 as exploited,+} then search the console's agent-communication logs for a certificate validation …
  {+- "Upgrade Veeam ONE to 13.1.0.7034, 13.0.2.7159 or, on version 12, 12.3.0.7165."+}
@@ -188,0 +191,8 @@ updates:
  {+- at: "2026-12-17T04:35:42Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CISA added Veeam Service Provider Console CVE-2026-58072 and CVE-2026-58073 to its Known Exploited+}
{+      Vulnerabilities catalogue on 2026-12-16, a second authority for the exploitation the Canadian Centre+}
{+      for Cyber Security reported on 2026-12-02; upgrading the console is now the first task.+}
{+    fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags]+}
@@ -194 +204 @@ Veeam's two security bulletins of 2026-08-04 list eleven vulnerabilities as of 2
… 2026-08-04](https://www.veeam.com/kb4893)). CVE-2026-58072 (9.0) permits arbitrary file write on the management [-server leading-]{+server, which can lead+} to remote code execution; CVE-2026-58067 (8.7) is an unauthenticated memory-exhaustion …
@@ -202 +212 @@ The Canadian Centre for Cyber Security revised its advisory AV26-777 on 2026-12-
**Defender takeaway:** [-the exposure question is narrower than the CVE count suggests. Establish-]{+establish+} which Veeam ONE agent hosts and Service Provider Console instances … into unauthenticated code execution on the console ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console)). [-The remaining post-authentication-]{+CISA lists both console+} flaws[-matter chiefly-] as [-escalation once someone is inside.-]{+exploited, so upgrade that console first ([CISA, 2026-12-16](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)).+} After upgrading, run the log check above.
@@ -210,0 +221,4 @@ Veeam's Veeam ONE bulletin, last modified 2026-08-25, lists seven CVEs, among th

{+## Update — 2026-12-17T04:35:42Z+}

{+CISA added CVE-2026-58072, listed as Veeam Service Provider Console Path Traversal, and … (72 words, whole in the current state above) … for Cyber Security reported on 2026-12-02 from unnamed open-source reporting ([CCCS, 2026-08-04](https://cyber.gc.ca/en/alerts-advisories/veeam-security-advisory-av26-777)).+}
