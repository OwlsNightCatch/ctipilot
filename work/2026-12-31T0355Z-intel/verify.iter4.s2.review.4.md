# review entries/2026-12-29/cve-2026-149118-apache-activemq-classic-websocket.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 2/10, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-149118, Apache ActiveMQ Classic: insufficiently restricted transport-factory selection in WebSocket connectors"
    5  headline: "ActiveMQ brokers under active intrusion: patch, change default logins and keep Jolokia closed"
    6  summary: >
    7    An unauthenticated attacker who reaches an enabled WebSocket connector of ActiveMQ Classic may run code on the
    8    broker. One intrusion used the older Jolokia flaw with the default login; which flaw a mining crew used on 19
    9    brokers is unknown. Upgrade to 5.19.13 or 6.4.1.
   10  discovered_at: "2026-12-29T04:37:00Z"
   11  updated_at: "2026-12-31T04:46:04Z"
   12  event_date: "2026-12-27"
   13  run_id: 2026-12-29T0355Z-intel
   14  priority: high
   15  immediate_action: null
   16  tags: [vulnerabilities, actively-exploited, rce, pre-auth, ai-abuse, patch-available]
   17  regions: [global]
   18  sectors: [technology]
   19  entities:
   20    - product:apache-activemq
   21  techniques: [T1190, T1078.001, T1059.004, T1496]
   22  affected_products: ["Apache ActiveMQ Classic"]
   23  cves:
   24    - id: CVE-2026-149118
   25      cvss: null
   26      cvss_version: null
   27      type: rce
   28      vector: zero-click
   29      auth: pre-auth
   30      status: [patch-available]
   31      affected: "5.14.0 before 5.19.13 and 6.0.0 before 6.4.1, with a WS or WSS connector enabled and reachable"
   32      fixed: "5.19.13; 6.4.1"
   33    - id: CVE-2026-34197
   34      type: rce
   35      vector: zero-click
   36      auth: post-auth
   37      status: [exploited, patch-available, cisa-kev]
   38      affected: "before 5.19.4 and 6.0.0 before 6.2.3"
   39      fixed: "5.19.4; 6.2.3"
   40    - id: CVE-2026-149112
   41      type: auth-bypass
   42      vector: zero-click
   43      auth: pre-auth
   44      status: [patch-available]
   45      affected: "before 5.19.13 and 6.0.0 before 6.4.1, with LDAP login and a missing or empty userSearchMatching"
   46      fixed: "5.19.13; 6.4.1"
   47    - id: CVE-2026-154292
   48      type: auth-bypass
   49      vector: zero-click
   50      auth: pre-auth
   51      status: [patch-available]
   52      affected: "before 5.19.13, and 6.4.0; blocking TLS transports"
   53      fixed: "5.19.13; 6.4.1"
   54  sources:
        … 2 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 55-62
   63    - url: "https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118"
   64      publisher: "Lupovis"
   65      date: "2026-12-29"
   66      role: corroborating
   67    - url: "https://www.rapid7.com/db/vulnerabilities/cve-2026-45505/"
   68      publisher: "Rapid7"
   69      date: "2026-06-01"
   70      role: corroborating
   71    - url: "https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s"
   72      publisher: "Lupovis"
   73      date: "2026-12-29"
   74      role: corroborating
   75    - url: "https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt"
   76      publisher: "Apache ActiveMQ"
   77      date: "2026-12-27"
   78      role: corroborating
   79    - url: "https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt"
   80      publisher: "Apache ActiveMQ"
   81      date: "2026-12-27"
   82      role: corroborating
   83    - url: "https://security-tracker.debian.org/tracker/CVE-2026-149118"
   84      publisher: "Debian"
   85      date: "2026-12-31"
   86      role: corroborating
   87    - url: "https://security-tracker.debian.org/tracker/CVE-2026-34197"
   88      publisher: "Debian"
   89      date: "2026-12-31"
   90      role: corroborating
   91    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   92      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   93      date: "2026-04-16"
   94      role: corroborating
   95  closed_sources: []
   96  evidence:
        … 1 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 97-99
  100    - quote: "Apache ActiveMQ Improper Input Validation Vulnerability"
  101      publisher: "CISA Known Exploited Vulnerabilities catalogue"
  102      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  103  verification: multi-source
  104  sourcing_note: "Apache states the flaws; the intrusions and the mining crew rest on files and logs Lupovis took from the attackers' servers."
  105  confidence: high
  106  references: []
  107  deep_dive: false
  108  deep_dive_category: null
  109  org_triage: null
  110  classification:
  111    reliability: A
  112    credibility: 1
  113  surface_hit: false
  114  actions:
  115    - "Upgrade ActiveMQ Classic to 5.19.13 or 6.4.1; until then remove the ws and wss transport connectors or block their ports from untrusted networks, and change any default console login."
  116    - "Keep /admin and /api/jolokia/ off untrusted networks, and search activemq.log for network connectors with vm:// and brokerConfig=xbean, and the broker JVM for spawned shells."
  117  updates:
  118    - at: "2026-12-31T04:46:04Z"
  119      run_id: 2026-12-31T0355Z-intel
  120      type: update
  121      change:
  122        kind: action
  123        line: "Intrusions hit ActiveMQ brokers: change default logins, block Jolokia and unused WS/WSS connectors, and search for vm:// connectors."
  124      summary: >
  125        Lupovis reports intrusions into ActiveMQ brokers: an operator it assesses to be an AI agent used
  126        CVE-2026-34197 with the default login and moved into an Alfresco database, and a mining crew ran its
  127        payload on 19 brokers, by a flaw Lupovis could not determine. Apache also fixed two authentication
  128        bypasses, CVE-2026-149112 and CVE-2026-154292, in the same releases. Lupovis advises changing the console login, keeping /admin and /api/jolokia/ off the internet, removing unused WS and WSS connectors and searching for vm:// connectors.
  129      fields: [actions, body, classification, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, techniques, verification]
  130  migrated_from: null
  131  ---
  132  
  133  ActiveMQ Classic does not sufficiently restrict transport-factory selection during WebSocket subprotocol negotiation. A crafted HTTP upgrade request to an enabled WS or WSS connector can make the broker load attacker-controlled broker configuration, which may lead to code execution as the broker process, and the processing runs before authentication and authorisation ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt)). Lupovis saw an operator it assesses to be an AI agent use the older Jolokia flaw CVE-2026-34197, with the shipped default login, on 26 December. A mining crew ran its payload on 19 brokers on 29 December; Lupovis does not know which of the two flaws it used on each ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118); [Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)).
  134  
  135  **Exposure:** for CVE-2026-34197, any broker before 5.19.7 or 6.2.6 whose console or `/api/jolokia/` is reachable and accepts the default or a stolen login, since CVE-2026-45505 bypasses the fix shipped in 5.19.4 and 6.2.3 ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118); [Rapid7](https://www.rapid7.com/db/vulnerabilities/cve-2026-45505/)). For CVE-2026-149118, 5.14.0 before 5.19.13 and 6.0.0 before 6.4.1, only where a WS or WSS connector is enabled and reachable. The current standard configuration disables WebSocket transport ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt)). The configuration shipped with 5.19.6 and 6.2.5 defines an active ws connector on port 61614 on all interfaces, and a file kept through upgrades still does ([The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html)).
  136  
  137  **Detection:**
  138  
  139  - Firewall or proxy logs: connections to the WebSocket ports (61614 in the shipped configuration, [The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html)) from outside the expected client networks.
  140  - Broker and web logs: Jolokia POSTs with `addNetworkConnector`, `activemq.log` connectors with `vm://` and `brokerConfig=xbean:` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118)).
  141  - Proxy logs: the broker's Java process fetching XML. Process creation: it starting `bash` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118)).
  142  
  143  As of 31 December Debian lists its bookworm and trixie ActiveMQ packages, security builds included, as vulnerable to both flaws ([Debian, 2026-12-31](https://security-tracker.debian.org/tracker/CVE-2026-149118); [Debian, 2026-12-31](https://security-tracker.debian.org/tracker/CVE-2026-34197)).
  144  
  145  ## Update — 2026-12-31T04:46:04Z
  146  
  147  Lupovis reports intrusions into ActiveMQ brokers: an operator it assesses to be an AI agent used CVE-2026-34197 with the default login and moved from the broker into an Alfresco database, and a mining crew ran its payload on 19 brokers, by a flaw Lupovis could not determine ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118); [Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)). The same releases also fix an LDAP login bypass, CVE-2026-149112 ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt)), and a client-certificate bypass, CVE-2026-154292 ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt)). Lupovis advises changing the console login, keeping `/admin` and `/api/jolokia/` off the internet, removing WS and WSS connectors nothing uses, and searching `activemq.log` for `vm://` connectors with `brokerConfig=xbean:` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-149118, Apache ActiveMQ Classic: insufficiently restricted tran
headline: "ActiveMQ [-Classic: unauthenticated flaw on enabled WebSocket connectors may allow code execution"-]{+brokers under active intrusion: patch, change default logins and keep Jolokia closed"+}
@@ -8 +8,2 @@ summary: >
  broker. {+One intrusion used the older Jolokia flaw with the default login; which flaw a mining crew used on 19+}
{+  brokers is unknown.+} Upgrade to 5.19.13 or [-6.4.1 and check the configured transport connectors.-]{+6.4.1.+}
@@ -10 +11 @@ discovered_at: "2026-12-29T04:37:00Z"
updated_at: [-null-]{+"2026-12-31T04:46:04Z"+}
@@ -13 +14 @@ run_id: 2026-12-29T0355Z-intel
priority: [-notable-]{+high+}
@@ -15 +16 @@ immediate_action: null
tags: [vulnerabilities, {+actively-exploited,+} rce, pre-auth, {+ai-abuse,+} patch-available]
@@ -20 +21 @@ entities:
techniques: [-[T1190]-]{+[T1190, T1078.001, T1059.004, T1496]+}
@@ -31,0 +33,21 @@ cves:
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
{+    affected: "before 5.19.13 and 6.0.0 before 6.4.1, with LDAP login and a missing or empty userSearchMatching"+}
{+    fixed: "5.19.13; 6.4.1"+}
{+  - id: CVE-2026-154292+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "before 5.19.13, and 6.4.0; blocking TLS transports"+}
{+    fixed: "5.19.13; 6.4.1"+}
@@ -40,0 +63,32 @@ sources:
  {+- url: "https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118"+}
{+    publisher: "Lupovis"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
{+  - url: "https://www.rapid7.com/db/vulnerabilities/cve-2026-45505/"+}
{+    publisher: "Rapid7"+}
{+    date: "2026-06-01"+}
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
{+  - url: "https://security-tracker.debian.org/tracker/CVE-2026-34197"+}
{+    publisher: "Debian"+}
{+    date: "2026-12-31"+}
{+    role: corroborating+}
{+  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-04-16"+}
{+    role: corroborating+}
@@ -46,2 +100,5 @@ evidence:
  {+- quote: "Apache ActiveMQ Improper Input Validation Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
verification: [-single-source-]{+multi-source+}
sourcing_note: "Apache [-speaks for its own product; The Hacker News adds-]{+states the flaws;+} the [-configuration-]{+intrusions and the mining crew rest on+} files [-that older releases shipped."-]{+and logs Lupovis took from the attackers' servers."+}
@@ -55 +112 @@ classification:
  credibility: [-2-]{+1+}
@@ -58,2 +115,15 @@ actions:
… 6.4.1; until then remove the ws and wss transport connectors[-from the effective broker configuration-] or block their ports from untrusted [-networks."-]{+networks, and change any default console login."+}
{+  - "Keep /admin and /api/jolokia/ off untrusted networks, and search activemq.log for network connectors with vm:// and brokerConfig=xbean, and the broker JVM for spawned shells."+}
updates:
  [-[]-]{+- at: "2026-12-31T04:46:04Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Intrusions hit ActiveMQ brokers: change default logins, block Jolokia and unused WS/WSS connectors, and search for vm:// connectors."+}
{+    summary: >+}
{+      Lupovis reports intrusions into ActiveMQ brokers: an operator it assesses to be an AI agent used+}
{+      CVE-2026-34197 with the default login and moved into an Alfresco database, and a mining crew ran its+}
{+      payload on 19 brokers, by a flaw Lupovis could not determine. Apache also fixed two authentication+}
{+      bypasses, CVE-2026-149112 and CVE-2026-154292, in the same releases. Lupovis advises changing the console login, keeping /admin and /api/jolokia/ off the internet, removing unused WS and WSS connectors and searching for vm:// connectors.+}
{+    fields: [actions, body, classification, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, techniques, verification]+}
@@ -63 +133,11 @@ migrated_from: null
… the processing runs before authentication and authorisation ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt)). [-No exploitation was reported as-]{+Lupovis saw an operator it assesses to be an AI agent use … (42 words, whole in the current state above) … payload on 19 brokers on 29 December; Lupovis does not know which+} of [-28 December-]{+the two flaws it used on each ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118); [Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)).+}

{+**Exposure:** for CVE-2026-34197, any broker before 5.19.7 or 6.2.6 whose console or … (92 words, whole in the current state above) … 61614 on all interfaces, and a file kept through upgrades still does+} ([The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html)).

{+**Detection:**+}

{+- Firewall or proxy logs: connections to the WebSocket ports (61614 in the shipped configuration, [The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html)) from outside the expected client networks.+}
{+- Broker and web logs: Jolokia POSTs with `addNetworkConnector`, `activemq.log` connectors with `vm://` and `brokerConfig=xbean:` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118)).+}
{+- Proxy logs: the broker's Java process fetching XML. Process creation: it starting `bash` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118)).+}

{+As of 31 December Debian lists its bookworm and trixie ActiveMQ packages, security builds included, as vulnerable to both flaws ([Debian, 2026-12-31](https://security-tracker.debian.org/tracker/CVE-2026-149118); [Debian, 2026-12-31](https://security-tracker.debian.org/tracker/CVE-2026-34197)).+}
@@ -65 +145 @@ ActiveMQ Classic does not sufficiently restrict transport-factory selection duri
[-**Exposure:** 5.14.0 before 5.19.13 and 6.0.0 before 6.4.1, only where a WS or WSS connector is enabled and reachable. The current standard configuration disables WebSocket transport ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149118-announcement.txt)). The configuration shipped with 5.19.6 and 6.2.5 defines an active ws connector on port 61614 on all interfaces, and a file kept through upgrades still does ([The Hacker News, 2026-12-28](https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html)).-]{+## Update — 2026-12-31T04:46:04Z+}
@@ -67 +147 @@ ActiveMQ Classic does not sufficiently restrict transport-factory selection duri
[-**Detection:** connections-]{+Lupovis reports intrusions into ActiveMQ brokers: an operator it assesses+} to {+be an AI agent used CVE-2026-34197 with+} the [-WebSocket ports (61614 in the shipped configuration)-]{+default login and moved+} from[-outside-] the [-expected client networks, in firewall or proxy logs,-]{+broker into an Alfresco database,+} and [-process creation under-]{+a mining crew ran its payload on 19 brokers, by a flaw … (44 words, whole in the current state above) … 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt)), and a client-certificate bypass, CVE-2026-154292 ([Apache ActiveMQ, 2026-12-27](https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt)). Lupovis advises changing+} the [-broker's Java process.-]{+console login, keeping `/admin` and `/api/jolokia/` off the internet, removing WS and WSS connectors nothing uses, and searching `activemq.log` for `vm://` connectors with `brokerConfig=xbean:` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118)).+}
