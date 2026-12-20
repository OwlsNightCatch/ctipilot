# review entries/2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 3/4, evidence 5/5, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "Gunra ransomware-as-a-service: a joint six-agency advisory documents FortiOS edge exploitation, a persistent MFA backdoor built from one fixed OTP value, and a Linux encryptor whose keys can be reconstructed"
    5  headline: "Six agencies publish the Gunra RaaS playbook — edge exploitation, an OTP-value MFA backdoor, and a recoverable Linux key"
    6  summary: >
    7    The FBI, CISA, DC3, NSA, the US Secret Service and South Korea's National Police Agency published joint advisory
    8    AA26-222A on 2026-08-10 on Gunra, a Conti-derived double-extortion ransomware-as-a-service that opened an affiliate
    9    programme in January 2026 and lists victims across Europe, the Americas, the Middle East, Africa and Asia-Pacific in
   10    government services, utilities, healthcare, financial services, transport and critical manufacturing. Initial access
   11    is exploitation of the known FortiOS and FortiProxy authentication-bypass flaws CVE-2024-55591 and CVE-2025-24472 on
   12    internet-facing firewall and VPN appliances, after which the actors abuse scheduled tasks to create a persistent
   13    super-user account, and — in one case — edited the authentication-processing files on a victim's VDI authentication
   14    portal so that one attacker-chosen one-time-password value always validated, giving a durable MFA bypass that survives
   15    password resets. The advisory also records a defender-usable weakness: the Linux encryptor seeds its key generator
   16    with the system clock, so responders may reconstruct keys from file timestamps and recover data without paying.
   17  discovered_at: "2026-08-11T04:36:00Z"
   18  updated_at: null
   19  event_date: "2026-08-10"
   20  run_id: 2026-08-11T0411Z-intel
   21  priority: high
   22  immediate_action: null
   23  tags: [ransomware, organized-crime, actively-exploited, auth-bypass, identity, vulnerabilities]
   24  regions: [global, europe]
   25  sectors: [public-sector, healthcare, finance, energy, transport, manufacturing]
   26  entities: [actor:gunra]
   27  techniques: [T1190, T1133, T1078.001, T1078.002, T1098, T1021.001, T1021.002, T1003, T1003.003, T1550.002, T1550.003, T1040, T1539, T1556.006, T1555, T1685, T1070.003, T1678, T1622, T1679, T1049, T1083, T1106, T1005, T1114, T1530, T1560, T1567, T1048, T1486, T1490, T1047, T1059.003, T1105, T1572, T1657]
   28  affected_products: ["Fortinet FortiOS", "Fortinet FortiProxy"]
   29  cves:
   30    - id: CVE-2024-55591
   31      cvss: null
   32      epss: null
   33      type: auth-bypass
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [exploited, patch-available, cisa-kev]
   37      affected: "FortiOS 7.0.0 through 7.0.16; FortiProxy 7.0.0 through 7.0.19 and 7.2.0 through 7.2.12"
   38      fixed: "FortiOS 7.0.17; FortiProxy 7.0.20 and 7.2.13"
   39    - id: CVE-2025-24472
   40      cvss: null
   41      epss: null
   42      type: auth-bypass
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [exploited, patch-available, cisa-kev]
   46      affected: "FortiOS 7.0.0 through 7.0.16; FortiProxy 7.0.0 through 7.0.19 and 7.2.0 through 7.2.12"
   47      fixed: "FortiOS 7.0.17; FortiProxy 7.0.20 and 7.2.13"
   48  sources:
   49    - url: "https://fortiguard.fortinet.com/psirt/FG-IR-24-535"
   50      publisher: "Fortinet PSIRT (FG-IR-24-535)"
   51      date: "2025-01-14"
   52      role: primary
        … 3 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 53-64
   65  closed_sources: []
   66  evidence:
        … 5 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 67-77
   78  verification: multi-source
   79  sourcing_note: "Primary is the joint advisory of six national authorities, which is also the disclosing party for the FBI and KNPA case material it describes; the Linux key-recovery weakness is corroborated by the independent research the advisory itself cites."
   80  confidence: high
   81  references: []
   82  deep_dive: true
   83  deep_dive_category: ransomware-affiliate
   84  org_triage: null
   85  classification:
   86    reliability: A
   87    credibility: 2
   88  watchlist_hit: false
   89  actions:
   90    - "Search authentication-server change history on every VDI, SSL-VPN and SSO portal for edits to authentication-processing files, and re-validate that a repeated OTP value cannot authenticate — a password reset and an MFA re-enrolment do not remove this backdoor."
   91    - "If a Linux host has been encrypted by the Gunra ELF variant, preserve the encrypted files, their timestamps and the system logs before any rebuild: the advisory states the keys can be reconstructed from file timestamps, and reimaging destroys the recovery path."
   92  updates:
   93  … 2026-12-13T14:33:23Z update internal: CISA lists CVE-2024-55591, CVE-2025-24472 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
  101    - at: "2026-12-20T15:25:21Z"
  102      run_id: 2026-12-20T1406Z-audit
  103      type: correction
  104      summary: >
  105        Fortinet's FG-IR-24-535 lists FortiOS 7.0.0 through 7.0.16 and FortiProxy 7.0.0 through 7.0.19 and
  106        7.2.0 through 7.2.12 as affected, fixed in FortiOS 7.0.17 and FortiProxy 7.0.20 and 7.2.13; FortiOS
  107        7.2, 7.4 and 7.6 are not affected.
  108      fields: [actions, body, classification, cves, evidence, sources]
  109  migrated_from: null
  110  ---
  111  
  112  Six authorities — the FBI, CISA, the Department of Defense Cyber Crime Center, the NSA, the US Secret Service and the Republic of Korea's National Police Agency — published a joint #StopRansomware advisory on Gunra on 2026-08-10 ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)). Gunra first appeared in April 2025 and is, in the authoring agencies' assessment, based on or significantly influenced by the Conti source code leaked in 2022; as of January 2026 it runs a structured affiliate programme advertised on criminal forums, and the FBI records the group also operating under the name Golden Community and recruiting penetration testers as initial-access brokers ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)). The victim set on the group's leak site spans the Americas, Europe, the Middle East, Africa and Asia-Pacific, and the advisory names government services and facilities, utilities, healthcare, financial services, critical manufacturing and transport among the affected sectors.
  113  
  114  **Initial access is the edge appliance.** The FBI observed Gunra obtaining access primarily by exploiting known vulnerabilities in internet-facing firewall and VPN appliances, specifically the FortiOS and FortiProxy authentication-bypass flaws CVE-2024-55591 and CVE-2025-24472, both CWE-288 ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)). Fortinet lists FortiOS 7.0.0 through 7.0.16 and FortiProxy 7.0.0 through 7.0.19 and 7.2.0 through 7.2.12 as affected ([Fortinet PSIRT FG-IR-24-535](https://fortiguard.fortinet.com/psirt/FG-IR-24-535)), and the joint advisory is explicit about what the exploitation buys: those two flaws let an actor abuse scheduled tasks on a vulnerable FortiOS firewall to create a new persistent super-user account carrying a hard-coded password ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)). That account is the cheapest hunt in this advisory: an appliance administrator enumeration that finds an unexplained super-user has likely found an intrusion, and finding it after patching means the patch did not evict anyone. Separately, KNPA observed initial access through credential-exposure and SSH access-control weaknesses on internet-facing VPN gateways, and in one case through an SSL-VPN administrator account reachable with default credentials because no account-lockout control was configured.
  115  
  116  **The identity plane is where the intrusion becomes durable.** After taking a network administrator's workstation and the SSL-VPN administrative console, the actors located an unused account with reach into both the internet-facing and internal networks and modified its configuration to bypass the mandatory password-change requirement, then used it ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)). Against one victim they manipulated the traffic-control functionality of the SSL-VPN appliance itself to collect the credentials and session material users were sending to a corporate VDI authentication portal, then replayed the captured session cookies to impersonate legitimate users. Against the same victim they went one step further and edited the authentication-processing files on that VDI authentication portal server so that a specific attacker-chosen one-time-password value would always authenticate successfully — a standing MFA bypass rather than a stolen token. Credential access elsewhere is conventional but thorough: `secretsdump.py` against domain controllers to pull hashes out of NTDS for pass-the-hash and pass-the-ticket movement, `psexec.py` and `smbclient.py` over SMB for lateral movement, RDP into the VDI estate, and in one case theft of a symmetric key from a system access-control server that decrypted the stored passwords for every enterprise server account.
  117  
  118  **Behavioural shape, in telemetry terms.** The operators work deliberately unsociable hours — the advisory records reconnaissance and internal activity concentrated between 22:00 and 06:00 to avoid administrator attention — and clear system and network access logs and shell command history behind them ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)). Collection and exfiltration precede encryption: a purpose-built executable pulls data out of Microsoft OneDrive and SharePoint, and for at least one victim compressed archives running to tens of terabytes went to a consumer file-sharing service. Recovery is attacked directly: volume shadow copies are deleted through WMI from a command shell before encryption, and against one victim backup and archive data was deleted at both the primary data centre *and* the disaster-recovery site, before and after deployment. The encryptor enumerates drives through native APIs, checks for a debugger, skips system directories to avoid encrypting non-critical files and encrypts with ChaCha20 and RSA-4096; ransom notes route victims to a Tor negotiation portal ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)).
  119  
  120  **The one piece of genuinely good news is a cryptographic mistake.** The advisory records that as of March 2026 researchers identified a weakness in the Linux ELF variants: the encryption keys come from a weak pseudo-random generator seeded with the predictable `srand(time(NULL))`, and defenders may use that to mathematically reconstruct the keys from file timestamps and recover files without paying ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a); original research at [Breakglass Intelligence, 2026-03-12](https://intel.breakglass.tech/post/gunra-ransomware-s-linux-variant-has-a-fatal-flaw-time-seeded-rand-makes-encrypted-files-recoverable-without-paying)). The advisory's instruction for a Gunra Linux incident is therefore to preserve the encrypted files, their timestamps, the ransom notes and the system logs. No such weakness is recorded for the Windows encryptor.
  121  
  122  **Detection concepts.** Three of this actor's behaviours produce durable, vendor-neutral signal. In edge-appliance administrative logs and configuration audit trails, surface any newly created administrative or super-user account and any change that clears a mandatory-password-change flag on a dormant account. In authentication-server change control, file-integrity monitoring over the authentication-processing components of VDI, SSL-VPN and SSO portals is the only control that sees the OTP backdoor at all; it produces no failed logins, no impossible travel and no anomalous token, because from the portal's point of view the authentication genuinely succeeded. In endpoint process telemetry with parent lineage, the shadow-copy deletion is a command shell invoking the WMI command-line utility with a shadowcopy delete operation, and the credential-dumping and lateral-movement steps present as the Impacket family's characteristic service-creation-over-SMB and NTDS access patterns on domain controllers.
  123  
  124  **Triage:** AnyDesk, 7-Zip, RClone and FileZilla are dual-use: presence alone is no signal ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)). The discriminators are contextual: the same remote-access agent installed on a host that has no help-desk ticket behind it, an archiving utility writing multi-gigabyte archives on a file server at 03:00, an account whose password-change requirement was cleared without a change record, and — the sharpest one — a successful multi-factor authentication in which the presented one-time-password value is identical across sessions or across users.
  125  
  126  **Defender takeaway:** two of Gunra's steps outlive the obvious remediation. Patching the FortiOS or FortiProxy appliance does not delete an administrative account the actor already created on it, and resetting user passwords or re-enrolling second factors does not remove an authentication-portal file that has been edited to accept a fixed code. Any organisation that ran an affected FortiOS 7.0 or FortiProxy 7.0 or 7.2 build internet-facing through the exploitation window for these two flaws owes itself an appliance-configuration review and an integrity check of its authentication portals, not merely a version check. Where a Linux host has already been encrypted, preserve the evidence before rebuilding — the recovery path documented here depends on file timestamps that a reimage destroys.
  127  
  128  ## Correction — 2026-12-20T15:25:21Z
  129  
  130  Fortinet's advisory FG-IR-24-535, which covers both CVE-2024-55591 and CVE-2025-24472, lists FortiOS 7.0.0 through 7.0.16 and FortiProxy 7.0.0 through 7.0.19 and 7.2.0 through 7.2.12 as affected, fixed in FortiOS 7.0.17 and FortiProxy 7.0.20 and 7.2.13; FortiOS 7.2, 7.4 and 7.6 are not affected ([Fortinet PSIRT FG-IR-24-535](https://fortiguard.fortinet.com/psirt/FG-IR-24-535)). The exposure is those builds, not every unpatched FortiOS or FortiProxy appliance.

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -31 +31 @@ cves:
    cvss: [-"n/a"-]{+null+}
@@ -37,2 +37,2 @@ cves:
    affected: [-"specific FortiOS and-]{+"FortiOS 7.0.0 through 7.0.16;+} FortiProxy [-versions — see the CVE record; the advisory does not restate the range"-]{+7.0.0 through 7.0.19 and 7.2.0 through 7.2.12"+}
    fixed: [-"not stated in this advisory"-]{+"FortiOS 7.0.17; FortiProxy 7.0.20 and 7.2.13"+}
@@ -40 +40 @@ cves:
    cvss: [-"n/a"-]{+null+}
@@ -46,2 +46,2 @@ cves:
    affected: [-"specific FortiOS and-]{+"FortiOS 7.0.0 through 7.0.16;+} FortiProxy [-versions — see the CVE record; the advisory does not restate the range"-]{+7.0.0 through 7.0.19 and 7.2.0 through 7.2.12"+}
    fixed: [-"not stated in this advisory"-]{+"FortiOS 7.0.17; FortiProxy 7.0.20 and 7.2.13"+}
@@ -48,0 +49,4 @@ sources:
  {+- url: "https://fortiguard.fortinet.com/psirt/FG-IR-24-535"+}
{+    publisher: "Fortinet PSIRT (FG-IR-24-535)"+}
{+    date: "2025-01-14"+}
{+    role: primary+}
@@ -65,2 +68,0 @@ evidence:
[-  - quote: "create a new, malicious persistent user forticloud-sync with super user privileges and a hard-coded password"-]
[-    publisher: "FBI, CISA, DC3, NSA, USSS and Republic of Korea National Police Agency"-]
@@ -85 +87 @@ classification:
  credibility: [-1-]{+2+}
@@ -89 +91 @@ actions:
  - "If a Linux host has been encrypted [-with-]{+by+} the [-.GNRA extension,-]{+Gunra ELF variant,+} preserve the encrypted files, their timestamps and the system logs …
@@ -98,0 +101,8 @@ updates:
  {+- at: "2026-12-20T15:25:21Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Fortinet's FG-IR-24-535 lists FortiOS 7.0.0 through 7.0.16 and FortiProxy 7.0.0 through 7.0.19 and+}
{+      7.2.0 through 7.2.12 as affected, fixed in FortiOS 7.0.17 and FortiProxy 7.0.20 and 7.2.13; FortiOS+}
{+      7.2, 7.4 and 7.6 are not affected.+}
{+    fields: [actions, body, classification, cves, evidence, sources]+}
@@ -102 +112 @@ migrated_from: null
… it runs a structured affiliate programme advertised on criminal forums,[-supplying a management panel, a configurable builder, cross-platform lockers and affiliate documentation,-] and the FBI records the group also operating under the … healthcare, financial services, critical manufacturing and transport among the affected [-sectors — which is why this reads directly onto the European public-sector and critical-infrastructure estate, not only onto its Korean and American case studies.-]{+sectors.+}
@@ -104 +114 @@ Six authorities — the FBI, CISA, the Department of Defense Cyber Crime Center,
… flaws CVE-2024-55591 and CVE-2025-24472, both CWE-288 ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)). [-The advisory points at the CVE records rather than restating-]{+Fortinet lists FortiOS 7.0.0 through 7.0.16 and FortiProxy 7.0.0 through 7.0.19 and 7.2.0 through 7.2.12 as+} affected [-versions,-]{+([Fortinet PSIRT FG-IR-24-535](https://fortiguard.fortinet.com/psirt/FG-IR-24-535)),+} and [-it-]{+the joint advisory+} is explicit about what the exploitation buys: those two flaws … vulnerable FortiOS firewall to create a new persistent super-user account[-named `forticloud-sync`-] carrying a hard-coded password ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)). That account[-name-] is the cheapest hunt in this advisory: an appliance administrator enumeration that finds [-it-]{+an unexplained super-user+} has {+likely+} found an intrusion, and finding it after patching means the …
@@ -108 +118,5 @@ Six authorities — the FBI, CISA, the Department of Defense Cyber Crime Center,
… them ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)). Collection and exfiltration precede encryption:[-business documents, databases, personal data and internal mail are staged,-] a purpose-built executable pulls data out of Microsoft OneDrive and … running to tens of terabytes went to a consumer file-sharing [-service, with 7-Zip, RClone and FileZilla among the tools observed on the group's own infrastructure.-]{+service.+} Recovery is attacked directly: volume shadow copies are deleted through … *and* the disaster-recovery site, before and after deployment. The encryptor[-itself-] enumerates [-every drive letter-]{+drives+} through[-the-] native[-file-enumeration-] APIs,[-skips system directories and system-critical file extensions so the host stays bootable and the ransom note stays readable,-] checks for a debugger, {+skips system directories to avoid encrypting non-critical files+} and encrypts[-the surviving user data multi-threaded-] with ChaCha20 and [-RSA-4096, appending `.ENCRT`. Ransom-]{+RSA-4096; ransom+} notes[-land per directory and-] route victims to a Tor negotiation portal {+([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)).+}

{+**The one piece of genuinely good news is a cryptographic mistake.** The … (42 words, whole in the current state above) … keys come from a weak pseudo-random generator seeded with the predictable `srand(time(NULL))`,+} and [-an-]{+defenders may use that to mathematically reconstruct the keys from file timestamps and recover files without paying ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a); original research at [Breakglass Intelligence, 2026-03-12](https://intel.breakglass.tech/post/gunra-ransomware-s-linux-variant-has-a-fatal-flaw-time-seeded-rand-makes-encrypted-files-recoverable-without-paying)). The advisory's instruction for a Gunra Linux incident is therefore to preserve the+} encrypted [-messenger-]{+files, their timestamps, the ransom notes and the system logs. No such weakness is recorded for the Windows encryptor.+}

{+**Detection concepts.** Three of this actor's behaviours produce durable, vendor-neutral signal. In … (108 words, whole in the current state above) … the shadow-copy deletion is a command shell invoking the WMI command-line utility+} with a [-five-to-seven-day clock.-]{+shadowcopy delete operation, and the credential-dumping and lateral-movement steps present as the Impacket family's characteristic service-creation-over-SMB and NTDS access patterns on domain controllers.+}
@@ -110 +124 @@ Six authorities — the FBI, CISA, the Department of Defense Cyber Crime Center,
[-**The one piece of genuinely good news-]{+**Triage:** AnyDesk, 7-Zip, RClone and FileZilla are dual-use: presence alone+} is [-a cryptographic mistake.**-]{+no signal ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a)).+} The [-advisory records that as of March 2026 researchers identified a weakness in-]{+discriminators are contextual:+} the [-Linux ELF variants, which append `.GNRA`: the encryption keys come from-]{+same remote-access agent installed on+} a [-weak pseudo-random generator seeded with the predictable `srand(time(NULL))`, and defenders may use-]{+host+} that [-to mathematically reconstruct the keys from-]{+has no help-desk ticket behind it, an archiving utility writing multi-gigabyte archives on a+} file [-timestamps and recover files without paying ([CISA et al., 2026-08-10](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-222a); original research-]{+server+} at [-[Breakglass Intelligence, 2026-03-12](https://intel.breakglass.tech/post/gunra-ransomware-s-linux-variant-has-a-fatal-flaw-time-seeded-rand-makes-encrypted-files-recoverable-without-paying)). This has-]{+03:00,+} an [-operational consequence that cuts against normal incident-response reflex: the advisory's own instruction, for-]{+account whose password-change requirement was cleared without+} a [-Gunra Linux incident where encryption has happened, is to preserve the encrypted files, their timestamps, the ransom notes-]{+change record,+} and {+—+} the [-system logs-]{+sharpest one+} —[-because-] a [-rebuild-from-backup-and-move-on response throws away the timestamps-]{+successful multi-factor authentication in which+} the [-key reconstruction depends on. No such weakness-]{+presented one-time-password value+} is [-recorded for the Windows encryptor.-]{+identical across sessions or across users.+}
@@ -112 +126 @@ Six authorities — the FBI, CISA, the Department of Defense Cyber Crime Center,
[-**Detection concepts.** Three-]{+**Defender takeaway:** two+} of [-this actor's behaviours produce durable, vendor-neutral signal. In edge-appliance administrative logs and configuration audit trails, surface any newly created administrative-]{+Gunra's steps outlive the obvious remediation. Patching the FortiOS+} or [-super-user-]{+FortiProxy appliance does not delete an administrative+} account {+the actor already created on it,+} and [-any change-]{+resetting user passwords or re-enrolling second factors does not remove an authentication-portal file+} that [-clears a mandatory-password-change flag on-]{+has been edited to accept+} a [-dormant account — both are the advisory's stated persistence steps, and both are visible in configuration state rather than in transient telemetry. In authentication-server change control, file-integrity monitoring over the authentication-processing components of VDI, SSL-VPN and SSO portals is the only control-]{+fixed code. Any organisation+} that [-sees-]{+ran an affected FortiOS 7.0 or FortiProxy 7.0 or 7.2 build internet-facing through+} the [-OTP backdoor at all; it produces no failed logins, no impossible travel-]{+exploitation window for these two flaws owes itself an appliance-configuration review+} and [-no anomalous token, because from the portal's point-]{+an integrity check+} of [-view the-]{+its+} authentication [-genuinely succeeded. In endpoint process telemetry with parent lineage, the shadow-copy deletion is-]{+portals, not merely+} a [-command shell invoking the WMI command-line utility with-]{+version check. Where+} a [-shadowcopy delete operation, and-]{+Linux host has already been encrypted, preserve+} the [-credential-dumping and lateral-movement steps present as-]{+evidence before rebuilding —+} the [-Impacket family's characteristic service-creation-over-SMB and NTDS access patterns-]{+recovery path documented here depends+} on [-domain controllers.-]{+file timestamps that a reimage destroys.+}
@@ -114 +128 @@ Six authorities — the FBI, CISA, the Department of Defense Cyber Crime Center,
[-**Triage:** the tooling here is deliberately dual-use-]{+## Correction+} — [-remote-access and archiving utilities that administrators run legitimately every day — so presence alone is not the signal and the advisory says as much. The discriminators are contextual: the same remote-access agent installed on a host that has no help-desk ticket behind it, an archiving utility writing multi-gigabyte archives on a file server at 03:00, an account whose password-change requirement was cleared without a change record, and — the sharpest one — a successful multi-factor authentication in which the presented one-time-password value is identical across sessions or across users. Legitimate one-time codes never repeat; that is the whole property they exist for.-]{+2026-12-20T15:25:21Z+}
@@ -116 +130 @@ Six authorities — the FBI, CISA, the Department of Defense Cyber Crime Center,
[-**Defender takeaway:** two of Gunra's steps outlive the obvious remediation. Patching the-]{+Fortinet's advisory FG-IR-24-535, which covers both CVE-2024-55591 and CVE-2025-24472, lists+} FortiOS [-or-]{+7.0.0 through 7.0.16 and+} FortiProxy [-appliance does not delete an administrative account the actor already created on it,-]{+7.0.0 through 7.0.19+} and [-resetting user passwords or re-enrolling second factors does not remove an authentication-portal file that has been edited to accept a-]{+7.2.0 through 7.2.12 as affected,+} fixed [-code. Any organisation that ran an unpatched-]{+in+} FortiOS [-or-]{+7.0.17 and+} FortiProxy [-appliance internet-facing through the exploitation window for these two flaws owes itself an appliance-configuration review-]{+7.0.20 and 7.2.13; FortiOS 7.2, 7.4+} and [-an integrity check of its authentication portals,-]{+7.6 are+} not [-merely a version check. Where a Linux host has already been encrypted, preserve the evidence before rebuilding — the recovery path documented here depends on file timestamps that a reimage destroys.-]{+affected ([Fortinet PSIRT FG-IR-24-535](https://fortiguard.fortinet.com/psirt/FG-IR-24-535)). The exposure is those builds, not every unpatched FortiOS or FortiProxy appliance.+}
