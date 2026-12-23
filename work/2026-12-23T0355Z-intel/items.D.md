# S3#1
title: 'Storm-3429: Microsoft publishes the Entra ID attack chain against Ivanti integration apps; CCB and Expel
  carry Ivanti''s updated guidance (suspend Anonymous User on-premises, hundreds of customers report attempts)'
sources:
- url: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
  publisher: Microsoft Security Research / Defender Experts
  date: '2026-12-23'
  role: primary
- url: https://expel.com/blog/ivanti-itsm-incident-entra-app-access/
  publisher: Expel
  date: '2026-12-22'
  role: corroborating
- url: https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used
  publisher: Centre for Cybersecurity Belgium (CCB)
  date: '2026-12-22'
  role: corroborating
discovery_trace: 'first seen at: msft-ti, URL https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
  (primary, no pivot); expel feed -> https://expel.com/blog/ivanti-itsm-incident-entra-app-access/; news-search
  ''Ivanti ITSM'' -> CCB advisory, URL https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used'
summary: 'Microsoft published its first-party write-up of Storm-3429 (the entry holds it only through The Hacker
  News quoting an X post). Successful service-principal sign-ins start 2026-12-18 08:13 UTC with valid client secrets;
  the broad wave ran about 7.5 hours from 2026-12-19 22:16 UTC from cloud-hosted addresses. After Graph reconnaissance
  the actor searched mailboxes for password, secret, VPN, SQL, connection-string and API-key terms (the terms appear
  in Graph activity log RequestUri), added client secrets and certificates to other applications (some expiring
  December 2028), and where an app had Azure rights pulled storage account keys and AKS cluster-admin credentials
  and attempted a VM runCommand (execution unconfirmed). Microsoft says disable sign-in for the affected service
  principal, replace credentials, note app-only tokens stay valid 60 to 90 minutes, and export Entra sign-in logs
  early (7 days on Free, 30 on P1/P2). Expel independently observed the same chain at five organisations (read-only
  mailbox access, up to six messages per mailbox in under two seconds) and relays Ivanti''s 2026-12-22 update that
  all commercial ITSM customers should treat shared credentials as compromised and that hundreds of customers report
  attempted exploitation; CCB adds that Ivanti also asks on-premises ITSM customers to suspend Anonymous User functionality
  and that no notification is not proof of no impact.

  '
claims:
- text: 'Earliest successful service-principal sign-in Microsoft observed: 2026-12-18 08:13 UTC, to an app named
    Ivanti Entra ID Connector'
  kind: claim
  owner: Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
  passage: The earliest successful service principal sign-in Microsoft observed in an affected organization’s tenant,
    to an application named Ivanti Entra ID Connector.
- text: Microsoft assesses an agentic offensive framework automated the activity
  kind: assessment
  owner: Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
  passage: we assess that the actor used an agentic offensive framework (AOF) to automate it.
- text: Actor added secrets and certificates to other apps, signed in with them, and pulled storage keys and AKS
    credentials where apps had Azure access
  kind: claim
  owner: Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
  passage: it also added client secrets and certificates to other applications and later signed in with them
- text: Storage account access keys and AKS cluster credentials retrieved
  kind: claim
  owner: Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
  passage: it retrieved storage account keys and Azure Kubernetes Service (AKS) cluster credentials.
- text: App-only access tokens keep working until expiry, 60 to 90 minutes by default
  kind: fact
  owner: Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
  passage: which by default is 60 to 90 minutes for app-only tokens
- text: Sign-in logs are kept 7 days (Entra ID Free) or 30 days (P1/P2)
  kind: fact
  owner: Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
  passage: Microsoft Entra keeps sign-in logs for 7 days with Microsoft Entra ID Free and for 30 days with P1 or
    P2.
- text: 'Expel: mailbox access seen was read-only (no send, delete or inbox rules where mailbox visibility existed)'
  kind: claim
  owner: Expel
  source_url: https://expel.com/blog/ivanti-itsm-incident-entra-app-access/
  passage: 'The access we saw was read-only: no sending, deleting, or mailbox rules in the investigations where
    we had mailbox visibility.'
- text: 'Ivanti''s 2026-12-22 update: all commercial ITSM customers should consider shared credentials compromised;
    hundreds report attempted exploitation (relayed by Expel; Ivanti''s own page is a script shell and was not readable)'
  kind: claim
  owner: Ivanti, relayed by Expel
  source_url: https://expel.com/blog/ivanti-itsm-incident-entra-app-access/
  passage: In its December 22 update, Ivanti said all commercial ITSM customers should consider the credentials
    they shared with Ivanti compromised. It also said hundreds of customers have reported attempted exploitation.
- text: Ivanti recommends on-premises ITSM customers suspend Anonymous User functionality
  kind: claim
  owner: Ivanti, relayed by CCB
  source_url: https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used
  passage: Ivanti also recommends that ITSM on-premises customers suspend Anonymous User functionality.
- text: CCB advises not to treat lack of notification as proof of being unaffected
  kind: fact
  owner: CCB
  source_url: https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used
  passage: the CCB advises organisations not to treat the absence of a notification as confirmation that they are
    unaffected.
evidence:
- quote: Since December 18, 2026, Microsoft Defender Experts investigated a campaign targeting Ivanti’s service
    principals and application integrations
  attribution: Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
- quote: In its December 22 update, Ivanti said all commercial ITSM customers should consider the credentials they
    shared with Ivanti compromised.
  attribution: Expel, relaying Ivanti
  source_url: https://expel.com/blog/ivanti-itsm-incident-entra-app-access/
region_nexus: global; CCB (Belgium) advisory
primary_sector_nexus: 'indirect: any public body on Ivanti cloud ITSM with Entra ID integrations'
sector: technology
cves: []
techniques:
- T1199
- T1078.004
- T1098.001
- T1552.008
- T1555.006
- T1087.004
- T1069.003
- T1580
- T1114.002
- T1119
affected_products:
- Ivanti Neurons for ITSM
- Microsoft Entra ID
entity_keys:
- incident:ivanti-itsm-cloud-credential-database-incident-2026-12
- actor:storm-3429
- product:ivanti-neurons-for-itsm
- product:microsoft-entra-id
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer
extended_notes: 'SOCRadar''s 12-22 post and CyberScoop and SecurityWeek 12-22 relay the same Ivanti bulletin. Microsoft''s
  post carries advanced hunting queries and Defender XDR alert names (not reproduced here). Its ATT&CK list is the
  technique set above. Detection anchors the post names: Entra service-principal sign-in logs, Microsoft Graph activity
  logs (SignInActivityId joins to sign-in UniqueTokenIdentifier; search terms visible in RequestUri), Exchange MailItemsAccessed,
  audit of credential/owner/app-role additions since 2026-12-17, Conditional Access for workload identities.

  '

# S3#2
title: 'CVE-2026-128050: default-credential RCE in Mirth Connect, BridgeLink and Open Integration Engine exploited
  within 13 hours of disclosure (Unit 42)'
sources:
- url: https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt
  publisher: Palo Alto Networks Unit 42 (timely threat intel)
  date: '2026-12-22'
  role: primary
- url: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-01
  publisher: CISA (ICSMA-26-335-01)
  date: '2026-12-01'
  role: corroborating
discovery_trace: 'first seen at: unit42-timely-threat-intel, commit 7366ba8/ff1a76f, URL https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt
  -> CISA advisory, URL https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-01 (CSAF read with
  cisa csaf)'
summary: 'Unit 42 observed exploitation of CVE-2026-128050 (CVSS 9.8) on 2026-12-02 08:54 UTC, under 13 hours after
  CISA''s ICS medical advisory of 2026-12-01: a default administrator password on an exposed API lets an attacker
  create channels whose scripts run on the server. Affected: NextGen Healthcare Mirth Connect before 4.7.0, Innovar
  BridgeLink before 26.3.1, Open Integration Engine up to 4.6.0. Post-exploitation spawned shells from the integration
  service (mcservice.exe) to read mirth.properties and harvest SSH keys, AWS keys, PowerShell history and LLM API
  keys, then attempted connections to a Monero mining pool and a second exploitation server; a verification command
  ran first. The flaw is not in CISA KEV and CISA''s advisory (revised 2026-12-10) states no known public exploitation
  was reported to it. Hunting hooks: shells spawned by the Mirth/BridgeLink/OIE service or its Java runtime, credential-pattern
  searches, unexpected egress from integration-engine hosts; rotate the default admin password and keep the API
  off untrusted networks.

  '
claims:
- text: Exploitation observed 2026-12-02 08:54 UTC, under 13 hours after disclosure
  kind: claim
  owner: Unit 42
  source_url: https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt
  passage: We observed in-the-wild exploitation of CVE-2026-128050 (CVSS 9.8, CISA ICSMA-26-335-01) on 2026-12-02
    at 08:54 UTC, less than 13 hours after public disclosure on 2026-12-01.
- text: Affected products and versions
  kind: claim
  owner: Unit 42
  source_url: https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt
  passage: default credentials enabling remote script execution in NextGen Healthcare Mirth Connect (\<4.7.0), Innovar
    BridgeLink (\<26.3.1), and Open Integration Engine (\<=4.6.0).
- text: Post-exploitation reads mirth.properties and harvests SSH keys, cloud keys, PowerShell history and LLM API
    keys
  kind: claim
  owner: Unit 42
  source_url: https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt
  passage: harvest SSH keys, cloud credentials (AKIA), PowerShell history, and LLM API keys.
- text: At observation time no public PoC and no KEV listing
  kind: claim
  owner: Unit 42
  source_url: https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt
  passage: CVE-2026-128050 had no public proof-of-concept exploit or KEV listing
- text: 'CISA: no known public exploitation reported to CISA (advisory as revised 2026-12-10)'
  kind: fact
  owner: CISA
  source_url: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-01
  passage: No known public exploitation specifically targeting these vulnerabilities has been reported to CISA at
    this time.
- text: Mirth Connect fixed in 4.7.0 with channel scripts disabled by default server-wide
  kind: fact
  owner: CISA
  source_url: https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsma-26-335-01.json
  passage: Nextgen Healthcare has addressed the vulnerabilities in version 4.7.0. Channel scripts are now disabled
    by default server-wide
- text: Flaw requires default admin password, exposed API port and (Mirth) no configured RBAC extension
  kind: fact
  owner: CISA
  source_url: https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsma-26-335-01.json
  passage: is installed but remains default admin password is not changed and its API port is left exposed on the
    network
evidence:
- quote: We observed in-the-wild exploitation of CVE-2026-128050 (CVSS 9.8, CISA ICSMA-26-335-01) on 2026-12-02
    at 08:54 UTC, less than 13 hours after public disclosure on 2026-12-01.
  attribution: Palo Alto Networks Unit 42
  source_url: https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt
region_nexus: global; integration engines are used in hospitals and health networks
primary_sector_nexus: 'indirect: public hospitals, emergency medical services and health-data integration run by
  public bodies'
sector: healthcare
cves:
- CVE-2026-128050
cve_table:
- cve: CVE-2026-128050
  product: NextGen Healthcare Mirth Connect, Innovar BridgeLink, Open Integration Engine
  cvss: 9.8 (CNA icscert, v3.1); 9.3 v4
  epss: null
  kev: false
  exploited: yes, observed 2026-12-02 (Unit 42)
  affected: Mirth Connect < 4.7.0; BridgeLink < 26.3.1; Open Integration Engine <= 4.6.0
  fixed: Mirth Connect 4.7.0; BridgeLink 26.3.1; CISA names Open Integration Engine 4.6.1 (no such release is listed
    by the project, see extended_notes)
  type: use of default credentials leading to script execution (CWE-1392)
  vector: network
  auth: none beyond the unchanged default password
  source: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-335-01
techniques:
- T1190
- T1078.001
- T1059.003
- T1552.001
- T1552.003
- T1082
- T1496
affected_products:
- NextGen Healthcare Mirth Connect
- Innovar BridgeLink
- Open Integration Engine
entity_keys: []
new_entities:
- key: product:nextgen-mirth-connect
  type: product
  name: Mirth Connect
  aliases:
  - NextGen Connect
  summary: NextGen Healthcare's healthcare integration engine, affected by CVE-2026-128050 (CISA ICSMA-26-335-01,
    2026-12-01).
- key: product:innovar-bridgelink
  type: product
  name: BridgeLink
  aliases: []
  summary: Innovar Healthcare integration engine, fixed for CVE-2026-128050 in 26.3.1 (CISA).
- key: product:open-integration-engine
  type: product
  name: Open Integration Engine
  aliases:
  - OIE
  summary: Open-source fork of Mirth Connect, affected by CVE-2026-128050 up to 4.6.0 (CISA, Unit 42).
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: new
extended_notes: 'Exploitation is single-source (Unit 42 first-hand telemetry); CISA confirms the flaw, not the exploitation.
  CISA''s advisory names 4.6.1 as the Open Integration Engine fix, but the project''s GitHub releases list v4.7.0
  (2026-10-21) as latest and no 4.6.1 tag (GitHub API checked this run); v4.7.0 release notes do not mention a default-password
  change, so changing the admin password is the load-bearing step. Siblings in the same advisory, no exploitation
  reported: CVE-2026-128061 (default keystore credentials, CVSS 6.4) and CVE-2026-128062 (no password complexity
  rules, 6.5). The flaw predates the window; the exploitation report (2026-12-22) is the in-window development.
  The default admin port and probe command are deliberately left out.

  '

# S3#3
title: 'W3C breached through an unauthenticated RCE in the Nu HTML Checker (GHSA-h42g-x9f9-rgvr, no CVE): 32 hours
  of lateral movement, password hashes and mailboxes copied'
sources:
- url: https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/
  publisher: W3C
  date: '2026-12-21'
  role: primary
- url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
  publisher: validator/validator project advisory
  date: '2026-12-22'
  role: primary
- url: https://thehackernews.com/2026/12/hacker-breaches-w3c-via-critical-html.html
  publisher: The Hacker News
  date: '2026-12-22'
  role: corroborating
discovery_trace: 'first seen at: hackernews, URL https://thehackernews.com/2026/12/hacker-breaches-w3c-via-critical-html.html
  -> primary: W3C incident report, URL https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/ ->
  primary: GitHub advisory, URL https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr'
summary: 'W3C says an attacker used a flaw in its public Nu HTML Checker on 19 December to run commands on the validator
  servers, then over 32 hours used SSH keys and system passwords found there to reach many internal servers, configuration
  management and source repositories; the directory holding account password hashes and several staff and board
  mailboxes were copied or read. The project advisory rates it critical (CVSS 9.8, no CVE): when the checker runs
  as a web service (servlet, vnu.war or the Docker image), an unauthenticated request can pass its own schema through
  the schema or preset parameters, which the bundled Saxon 9.1 evaluates with Java extension functions enabled,
  giving command execution and file reads. Fixed in 26.12.22 (Maven nu.validator:validator and npm vnu-jar); the
  command-line checker is not affected by itself. Self-hosters of a checker service should upgrade or block non-preset
  schema and preset values at a reverse proxy (POST bodies included), treat an exposed instance as possibly compromised,
  and rotate every credential its service user could read.

  '
claims:
- text: Attacker ran commands on validator servers on 19 December via the Nu HTML Checker
  kind: claim
  owner: W3C
  source_url: https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/
  passage: On 19 December they used it to run commands on the servers hosting that service.
- text: Over 32 hours moved to other internal systems with SSH keys and system passwords found on the way
  kind: claim
  owner: W3C
  source_url: https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/
  passage: over the next 32 hours, they moved to other internal systems. They used SSH keys and system passwords
    they found along the way
- text: Account credential directory copied
  kind: claim
  owner: W3C
  source_url: https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/
  passage: The attacker copied the directory that stores W3C account credentials.
- text: Staff and board mailboxes copied or read
  kind: claim
  owner: W3C
  source_url: https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/
  passage: a number of staff and board mailboxes were copied or read.
- text: Unauthenticated request can run arbitrary commands when run as a web service
  kind: fact
  owner: validator project
  source_url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
  passage: an unauthenticated request can run arbitrary commands on the server, as the user the checker runs as.
- text: Fixed in 26.12.22
  kind: fact
  owner: validator project
  source_url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
  passage: Fixed in 26.12.22.
- text: No CVE assigned at publication
  kind: fact
  owner: validator project
  source_url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
  passage: 'CVE ID: No known CVE'
- text: Access logs do not show POST bodies
  kind: fact
  owner: validator project
  source_url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
  passage: bearing in mind that a POST body doesn’t show up in most access logs
evidence:
- quote: The attacker got in through a vulnerability in one of our public web services, the Nu HTML Checker
  attribution: W3C
  source_url: https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/
- quote: Treat a server that’s been reachable this way as possibly compromised.
  attribution: validator project advisory
  source_url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
region_nexus: global; self-hosted HTML/accessibility validators are common in public-web teams and CI pipelines
  (not reported for Switzerland)
primary_sector_nexus: 'indirect: web teams that self-host the checker'
sector: technology
cves: []
techniques:
- T1190
- T1552.001
- T1552.004
- T1021.004
- T1114.002
affected_products:
- Nu HTML Checker (vnu.jar, vnu.war, Docker image, npm vnu-jar, Maven nu.validator:validator)
entity_keys: []
new_entities:
- key: incident:w3c-infrastructure-intrusion-2026-12
  type: incident
  name: W3C infrastructure intrusion (December 2026)
  aliases: []
  summary: W3C reports an attacker entered through its public Nu HTML Checker on 19 December 2026 and moved through
    internal systems until cut off on 20 December (W3C, 2026-12-21).
- key: product:nu-html-checker
  type: product
  name: Nu HTML Checker
  aliases:
  - vnu
  - validator.nu
  summary: Open-source HTML validator that powers the W3C validator and can run as a web service; fixed in 26.12.22
    for GHSA-h42g-x9f9-rgvr (project advisory, 2026-12-22).
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'The exploitation statement rests on the victim''s own report; the flaw and fix rest on the project
  advisory (the maintainers'' credits are not checked for independence from W3C). W3C also suspended its CSS, i18n,
  feed, RDF and link validators as a precaution and reset all account passwords; W3C accounts may be held by public-body
  staff who join W3C groups, so reused passwords are a secondary action.

  '

# S3#12
title: 'Node.js 26 JSON.parse use-after-free (CVE-2026-143945): Microsoft publishes exposure, detection and hunting
  guidance; no exploitation observed'
sources:
- url: https://www.microsoft.com/en-us/security/blog/2026/12/22/defending-against-critical-json-parse-vulnerability-node-js/
  publisher: Microsoft Security Research
  date: '2026-12-23'
  role: primary
discovery_trace: 'first seen at: msft-ti, URL https://www.microsoft.com/en-us/security/blog/2026/12/22/defending-against-critical-json-parse-vulnerability-node-js/
  (primary)'
summary: 'Microsoft describes CVE-2026-143945 (CVSS 9.8 by the OpenJS Foundation), a use-after-free in the V8 14.6
  JSON parser of Node.js 26 that a deeply nested malformed document triggers without authentication; catching the
  SyntaxError or using a framework body parser does not stop the corruption. Public PoC code crashes an app with
  one request; the reproduced RCE needs a reflected parsed body of attacker-controlled size, the exact build it
  was written for and direct access (nginx in front defeats that exploit, not the crash). Affected: 26 through 26.15.0
  and 27 alpha through 27.0.0-alpha.0.3.0; fixed in 26.15.1. Microsoft saw no exploitation as of 22 December; upgrade,
  restart every process, rebuild base images, and watch for unexpected Node crashes, repeated malformed JSON and
  unusual child processes.

  '
claims:
- text: Public PoC crashes a vulnerable application with a single request
  kind: claim
  owner: Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/defending-against-critical-json-parse-vulnerability-node-js/
  passage: Public proof-of-concept code demonstrates that attackers can crash a vulnerable application with a single
    request.
- text: No exploitation observed as of 2026-12-22
  kind: claim
  owner: Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/defending-against-critical-json-parse-vulnerability-node-js/
  passage: Microsoft has not observed exploitation of this vulnerability or any related compromise in customer environments
- text: nginx in front prevented the reported RCE exploit
  kind: claim
  owner: Node.js project via Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/defending-against-critical-json-parse-vulnerability-node-js/
  passage: placing nginx in front of the application prevented successful execution of the reported exploit.
- text: Upgrade Node.js 26 to 26.15.1 or later
  kind: fact
  owner: Microsoft
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/22/defending-against-critical-json-parse-vulnerability-node-js/
  passage: Upgrade Node.js 26 to version 26.15.1 or later
evidence: []
region_nexus: global
primary_sector_nexus: 'indirect: internet-facing Node.js applications'
sector: technology
cves:
- CVE-2026-143945
cve_table:
- cve: CVE-2026-143945
  product: Node.js (V8 JSON parser)
  cvss: 9.8 (CNA OpenJS, v3.0)
  epss: null
  kev: false
  exploited: no, per Microsoft 2026-12-22
  affected: Node.js 26 <= 26.15.0; Node.js 27 alpha <= 27.0.0-alpha.0.3.0; 22 and 24 not affected
  fixed: 26.15.1; 27.0.0-alpha.0.4.0
  type: use-after-free (CWE-416)
  vector: network
  auth: none
  source: https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability
techniques:
- T1190
- T1499.004
affected_products:
- Node.js
entity_keys:
- product:node-js
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: new
borderline: true
borderline_reason: 'Dropped 2026-12-19 and 12-22 (no exploitation, narrow RCE conditions). Reopen condition was
  a tested PoC or exploitation: Microsoft states public PoC code crashes an app; no exploitation'
extended_notes: 'The Node.js project page is cited by Microsoft; not fetched in this run. S3 claimed the CVE before
  S1 could (claimed.tsv 03:59Z).

  '

