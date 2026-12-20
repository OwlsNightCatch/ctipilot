# review entries/2026-11-25/greynoise-gt13-check-point-management-servers.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 6/6, evidence 3/3, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "GreyNoise GT13: an unattributed actor that GreyNoise believes used LLM tooling held persistent access to 24 Check Point Security Management servers in at least 22 organisations, government among them, using CVE-2026-16232 and a Rejetto HFS relay hijacked through CVE-2026-61500"
    5  headline: "GT13 held access to Check Point management servers in at least 22 organisations into November; check audit logs"
    6  summary: >
    7    GreyNoise reports that an actor it tracks as GT13 had persistent access to 24 Check Point Security Management servers in at least 22 organisations in 17 countries and territories, not Switzerland, government among seven named sectors, with confirmed activity from 2026-10-17 to 2026-11-02. The actor used a script for the SmartConsole authentication bypass CVE-2026-16232, which Check Point confirms and which has been fixed since July, to launch over 100 management tasks, copying the firewall database and the certificate authority. GreyNoise does not know how the actor first got in or who it is, and expects the campaign to be ongoing.
    8  discovered_at: "2026-11-25T04:38:00Z"
    9  updated_at: null
   10  event_date: "2026-11-23"
   11  run_id: 2026-11-25T0356Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [ai-abuse, actively-exploited, auth-bypass, cisa-kev]
   15  regions: [global]
   16  sectors: [public-sector, finance, energy, transport, manufacturing]
   17  entities: [actor:gt13, product:check-point-security-management-server, product:check-point-smartconsole, product:rejetto-hfs]
   18  techniques: [T1190, T1606.001, T1098.004, T1572, T1046, T1110.003, T1090.003, T1584.004, T1686.002, T1105, T1059.006]
   19  affected_products: ["Check Point Security Management Server", "Rejetto HFS"]
   20  cves:
   21    - id: CVE-2026-16232
   22      cvss: "9.3"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, cisa-kev, poc-public, patch-available]
   28      affected: "Security Management and Multi-Domain Security Management R82.10, R82, R81.20 (R81.10 and R81 end of support), with Trusted Clients unrestricted"
   29      fixed: "Jumbo Hotfix Accumulator: R82.10 from Take 36, R82 from Take 118, R81.20 from Take 158"
   30    - id: CVE-2026-61500
   31      cvss: "9.3"
   32      epss: null
   33      type: auth-bypass
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [exploited, patch-available, cisa-kev]
   37      affected: "Rejetto HFS 3.0.0 to below 3.2.1"
   38      fixed: "3.2.1"
   39  sources:
        … 6 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 40-63
   64  closed_sources: []
   65  evidence:
        … 3 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 66-74
   75  verification: single-source
   76  sourcing_note: "GreyNoise is the only first-hand observer of the campaign. Check Point's reply, quoted by BleepingComputer on 2026-11-25, confirms only that CVE-2026-16232 was used and does not confirm the victim count, persistence or the relay. CVE-2026-16232's 9.3 is Check Point's own score. GreyNoise's belief that the actor used LLM and agentic tooling is its own assessment; BleepingComputer's reading that the activity resembled cyberespionage is the outlet's, not GreyNoise's."
   77  confidence: medium
   78  references:
   79    - 2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232
   80    - 2026-07-13/rejetto-hfs-session-forgery-prng-rce-cve-2026-61500
   81  deep_dive: false
   82  deep_dive_category: null
   83  org_triage: null
   84  classification:
   85    reliability: B
   86    credibility: 2
   87  watchlist_hit: false
   88  actions:
   89    - "On every Check Point Security Management and Multi-Domain Security Management server, confirm the Jumbo Hotfix Accumulator is installed (R82.10 from Take 36, R82 from Take 118, R81.20 from Take 158), limit Trusted Clients to named administrator addresses, then search the Audit Logs View for \"Authentication method: Password based application token\" and for any unrecognised administrator name or source address; on a hit, treat the server as compromised, check /etc/ld.so.preload and unfamiliar SSH private keys and treat the firewall database, the internal CA and stored credentials as stolen, because GreyNoise saw the actor copy them from multiple servers and a patch does not evict that access."
   90  updates:
   91  … 2026-12-10T04:57:29Z improvement: GreyNoise's post also lists CVE-2025-5777 (Citrix NetScaler), CVE-2024-21893 (Ivanti), CVE-2026-41089 (Windows NetLogon) and CVE-2026-98432 (Linux IPv4 use-after-free) among the flaws GT13 used or attempted to exploit, without saying which succeeded; for CVE-2026-98432 the actor ran a script on its relay host to check for the bug and then tried to drop IPv4 packets carrying IP options with nftables.
  101  … 2026-12-13T15:25:37Z correction: GreyNoise's count is at least 22 organisations and 24 Check Point Security Management servers: the hedge applies to the organisation count, while the server count is stated flatly. CISA added CVE-2026-61500, the Rejetto HFS flaw used to hijack the relay, to its KEV catalogue on 2026-11-30.
  109    - at: "2026-12-20T15:36:31Z"
  110      run_id: 2026-12-20T1406Z-audit
  111      type: correction
  112      summary: >
  113        GreyNoise reports access up to its last visibility on 2026-11-02 and names seven sectors in an open
  114        list, so the headline speaks of access held, not held now, and the summary says named sectors.
  115      fields: [headline, summary, body]
  116  migrated_from: null
  117  ---
  118  
  119  GreyNoise reports an intrusion campaign it tracks as GT13 against Check Point Security Management servers: at least 22 organisations and 24 servers, confirmed activity against the Check Point servers from 2026-10-17 to 2026-11-02 and the actor's relay observed from 2026-10-02, victims in 17 named countries and territories (Germany, Austria and France among them, Switzerland not named) and sectors including government, financial services, energy and transportation ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)). GreyNoise could not determine when or how the actor first reached the Check Point servers, only that it did so before compromising the Rejetto HFS server it used as a relay; it does not attribute GT13, cannot judge motive and believes that the actor used LLM and agentic tooling ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).
  120  
  121  The actor ran a script for the SmartConsole authentication bypass CVE-2026-16232, purportedly adapted from the Metasploit module, to launch more than 100 management tasks, among them copying the firewall database and the internal certificate authority, minting a certificate and unloading security policies, which would disable the firewall ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)). Check Point confirmed the use of CVE-2026-16232 and called the flaw and its protections not new ([BleepingComputer, 2026-11-24](https://www.bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations/)); the fixes are Jumbo Hotfix Accumulator R82.10 from Take 36, R82 from Take 118 and R81.20 from Take 158, and exploitation needs internet access to the management server with no restriction on Trusted Clients ([Check Point, 2026-09-24](https://support.checkpoint.com/results/sk/sk185169)); Check Point's disclosure table scores the flaw 9.3 and lists exploitation against a handful of customers with a specific configuration ([Check Point, 2026-07-22](https://blog.checkpoint.com/security/security-advisory-action-required-active-exploitation-of-check-point-smartconsole-authentication-bypass-cve-2026-16232/)). The relay was taken over by forging an HFS session cookie after recovering the signing key from login responses (CVE-2026-61500, HFS 3.0.0 to below 3.2.1) ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign); [VulnCheck, 2026-07-13](https://www.vulncheck.com/advisories/rejetto-hfs-session-forgery-via-predictable-signing-key)).
  122  
  123  The actor planted an SSH key on its relay, and GreyNoise concludes from scp deliveries that each compromised device holds the matching private key; it also ran Nmap and a Chisel reverse proxy, used at least 30 Python scripts with victim-themed credential lists, and probed NetScaler, Ivanti Connect Secure, vCenter, Exchange, Oracle TNS assets and domain controllers without any stated success. A bulk certificate task to 24 servers failed on each; GreyNoise notified victims directly or through government partners and expects the campaign to be ongoing ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).
  124  
  125  **Exposure:** any Check Point Security Management or Multi-Domain Security Management server on R82.10, R82, R81.20 or an unsupported earlier train, below the fixed Jumbo Hotfix Accumulator, whose Trusted Clients list was unrestricted, reached from the internet or from a compromised internal host.
  126  
  127  **Detection:** in management-server audit logs, SmartConsole sessions authenticated by "Password based application token", which Check Point says to treat as suspicious and check for an unrecognised administrator name or address ([Check Point, 2026-09-24](https://support.checkpoint.com/results/sk/sk185169)); script-run, certificate-management and policy-unload events; outbound SSH or scp from management servers to the relay and other non-administrator hosts; unfamiliar SSH private keys and a registration in /etc/ld.so.preload, which GreyNoise says may indicate an implant; tunnelling-tool process creation. A server patched later still needs this check, reaching back to at least early October, since the actor held persistent access and copied the internal CA.
  128  
  129  **Defender takeaway:** install the fixed Jumbo Hotfix Accumulator and restrict Trusted Clients now, then treat any server with an unexplained application-token login as a compromised management plane: review policy changes and rebuild trust where the internal CA or stored credentials left.
  130  
  131  ## Improvement — 2026-12-10T04:57:29Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 93 words, lines 131-134
  135  ## Correction — 2026-12-13T15:25:37Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 64 words, lines 135-138
  139  ## Correction — 2026-12-20T15:36:31Z
  140  
  141  GreyNoise saw GT13's access until its visibility ended around 2026-11-02 and says it expects the campaign is ongoing; it lists seven sectors as examples, not as a complete count ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "GreyNoise GT13: an unattributed actor that GreyNoise believes used LLM t
headline: "GT13 [-holds-]{+held access to+} Check Point management servers in at least 22 [-organisations; patching does not evict it,-]{+organisations into November;+} check audit logs"
@@ -7 +7 @@ summary: >
… Security Management servers in at least 22 organisations in 17[-named-] countries and [-territories (Switzerland is-]{+territories,+} not [-among them),-]{+Switzerland,+} government among seven {+named+} sectors, with confirmed activity from 2026-10-17 to 2026-11-02. The actor … confirms and which has been fixed since July, to launch [-more than-]{+over+} 100 management [-tasks that copied-]{+tasks, copying+} the firewall database and the[-internal-] certificate authority. GreyNoise does not know how the actor first …
@@ -108,0 +109,7 @@ updates:
  {+- at: "2026-12-20T15:36:31Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      GreyNoise reports access up to its last visibility on 2026-11-02 and names seven sectors in an open+}
{+      list, so the headline speaks of access held, not held now, and the summary says named sectors.+}
{+    fields: [headline, summary, body]+}
@@ -130,0 +138,4 @@ GreyNoise reports the campaign impacting at least 22 distinct organisations, and

{+## Correction — 2026-12-20T15:36:31Z+}

{+GreyNoise saw GT13's access until its visibility ended around 2026-11-02 and says it expects the campaign is ongoing; it lists seven sectors as examples, not as a complete count ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).+}
