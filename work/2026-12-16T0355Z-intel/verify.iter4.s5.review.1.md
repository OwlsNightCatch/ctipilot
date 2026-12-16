# review entries/2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix.md against 29bd48b087c2e1f368deedca9c6a7c31cc1e1817 for 2026-12-16T0355Z-intel: current state and every change whole; collapsed: sources 7/10, evidence 6/7, updates 4/5, sections 4/5 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-20079 — Cisco Secure Firewall Management Center: unauthenticated authentication bypass to root, unpatched for five months and only exploitable in a post-boot window (CVSS 10.0)"
    5  headline: "Cisco has replaced the hot fixes for its CVSS 10.0 Secure FMC authentication bypass with the September hardening releases"
    6  summary: >
    7    CVE-2026-20079 is a CVSS 10.0 authentication bypass in the web interface of Cisco Secure Firewall Management Center
    8    that lets an unauthenticated remote attacker execute script files and obtain root on the firewall management plane.
    9    Cisco disclosed it on 2026-03-04 with no patch and no workaround, added per-train hot fixes and a compromise check on
   10    2026-07-31, and has since replaced the hot fixes with its September hardening releases. VulnCheck published a working exploit chain in March, and the same interface carries the KEV-listed flaw CVE-2026-20316. CISA added this CVE to KEV on 2026-09-09, confirming active exploitation.
   11  discovered_at: "2026-08-04T04:45:00Z"
   12  updated_at: "2026-12-16T04:47:39Z"
   13  event_date: "2026-07-31"
   14  run_id: 2026-08-04T0411Z-intel
   15  priority: high
   16  immediate_action: null
   17  tags: [vulnerabilities, auth-bypass, rce, pre-auth, patch-available, actively-exploited, cisa-kev, ransomware, nation-state]
   18  regions: [global]
   19  sectors: [technology, public-sector]
   20  entities: ["actor:sandworm", "actor:qilin", "actor:uat-12197", "actor:uat-11823", "actor:uat-11988", "malware:cyclops-blink"]
   21  techniques: [T1190, T1078.001, T1068, T1505.003, T1572, T1486, T1685, T1071.004, T1136.001, T1053.003, T1087.002, T1105]
   22  affected_products: ["Cisco Secure Firewall Management Center", "Cisco Security Cloud Control Firewall Management"]
   23  cves:
   24    - id: CVE-2026-20079
   25      cvss: "10.0"
   26      epss: null
   27      type: auth-bypass
   28      vector: zero-click
   29      auth: pre-auth
   30      status: [exploited, cisa-kev, patch-available]
   31      affected: "Cisco Secure FMC Software release trains 7.0, 7.2, 7.4, 7.6, 7.7 and 10.0, regardless of device configuration; Cisco Security Cloud Control (SCC) Firewall Management was fixed server-side by Cisco with no customer action"
   32      fixed: "September 2026 hardening releases (advisory revision 2.6, 2026-09-16): 7.0 and earlier to 7.0.10, 7.2 to 7.2.12, 7.4 to 7.4.8, 7.6 to 7.6.6, 7.7 to 7.7.13, 10.0 to 10.0.2, 10.1 to 10.1.0. The earlier per-train hot fixes are superseded."
   33    - id: CVE-2026-20324
   34      cvss: "9.9"
   35      epss: null
   36      type: rce
   37      vector: zero-click
   38      auth: post-auth
   39      status: [patch-available]
   40      affected: "Cisco Secure FMC Software (sftunnel inter-device communication protocol); ASA and FTD Software confirmed not affected"
   41      fixed: "Cisco Secure FMC/ASA/FTD Hardening Release: September 2026 (per-train fixed releases in advisory); no workaround"
   42    - id: CVE-2026-20242
   43      cvss: "9.8"
   44      epss: null
   45      type: deserialization
   46      vector: zero-click
   47      auth: pre-auth
   48      status: [patch-available]
   49      affected: "Cisco Secure FMC Software with External Database Access configured (allowlisted host required); ASA and FTD Software confirmed not affected"
   50      fixed: "Cisco Secure FMC/ASA/FTD Hardening Release: September 2026; interim mitigation available (disable External Database Access entirely)"
   51  sources:
        … 2 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 52-59
   60    - url: "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-static-cred-BET3Cjh"
   61      publisher: "Cisco PSIRT"
   62      date: "2026-07-29"
   63      role: corroborating
        … 1 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 64-67
   68    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   69      publisher: "CISA Known Exploited Vulnerabilities Catalog (CVE-2026-20316 listing)"
   70      date: "2026-07-29"
   71      role: corroborating
        … 4 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 72-87
   88    - url: "https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink"
   89      publisher: "Sophos X-Ops (Counter Threat Unit)"
   90      date: "2026-12-15"
   91      role: corroborating
   92  closed_sources: []
   93  evidence:
        … 6 evidence record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 94-105
  106    - quote: "However, the evidence observed by CTU researchers does not support this connection, and they associate these artifacts with two separate clusters."
  107      publisher: "Sophos X-Ops (Counter Threat Unit)"
  108      source_url: "https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink"
  109  verification: multi-source
  110  sourcing_note: null
  111  confidence: high
  112  references: [2026-07-30/cisco-secure-fmc-cve-2026-20316-static-credential-exploited]
  113  deep_dive: false
  114  deep_dive_category: null
  115  org_triage: null
  116  classification:
  117    reliability: A
  118    credibility: 1
  119  watchlist_hit: false
  120  actions:
  121    - "Upgrade every Secure FMC to its September 2026 hardening release (7.0 and earlier to 7.0.10, 7.2 to 7.2.12, 7.4 to 7.4.8, 7.6 to 7.6.6, 7.7 to 7.7.13, 10.0 to 10.0.2, 10.1 to 10.1.0). Cisco replaced the earlier per-train hot fixes with these releases on 2026-09-16; there is no workaround, and no configuration makes an FMC non-vulnerable."
  122    - "Run Cisco's revised compromise check on every FMC that has been network-reachable since 2026-03-04: in expert mode, `zgrep \"package_info.*license\" /var/log/messages*` — a hit naming /var/tmp/license.tmp may indicate the chain was exploited, and Cisco directs those cases to TAC rather than to self-remediation. Also check each FMC for local accounts no administrator created, unexpected crontab entries and recurring outbound beacons, which Sophos found on compromised FMCs."
  123  updates:
  124  … 2026-09-10T05:32:00Z update: CISA added CVE-2026-20079 to its Known Exploited Vulnerabilities catalog on 2026-09-09, confirming active exploitation Cisco itself had not previously reported ("not aware of any public announcements or malicious use"). Status moves from patch-available-only to confirmed exploited; the hot fixes and compromise check this entry already describes are unchanged, but the compromise check is now the do-now priority rather than a precaution.
  134  … 2026-09-13T04:37:32Z update: Cisco Talos named three distinct post-compromise clusters exploiting this CVE and its sibling CVE-2026-20316: one deploying a web shell for credential theft, one assessed to overlap in tooling with Sandworm and deploying a Cyclops Blink variant, and one deploying Qilin-affiliate ransomware. Cisco's own advisory was separately revised to confirm it became aware of active exploitation in August 2026, and Cisco has scheduled a further hardening release for 2026-09-16.
  144  … 2026-09-18T05:04:00Z update: Cisco's promised 2026-09-16 hardening release shipped on schedule, adding two more critical, unauthenticated-adjacent root-RCE flaws to the same Secure FMC product line: CVE-2026-20324 (sftunnel arbitrary file write, requires existing low-priv credentials) and CVE-2026-20242 (Java deserialization via the External Database Access allowlist, no credentials of its own needed). Neither is reported exploited; ASA and FTD are confirmed not affected by either.
  155  … 2026-09-20T13:32:48Z correction: The remediation this entry named is superseded. Cisco revised the advisory to 2.6 on 2026-09-16, replacing the per-train hot fixes with the September 2026 hardening releases and telling customers to upgrade to those instead. The headline, the fixed-version record, the action item and two body statements now name the hardening releases; a reader following the earlier guidance would have installed a hot fix the vendor no longer recommends.
  165    - at: "2026-12-16T04:47:39Z"
  166      run_id: 2026-12-16T0355Z-intel
  167      type: update
  168      summary: >
  169        Sophos's Counter Threat Unit published details on 2026-12-15 of FMC compromises that carried an
  170        x86-64 Cyclops Blink variant, an open-source tunnelling tool, Active Directory probing and
  171        cron-based persistence, and disputes Talos's grouping of the variant and a netcat reverse shell
  172        under one cluster.
  173      fields: [actions, body, evidence, sources, summary, techniques]
  174  migrated_from: null
  175  ---
  176  
  177  Cisco Secure Firewall Management Center is the box that holds the policy, the rules and the credentials for a firewall fleet, and CVE-2026-20079 gives an unauthenticated caller root on it. Cisco describes the flaw as "due to an improper system process that is created at boot time", reachable by sending crafted HTTP requests, and scores it CVSS 3.1 10.0 (CWE-288) against Secure FMC Software and Cisco Security Cloud Control Firewall Management "regardless of device configuration" ([Cisco PSIRT, 2026-08-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)). What makes this worth acting on now rather than in March is the timeline: the advisory went out on 2026-03-04 with no fix and no workaround, and the per-train hot fixes plus the first compromise-check guidance only arrived with advisory version 2.0 on 2026-07-31, and Cisco has revised that check several times since, v2.1 and v2.2 the same day and v2.3 and v2.4 on 2026-08-05 ([Cisco PSIRT, 2026-09-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)). For roughly five months the only available response was exposure reduction. Those hot fixes are no longer the remediation: revision 2.6 of 2026-09-16 replaced them with the September hardening releases (see the correction below).
  178  
  179  The mechanics explain why exposure is narrower than a CVSS 10.0 suggests, and why the detection guidance matters more than usual. VulnCheck built a working exploit and published the chain on 2026-03-26: a startup process leaves a partial `csm_processes` session in the `sfsnort.sessions` database, and if nobody authenticates after boot that session persists and can be upgraded using a hardcoded machine-user credential, yielding the `sf_action_id` request token; an arbitrary file write through the `validateLicense` bulk AJAX endpoint on `sajaxintf.cgi` drops a Cisco-format Makeself script to `/var/tmp/license.tmp`, and calling `pjb.cgi` with `SF::UI::DataObjectLibrary::upgradeReadinessCall` makes the appliance process that file as an upgrade package, executing it as root ([VulnCheck, 2026-03-26](https://www.vulncheck.com/blog/cisco-fmc-auth-bypass-cve-2026-20079)). VulnCheck also found the precondition is fragile — dashboard interaction by a real administrator, cloud-managed session activity, or a periodic cleanup all clear the injected session — so in its assessment the realistic exploitation window is shortly after a reboot, or on appliances nobody logs into. That same source counts roughly 300 internet-facing FMC instances on Censys and between 600 and 700 on FOFA.
  180  
  181  CISA's KEV addition on 2026-09-09 (see the update below) confirmed active exploitation of this CVE ([CISA, 2026-09-09](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The separate static low-privilege credential flaw CVE-2026-20316 on the same web interface is also KEV-listed ([CISA, 2026-07-29](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), and Cisco says it can be used with other Cisco Secure FMC Software vulnerabilities to elevate privileges ([Cisco PSIRT, 2026-07-29](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-static-cred-BET3Cjh)).
  182  
  183  Detection, and the discriminator: both advisories key compromise assessment on the same artifact — a `package_info.pl` invocation against `/var/tmp/license.tmp` in `/var/log/messages*`, run as root via `sudo` from the `www` account. Legitimate FMC upgrades and licensing operations do run `package_info.pl`, so the file path is the signal rather than the command: a genuine upgrade references a package under Cisco's own upgrade directories, not a temporary file in `/var/tmp`. Because the injected session only survives while no administrator has authenticated, correlate any unauthenticated web-UI activity against appliance boot and uptime records — a request sequence reaching CGI endpoints with no preceding interactive login, minutes after a reboot, is the shape here. Hardening beyond the fixed release is exposure reduction; Cisco notes that "If the FMC management interface does not have public internet access, the attack surface that is associated with this vulnerability is reduced", and low-touch appliances that nobody logs into are precisely the ones that stay exploitable longest.
  184  
  185  **Defender takeaway:** upgrade every Secure FMC to the September 2026 hardening release, because there is no workaround, and run Cisco's `license.tmp` compromise check on every FMC that has been reachable since Cisco's disclosure; an FMC with local accounts nobody created, unexpected cron entries or recurring outbound beacons matches what Sophos found on compromised FMCs, where the attackers also reached critical domain infrastructure by a path Sophos could not establish ([Sophos, 2026-12-15](https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink)).
  186  
  187  ## Update — 2026-09-10T05:32:00Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 83 words, lines 187-190
  191  ## Update — 2026-09-13T04:37:32Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 266 words, lines 191-196
  197  ## Update — 2026-09-18T05:04:00Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 144 words, lines 197-200
  201  ## Correction — 2026-09-20T13:32:48Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 116 words, lines 201-204
  205  ## Update — 2026-12-16T04:47:39Z
  206  
  207  Sophos's Counter Threat Unit published further details on 2026-12-15 about compromised Secure FMC appliances and assesses with high confidence that the implant is a Cyclops Blink variant compiled for x86-64 Linux, with added intelligence-gathering capability ([Sophos, 2026-12-15](https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink)). On one FMC the actors read the local account and password-hash files, created a local account, switched to it, made a downloaded file executable and began beaconing to the address it was downloaded from. Sophos says other threat actors, whose direct link to the Cyclops Blink activity was difficult to establish from the available logs, fetched an open-source tunnelling tool with wget onto one FMC, and that attackers then probed internal Active Directory accounts and moved laterally into critical domain infrastructure through several administrative accounts they had likely compromised ([Sophos, 2026-12-15](https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink)). Sophos saw no telemetry showing whether the implant or the tunnel enabled that movement. On a second FMC, reconnaissance from the implant's command-and-control address began in mid-May and the implant was installed and beaconing by early June ([Sophos, 2026-12-15](https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink)).
  208  
  209  The compromised appliances also carried three cron-based persistence mechanisms: a launcher that decrypts and starts an open-source Global Socket binary, a script that changes the local firewall and starts a SOCKS5 tunnel, and a netcat named-pipe reverse shell. Sophos could not tie them to the implant and saw no cryptomining on these hosts ([Sophos, 2026-12-15](https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink)). A cron entry on an FMC that no administrator wrote is worth checking against these three.
  210  
  211  Talos attributed the Cyclops Blink variant and a netcat reverse shell to the single cluster UAT-11823 ([Cisco Talos, 2026-09-09](https://blog.talosintelligence.com/fmc-ongoing-exploitation/)). Sophos writes that the evidence its researchers observed does not support that connection and associates the two artifacts with separate clusters, and describes a mix of Russian Cyclops Blink malware and ecrime-linked backdoors on multiple FMC devices in April and May 2026, weeks after disclosure ([Sophos, 2026-12-15](https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 29bd48b087c2e1f368deedca9c6a7c31cc1e1817: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10,5 +10 @@ summary: >
  2026-07-31, and has [-revised that check three times since, most recently on 2026-08-03.-]{+since replaced the hot fixes with its September hardening releases.+} VulnCheck [-built-]{+published+} a working exploit[-and published the-] chain in March, and the same[-management-] interface carries the[-separate,-] KEV-listed[-and actively exploited static-credential-] flaw [-CVE-2026-20316 that Cisco says can be combined with other-]
[-  Secure FMC flaws to elevate privileges.-]{+CVE-2026-20316.+} CISA added this CVE to[-its own-] KEV[-catalog-] on 2026-09-09, confirming active [-exploitation Cisco had not previously reported.-]{+exploitation.+}
@@ -16 +12 @@ discovered_at: "2026-08-04T04:45:00Z"
updated_at: [-"2026-09-18T05:04:00Z"-]{+"2026-12-16T04:47:39Z"+}
@@ -25 +21 @@ entities: ["actor:sandworm", "actor:qilin", "actor:uat-12197", "actor:uat-11823"
techniques: [T1190, T1078.001, T1068, T1505.003, T1572, T1486, T1685, [-T1071.004]-]{+T1071.004, T1136.001, T1053.003, T1087.002, T1105]+}
@@ -66 +62 @@ sources:
    date: [-"2026-08-03"-]{+"2026-07-29"+}
@@ -71,0 +68,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities Catalog (CVE-2026-20316 listing)"+}
{+    date: "2026-07-29"+}
{+    role: corroborating+}
@@ -87,0 +88,4 @@ sources:
  {+- url: "https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink"+}
{+    publisher: "Sophos X-Ops (Counter Threat Unit)"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
@@ -101,0 +106,3 @@ evidence:
  {+- quote: "However, the evidence observed by CTU researchers does not support this connection, and they associate these artifacts with two separate clusters."+}
{+    publisher: "Sophos X-Ops (Counter Threat Unit)"+}
{+    source_url: "https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink"+}
@@ -105 +111,0 @@ confidence: high
[-update_of: null-]
@@ -116 +122 @@ actions:
… expert mode, `zgrep \"package_info.*license\" /var/log/messages*` — a hit naming /var/tmp/license.tmp [-means-]{+may indicate+} the chain [-reached the package-install step,-]{+was exploited,+} and Cisco directs those cases to TAC rather than to [-self-remediation."-]{+self-remediation. Also check each FMC for local accounts no administrator created, unexpected crontab entries and recurring outbound beacons, which Sophos found on compromised FMCs."+}
@@ -158,0 +165,9 @@ updates:
  {+- at: "2026-12-16T04:47:39Z"+}
{+    run_id: 2026-12-16T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Sophos's Counter Threat Unit published details on 2026-12-15 of FMC compromises that carried an+}
{+      x86-64 Cyclops Blink variant, an open-source tunnelling tool, Active Directory probing and+}
{+      cron-based persistence, and disputes Talos's grouping of the variant and a netcat reverse shell+}
{+      under one cluster.+}
{+    fields: [actions, body, evidence, sources, summary, techniques]+}
@@ -162 +177 @@ migrated_from: null
… version 2.0 on 2026-07-31, and Cisco has revised that check [-three-]{+several+} times since, v2.1 and v2.2 the same day and v2.3 {+and v2.4+} on [-2026-08-03.-]{+2026-08-05 ([Cisco PSIRT, 2026-09-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2)).+} For roughly five months the only available response was exposure …
@@ -164 +179 @@ Cisco Secure Firewall Management Center is the box that holds the policy, the ru
… after boot that session persists and can be upgraded using [-the-]{+a+} hardcoded machine-user [-credential `report:snortrules`,-]{+credential,+} yielding the `sf_action_id` request token; an arbitrary file write through …
@@ -166 +181 @@ The mechanics explain why exposure is narrower than a CVSS 10.0 suggests, and wh
[-Cisco's advisory, as first published on 2026-08-03, said it had seen no public announcements or malicious use of this CVE ([Cisco PSIRT, 2026-08-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2));-]CISA's KEV addition on 2026-09-09 (see the update below) [-now confirms-]{+confirmed+} active exploitation [-Cisco itself had not observed, and Cisco's own advisory has since been revised to say the same thing.-]{+of this CVE ([CISA, 2026-09-09](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+} The[-reason to treat it as out-of-band even before that KEV listing sat on the same web interface: the-] separate static low-privilege credential flaw CVE-2026-20316 {+on the same web interface+} is [-CISA-]{+also+} KEV-listed [-with exploitation Cisco says has been ongoing since July 2026 (covered here on 2026-07-30),-]{+([CISA, 2026-07-29](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)),+} and[-in that advisory-] Cisco [-raises the Security Impact Rating to High specifically because "this vulnerability-]{+says it+} can be used with other Cisco Secure FMC Software vulnerabilities to elevate [-privileges"-]{+privileges+} ([Cisco PSIRT, [-2026-08-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-static-cred-BET3Cjh)). An attacker already using the exploited flaw for low-privilege read access is one documented step from the root path this CVE opens.-]{+2026-07-29](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-static-cred-BET3Cjh)).+}
@@ -169,0 +185,2 @@ Detection, and the discriminator: both advisories key compromise assessment on t
{+**Defender takeaway:** upgrade every Secure FMC to the September 2026 hardening release, … (71 words, whole in the current state above) … critical domain infrastructure by a path Sophos could not establish ([Sophos, 2026-12-15](https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink)).+}

@@ -186,0 +204,8 @@ The per-train hot fixes are no longer Cisco's remediation for CVE-2026-20079. Re

{+## Update — 2026-12-16T04:47:39Z+}

{+Sophos's Counter Threat Unit published further details on 2026-12-15 about compromised Secure … (167 words, whole in the current state above) … and the implant was installed and beaconing by early June ([Sophos, 2026-12-15](https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink)).+}

{+The compromised appliances also carried three cron-based persistence mechanisms: a launcher that … (71 words, whole in the current state above) … an FMC that no administrator wrote is worth checking against these three.+}

{+Talos attributed the Cyclops Blink variant and a netcat reverse shell to … (66 words, whole in the current state above) … FMC devices in April and May 2026, weeks after disclosure ([Sophos, 2026-12-15](https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink)).+}
