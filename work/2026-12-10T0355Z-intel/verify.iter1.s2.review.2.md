# review entries/2026-11-25/greynoise-gt13-check-point-management-servers.md against 91098b5e37fa886adc72c0ab0830c5799de1c850 for 2026-12-10T0355Z-intel: current state and every change whole; collapsed: sources 5/5, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "GreyNoise GT13: an unattributed actor that GreyNoise believes used LLM tooling held persistent access to at least 24 Check Point Security Management servers at 22 organisations, government among them, using CVE-2026-16232 and a Rejetto HFS relay hijacked through CVE-2026-61500"
    5  headline: "GT13 holds Check Point management servers at 22 organisations; patching does not evict it, check audit logs"
    6  summary: >
    7    GreyNoise reports that an actor it tracks as GT13 had persistent access to at least 24 Check Point Security Management servers at 22 organisations in 17 named countries and territories (Switzerland is not among them), government among seven sectors, with confirmed activity from 2026-10-17 to 2026-11-02. The actor used a script for the SmartConsole authentication bypass CVE-2026-16232, which Check Point confirms and which has been fixed since July, to launch more than 100 management tasks that copied the firewall database and the internal certificate authority. GreyNoise does not know how the actor first got in or who it is, and expects the campaign to be ongoing.
    8  discovered_at: "2026-11-25T04:38:00Z"
    9  updated_at: null
   10  event_date: "2026-11-23"
   11  run_id: 2026-11-25T0356Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [ai-abuse, actively-exploited, auth-bypass]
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
   36      status: [exploited, patch-available]
   37      affected: "Rejetto HFS 3.0.0 to below 3.2.1"
   38      fixed: "3.2.1"
   39  sources:
        … 5 sources record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 40-59
   60  closed_sources: []
   61  evidence:
        … 3 evidence record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 62-70
   71  verification: single-source
   72  sourcing_note: "GreyNoise is the only first-hand observer of the campaign. Check Point's reply, quoted by BleepingComputer on 2026-11-25, confirms only that CVE-2026-16232 was used and does not confirm the victim count, persistence or the relay. CVE-2026-16232's 9.3 is Check Point's own score. GreyNoise's belief that the actor used LLM and agentic tooling is its own assessment; BleepingComputer's reading that the activity resembled cyberespionage is the outlet's, not GreyNoise's."
   73  confidence: medium
   74  references:
   75    - 2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232
   76    - 2026-07-13/rejetto-hfs-session-forgery-prng-rce-cve-2026-61500
   77  deep_dive: false
   78  deep_dive_category: null
   79  org_triage: null
   80  classification:
   81    reliability: B
   82    credibility: 2
   83  watchlist_hit: false
   84  actions:
   85    - "On every Check Point Security Management and Multi-Domain Security Management server, confirm the Jumbo Hotfix Accumulator is installed (R82.10 from Take 36, R82 from Take 118, R81.20 from Take 158), limit Trusted Clients to named administrator addresses, then search the Audit Logs View for \"Authentication method: Password based application token\" and for any unrecognised administrator name or source address; on a hit, treat the server as compromised, check /etc/ld.so.preload and unfamiliar SSH private keys and treat the firewall database, the internal CA and stored credentials as stolen, because GreyNoise saw the actor copy them from multiple servers and a patch does not evict that access."
   86  updates:
   87    - at: "2026-12-10T04:57:29Z"
   88      run_id: 2026-12-10T0355Z-intel
   89      type: improvement
   90      summary: >
   91        GreyNoise's post also lists CVE-2025-5777 (Citrix NetScaler), CVE-2024-21893 (Ivanti),
   92        CVE-2026-41089 (Windows NetLogon) and CVE-2026-98432 (Linux IPv4 use-after-free) among the flaws
   93        GT13 used or attempted to exploit, without saying which reached a victim.
   94      fields: [body]
   95  migrated_from: null
   96  ---
   97  
   98  GreyNoise reports an intrusion campaign it tracks as GT13 against Check Point Security Management servers: at least 22 organisations and 24 servers, confirmed activity against the Check Point servers from 2026-10-17 to 2026-11-02 and the actor's relay observed from 2026-10-02, victims in 17 named countries and territories (Germany, Austria and France among them, Switzerland not named) and sectors including government, financial services, energy and transportation ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)). GreyNoise could not determine when or how the actor first reached the Check Point servers, only that it did so before compromising the Rejetto HFS server it used as a relay; it does not attribute GT13, cannot judge motive and believes that the actor used LLM and agentic tooling ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).
   99  
  100  The actor ran a script for the SmartConsole authentication bypass CVE-2026-16232, purportedly adapted from the Metasploit module, to launch more than 100 management tasks, among them copying the firewall database and the internal certificate authority, minting a certificate and unloading security policies, which would disable the firewall ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)). Check Point confirmed the use of CVE-2026-16232 and called the flaw and its protections not new ([BleepingComputer, 2026-11-24](https://www.bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations/)); the fixes are Jumbo Hotfix Accumulator R82.10 from Take 36, R82 from Take 118 and R81.20 from Take 158, and exploitation needs internet access to the management server with no restriction on Trusted Clients ([Check Point, 2026-09-24](https://support.checkpoint.com/results/sk/sk185169)); Check Point's disclosure table scores the flaw 9.3 and lists exploitation against a handful of customers with a specific configuration ([Check Point, 2026-07-22](https://blog.checkpoint.com/security/security-advisory-action-required-active-exploitation-of-check-point-smartconsole-authentication-bypass-cve-2026-16232/)). The relay was taken over by forging an HFS session cookie after recovering the signing key from login responses (CVE-2026-61500, HFS 3.0.0 to below 3.2.1) ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign); [VulnCheck, 2026-07-13](https://www.vulncheck.com/advisories/rejetto-hfs-session-forgery-via-predictable-signing-key)).
  101  
  102  The actor planted an SSH key on its relay, and GreyNoise concludes from scp deliveries that each compromised device holds the matching private key; it also ran Nmap and a Chisel reverse proxy, used at least 30 Python scripts with victim-themed credential lists, and probed NetScaler, Ivanti Connect Secure, vCenter, Exchange, Oracle TNS assets and domain controllers without any stated success. A bulk certificate task to 24 servers failed on each; GreyNoise notified victims directly or through government partners and expects the campaign to be ongoing ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).
  103  
  104  **Exposure:** any Check Point Security Management or Multi-Domain Security Management server on R82.10, R82, R81.20 or an unsupported earlier train, below the fixed Jumbo Hotfix Accumulator, whose Trusted Clients list was unrestricted, reached from the internet or from a compromised internal host.
  105  
  106  **Detection:** in management-server audit logs, SmartConsole sessions authenticated by "Password based application token", which Check Point says to treat as suspicious and check for an unrecognised administrator name or address ([Check Point, 2026-09-24](https://support.checkpoint.com/results/sk/sk185169)); script-run, certificate-management and policy-unload events; outbound SSH or scp from management servers to the relay and other non-administrator hosts; unfamiliar SSH private keys and a registration in /etc/ld.so.preload, which GreyNoise says may indicate an implant; tunnelling-tool process creation. A server patched later still needs this check, reaching back to at least early October, since the actor held persistent access and copied the internal CA.
  107  
  108  **Defender takeaway:** install the fixed Jumbo Hotfix Accumulator and restrict Trusted Clients now, then treat any server with an unexplained application-token login as a compromised management plane: review policy changes and rebuild trust where the internal CA or stored credentials left.
  109  
  110  ## Improvement — 2026-12-10T04:57:29Z
  111  
  112  GreyNoise's post says the actor used or attempted to exploit multiple CVEs, naming among others CVE-2025-5777 (Citrix NetScaler), CVE-2024-21893 (Ivanti), CVE-2026-41089 (Windows NetLogon) and CVE-2026-98432 (Linux IPv4 use-after-free), besides the Check Point and Rejetto HFS flaws above; it does not say which of them reached a victim ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)). For CVE-2026-98432, GreyNoise saw the actor run a script on its relay host to check for the bug and then try to drop IPv4 packets carrying IP options with nftables, which it describes as protecting the relay from others who might exploit the bug ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 91098b5e37fa886adc72c0ab0830c5799de1c850: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -86 +86,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-10T04:57:29Z"+}
{+    run_id: 2026-12-10T0355Z-intel+}
{+    type: improvement+}
{+    summary: >+}
{+      GreyNoise's post also lists CVE-2025-5777 (Citrix NetScaler), CVE-2024-21893 (Ivanti),+}
{+      CVE-2026-41089 (Windows NetLogon) and CVE-2026-98432 (Linux IPv4 use-after-free) among the flaws+}
{+      GT13 used or attempted to exploit, without saying which reached a victim.+}
{+    fields: [body]+}
@@ -100,0 +109,4 @@ The actor planted an SSH key on its relay, and GreyNoise concludes from scp deli

{+## Improvement — 2026-12-10T04:57:29Z+}

{+GreyNoise's post says the actor used or attempted to exploit multiple CVEs, … (95 words, whole in the current state above) … protecting the relay from others who might exploit the bug ([GreyNoise, 2026-11-23](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign)).+}
