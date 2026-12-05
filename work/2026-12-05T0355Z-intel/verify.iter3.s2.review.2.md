# review entries/2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce.md against 165652f7afc36a4fbff204ce8d8c8372cbe18017 for 2026-12-05T0355Z-intel: current state and every change whole; collapsed: evidence 3/5, updates 3/4, sections 0/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: 'CVE-2026-90436, Confluence Data Center 1.x to 9.x: Apache Axis remote code execution behind the Remote API when enabled, fixed in 9.2.28 (CVSS 4.0 9.3)'
    5  headline: 'Confluence Data Center: Axis RCE (Remote API on) exploited in the wild, Metasploit module public; update to 9.2.28'
    6  summary: Atlassian's advisory of 2026-11-09 says Apache Axis, which Confluence uses for its XML-RPC and SOAP APIs, has a critical remote-code-execution flaw (CVE-2026-90436, CVSS 4.0 9.3, no privileges or user interaction), exploitable in Confluence Data Center 1.x to 9.x only when the Remote API setting is enabled, which it is not by default for new installations. The fix is 9.2.28; the workaround is to clear the Remote API checkbox without a restart; Atlassian cannot confirm whether instances were affected and asks teams to check them; Rapid7 MDR detected exploitation against a Confluence Data Center server in a customer environment on 2026-11-13, and the same flaw is exploited against N-able N-central servers that embed Axis. Rapid7 dates a public Metasploit module for Confluence to 2026-11-17, and its wrap-up of 2026-12-04 lists the module in the framework release.
    7  discovered_at: '2026-11-11T03:39:30Z'
    8  updated_at: "2026-12-05T04:45:00Z"
    9  event_date: '2026-11-09'
   10  run_id: 2026-11-11T0256Z-intel
   11  priority: high
   12  immediate_action: null
   13  tags:
   14    - vulnerabilities
   15    - pre-auth
   16    - rce
   17    - cisa-kev
   18    - patch-available
   19    - poc-public
   20    - actively-exploited
   21  regions:
   22    - global
   23  sectors: []
   24  entities:
   25    - product:atlassian-confluence-data-center
   26  techniques:
   27    - T1190
   28  affected_products:
   29    - Atlassian Confluence Data Center
   30  cves:
   31    - id: CVE-2026-90436
   32      cvss: '9.3'
   33      epss: '0.01128'
   34      type: rce
   35      vector: zero-click
   36      auth: pre-auth
   37      status:
   38        - exploited
   39        - cisa-kev
   40        - patch-available
   41        - mitigation-only
   42        - poc-public
   43      affected: Confluence Data Center 1.x to 9.x with the Remote API (XML-RPC & SOAP) setting enabled; 10.x not affected; Cloud not affected
   44      fixed: '9.2.28; workaround: clear the Remote API (XML-RPC & SOAP) checkbox'
   45  sources:
   46    - url: https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html
   47      publisher: Atlassian (security advisory CVE-2026-90436)
   48      date: '2026-11-09'
   49      role: primary
   50    - url: https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/
   51      publisher: Rapid7 (emergent threat response)
   52      date: '2026-11-16'
   53      role: primary
   54    - url: https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4427
   55      publisher: BSI CERT-Bund (WID-SEC-2026-4427)
   56      date: '2026-11-10'
   57      role: corroborating
   58    - url: https://openwall.com/lists/oss-security/2026/11/06/12
   59      publisher: Apache Axis project (via oss-security)
   60      date: '2026-11-06'
   61      role: corroborating
   62    - url: https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers
   63      publisher: Huntback
   64      date: '2026-11-12'
   65      role: corroborating
   66    - url: https://previdian.com/VULN-2026-0009
   67      publisher: Previdian
   68      date: '2026-11-12'
   69      role: corroborating
   70    - url: https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/
   71      publisher: BleepingComputer
   72      date: '2026-11-12'
   73      role: corroborating
   74    - url: https://www.cisa.gov/news-events/alerts/2026/11/18/cisa-adds-four-known-exploited-vulnerabilities-catalog
   75      publisher: CISA
   76      date: '2026-11-18'
   77      role: corroborating
   78    - url: https://lists.apache.org/thread/8slf0j9gz35z56t0glt5h0ncwlbn4bdz
   79      publisher: Apache Axis project (announcement thread)
   80      date: '2026-11-06'
   81      role: corroborating
   82    - url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
   83      publisher: Rapid7 (Metasploit wrap-up)
   84      date: '2026-12-04'
   85      role: corroborating
   86  closed_sources: []
   87  evidence:
        … 2 evidence record(s) unchanged since 165652f7afc36a4fbff204ce8d8c8372cbe18017, lines 88-93
   94    - quote: On November 13, 2026, Rapid7 MDR detected exploitation of CVE-2026-90436 against Atlassian Confluence Data Center in a customer environment.
   95      publisher: Rapid7
   96      source_url: https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/
        … 1 evidence record(s) unchanged since 165652f7afc36a4fbff204ce8d8c8372cbe18017, lines 97-99
  100    - quote: 'Adds an exploit module for CVE-2026-90436, an unauthenticated Apache Axis 1 SOAP Fault deserialization vulnerability in Atlassian Confluence Data Center.'
  101      publisher: Rapid7
  102      source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
  103  verification: multi-source
  104  sourcing_note: Atlassian's advisory carries the flaw, score, fixed version and workaround and says nothing about exploitation, and Rapid7 MDR is the only source for the observed Confluence intrusion and for the Metasploit module's date. The N-able N-central exploitation rests on Huntback's count from a mining pool's public rig list and Previdian's honeypot via BleepingComputer, and CISA's KEV listing of 2026-11-18 names neither Confluence nor N-central and no actor.
  105  confidence: high
  106  references: []
  107  deep_dive: false
  108  deep_dive_category: null
  109  org_triage: null
  110  classification:
  111    reliability: A
  112    credibility: 2
  113  watchlist_hit: false
  114  actions:
  115    - On every Confluence Data Center instance, open General Configuration, Further Configuration and clear the Remote API (XML-RPC & SOAP) checkbox now (no restart), confirm the soap-axis1 confluenceservice-v2 servlet path answers HTTP 403, and upgrade to 9.2.28, because Rapid7 MDR responded to a compromised Confluence server on 2026-11-13 and Atlassian asks teams to check instances for compromise.
  116  updates:
  117  … 2026-11-13T03:55:03Z update: The same flaw, CVE-2026-90436, is exploited against N-able N-central servers that embed Apache Axis (Huntback, Previdian); no source reports exploitation of Confluence, and Apache does not expect to release an Axis 1.x fix, so the Remote API setting stays the lever.
  127  … 2026-11-19T05:05:36Z update: CISA added CVE-2026-90436 to its Known Exploited Vulnerabilities catalog on 2026-11-18, naming neither Confluence nor N-able N-central, and Apache's announcement says authentication handlers configured on a service do not protect against the fault and recommends migrating off the end-of-life Axis 1.
  136  … 2026-11-22T14:43:14Z correction internal: The Apache Axis announcement thread was dated 2026-11-01 in its citation and source record; the message is dated 2026-11-06, and both now carry that date.
  144    - at: "2026-12-05T04:45:00Z"
  145      run_id: 2026-12-05T0355Z-intel
  146      type: update
  147      summary: >
  148        Rapid7's emergent-threat post of 2026-11-16 reports that its MDR team detected exploitation of
  149        CVE-2026-90436 against a Confluence Data Center server in a customer environment on 2026-11-13, with
  150        the intrusion's behavior and post-exploitation steps, and dates a public Metasploit module to
  151        2026-11-17. Rapid7's wrap-up of 2026-12-04 lists the same module in the framework release. Earlier
  152        statements that no source reported exploitation of Confluence no longer hold.
  153      fields: [title, headline, summary, tags, cves, sources, evidence, sourcing_note, body, priority, actions, verification]
  154  migrated_from: null
  155  ---
  156  
  157  Atlassian's advisory of 2026-11-09 says Confluence uses the third-party library Apache Axis in its XML-RPC and SOAP APIs and that Apache Axis has published a critical vulnerability, CVE-2026-90436, that allows remote code execution ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)). A Confluence Data Center instance is vulnerable only if the "Remote API (XML-RPC & SOAP)" setting is enabled; the setting has been off by default for new installations since Confluence 3.0 and the feature was removed in Confluence 10.0, so 10.x is not affected, nor is Confluence Cloud ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)). Atlassian scores the flaw 9.3 (CVSS 4.0, network vector, no privileges, no user interaction), lists Confluence Data Center 1.x to 9.x as affected and 9.2.28 as the fixed version ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)). If patching must wait, clearing the Remote API checkbox needs no restart, and a request to the soap-axis1 confluenceservice-v2 servlet path should then answer HTTP 403. Atlassian says it "cannot confirm if your instances have been affected" and asks teams to check affected instances for compromise ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)); BSI CERT-Bund's bulletin rates the issue critical and its second revision notes that an exploit was added (translated from German) ([BSI CERT-Bund, 2026-11-10](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4427)). Rapid7 MDR detected exploitation of the flaw against a Confluence Data Center server in a customer environment on 2026-11-13 ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). The Apache Axis project says the flaw allows unauthenticated remote class instantiation through a SOAP fault and that it does not expect to release an Axis 1.x fix ([Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12)), and the same flaw is exploited against on-premises N-able N-central servers ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers); [Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009); [BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/)).
  158  
  159  **Exposure:** a Data Center instance on any 9.x or earlier release, with 9.2.28 the only fixed version listed, whose Remote API (XML-RPC & SOAP) setting is ticked; the setting sits under General Configuration, Further Configuration.
  160  
  161  **Detection:** web access logs for requests to the soap-axis1 servlet path and the XML-RPC endpoint from unexpected sources, and child processes of the Confluence JVM that the application does not normally start. Rapid7 MDR saw unauthenticated POST requests to the soap-axis1 confluenceservice-v2 servlet path each answered with HTTP 500, followed within seconds by Bash and curl started by Confluence's Java process as the confluence service account ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). After a suspected compromise, check what Confluence stores: Rapid7 saw database reads with Confluence's own credentials, attachments named for credentials and keys read, Crowd API queries with a Confluence application credential, an AS-REP roasting attempt against a domain controller and, about twelve hours in, a Microsoft 365 sign-in by an integration service account using legacy authentication ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)).
  162  
  163  **Defender takeaway:** switch the Remote API off today and upgrade to 9.2.28, because Rapid7 MDR responded to a compromised Confluence server on 2026-11-13 ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)); for any instance that had the API enabled and was reachable from untrusted networks, review the access logs and treat the credentials Confluence stores as exposed until the review clears it, since the access Rapid7 observed relied on them ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)).
  164  
  165  ## Update — 2026-11-13T03:55:03Z
  166  
  167  The same flaw, CVE-2026-90436, is now exploited against another product: it is the first stage of the 4EverAble2Shell chain on N-able N-central servers, followed by a separate root escalation ([BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/)). Huntback counts at least 21 production N-central servers running a cryptominer after a crafted SOAP fault sent to the Apache Axis endpoint ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)), and Previdian's honeypot recorded attempts at the chain ([Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009)). The Apache Axis project says it does not expect to release an Axis 1.x fix ([Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12)), so a Confluence instance with the Remote API ticked relies on Atlassian's 9.2.28 or on switching the setting off.
  168  
  169  ## Update — 2026-11-19T05:05:36Z
  170  
  171  CISA added CVE-2026-90436 to its Known Exploited Vulnerabilities catalog on 2026-11-18 on evidence of active exploitation, naming neither Confluence nor N-able N-central and no actor ([CISA, 2026-11-18](https://www.cisa.gov/news-events/alerts/2026/11/18/cisa-adds-four-known-exploited-vulnerabilities-catalog)). Apache's announcement adds that the fault is parsed while the engine resolves the target service, before any per-service handler chain runs, so authentication handlers configured on a service do not protect against it, and recommends migrating from the end-of-life Axis 1 to a different SOAP engine such as Apache Axis 2/Java ([Apache Axis project, 2026-11-06](https://lists.apache.org/thread/8slf0j9gz35z56t0glt5h0ncwlbn4bdz)). Atlassian's advisory is unchanged and still says it cannot confirm whether instances were affected ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)).
  172  
  173  ## Update — 2026-12-05T04:45:00Z
  174  
  175  Rapid7's emergent-threat post of 2026-11-16, updated 2026-11-19, says its MDR team responded on 2026-11-13 to a surge of alerts on abnormal child processes launched by a Confluence Data Center server in a customer environment, and that CVE-2026-90436 is exploited in the wild against both Confluence Data Center and N-able N-central ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). The access logs showed unauthenticated POST requests to the soap-axis1 confluenceservice-v2 servlet path, each answered with HTTP 500, and within seconds Confluence's Java process launched Bash and curl as the confluence service account ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). From that foothold the attacker enumerated the host, Confluence configuration, encryption keys and database settings, authenticated to MySQL with Confluence's own credentials and queried page bodies, application links and attachments named for credentials, tokens, VPN configurations and private keys ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). It also queried the Atlassian Crowd API with a Confluence application credential, attempted an AS-REP roast against a domain controller without success, used an acquired service-account credential against a production cloud data warehouse about four hours in, and signed in to Microsoft 365 as an integration service account with legacy authentication about twelve hours in ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). Rapid7 recommends remediating exposed systems on an emergency basis outside normal patching cycles ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)).
  176  
  177  The same post dates a Metasploit module for Confluence to 2026-11-17 and links pull request 22153 ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)), and Rapid7's Metasploit wrap-up of 2026-12-04 lists that pull request among the release's modules, describing it as an exploit for an unauthenticated Apache Axis 1 SOAP Fault deserialization vulnerability in Confluence Data Center ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). Rapid7 lists it among six Emergent Threat Response modules covering actively exploited vulnerabilities across Cisco, Atlassian and Zimbra products ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). The wrap-up's description of the module names no affected versions and does not mention the Remote API setting ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)), which Atlassian's advisory of 2026-11-09 still names as the condition for the flaw ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)); Rapid7's post says the module works against instances with the Remote API enabled ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 165652f7afc36a4fbff204ce8d8c8372cbe18017: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -4,3 +4,3 @@ kind: vulnerability
title: 'CVE-2026-90436,[-Atlassian-] Confluence Data Center 1.x to 9.x: {+Apache Axis+} remote code execution[-through the bundled Apache Axis-] behind the Remote API[-(XML-RPC and SOAP)-] when [-that API is enabled;-]{+enabled,+} fixed in [-9.2.28, Confluence 10 not affected-]{+9.2.28+} (CVSS 4.0 9.3)'
headline: 'Confluence Data Center: Axis RCE (Remote API on)[-now-] exploited in [-N-able N-central;-]{+the wild, Metasploit module public;+} update to [-9.2.28 or disable it'-]{+9.2.28'+}
summary: Atlassian's advisory of 2026-11-09 says Apache Axis, which Confluence uses for its XML-RPC and SOAP APIs, has a critical remote-code-execution flaw (CVE-2026-90436, CVSS 4.0 9.3, no privileges or user interaction), exploitable in Confluence Data Center 1.x to 9.x only when the Remote API setting is enabled, which it is not by default for new installations. The fix is 9.2.28; the workaround is to clear the Remote API checkbox without a restart; Atlassian cannot confirm whether instances were affected and asks teams to check them; [-no source reports-]{+Rapid7 MDR detected+} exploitation [-of Confluence, but-]{+against a Confluence Data Center server in a customer environment on 2026-11-13, and+} the same flaw is exploited against N-able N-central servers that embed Axis. {+Rapid7 dates a public Metasploit module for Confluence to 2026-11-17, and its wrap-up of 2026-12-04 lists the module in the framework release.+}
@@ -8 +8 @@ discovered_at: '2026-11-11T03:39:30Z'
updated_at: [-'2026-11-19T05:05:36Z'-]{+"2026-12-05T04:45:00Z"+}
@@ -11 +11 @@ run_id: 2026-11-11T0256Z-intel
priority: [-notable-]{+high+}
@@ -18,0 +19,2 @@ tags:
  {+- poc-public+}
{+  - actively-exploited+}
@@ -39,0 +42 @@ cves:
      {+- poc-public+}
@@ -46,0 +50,4 @@ sources:
  {+- url: https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/+}
{+    publisher: Rapid7 (emergent threat response)+}
{+    date: '2026-11-16'+}
{+    role: primary+}
@@ -74,0 +82,4 @@ sources:
  {+- url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release+}
{+    publisher: Rapid7 (Metasploit wrap-up)+}
{+    date: '2026-12-04'+}
{+    role: corroborating+}
@@ -82,0 +94,3 @@ evidence:
  {+- quote: On November 13, 2026, Rapid7 MDR detected exploitation of CVE-2026-90436 against Atlassian Confluence Data Center in a customer environment.+}
{+    publisher: Rapid7+}
{+    source_url: https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/+}
@@ -86,2 +100,5 @@ evidence:
  {+- quote: 'Adds an exploit module for CVE-2026-90436, an unauthenticated Apache Axis 1 SOAP Fault deserialization vulnerability in Atlassian Confluence Data Center.'+}
{+    publisher: Rapid7+}
{+    source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release+}
verification: [-single-source-]{+multi-source+}
sourcing_note: Atlassian's advisory carries the flaw, score, fixed version and [-workaround; BSI CERT-Bund lists the same advisory-]{+workaround+} and[-is a restatement. Atlassian's advisory-] says nothing about [-exploitation-]{+exploitation,+} and [-no-]{+Rapid7 MDR is the only+} source[-reports any against Confluence; its request to check affected instances-] for[-compromise is a precaution-] the [-advisory does not explain.-]{+observed Confluence intrusion and for the Metasploit module's date.+} The[-exploitation reported against-] N-able N-central {+exploitation+} rests on Huntback's count from a mining pool's public rig list and[-on-] Previdian's [-honeypot, relayed by-]{+honeypot via+} BleepingComputer, and [-CISA added the CVE to its Known Exploited Vulnerabilities catalog on 2026-11-18, naming-]{+CISA's KEV listing of 2026-11-18 names+} neither Confluence nor[-N-able-] N-central and no actor.
@@ -98 +115 @@ actions:
  - On every Confluence Data Center instance, open General Configuration, Further Configuration and clear the Remote API (XML-RPC & SOAP) checkbox now (no restart), confirm the soap-axis1 confluenceservice-v2 servlet path answers HTTP 403, and upgrade to 9.2.28, because [-Atlassian cannot confirm whether instances were affected-]{+Rapid7 MDR responded to a compromised Confluence server on 2026-11-13+} and {+Atlassian+} asks teams to check [-them-]{+instances+} for compromise.
@@ -126,0 +144,10 @@ updates:
  {+- at: "2026-12-05T04:45:00Z"+}
{+    run_id: 2026-12-05T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Rapid7's emergent-threat post of 2026-11-16 reports that its MDR team detected exploitation of+}
{+      CVE-2026-90436 against a Confluence Data Center server in a customer environment on 2026-11-13, with+}
{+      the intrusion's behavior and post-exploitation steps, and dates a public Metasploit module to+}
{+      2026-11-17. Rapid7's wrap-up of 2026-12-04 lists the same module in the framework release. Earlier+}
{+      statements that no source reported exploitation of Confluence no longer hold.+}
{+    fields: [title, headline, summary, tags, cves, sources, evidence, sourcing_note, body, priority, actions, verification]+}
@@ -130 +157 @@ migrated_from: null
Atlassian's advisory of 2026-11-09 says Confluence uses the third-party library Apache Axis in its XML-RPC and SOAP APIs and that Apache Axis has published a critical vulnerability, CVE-2026-90436, that allows remote code execution ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)). A Confluence Data Center instance is vulnerable only if the "Remote API (XML-RPC & SOAP)" setting is enabled; the setting has been off by default for new installations since Confluence 3.0 and the feature was removed in Confluence 10.0, so 10.x is not affected, nor is Confluence Cloud ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)). Atlassian scores the flaw 9.3 (CVSS 4.0, network vector, no privileges, no user interaction), lists Confluence Data Center 1.x to 9.x as affected and 9.2.28 as the fixed version ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)). If patching must wait, clearing the Remote API checkbox needs no restart, and a request to the soap-axis1 confluenceservice-v2 servlet path should then answer HTTP 403. Atlassian says it "cannot confirm if your instances have been affected" and asks teams to check affected instances for compromise ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html));[-no source reports exploitation of Confluence, and-] BSI CERT-Bund's bulletin rates the issue critical and its second revision notes that an exploit was added (translated from German) ([BSI CERT-Bund, 2026-11-10](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4427)). {+Rapid7 MDR detected exploitation of the flaw against a Confluence Data Center server in a customer environment on 2026-11-13 ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)).+} The Apache Axis project says the flaw allows unauthenticated remote class instantiation through a SOAP fault and that it does not expect to release an Axis 1.x fix ([Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12)), and the same flaw is exploited against on-premises N-able N-central servers ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers); [Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009); [BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/)).
@@ -134 +161 @@ Atlassian's advisory of 2026-11-09 says Confluence uses the third-party library
**Detection:** web access logs for requests to the soap-axis1 servlet path and the XML-RPC endpoint from unexpected sources, and child processes of the Confluence JVM that the application does not normally [-start; this is an inference from-]{+start. Rapid7 MDR saw unauthenticated POST requests to+} the [-attack mechanics, not-]{+soap-axis1 confluenceservice-v2 servlet path each answered with HTTP 500, followed within seconds by Bash and curl started by Confluence's Java process as the confluence service account ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). After+} a [-source statement.-]{+suspected compromise, check what Confluence stores: Rapid7 saw database reads with Confluence's own credentials, attachments named for credentials and keys read, Crowd API queries with a Confluence application credential, an AS-REP roasting attempt against a domain controller and, about twelve hours in, a Microsoft 365 sign-in by an integration service account using legacy authentication ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)).+}
@@ -136 +163 @@ Atlassian's advisory of 2026-11-09 says Confluence uses the third-party library
**Defender takeaway:** switch the Remote API off today and upgrade to 9.2.28, because [-the flaw is already exploited against another product's embedded Axis; because Atlassian asks for-]{+Rapid7 MDR responded to+} a [-compromise check, review the access logs of-]{+compromised Confluence server on 2026-11-13 ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)); for+} any instance that had the API enabled and was reachable from untrusted [-networks.-]{+networks, review the access logs and treat the credentials Confluence stores as exposed until the review clears it, since the access Rapid7 observed relied on them ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)).+}
@@ -140 +167 @@ Atlassian's advisory of 2026-11-09 says Confluence uses the third-party library
The same flaw, CVE-2026-90436, is now exploited against another product: it is the first stage of the 4EverAble2Shell chain on N-able N-central servers, followed by a separate root escalation ([BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/)). Huntback counts at least 21 production N-central servers running a cryptominer after a crafted SOAP fault sent to the Apache Axis endpoint ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers)), and Previdian's honeypot recorded attempts at the chain ([Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009)).[-No source reports exploitation of Confluence.-] The Apache Axis project says it does not expect to release an Axis 1.x fix ([Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12)), so a Confluence instance with the Remote API ticked relies on Atlassian's 9.2.28 or on switching the setting off.
@@ -144 +171,7 @@ The same flaw, CVE-2026-90436, is now exploited against another product: it is t
CISA added CVE-2026-90436 to its Known Exploited Vulnerabilities catalog on 2026-11-18 on evidence of active exploitation, naming neither Confluence nor N-able N-central and no [-actor; the exploitation reported so far is against N-able N-central, not Confluence-]{+actor+} ([CISA, 2026-11-18](https://www.cisa.gov/news-events/alerts/2026/11/18/cisa-adds-four-known-exploited-vulnerabilities-catalog)). Apache's announcement adds that the fault is parsed while the engine resolves the target service, before any per-service handler chain runs, so authentication handlers configured on a service do not protect against it, and recommends migrating from the end-of-life Axis 1 to a different SOAP engine such as Apache Axis 2/Java ([Apache Axis project, 2026-11-06](https://lists.apache.org/thread/8slf0j9gz35z56t0glt5h0ncwlbn4bdz)). Atlassian's advisory is unchanged and still says it cannot confirm whether instances were affected ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)).

{+## Update — 2026-12-05T04:45:00Z+}

{+Rapid7's emergent-threat post of 2026-11-16, updated 2026-11-19, says its MDR team responded on 2026-11-13 to a surge of alerts on abnormal child processes launched by a Confluence Data Center server in a customer environment, and that CVE-2026-90436 is exploited in the wild against both Confluence Data Center and N-able N-central ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). The access logs showed unauthenticated POST requests to the soap-axis1 confluenceservice-v2 servlet path, each answered with HTTP 500, and within seconds Confluence's Java process launched Bash and curl as the confluence service account ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). From that foothold the attacker enumerated the host, Confluence configuration, encryption keys and database settings, authenticated to MySQL with Confluence's own credentials and queried page bodies, application links and attachments named for credentials, tokens, VPN configurations and private keys ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). It also queried the Atlassian Crowd API with a Confluence application credential, attempted an AS-REP roast against a domain controller without success, used an acquired service-account credential against a production cloud data warehouse about four hours in, and signed in to Microsoft 365 as an integration service account with legacy authentication about twelve hours in ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)). Rapid7 recommends remediating exposed systems on an emergency basis outside normal patching cycles ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)).+}

{+The same post dates a Metasploit module for Confluence to 2026-11-17 and links pull request 22153 ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)), and Rapid7's Metasploit wrap-up of 2026-12-04 lists that pull request among the release's modules, describing it as an exploit for an unauthenticated Apache Axis 1 SOAP Fault deserialization vulnerability in Confluence Data Center ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). Rapid7 lists it among six Emergent Threat Response modules covering actively exploited vulnerabilities across Cisco, Atlassian and Zimbra products ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). The wrap-up's description of the module names no affected versions and does not mention the Remote API setting ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)), which Atlassian's advisory of 2026-11-09 still names as the condition for the flaw ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)); Rapid7's post says the module works against instances with the Remote API enabled ([Rapid7, 2026-11-16](https://www.rapid7.com/blog/post/etr-rapid7-detected-exploitation-of-cve-2026-90436-against-atlassian-confluence-data-center-n-able-n-central-also-exploited/)).+}
