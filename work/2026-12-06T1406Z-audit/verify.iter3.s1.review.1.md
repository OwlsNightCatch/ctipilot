# review entries/2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 8/8, updates 4/5, sections 3/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-73570, Zimbra Collaboration: a pre-auth command injection patched without a CVE in July is exploited, with probing before disclosure and root escalation, secret theft and cluster-wide movement observed"
    5  headline: "Fixed on 20 July, identified on 13 August, probed from 28 July: a CVE-keyed patch process never saw this one coming"
    6  summary: >
    7    Zimbra shipped ZCS 10.1.20 on 2026-07-20 with a fix for a command injection in the SNMP monitoring component, and the
    8    identifier CVE-2026-73570 followed on 2026-08-13. Microsoft Threat Intelligence now reports confirmed intrusions in
    9    more than one region and industry, with probing of the injection point from 2026-07-28, before disclosure, and CISA
   10    lists the flaw in KEV (added 2026-08-21). The flaw needs no authentication and applies only where the optional
   11    zimbra-snmp package is installed and SNMP notifications are enabled; Microsoft's cases combined web shells, root
   12    escalation, theft of Zimbra's authentication keys and cluster-wide movement, so an upgrade does not evict an attacker
   13    already inside. CSIRT Italia reports that exploitation of this flaw has also led to ELock-family ransomware, cryptomining
   14    and theft of the LDAP database and credential hashes on exposed servers, and found no intrusion on regularly updated
   15    instances. Huntback reports a botnet kit whose Zimbra module queued 13,231 mail servers in November and re-targets
   16    servers that were cleaned but left exposed.
   17  discovered_at: "2026-08-20T04:36:00Z"
   18  updated_at: "2026-12-06T15:03:19Z"
   19  event_date: "2026-08-18"
   20  run_id: 2026-08-20T0409Z-intel
   21  priority: high
   22  immediate_action: null
   23  tags: [vulnerabilities, rce, pre-auth, actively-exploited, cisa-kev, patch-available, ransomware]
   24  regions: [global, europe]
   25  sectors: [public-sector, education, telco]
   26  entities: ["product:zimbra-collaboration", "malware:elock"]
   27  techniques: [T1190, T1059.004, T1595.002, T1105, T1505.003, T1548.003, T1543.002, T1053.003, T1620, T1036.005, T1070.006, T1552.001, T1021.004, T1570, T1090, T1071.001, T1114.001, T1560.001, T1486, T1496.001, T1531, T1005, T1110, T1564.001, T1571]
   28  affected_products: ["Zimbra Collaboration"]
   29  cves:
   30    - id: CVE-2026-73570
   31      cvss: "8.9"
   32      epss: 0.71663
   33      type: rce
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [exploited, cisa-kev, patch-available]
   37      affected: "Zimbra Collaboration before 10.1.20, where the optional zimbra-snmp package is installed and SNMP notifications are enabled"
   38      fixed: "10.1.20"
   39  sources:
   40    - url: "https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories"
   41      publisher: "Zimbra (vendor security advisories)"
   42      date: "2026-08-13"
   43      role: primary
   44    - url: "https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1041/"
   45      publisher: "CERT-FR (ANSSI)"
   46      date: "2026-08-19"
   47      role: corroborating
   48    - url: "https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570"
   49      publisher: "ENISA EU Vulnerability Database"
   50      date: "2026-08-13"
   51      role: corroborating
   52    - url: "https://thehackernews.com/2026/07/zimbra-patches-critical-snmp-command.html"
   53      publisher: "The Hacker News"
   54      date: "2026-07-21"
   55      role: corroborating
   56    - url: "https://www.microsoft.com/en-us/security/blog/2026/09/30/unauthenticated-command-injection-on-internet-facing-mail-servers-tracking-cve-2026-73570/"
   57      publisher: "Microsoft Threat Intelligence"
   58      date: "2026-09-30"
   59      role: corroborating
   60    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   61      publisher: "CISA Known Exploited Vulnerabilities catalog"
   62      date: "2026-08-21"
   63      role: corroborating
   64    - url: "https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.20"
   65      publisher: "Zimbra (10.1.20 release notes)"
   66      date: "2026-07-20"
   67      role: corroborating
   68    - url: "https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.21"
   69      publisher: "Zimbra (10.1.21 release notes)"
   70      date: "2026-09-24"
   71      role: corroborating
   72    - url: "https://security-hub.ncsc.admin.ch/#/posts/13022"
   73      publisher: "NCSC Switzerland, Cyber Security Hub"
   74      date: "2026-10-01"
   75      role: corroborating
   76    - url: "https://www.acn.gov.it/portale/w/zimbra-zcs-rilevato-sfruttamento-di-vulnerabilita-in-versioni-non-aggiornate"
   77      publisher: "ACN / CSIRT Italia (bulletin BL01/261005/CSIRT-ITA)"
   78      date: "2026-10-05"
   79      role: corroborating
   80    - url: "https://www.elastic.co/security-labs/threat-command/command-injection-zimbra-cve-2026-73570"
   81      publisher: "Elastic Security Labs"
   82      date: "2026-10-23"
   83      role: corroborating
   84    - url: "https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers"
   85      publisher: "Huntback"
   86      date: "2026-12-04"
   87      role: corroborating
   88  closed_sources: []
   89  evidence:
        … 8 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 90-114
  115  verification: multi-source
  116  sourcing_note: >
  117    Exploitation is confirmed first-hand by Microsoft Threat Intelligence, which investigated intrusions in more than one
  118    region and industry and names no actor, and CISA lists the flaw in KEV; ENISA's EU Vulnerability Database lists it
  119    in the EU KEV catalog from 2026-08-18 and CERT-FR relayed that. Zimbra's own advisory table carries no CVSS score for this
  120    CVE (its score column reads TBD), so the 8.9 comes from the ENISA record, which is cited directly, and the EPSS figure is FIRST's score for 2026-10-20. CSIRT Italia's account of ransomware, cryptomining and data theft comes from incidents it handled itself, and it says the evidence does not tie its two ransomware cases to one actor or payload. Elastic Security Labs reproduced the chain in its own lab; its detection sequence and its finding about public proofs of concept are its own.
  121  confidence: high
  122  references: []
  123  deep_dive: false
  124  deep_dive_category: null
  125  org_triage: null
  126  classification:
  127    reliability: A
  128    credibility: 1
  129  watchlist_hit: false
  130  actions:
  131    - "Upgrade every Zimbra Collaboration host to 10.1.21 (10.1.20 is the minimum for CVE-2026-73570); where the upgrade cannot happen at once, remove the zimbra-snmp package or disable SNMP notifications and restrict SNMP and SMTP to trusted hosts."
  132    - "On every host that ran a build before 10.1.20 with SNMP notifications enabled at any time since 2026-07-28, upgrading is not enough: rotate all domain zimbraPreAuthKey values and run the compromise check on every mailbox node, covering the zimbra user's crontab and /opt/zimbra/.ssh/authorized_keys, JSP or stray text files under /opt/zimbra/jetty_base/webapps/zimbra/public, droppers in /tmp and /var/tmp, and outbound connections from the mail server; where web shells or an LDAP dump turn up, rotate every mailbox and administrative credential."
  133  updates:
  134  … 2026-10-02T04:54:58Z update: Microsoft Threat Intelligence published first-hand analysis of confirmed intrusions: probing of the injection point from 2026-07-28, before the 2026-08-13 disclosure, then web shells, root escalation, theft of Zimbra's authentication keys and cluster-wide movement, with the injection signature to hunt for. The 10.1.21 release, which also fixes unauthenticated password-recovery code prediction, and NCSC-CH's advisory of 2026-10-01 are added. CISA's KEV listing of 2026-08-21, not recorded before, is added; the 10.1.20 release date is corrected to 2026-07-20, the EPSS score is refreshed to 0.117 (FIRST, 2026-10-01), ENISA's 18 August date is its EU KEV listing, and the actions now ask for a compromise check as well as the upgrade.
  146  … 2026-10-06T05:00:00Z update: CSIRT Italia's bulletin of 2026-10-05 reports compromises of exposed Zimbra servers through CVE-2026-73570 that ended in ELock-family ransomware, cryptomining, web shells with theft of the LDAP database and credential hashes, and a 48-hour mail outage for more than 6,000 mailboxes, and found no intrusion on regularly updated instances. Its host checks (the zimbra user's crontab and authorized_keys, JSP files in the Jetty public directory, droppers in temporary directories, egress) are added to the compromise check.
  156  … 2026-10-21T08:12:17Z improvement internal: EPSS refreshed from 0.117 (FIRST, 2026-10-01) to 0.717 (FIRST, 2026-10-20); the score rose on 2026-10-06 and the sourcing note now dates it 2026-10-20.
  164  … 2026-10-24T03:44:32Z improvement: Elastic Security Labs reproduced the chain and found that several public proofs of concept never trigger it, so a failed test does not show a host is patched; its process-lineage detection for the Swatchdog notification path is added to the detection guidance.
  172    - at: "2026-12-06T15:03:19Z"
  173      run_id: 2026-12-06T1406Z-audit
  174      type: update
  175      summary: >
  176        Huntback's analysis of 2026-12-04 shows a botnet kit's Zimbra module for this flaw: it queued 13,231
  177        mail servers on port 25, hides its request in TLS from plain-SMTP sensors, fetches its bot over
  178        plain HTTP on port 443 and re-targets servers that were cleaned but left exposed; the mail log and
  179        outbound proxy logs are where it shows.
  180      fields: [body, sources, summary, techniques]
  181  migrated_from: null
  182  ---
  183  
  184  Zimbra's own security-advisory table records the fix for CVE-2026-73570 as "Fixed a command injection vulnerability in the SNMP monitoring component when SNMP notifications are enabled", shipped in release 10.1.20 ([Zimbra, 2026-08-13](https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories)). That release went out on 20 July 2026 ([Zimbra, 2026-07-20](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.20)) carrying nine fixes, and at the time none of them had been flagged as actively exploited; the vendor's stated position was that "in line with industry best practices, information disclosure is limited for security vulnerability fixes" ([The Hacker News, 2026-07-21](https://thehackernews.com/2026/07/zimbra-patches-critical-snmp-command.html)). The identifier arrived 24 days later, on 13 August, and the ENISA record describes the mechanism in full: because untrusted input is not properly sanitised during SNMP notification processing, "an unauthenticated attacker can send specially crafted SMTP requests that may result in execution of arbitrary operating system commands as the Zimbra user" ([ENISA EU Vulnerability Database, 2026-08-13](https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570)). ENISA scores it 8.9 with high attack complexity ([ENISA EU Vulnerability Database, 2026-08-13](https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570)), and the flaw applies only to deployments where the optional zimbra-snmp package is installed and SNMP notifications are enabled.
  185  
  186  On 19 August CERT-FR issued its own advisory for the Zimbra bulletin and stated plainly that ENISA records CVE-2026-73570 as actively exploited ([CERT-FR, 2026-08-19](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1041/)). ENISA's record lists it in the EU KEV catalog from 18 August ([ENISA EU Vulnerability Database, 2026-08-13](https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570)). What makes this worth an out-of-band look rather than a place in the next patch window is the sequence rather than the score: the code was fixed in July with no identifier attached, so an estate that drives its patching from CVE feeds, scanner signatures or an SBOM pipeline had nothing to match against for 24 days, and the flaw only became visible to those processes five days before it was recorded as exploited. Anyone who upgraded to 10.1.20 in July for unrelated reasons is already covered and does not know it; anyone who deferred is now unpatched against a flaw with a published exploitation status.
  187  
  188  **Exposure:** Zimbra Collaboration before 10.1.20 with the optional zimbra-snmp package installed and SNMP notifications enabled, which makes it a package check rather than a version check; CSIRT Italia also found compromises through older flaws on unsupported or unpatched lines ([ACN / CSIRT Italia, 2026-10-05](https://www.acn.gov.it/portale/w/zimbra-zcs-rilevato-sfruttamento-di-vulnerabilita-in-versioni-non-aggiornate)).
  189  
  190  **Detection:** The behaviour to look for follows from the mechanism. Command injection at the point where a notification is formatted means the observable is a command run from the notification path that carries more than the notification itself. In process-execution telemetry with parent lineage, a shell created by Perl running a generated swatchdog script is the baseline Microsoft's hunting logic starts from, and the signal is the injection signature inside that invocation: a legitimate snmptrap invocation immediately followed by shell metacharacters and a wget or curl call, wrapped in a trailing comment character that swallows the remaining legitimate arguments ([Microsoft Threat Intelligence, 2026-09-30](https://www.microsoft.com/en-us/security/blog/2026/09/30/unauthenticated-command-injection-on-internet-facing-mail-servers-tracking-cve-2026-73570/)). Elastic describes the same lineage as a two-step sequence on one host within 30 seconds: a shell whose parent is a Perl process running the generated Swatchdog script and whose command line carries snmptrap and the service-name and service-status MIB strings, then any child of that shell other than snmptrap, which Elastic calls a very strong indicator of successful exploitation and also uses to hunt retroactively for pre-patch attempts ([Elastic Security Labs, 2026-10-23](https://www.elastic.co/security-labs/threat-command/command-injection-zimbra-cve-2026-73570)). On the network side, the wget or curl call in the injection signature shows up as an outbound connection from the mail server made by the zimbra account. CSIRT Italia adds host checks for a server already compromised: the zimbra user's crontab and /opt/zimbra/.ssh/authorized_keys, SNMP exploit scripts under /opt/zimbra/data/tmp, JSP files or stray text files in the Jetty public directory, droppers, miners and ransomware payloads in /tmp and /var/tmp ([ACN / CSIRT Italia, 2026-10-05](https://www.acn.gov.it/portale/w/zimbra-zcs-rilevato-sfruttamento-di-vulnerabilita-in-versioni-non-aggiornate)). **Triage:** the notification path itself legitimately runs a shell that invokes snmptrap, so a shell child of the swatchdog Perl script is not suspicious on its own; the discriminator is what the command line carries beyond the snmptrap invocation, namely shell metacharacters followed by a wget, curl or other non-snmptrap command ([Microsoft Threat Intelligence, 2026-09-30](https://www.microsoft.com/en-us/security/blog/2026/09/30/unauthenticated-command-injection-on-internet-facing-mail-servers-tracking-cve-2026-73570/)).
  191  
  192  **Defender takeaway:** the check that scopes this is a package check, not a version check: a Zimbra estate without the optional zimbra-snmp package installed and SNMP notifications enabled is not exposed to this flaw regardless of build. For everyone else, 10.1.20 or later is the remediation and removing the package or disabling notifications is the control that works without a maintenance window. Because exploitation preceded the identifier, an upgrade does not show that a host is clean: the compromise check is the second half of the remediation, covering the web shells, sudo configuration, systemd units and Zimbra secrets Microsoft describes. A vendor fix that ships ahead of its identifier is also invisible to every CVE-keyed process an organisation runs, so "we patch what the scanner shows" leaves a gap exactly as long as the gap between the release and the CVE. A failed test with a public proof of concept is not evidence that a host is patched: Elastic found that several of them write a payload Swatchdog never matches, so decide on the package, the SNMP notification setting and the version, not on a proof-of-concept run ([Elastic Security Labs, 2026-10-23](https://www.elastic.co/security-labs/threat-command/command-injection-zimbra-cve-2026-73570)).
  193  
  194  ## Update — 2026-10-02T04:54:58Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 312 words, lines 194-201
  202  ## Update — 2026-10-06T05:00:00Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 514 words, lines 202-207
  208  ## Improvement — 2026-10-24T03:44:32Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 251 words, lines 208-213
  214  ## Update — 2026-12-06T15:03:19Z
  215  
  216  Huntback, which runs decoys and scans the servers attackers use, published on 2026-12-04 the Zimbra module of one botnet operator's exploitation kit, collected from two of the operator's staging servers between 17 and 24 November ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). The module connects to the SMTP port and proceeds only when the greeting identifies Zimbra, upgrades the session to TLS where the server offers it, so a network sensor that reads only plain SMTP misses the request while the server's own mail log still records it, and leaves without waiting for proof, because the command runs later when Zimbra's monitoring processes its log ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). The delivered command downloads a bot with Zimbra's bundled curl, then the system curl, then wget, over plain HTTP on port 443 with a fallback on 8443, saves it as a hidden file in Zimbra's data directory or in /tmp and starts it as the zimbra user; the controller addresses are appended after the download, so the file on disk never matches the hash of the staged one ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). The kit's candidate list holds 13,231 mail servers on port 25, and a server that was hit and cleaned returns to the pool and is tried again ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Huntback gives no count of Zimbra servers the kit compromised and does not name the operator ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)).
  217  
  218  For detection, Huntback points to recipient addresses carrying shell syntax in the mail log, which marks an attempt whether or not it worked, followed within minutes by a download, and to plain HTTP from the mail server to port 443 or 8443 in firewall or proxy logs ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Hiding the product name from the SMTP banner only makes this one kit skip the server ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Where the bot is found, Huntback treats everything the zimbra account can read as exposed, including mailboxes, the LDAP and database passwords in the local configuration and the server's TLS keys, and advises rebuilding or restoring the server and rotating those secrets ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Because a cleaned server is tried again, the clean-up lasts only once the server runs 10.1.20 or later or the SNMP package or notifications are off.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -15 +15,2 @@ summary: >
  instances. {+Huntback reports a botnet kit whose Zimbra module queued 13,231 mail servers in November and re-targets+}
{+  servers that were cleaned but left exposed.+}
@@ -17 +18 @@ discovered_at: "2026-08-20T04:36:00Z"
updated_at: [-"2026-10-06T05:00:00Z"-]{+"2026-12-06T15:03:19Z"+}
@@ -26 +27 @@ entities: ["product:zimbra-collaboration", "malware:elock"]
techniques: [T1190, T1059.004, T1595.002, T1105, T1505.003, T1548.003, T1543.002, T1053.003, T1620, T1036.005, T1070.006, T1552.001, T1021.004, T1570, T1090, T1071.001, T1114.001, T1560.001, T1486, T1496.001, T1531, T1005, [-T1110]-]{+T1110, T1564.001, T1571]+}
@@ -82,0 +84,4 @@ sources:
  {+- url: "https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers"+}
{+    publisher: "Huntback"+}
{+    date: "2026-12-04"+}
{+    role: corroborating+}
@@ -166,0 +172,9 @@ updates:
  {+- at: "2026-12-06T15:03:19Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Huntback's analysis of 2026-12-04 shows a botnet kit's Zimbra module for this flaw: it queued 13,231+}
{+      mail servers on port 25, hides its request in TLS from plain-SMTP sensors, fetches its bot over+}
{+      plain HTTP on port 443 and re-targets servers that were cleaned but left exposed; the mail log and+}
{+      outbound proxy logs are where it shows.+}
{+    fields: [body, sources, summary, techniques]+}
@@ -198,0 +213,6 @@ Its detection is a process sequence on one host within 30 seconds, a shell start

{+## Update — 2026-12-06T15:03:19Z+}

{+Huntback, which runs decoys and scans the servers attackers use, published on 2026-12-04 the Zimbra module of one botnet operator's exploitation kit, collected from two of the operator's staging servers between 17 and 24 November ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). The module connects to the SMTP port and proceeds only when the greeting identifies Zimbra, upgrades the session to TLS where the server offers it, so a network sensor that reads only plain SMTP misses the request while the server's own mail log still records it, and leaves without waiting for proof, because the command runs later when Zimbra's monitoring processes its log ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). The delivered command downloads a bot with Zimbra's bundled curl, then the system curl, then wget, over plain HTTP on port 443 with a fallback on 8443, saves it as a hidden file in Zimbra's data directory or in /tmp and starts it as the zimbra user; the controller addresses are appended after the download, so the file on disk never matches the hash of the staged one ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). The kit's candidate list holds 13,231 mail servers on port 25, and a server that was hit and cleaned returns to the pool and is tried again ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Huntback gives no count of Zimbra servers the kit compromised and does not name the operator ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)).+}

{+For detection, Huntback points to recipient addresses carrying shell syntax in the mail log, which marks an attempt whether or not it worked, followed within minutes by a download, and to plain HTTP from the mail server to port 443 or 8443 in firewall or proxy logs ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Hiding the product name from the SMTP banner only makes this one kit skip the server ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Where the bot is found, Huntback treats everything the zimbra account can read as exposed, including mailboxes, the LDAP and database passwords in the local configuration and the server's TLS keys, and advises rebuilding or restoring the server and rotating those secrets ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Because a cleaned server is tried again, the clean-up lasts only once the server runs 10.1.20 or later or the SNMP package or notifications are off.+}
