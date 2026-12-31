# review entries/2026-12-29/cve-2026-149118-apache-activemq-classic-websocket.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 2/8, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-149118, Apache ActiveMQ Classic: insufficiently restricted transport-factory selection in WebSocket connectors"
    5  headline: "ActiveMQ brokers under active intrusion: patch, change default logins and keep Jolokia closed"
    6  summary: >
    7    An unauthenticated attacker who reaches an enabled WebSocket connector of ActiveMQ Classic may run code on the
    8    broker. Intrusions use the older Jolokia flaw with default logins. Upgrade to 5.19.13 or 6.4.1.
    9  discovered_at: "2026-12-29T04:37:00Z"
   10  updated_at: "2026-12-31T04:46:04Z"
   11  event_date: "2026-12-27"
   12  run_id: 2026-12-29T0355Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [vulnerabilities, actively-exploited, rce, pre-auth, ai-abuse, patch-available]
   16  regions: [global]
   17  sectors: [technology]
   18  entities:
   19    - product:apache-activemq
   20  techniques: [T1190, T1078.001, T1059.004, T1053.003, T1496]
   21  affected_products: ["Apache ActiveMQ Classic"]
   22  cves:
   23    - id: CVE-2026-149118
   24      cvss: null
   25      cvss_version: null
   26      type: rce
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [patch-available]
   30      affected: "5.14.0 before 5.19.13 and 6.0.0 before 6.4.1, with a WS or WSS connector enabled and reachable"
   31      fixed: "5.19.13; 6.4.1"
   32    - id: CVE-2026-34197
   33      type: rce
   34      vector: zero-click
   35      auth: post-auth
   36      status: [exploited, patch-available, cisa-kev]
   37      affected: "before 5.19.4 and 6.0.0 before 6.2.3"
   38      fixed: "5.19.4; 6.2.3"
   39    - id: CVE-2026-149112
   40      type: auth-bypass
   41      vector: zero-click
   42      auth: pre-auth
   43      status: [patch-available]
   44      affected: "before 5.19.13 and 6.0.0 before 6.4.1, with LDAP login and an empty userSearchMatching"
   45      fixed: "5.19.13; 6.4.1"
   46    - id: CVE-2026-154292
   47      type: auth-bypass
   48      vector: zero-click
   49      auth: pre-auth
   50      status: [patch-available]
   51      affected: "before 5.19.13 and 6.4.0, blocking TLS transports"
   52      fixed: "5.19.13; 6.4.1"
   53  sources:
        … 2 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 54-61
   62    - url: "https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118"
   63      publisher: "Lupovis"
   64      date: "2026-12-29"
   65      role: corroborating
   66    - url: "https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s"
   67      publisher: "Lupovis"
   68      date: "2026-12-29"
   69      role: corroborating
   70    - url: "https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt"
   71      publisher: "Apache ActiveMQ"
   72      date: "2026-12-27"
   73      role: corroborating
   74    - url: "https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt"
   75      publisher: "Apache ActiveMQ"
   76      date: "2026-12-27"
   77      role: corroborating
   78    - url: "https://security-tracker.debian.org/tracker/CVE-2026-149118"
   79      publisher: "Debian"
   80      date: "2026-12-31"
   81      role: corroborating
   82    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   83      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   84      date: "2026-04-16"
   85      role: corroborating
   86  closed_sources: []
   87  evidence:
        … 1 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 88-90
   91    - quote: "Apache ActiveMQ Improper Input Validation Vulnerability"
   92      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   93      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   94  verification: multi-source
   95  sourcing_note: "Apache states the flaws; the intrusions and the mining crew rest on Lupovis sensor observations."
   96  confidence: high
   97  references: []
   98  deep_dive: false
   99  deep_dive_category: null
  100  org_triage: null
  101  classification:
  102    reliability: A
  103    credibility: 1
  104  surface_hit: false
  105  actions:
  106    - "Upgrade ActiveMQ Classic to 5.19.13 or 6.4.1; until then remove the ws and wss transport connectors or block their ports from untrusted networks, and change any default console login."
  107    - "Keep /admin and /api/jolokia/ off untrusted networks, and search activemq.log for network connectors with vm:// and brokerConfig=xbean, and the broker JVM for spawned shells."
  108  updates:
  109    - at: "2026-12-31T04:46:04Z"
  110      run_id: 2026-12-31T0355Z-intel
  111      type: update
  112      change:
  113        kind: action
  114        line: "Intrusions hit ActiveMQ through the older Jolokia flaw: change default console logins, block Jolokia and search for vm:// connectors."
  115      summary: >
  116        Lupovis reports intrusions into ActiveMQ brokers: an operator it assesses to be an AI agent used
  117        CVE-2026-34197 with the default login and moved from the broker into an Alfresco database, and a
  118        mining crew ran its payload on 19 brokers.
  119      fields: [actions, body, classification, cves, evidence, headline, sources, sourcing_note, summary, tags, techniques, verification]
  120  migrated_from: null
  121  ---
  122  
  123  ActiveMQ Classic does not sufficiently restrict transport-factory selection during WebSocket subprotocol negotiation. A crafted HTTP upgrade request to an enabled WS or WSS connector can make the broker load attacker-controlled broker configuration, which may lead to code execution as the broker process, and the processing runs before authentication and authorisation ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt)). Lupovis saw an operator it assesses to be an AI agent use the older Jolokia flaw CVE-2026-34197, with the shipped default login, on 26 December, and a mining crew hit 19 brokers on 29 December by either flaw ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118); [Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)).
  124  
  125  **Exposure:** 5.14.0 before 5.19.13 and 6.0.0 before 6.4.1, only where a WS or WSS connector is enabled and reachable. The current standard configuration disables WebSocket transport ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt)). The configuration shipped with 5.19.6 and 6.2.5 defines an active ws connector on port 61614 on all interfaces, and a file kept through upgrades still does ([The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html)).
  126  
  127  **Detection:**
  128  
  129  - Firewall or proxy logs: connections to the WebSocket ports (61614 in the shipped configuration, [The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html)) from outside the expected client networks.
  130  - Broker and web logs: Jolokia POSTs with `addNetworkConnector`, `activemq.log` connectors with `vm://` and `brokerConfig=xbean:` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118)).
  131  - Process creation: the broker's Java process fetching XML or starting `bash`.
  132  
  133  Debian's trixie security build is still listed vulnerable to CVE-2026-149118 ([Debian, 2026-12-31](https://security-tracker.debian.org/tracker/CVE-2026-149118)).
  134  
  135  ## Update — 2026-12-31T04:46:04Z
  136  
  137  Lupovis reports intrusions into ActiveMQ brokers: an operator it assesses to be an AI agent used CVE-2026-34197 with the default login and moved from the broker into an Alfresco database, and a mining crew ran its payload on 19 brokers ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118); [Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)). The same releases also fix an LDAP login bypass, CVE-2026-149112 ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt)), and a client-certificate bypass, CVE-2026-154292 ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-149118, Apache ActiveMQ Classic: insufficiently restricted tran
headline: "ActiveMQ [-Classic: unauthenticated flaw on enabled WebSocket connectors may allow code execution"-]{+brokers under active intrusion: patch, change default logins and keep Jolokia closed"+}
@@ -8 +8 @@ summary: >
  broker. {+Intrusions use the older Jolokia flaw with default logins.+} Upgrade to 5.19.13 or [-6.4.1 and check the configured transport connectors.-]{+6.4.1.+}
@@ -10 +10 @@ discovered_at: "2026-12-29T04:37:00Z"
updated_at: [-null-]{+"2026-12-31T04:46:04Z"+}
@@ -15 +15 @@ immediate_action: null
tags: [vulnerabilities, {+actively-exploited,+} rce, pre-auth, {+ai-abuse,+} patch-available]
@@ -20 +20 @@ entities:
techniques: [-[T1190]-]{+[T1190, T1078.001, T1059.004, T1053.003, T1496]+}
@@ -31,0 +32,21 @@ cves:
  {+- id: CVE-2026-34197+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [exploited, patch-available, cisa-kev]+}
{+    affected: "before 5.19.4 and 6.0.0 before 6.2.3"+}
{+    fixed: "5.19.4; 6.2.3"+}
{+  - id: CVE-2026-149112+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "before 5.19.13 and 6.0.0 before 6.4.1, with LDAP login and an empty userSearchMatching"+}
{+    fixed: "5.19.13; 6.4.1"+}
{+  - id: CVE-2026-154292+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "before 5.19.13 and 6.4.0, blocking TLS transports"+}
{+    fixed: "5.19.13; 6.4.1"+}
@@ -40,0 +62,24 @@ sources:
  {+- url: "https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118"+}
{+    publisher: "Lupovis"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
{+  - url: "https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s"+}
{+    publisher: "Lupovis"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
{+  - url: "https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt"+}
{+    publisher: "Apache ActiveMQ"+}
{+    date: "2026-12-27"+}
{+    role: corroborating+}
{+  - url: "https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt"+}
{+    publisher: "Apache ActiveMQ"+}
{+    date: "2026-12-27"+}
{+    role: corroborating+}
{+  - url: "https://security-tracker.debian.org/tracker/CVE-2026-149118"+}
{+    publisher: "Debian"+}
{+    date: "2026-12-31"+}
{+    role: corroborating+}
{+  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-04-16"+}
{+    role: corroborating+}
@@ -46,2 +91,5 @@ evidence:
  {+- quote: "Apache ActiveMQ Improper Input Validation Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
verification: [-single-source-]{+multi-source+}
sourcing_note: "Apache [-speaks for its own product; The Hacker News adds-]{+states the flaws; the intrusions and+} the [-configuration files that older releases shipped."-]{+mining crew rest on Lupovis sensor observations."+}
@@ -55 +103 @@ classification:
  credibility: [-2-]{+1+}
@@ -58,2 +106,14 @@ actions:
… 6.4.1; until then remove the ws and wss transport connectors[-from the effective broker configuration-] or block their ports from untrusted [-networks."-]{+networks, and change any default console login."+}
{+  - "Keep /admin and /api/jolokia/ off untrusted networks, and search activemq.log for network connectors with vm:// and brokerConfig=xbean, and the broker JVM for spawned shells."+}
updates:
  [-[]-]{+- at: "2026-12-31T04:46:04Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Intrusions hit ActiveMQ through the older Jolokia flaw: change default console logins, block Jolokia and search for vm:// connectors."+}
{+    summary: >+}
{+      Lupovis reports intrusions into ActiveMQ brokers: an operator it assesses to be an AI agent used+}
{+      CVE-2026-34197 with the default login and moved from the broker into an Alfresco database, and a+}
{+      mining crew ran its payload on 19 brokers.+}
{+    fields: [actions, body, classification, cves, evidence, headline, sources, sourcing_note, summary, tags, techniques, verification]+}
@@ -63 +123 @@ migrated_from: null
… the processing runs before authentication and authorisation ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt)). [-No exploitation was reported as of 28-]{+Lupovis saw an operator it assesses to be an AI agent use the older Jolokia flaw CVE-2026-34197, with the shipped default login, on 26 December, and a mining crew hit 19 brokers on 29+} December [-([The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html)).-]{+by either flaw ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118); [Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)).+}
@@ -67 +127,11 @@ ActiveMQ Classic does not sufficiently restrict transport-factory selection duri
**Detection:**

{+- Firewall or proxy logs:+} connections to the WebSocket ports (61614 in the shipped [-configuration)-]{+configuration, [The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html))+} from outside the expected client [-networks, in firewall or proxy logs,-]{+networks.+}
{+- Broker+} and [-process creation under-]{+web logs: Jolokia POSTs with `addNetworkConnector`, `activemq.log` connectors with `vm://` and `brokerConfig=xbean:` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118)).+}
{+- Process creation:+} the broker's Java [-process.-]{+process fetching XML or starting `bash`.+}

{+Debian's trixie security build is still listed vulnerable to CVE-2026-149118 ([Debian, 2026-12-31](https://security-tracker.debian.org/tracker/CVE-2026-149118)).+}

{+## Update — 2026-12-31T04:46:04Z+}

{+Lupovis reports intrusions into ActiveMQ brokers: an operator it assesses to be … (65 words, whole in the current state above) … CVE-2026-149112 ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt)), and a client-certificate bypass, CVE-2026-154292 ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt)).+}
