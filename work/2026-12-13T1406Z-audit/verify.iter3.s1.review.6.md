# review entries/2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 11/11, evidence 7/7, updates 5/6, sections 3/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-73570, Zimbra Collaboration: a pre-auth command injection patched without a CVE in July is exploited, with probing before disclosure and root escalation, secret theft and cluster-wide movement observed"
    5  headline: "Fixed 20 July, identified 13 August, probed from 28 July: an upgrade does not show a Zimbra host is clean"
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
        … 11 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 40-83
   84  closed_sources: []
   85  evidence:
        … 7 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 86-108
  109  verification: multi-source
  110  sourcing_note: >
  111    Exploitation is confirmed first-hand by Microsoft Threat Intelligence, which investigated intrusions in more than one
  112    region and industry and names no actor, and CISA lists the flaw in KEV; ENISA's EU Vulnerability Database lists it
  113    in the EU KEV catalog from 2026-08-18 and CERT-FR relayed that. Zimbra's own advisory table carries no CVSS score for this
  114    CVE (its score column reads TBD), so the 8.9 comes from the ENISA record, which is cited directly, and the EPSS figure is FIRST's score for 2026-10-20. CSIRT Italia's account of ransomware, cryptomining and data theft comes from incidents it handled itself, and it says the evidence does not tie its two ransomware cases to one actor or payload. Elastic Security Labs reproduced the chain in its own lab; its detection sequence and its finding about public proofs of concept are its own.
  115  confidence: high
  116  references: []
  117  deep_dive: false
  118  deep_dive_category: null
  119  org_triage: null
  120  classification:
  121    reliability: A
  122    credibility: 1
  123  watchlist_hit: false
  124  actions:
  125    - "Upgrade every Zimbra Collaboration host to 10.1.21 (10.1.20 is the minimum for CVE-2026-73570); where the upgrade cannot happen at once, remove the zimbra-snmp package or disable SNMP notifications and restrict SNMP and SMTP to trusted hosts."
  126    - "On every host that ran a build before 10.1.20 with SNMP notifications enabled at any time since 2026-07-28, upgrading is not enough: rotate all domain zimbraPreAuthKey values and run the compromise check on every mailbox node, covering the zimbra user's crontab and /opt/zimbra/.ssh/authorized_keys, JSP or stray text files under /opt/zimbra/jetty_base/webapps/zimbra/public, droppers in /tmp and /var/tmp, and outbound connections from the mail server; where web shells or an LDAP dump turn up, rotate every mailbox and administrative credential."
  127  updates:
  128  … 2026-10-02T04:54:58Z update: Microsoft Threat Intelligence published first-hand analysis of confirmed intrusions: probing of the injection point from 2026-07-28, before the 2026-08-13 disclosure, then web shells, root escalation, theft of Zimbra's authentication keys and cluster-wide movement, with the injection signature to hunt for. The 10.1.21 release, which also fixes unauthenticated password-recovery code prediction, and NCSC-CH's advisory of 2026-10-01 are added. CISA's KEV listing of 2026-08-21, not recorded before, is added; the 10.1.20 release date is corrected to 2026-07-20, the EPSS score is refreshed to 0.117 (FIRST, 2026-10-01), ENISA's 18 August date is its EU KEV listing, and the actions now ask for a compromise check as well as the upgrade.
  140  … 2026-10-06T05:00:00Z update: CSIRT Italia's bulletin of 2026-10-05 reports compromises of exposed Zimbra servers through CVE-2026-73570 that ended in ELock-family ransomware, cryptomining, web shells with theft of the LDAP database and credential hashes, and a 48-hour mail outage for more than 6,000 mailboxes, and found no intrusion on regularly updated instances. Its host checks (the zimbra user's crontab and authorized_keys, JSP files in the Jetty public directory, droppers in temporary directories, egress) are added to the compromise check.
  150  … 2026-10-21T08:12:17Z improvement internal: EPSS refreshed from 0.117 (FIRST, 2026-10-01) to 0.717 (FIRST, 2026-10-20); the score rose on 2026-10-06 and the sourcing note now dates it 2026-10-20.
  158  … 2026-10-24T03:44:32Z improvement: Elastic Security Labs reproduced the chain and found that several public proofs of concept never trigger it, so a failed test does not show a host is patched; its process-lineage detection for the Swatchdog notification path is added to the detection guidance.
  166  … 2026-12-06T15:03:19Z update: Huntback's analysis of 2026-12-04 shows a botnet kit's Zimbra module for this flaw: it queued 13,231 mail servers on port 25, hides its request in TLS from plain-SMTP sensors, fetches its bot over plain HTTP on port 443 and re-targets servers that were cleaned but left exposed; the mail log and outbound proxy logs are where it shows.
  175    - at: "2026-12-13T15:49:15Z"
  176      run_id: 2026-12-13T1406Z-audit
  177      type: improvement
  178      internal: true
  179      summary: >
  180        Trim of the main analysis from 857 to 547 words: cut the July release's fix count and the vendor's
  181        disclosure quote (with it the Hacker News source and evidence records that carried only that claim),
  182        the paragraph on CVE-keyed patch processes and the takeaway sentence restating it, ENISA's score and
  183        EU KEV date (both in the CVE record and the CERT-FR sentence), the identifier's date the ENISA
  184        citation already carries, the Exposure line's package-check clause the takeaway repeats, two clauses
  185        of detection colour, and an introductory detection sentence; the Triage line became its own
  186        paragraph. The Detection line keeps Microsoft's trailing-comment detail of the injection signature
  187        and Elastic's advice to hunt retroactively with its rule, and the headline states the takeaway's
  188        point instead of the cut paragraph's; the network-side detection sentence lost a four-word clause.
  189      fields: [body, sources, evidence, headline]
  190  migrated_from: null
  191  ---
  192  
  193  Zimbra's own security-advisory table records the fix for CVE-2026-73570 as "Fixed a command injection vulnerability in the SNMP monitoring component when SNMP notifications are enabled", shipped in release 10.1.20 ([Zimbra, 2026-08-13](https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories)). That release went out on 20 July 2026 ([Zimbra, 2026-07-20](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.20)). The identifier arrived 24 days later, and the ENISA record describes the mechanism in full: because untrusted input is not properly sanitised during SNMP notification processing, "an unauthenticated attacker can send specially crafted SMTP requests that may result in execution of arbitrary operating system commands as the Zimbra user" ([ENISA EU Vulnerability Database, 2026-08-13](https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570)).
  194  
  195  On 19 August CERT-FR issued its own advisory for the Zimbra bulletin and stated plainly that ENISA records CVE-2026-73570 as actively exploited ([CERT-FR, 2026-08-19](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1041/)).
  196  
  197  **Exposure:** Zimbra Collaboration before 10.1.20 with the optional zimbra-snmp package installed and SNMP notifications enabled; CSIRT Italia also found compromises through older flaws on unsupported or unpatched lines ([ACN / CSIRT Italia, 2026-10-05](https://www.acn.gov.it/portale/w/zimbra-zcs-rilevato-sfruttamento-di-vulnerabilita-in-versioni-non-aggiornate)).
  198  
  199  **Detection:** In process-execution telemetry with parent lineage, a shell created by Perl running a generated swatchdog script is the baseline Microsoft's hunting logic starts from, and the signal is the injection signature inside that invocation: a legitimate snmptrap invocation immediately followed by shell metacharacters and a wget or curl call wrapped in a trailing # comment ([Microsoft Threat Intelligence, 2026-09-30](https://www.microsoft.com/en-us/security/blog/2026/09/30/unauthenticated-command-injection-on-internet-facing-mail-servers-tracking-cve-2026-73570/)). Elastic describes the same lineage as a sequence on one host within 30 seconds: a shell whose parent is a Perl process running the generated Swatchdog script and whose command line carries snmptrap and the service-name and service-status MIB strings, then any child of that shell other than snmptrap — Elastic advises hunting retroactively with it ([Elastic Security Labs, 2026-10-23](https://www.elastic.co/security-labs/threat-command/command-injection-zimbra-cve-2026-73570)). On the network side, the wget or curl call shows up as an outbound connection from the mail server made by the zimbra account. CSIRT Italia adds host checks for a server already compromised: the zimbra user's crontab and /opt/zimbra/.ssh/authorized_keys, SNMP exploit scripts under /opt/zimbra/data/tmp, JSP files or stray text files in the Jetty public directory, droppers, miners and ransomware payloads in /tmp and /var/tmp ([ACN / CSIRT Italia, 2026-10-05](https://www.acn.gov.it/portale/w/zimbra-zcs-rilevato-sfruttamento-di-vulnerabilita-in-versioni-non-aggiornate)).
  200  
  201  **Triage:** the notification path itself legitimately runs a shell that invokes snmptrap, so a shell child of the swatchdog Perl script is not suspicious on its own; the discriminator is what the command line carries beyond the snmptrap invocation, namely shell metacharacters followed by a wget, curl or other non-snmptrap command ([Microsoft Threat Intelligence, 2026-09-30](https://www.microsoft.com/en-us/security/blog/2026/09/30/unauthenticated-command-injection-on-internet-facing-mail-servers-tracking-cve-2026-73570/)).
  202  
  203  **Defender takeaway:** the check that scopes this is a package check, not a version check: a Zimbra estate without the optional zimbra-snmp package installed and SNMP notifications enabled is not exposed to this flaw regardless of build. For everyone else, 10.1.20 or later is the remediation and removing the package or disabling notifications is the control that works without a maintenance window. Because exploitation preceded the identifier, an upgrade does not show that a host is clean: the compromise check is the second half of the remediation, covering the web shells, sudo configuration, systemd units and Zimbra secrets Microsoft describes. A failed test with a public proof of concept is not evidence that a host is patched: Elastic found that several of them write a payload Swatchdog never matches, so decide on the package, the SNMP notification setting and the version, not on a proof-of-concept run ([Elastic Security Labs, 2026-10-23](https://www.elastic.co/security-labs/threat-command/command-injection-zimbra-cve-2026-73570)).
  204  
  205  ## Update — 2026-10-02T04:54:58Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 312 words, lines 205-212
  213  ## Update — 2026-10-06T05:00:00Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 514 words, lines 213-218
  219  ## Improvement — 2026-10-24T03:44:32Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 251 words, lines 219-224
  225  ## Update — 2026-12-06T15:03:19Z
  226  
  227  Huntback, which runs decoys and scans the servers attackers use, published on 2026-12-04 an analysis of the Zimbra module of one botnet operator's exploitation kit, collected from two of the operator's servers between 17 and 24 November ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). The module connects to the SMTP port and proceeds only when the greeting identifies Zimbra, upgrades the session to TLS where the server offers it, so a network sensor that reads only plain SMTP misses the request while the server's own mail log still records it, and leaves without waiting for proof, because the command runs later when Zimbra's monitoring processes its log ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). The delivered command downloads a bot with Zimbra's bundled curl, then the system curl, then wget, over plain HTTP on port 443 with a fallback on 8443, saves it as a hidden file in Zimbra's data directory or in /tmp and starts it as the zimbra user; the controller addresses are appended after the download, so the file on disk never matches the hash of the staged one ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). The kit's candidate list holds 13,231 mail servers on port 25, and a server that was hit and cleaned returns to the pool and is tried again ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Huntback gives no count of Zimbra servers the kit compromised and does not name the operator ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)).
  228  
  229  For detection, Huntback points to recipient addresses carrying shell syntax in the mail log, which marks an attempt whether or not it worked, followed within minutes by a download, and to plain HTTP from the mail server to port 443 or 8443 in firewall or proxy logs ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Hiding the product name from the SMTP banner only makes this one kit skip the server ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Where the bot is found, Huntback treats everything the zimbra account can read as exposed, including mailboxes, the LDAP and database passwords in the local configuration and the server's TLS keys, and advises rebuilding or restoring the server and rotating those secrets ([Huntback, 2026-12-04](https://huntback.io/blog/zimbra-cve-2026-73570-botnet-kit-13231-mail-servers)). Because a cleaned server is tried again, the clean-up lasts only once the server runs 10.1.20 or later or the SNMP package or notifications are off.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-73570, Zimbra Collaboration: a pre-auth command injection patch
headline: "Fixed[-on-] 20 July, identified[-on-] 13 August, probed from 28 July: {+an upgrade does not show+} a [-CVE-keyed patch process never saw this one coming"-]{+Zimbra host is clean"+}
@@ -52,4 +51,0 @@ sources:
[-  - url: "https://thehackernews.com/2026/07/zimbra-patches-critical-snmp-command.html"-]
[-    publisher: "The Hacker News"-]
[-    date: "2026-07-21"-]
[-    role: corroborating-]
@@ -96,2 +91,0 @@ evidence:
[-  - quote: "none of the identified vulnerabilities have been flagged as actively exploited"-]
[-    publisher: "The Hacker News"-]
@@ -180,0 +175,15 @@ updates:
  {+- at: "2026-12-13T15:49:15Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      Trim of the main analysis from 857 to 547 words: cut the July release's fix count and the vendor's+}
{+      disclosure quote (with it the Hacker News source and evidence records that carried only that claim),+}
{+      the paragraph on CVE-keyed patch processes and the takeaway sentence restating it, ENISA's score and+}
{+      EU KEV date (both in the CVE record and the CERT-FR sentence), the identifier's date the ENISA+}
{+      citation already carries, the Exposure line's package-check clause the takeaway repeats, two clauses+}
{+      of detection colour, and an introductory detection sentence; the Triage line became its own+}
{+      paragraph. The Detection line keeps Microsoft's trailing-comment detail of the injection signature+}
{+      and Elastic's advice to hunt retroactively with its rule, and the headline states the takeaway's+}
{+      point instead of the cut paragraph's; the network-side detection sentence lost a four-word clause.+}
{+    fields: [body, sources, evidence, headline]+}
@@ -184 +193,3 @@ migrated_from: null
… 2026-08-13](https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories)). That release went out on 20 July 2026 ([Zimbra, [-2026-07-20](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.20)) carrying nine fixes, and at the time none of them had been flagged as actively exploited; the vendor's stated position was that "in line with industry best practices, information disclosure is limited for security vulnerability fixes" ([The Hacker News, 2026-07-21](https://thehackernews.com/2026/07/zimbra-patches-critical-snmp-command.html)).-]{+2026-07-20](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.20)).+} The identifier arrived 24 days later,[-on 13 August,-] and the ENISA record describes the mechanism in full: because …

[-ENISA scores it 8.9 with high attack complexity ([ENISA EU Vulnerability Database, 2026-08-13](https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570)), and the flaw applies only to deployments where-]{+On 19 August CERT-FR issued its own advisory for+} the [-optional zimbra-snmp package is installed-]{+Zimbra bulletin+} and [-SNMP notifications are enabled.-]{+stated plainly that ENISA records CVE-2026-73570 as actively exploited ([CERT-FR, 2026-08-19](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1041/)).+}
@@ -186 +197 @@ Zimbra's own security-advisory table records the fix for CVE-2026-73570 as "Fixe
[-On 19 August CERT-FR issued its own advisory for the-]{+**Exposure:**+} Zimbra [-bulletin and stated plainly that ENISA records CVE-2026-73570 as actively exploited ([CERT-FR, 2026-08-19](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1041/)). ENISA's record lists it in the EU KEV catalog from 18 August ([ENISA EU Vulnerability Database, 2026-08-13](https://euvd.enisa.europa.eu/vulnerability/CVE-2026-73570)). What makes this worth an out-of-band look rather than a place in the next patch window is the sequence rather than the score: the code was fixed in July with no identifier attached, so an estate that drives its patching from CVE feeds, scanner signatures or an SBOM pipeline had nothing to match against for 24 days, and the flaw only became visible to those processes five days-]{+Collaboration+} before[-it was recorded as exploited. Anyone who upgraded to-] 10.1.20 [-in July for unrelated reasons is already covered-]{+with the optional zimbra-snmp package installed+} and [-does not know it; anyone who deferred is now-]{+SNMP notifications enabled; CSIRT Italia also found compromises through older flaws on unsupported or+} unpatched [-against a flaw with a published exploitation status.-]{+lines ([ACN / CSIRT Italia, 2026-10-05](https://www.acn.gov.it/portale/w/zimbra-zcs-rilevato-sfruttamento-di-vulnerabilita-in-versioni-non-aggiornate)).+}
@@ -188 +199 @@ On 19 August CERT-FR issued its own advisory for the Zimbra bulletin and stated
[-**Exposure:** Zimbra Collaboration before 10.1.20-]{+**Detection:** In process-execution telemetry+} with {+parent lineage, a shell created by Perl running a generated swatchdog script is+} the [-optional zimbra-snmp package installed-]{+baseline Microsoft's hunting logic starts from,+} and [-SNMP notifications enabled, which makes it-]{+the signal is the injection signature inside that invocation:+} a [-package check rather than-]{+legitimate snmptrap invocation immediately followed by shell metacharacters and a wget or curl call wrapped in a trailing # comment ([Microsoft Threat Intelligence, 2026-09-30](https://www.microsoft.com/en-us/security/blog/2026/09/30/unauthenticated-command-injection-on-internet-facing-mail-servers-tracking-cve-2026-73570/)). Elastic describes the same lineage as a sequence on one host within 30 seconds:+} a [-version check;-]{+shell whose parent is a Perl process running the generated Swatchdog script … (69 words, whole in the current state above) … an outbound connection from the mail server made by the zimbra account.+} CSIRT Italia [-also found compromises through older flaws on unsupported-]{+adds host checks for a server already compromised: the zimbra user's crontab and /opt/zimbra/.ssh/authorized_keys, SNMP exploit scripts under /opt/zimbra/data/tmp, JSP files+} or [-unpatched lines-]{+stray text files in the Jetty public directory, droppers, miners and ransomware payloads in /tmp and /var/tmp+} ([ACN / CSIRT Italia, 2026-10-05](https://www.acn.gov.it/portale/w/zimbra-zcs-rilevato-sfruttamento-di-vulnerabilita-in-versioni-non-aggiornate)).
@@ -190 +201 @@ On 19 August CERT-FR issued its own advisory for the Zimbra bulletin and stated
[-**Detection:** The behaviour to look for follows from the mechanism. Command injection at the point where a notification is formatted means the observable is a command run from the notification path that carries more than the notification itself. In process-execution telemetry with parent lineage, a shell created by Perl running a generated swatchdog script is the baseline Microsoft's hunting logic starts from, and the signal is the injection signature inside that invocation: a legitimate snmptrap invocation immediately followed by shell metacharacters and a wget or curl call, wrapped in a trailing comment character that swallows the remaining legitimate arguments ([Microsoft Threat Intelligence, 2026-09-30](https://www.microsoft.com/en-us/security/blog/2026/09/30/unauthenticated-command-injection-on-internet-facing-mail-servers-tracking-cve-2026-73570/)). Elastic describes the same lineage as a two-step sequence on one host within 30 seconds: a shell whose parent is a Perl process running the generated Swatchdog script and whose command line carries snmptrap and the service-name and service-status MIB strings, then any child of that shell other than snmptrap, which Elastic calls a very strong indicator of successful exploitation and also uses to hunt retroactively for pre-patch attempts ([Elastic Security Labs, 2026-10-23](https://www.elastic.co/security-labs/threat-command/command-injection-zimbra-cve-2026-73570)). On the network side, the wget or curl call in the injection signature shows up as an outbound connection from the mail server made by the zimbra account. CSIRT Italia adds host checks for a server already compromised: the zimbra user's crontab and /opt/zimbra/.ssh/authorized_keys, SNMP exploit scripts under /opt/zimbra/data/tmp, JSP files or stray text files in the Jetty public directory, droppers, miners and ransomware payloads in /tmp and /var/tmp ([ACN / CSIRT Italia, 2026-10-05](https://www.acn.gov.it/portale/w/zimbra-zcs-rilevato-sfruttamento-di-vulnerabilita-in-versioni-non-aggiornate)).-]**Triage:** the notification path itself legitimately runs a shell that …
@@ -192 +203 @@ On 19 August CERT-FR issued its own advisory for the Zimbra bulletin and stated
… sudo configuration, systemd units and Zimbra secrets Microsoft describes. A[-vendor fix that ships ahead of its identifier is also invisible to every CVE-keyed process an organisation runs, so "we patch what the scanner shows" leaves a gap exactly as long as the gap between the release and the CVE. A-] failed test with a public proof of concept is not …
