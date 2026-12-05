# review entries/2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce.md against 165652f7afc36a4fbff204ce8d8c8372cbe18017 for 2026-12-05T0355Z-intel: current state and every change whole; collapsed: evidence 3/4, updates 3/4, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: 'CVE-2026-90436, Confluence Data Center 1.x to 9.x: Apache Axis remote code execution behind the Remote API when enabled, fixed in 9.2.28 (CVSS 4.0 9.3)'
    5  headline: 'Confluence Data Center: Axis RCE (Remote API on) exploited in N-central, now a Metasploit module; update to 9.2.28'
    6  summary: Atlassian's advisory of 2026-11-09 says Apache Axis, which Confluence uses for its XML-RPC and SOAP APIs, has a critical remote-code-execution flaw (CVE-2026-90436, CVSS 4.0 9.3, no privileges or user interaction), exploitable in Confluence Data Center 1.x to 9.x only when the Remote API setting is enabled, which it is not by default for new installations. The fix is 9.2.28; the workaround is to clear the Remote API checkbox without a restart; Atlassian cannot confirm whether instances were affected and asks teams to check them; no source reports exploitation of Confluence, but the same flaw is exploited against N-able N-central servers that embed Axis. Rapid7's Metasploit wrap-up of 2026-12-04 adds a public exploit module for the flaw.
    7  discovered_at: '2026-11-11T03:39:30Z'
    8  updated_at: "2026-12-05T04:45:00Z"
    9  event_date: '2026-11-09'
   10  run_id: 2026-11-11T0256Z-intel
   11  priority: notable
   12  immediate_action: null
   13  tags:
   14    - vulnerabilities
   15    - pre-auth
   16    - rce
   17    - cisa-kev
   18    - patch-available
   19    - poc-public
   20  regions:
   21    - global
   22  sectors: []
   23  entities:
   24    - product:atlassian-confluence-data-center
   25  techniques:
   26    - T1190
   27  affected_products:
   28    - Atlassian Confluence Data Center
   29  cves:
   30    - id: CVE-2026-90436
   31      cvss: '9.3'
   32      epss: '0.01128'
   33      type: rce
   34      vector: zero-click
   35      auth: pre-auth
   36      status:
   37        - exploited
   38        - cisa-kev
   39        - patch-available
   40        - mitigation-only
   41        - poc-public
   42      affected: Confluence Data Center 1.x to 9.x with the Remote API (XML-RPC & SOAP) setting enabled; 10.x not affected; Cloud not affected
   43      fixed: '9.2.28; workaround: clear the Remote API (XML-RPC & SOAP) checkbox'
   44  sources:
   45    - url: https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html
   46      publisher: Atlassian (security advisory CVE-2026-90436)
   47      date: '2026-11-09'
   48      role: primary
   49    - url: https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4427
   50      publisher: BSI CERT-Bund (WID-SEC-2026-4427)
   51      date: '2026-11-10'
   52      role: corroborating
   53    - url: https://openwall.com/lists/oss-security/2026/11/06/12
   54      publisher: Apache Axis project (via oss-security)
   55      date: '2026-11-06'
   56      role: corroborating
   57    - url: https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers
   58      publisher: Huntback
   59      date: '2026-11-12'
   60      role: corroborating
   61    - url: https://previdian.com/VULN-2026-0009
   62      publisher: Previdian
   63      date: '2026-11-12'
   64      role: corroborating
   65    - url: https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/
   66      publisher: BleepingComputer
   67      date: '2026-11-12'
   68      role: corroborating
   69    - url: https://www.cisa.gov/news-events/alerts/2026/11/18/cisa-adds-four-known-exploited-vulnerabilities-catalog
   70      publisher: CISA
   71      date: '2026-11-18'
   72      role: corroborating
   73    - url: https://lists.apache.org/thread/8slf0j9gz35z56t0glt5h0ncwlbn4bdz
   74      publisher: Apache Axis project (announcement thread)
   75      date: '2026-11-06'
   76      role: corroborating
   77    - url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
   78      publisher: Rapid7 (Metasploit wrap-up)
   79      date: '2026-12-04'
   80      role: corroborating
   81  closed_sources: []
   82  evidence:
        … 3 evidence record(s) unchanged since 165652f7afc36a4fbff204ce8d8c8372cbe18017, lines 83-91
   92    - quote: 'Adds an exploit module for CVE-2026-90436, an unauthenticated Apache Axis 1 SOAP Fault deserialization vulnerability in Atlassian Confluence Data Center.'
   93      publisher: Rapid7
   94      source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release
   95  verification: single-source
   96  sourcing_note: Atlassian's advisory carries the flaw, score, fixed version and workaround and says nothing about exploitation, BSI CERT-Bund restates it, and Rapid7 is the only source for the Metasploit module. The exploitation reported against N-able N-central rests on Huntback's count from a mining pool's public rig list and Previdian's honeypot via BleepingComputer, no source reports it against Confluence, and CISA's KEV listing of 2026-11-18 names neither product nor an actor.
   97  confidence: high
   98  references: []
   99  deep_dive: false
  100  deep_dive_category: null
  101  org_triage: null
  102  classification:
  103    reliability: A
  104    credibility: 2
  105  watchlist_hit: false
  106  actions:
  107    - On every Confluence Data Center instance, open General Configuration, Further Configuration and clear the Remote API (XML-RPC & SOAP) checkbox now (no restart), confirm the soap-axis1 confluenceservice-v2 servlet path answers HTTP 403, and upgrade to 9.2.28, because Atlassian cannot confirm whether instances were affected and asks teams to check them for compromise.
  108  updates:
  109  … 2026-11-13T03:55:03Z update: The same flaw, CVE-2026-90436, is exploited against N-able N-central servers that embed Apache Axis (Huntback, Previdian); no source reports exploitation of Confluence, and Apache does not expect to release an Axis 1.x fix, so the Remote API setting stays the lever.
  119  … 2026-11-19T05:05:36Z update: CISA added CVE-2026-90436 to its Known Exploited Vulnerabilities catalog on 2026-11-18, naming neither Confluence nor N-able N-central, and Apache's announcement says authentication handlers configured on a service do not protect against the fault and recommends migrating off the end-of-life Axis 1.
  128  … 2026-11-22T14:43:14Z correction internal: The Apache Axis announcement thread was dated 2026-11-01 in its citation and source record; the message is dated 2026-11-06, and both now carry that date.
  136    - at: "2026-12-05T04:45:00Z"
  137      run_id: 2026-12-05T0355Z-intel
  138      type: update
  139      summary: >
  140        Rapid7's Metasploit wrap-up of 2026-12-04 adds a public exploit module for CVE-2026-90436, described
  141        as an unauthenticated Apache Axis 1 SOAP Fault deserialization flaw in Confluence Data Center.
  142      fields: [title, headline, summary, tags, cves, sources, evidence, sourcing_note, body]
  143  migrated_from: null
  144  ---
  145  
  146  Atlassian's advisory of 2026-11-09 says Confluence uses the third-party library Apache Axis in its XML-RPC and SOAP APIs and that Apache Axis has published a critical vulnerability, CVE-2026-90436, that allows remote code execution ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)). A Confluence Data Center instance is vulnerable only if the "Remote API (XML-RPC & SOAP)" setting is enabled; the setting has been off by default for new installations since Confluence 3.0 and the feature was removed in Confluence 10.0, so 10.x is not affected, nor is Confluence Cloud ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)). Atlassian scores the flaw 9.3 (CVSS 4.0, network vector, no privileges, no user interaction), lists Confluence Data Center 1.x to 9.x as affected and 9.2.28 as the fixed version ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)). If patching must wait, clearing the Remote API checkbox needs no restart, and a request to the soap-axis1 confluenceservice-v2 servlet path should then answer HTTP 403. Atlassian says it "cannot confirm if your instances have been affected" and asks teams to check affected instances for compromise ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)); no source reports exploitation of Confluence, and BSI CERT-Bund's bulletin rates the issue critical and its second revision notes that an exploit was added (translated from German) ([BSI CERT-Bund, 2026-11-10](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4427)). The Apache Axis project says the flaw allows unauthenticated remote class instantiation through a SOAP fault and that it does not expect to release an Axis 1.x fix ([Apache Axis project, 2026-11-06](https://openwall.com/lists/oss-security/2026/11/06/12)), and the same flaw is exploited against on-premises N-able N-central servers ([Huntback, 2026-11-12](https://huntback.io/blog/ncentral-4everable2shell-miners-on-live-servers); [Previdian, 2026-11-12](https://previdian.com/VULN-2026-0009); [BleepingComputer, 2026-11-12](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/)).
  147  
  148  **Exposure:** a Data Center instance on any 9.x or earlier release, with 9.2.28 the only fixed version listed, whose Remote API (XML-RPC & SOAP) setting is ticked; the setting sits under General Configuration, Further Configuration.
  149  
  150  **Detection:** web access logs for requests to the soap-axis1 servlet path and the XML-RPC endpoint from unexpected sources, and child processes of the Confluence JVM that the application does not normally start; this is an inference from the attack mechanics, not a source statement.
  151  
  152  **Defender takeaway:** switch the Remote API off today and upgrade to 9.2.28, because the flaw is already exploited against another product's embedded Axis; because Atlassian asks for a compromise check, review the access logs of any instance that had the API enabled and was reachable from untrusted networks.
  153  
  154  ## Update — 2026-11-13T03:55:03Z   … unchanged since 165652f7afc36a4fbff204ce8d8c8372cbe18017, 109 words, lines 154-157
  158  ## Update — 2026-11-19T05:05:36Z   … unchanged since 165652f7afc36a4fbff204ce8d8c8372cbe18017, 109 words, lines 158-161
  162  ## Update — 2026-12-05T04:45:00Z
  163  
  164  Rapid7's Metasploit wrap-up of 2026-12-04 adds an exploit module for CVE-2026-90436, path multi/http/atlassian_confluence_rce_cve_2026_90436, which it describes as an unauthenticated Apache Axis 1 SOAP Fault deserialization vulnerability in Confluence Data Center ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). Rapid7 lists it among six Emergent Threat Response modules covering actively exploited vulnerabilities across Cisco, Atlassian and Zimbra products ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). The wrap-up's description of the module names no affected versions and does not mention the Remote API setting ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)), which Atlassian's advisory of 2026-11-09 still names as the condition for the flaw ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 165652f7afc36a4fbff204ce8d8c8372cbe18017: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -4,3 +4,3 @@ kind: vulnerability
title: 'CVE-2026-90436,[-Atlassian-] Confluence Data Center 1.x to 9.x: {+Apache Axis+} remote code execution[-through the bundled Apache Axis-] behind the Remote API[-(XML-RPC and SOAP)-] when [-that API is enabled;-]{+enabled,+} fixed in [-9.2.28, Confluence 10 not affected-]{+9.2.28+} (CVSS 4.0 9.3)'
headline: 'Confluence Data Center: Axis RCE (Remote API on)[-now-] exploited in [-N-able N-central;-]{+N-central, now a Metasploit module;+} update to [-9.2.28 or disable it'-]{+9.2.28'+}
summary: Atlassian's advisory of 2026-11-09 says Apache Axis, which Confluence uses for its XML-RPC and SOAP APIs, has a critical remote-code-execution flaw (CVE-2026-90436, CVSS 4.0 9.3, no privileges or user interaction), exploitable in Confluence Data Center 1.x to 9.x only when the Remote API setting is enabled, which it is not by default for new installations. The fix is 9.2.28; the workaround is to clear the Remote API checkbox without a restart; Atlassian cannot confirm whether instances were affected and asks teams to check them; no source reports exploitation of Confluence, but the same flaw is exploited against N-able N-central servers that embed Axis. {+Rapid7's Metasploit wrap-up of 2026-12-04 adds a public exploit module for the flaw.+}
@@ -8 +8 @@ discovered_at: '2026-11-11T03:39:30Z'
updated_at: [-'2026-11-19T05:05:36Z'-]{+"2026-12-05T04:45:00Z"+}
@@ -18,0 +19 @@ tags:
  {+- poc-public+}
@@ -39,0 +41 @@ cves:
      {+- poc-public+}
@@ -74,0 +77,4 @@ sources:
  {+- url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release+}
{+    publisher: Rapid7 (Metasploit wrap-up)+}
{+    date: '2026-12-04'+}
{+    role: corroborating+}
@@ -85,0 +92,3 @@ evidence:
  {+- quote: 'Adds an exploit module for CVE-2026-90436, an unauthenticated Apache Axis 1 SOAP Fault deserialization vulnerability in Atlassian Confluence Data Center.'+}
{+    publisher: Rapid7+}
{+    source_url: https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release+}
@@ -87 +96 @@ verification: single-source
sourcing_note: Atlassian's advisory carries the flaw, score, fixed version and [-workaround; BSI CERT-Bund lists the same advisory-]{+workaround+} and[-is a restatement. Atlassian's advisory-] says nothing about [-exploitation-]{+exploitation, BSI CERT-Bund restates it,+} and [-no-]{+Rapid7 is the only+} source[-reports any against Confluence; its request to check affected instances-] for[-compromise is a precaution-] the [-advisory does not explain.-]{+Metasploit module.+} The exploitation reported against N-able N-central rests on Huntback's count from a mining pool's public rig list and[-on-] Previdian's [-honeypot, relayed by-]{+honeypot via+} BleepingComputer, {+no source reports it against Confluence,+} and [-CISA added the CVE to its Known Exploited Vulnerabilities catalog on 2026-11-18, naming-]{+CISA's KEV listing of 2026-11-18 names+} neither [-Confluence-]{+product+} nor [-N-able N-central and no-]{+an+} actor.
@@ -126,0 +136,7 @@ updates:
  {+- at: "2026-12-05T04:45:00Z"+}
{+    run_id: 2026-12-05T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Rapid7's Metasploit wrap-up of 2026-12-04 adds a public exploit module for CVE-2026-90436, described+}
{+      as an unauthenticated Apache Axis 1 SOAP Fault deserialization flaw in Confluence Data Center.+}
{+    fields: [title, headline, summary, tags, cves, sources, evidence, sourcing_note, body]+}
@@ -144,0 +161,4 @@ CISA added CVE-2026-90436 to its Known Exploited Vulnerabilities catalog on 2026

{+## Update — 2026-12-05T04:45:00Z+}

{+Rapid7's Metasploit wrap-up of 2026-12-04 adds an exploit module for CVE-2026-90436, path multi/http/atlassian_confluence_rce_cve_2026_90436, which it describes as an unauthenticated Apache Axis 1 SOAP Fault deserialization vulnerability in Confluence Data Center ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). Rapid7 lists it among six Emergent Threat Response modules covering actively exploited vulnerabilities across Cisco, Atlassian and Zimbra products ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)). The wrap-up's description of the module names no affected versions and does not mention the Remote API setting ([Rapid7, 2026-12-04](https://www.rapid7.com/blog/post/pt-cisco-atlassian-and-zimbra-etr-coverage-in-a-15-module-release)), which Atlassian's advisory of 2026-11-09 still names as the condition for the flaw ([Atlassian, 2026-11-09](https://confluence.atlassian.com/security/cve-2026-90436-remote-code-execution-in-confluence-data-center-and-server-1874560038.html)).+}
