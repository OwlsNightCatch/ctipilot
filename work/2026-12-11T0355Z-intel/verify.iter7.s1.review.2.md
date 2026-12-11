# review entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 1/2, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-0342, Palo Alto Networks PAN-OS: SAML signature-validation flaw, unauthenticated crash or internal requests, exploit attempts (CVSS 8.3)"
    5  headline: "PAN-OS CVE-2026-0342: exploit attempts on SAML-enabled firewalls; hotfixes out, some branches pending"
    6  summary: >
    7    CVE-2026-0342 (CVSS 4.0 8.3) in the SAML authentication feature of PAN-OS lets an unauthenticated user crash a firewall into maintenance mode with repeated crafted SAML responses or make unauthorized requests from the firewall to internal services; Palo Alto Networks reports exploit attempts on unpatched devices without mitigations.
    8    Every PA-Series, VM-Series and Panorama appliance with an active SAML authentication profile is exposed; switch the profile to a non-SAML type or install the hotfix, and note that several branch hotfixes carry an ETA of 12/16.
    9  discovered_at: "2026-12-10T04:46:33Z"
   10  updated_at: "2026-12-11T04:47:29Z"
   11  event_date: "2026-12-09"
   12  run_id: 2026-12-10T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Install the PAN-OS hotfix, or move SAML-protected services to another profile, on every firewall and Panorama"
   16    action: >
   17      Palo Alto Networks reports exploit attempts on unpatched PAN-OS devices without mitigations for CVE-2026-0342, a SAML signature flaw that an unauthenticated attacker reaches over the network.
   18      Find every PA-Series and VM-Series firewall and every Panorama with an active SAML authentication profile (GlobalProtect portal or gateway, management interface, Captive Portal, authentication policy) and install the fixed hotfix for its branch today: 12.2.4-h5, 12.1.11-h1, 11.2.16-h4, 11.1.16-h8 or 10.2.18-h16, or the older-branch hotfix the advisory lists, several of which carry an ETA of 12/16. Until it is installed, switch those services to a non-SAML profile.
   19  tags: [vulnerabilities, pre-auth, actively-exploited, patch-available, cisa-kev]
   20  regions: [global]
   21  sectors: [technology]
   22  entities: ["product:palo-alto-networks-pan-os"]
   23  techniques: [T1190, T1499.004]
   24  affected_products: ["Palo Alto Networks PAN-OS"]
   25  cves:
   26    - id: CVE-2026-0342
   27      cvss: "8.3"
   28      epss: null
   29      type: dos
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, patch-available, mitigation-only, cisa-kev]
   33      affected: "PAN-OS 12.2.0 through 12.2.4-h*, 12.1, 11.2, 11.1 and 10.2 releases below the hotfixes listed, on PA-Series, VM-Series and Panorama with an active SAML authentication profile; Cloud NGFW is not affected"
   34      fixed: "12.2.4-h5; 12.1.11-h1; 11.2.16-h4; 11.1.16-h8; 10.2.18-h16 (older-branch hotfixes: 12.1.10-h7, 12.1.7-h16, 12.1.4-h16, 11.2.13-h7, 11.2.10-h20, 11.2.7-h26, 11.2.4-h26, 11.1.13-h19, 11.1.10-h39, 11.1.7-h15, 11.1.6-h43, 11.1.4-h41, 10.2.16-h15, 10.2.13-h30, 10.2.10-h46, 10.2.7-h42)"
   35  sources:
        … 1 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 36-39
   40    - url: "https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog"
   41      publisher: "CISA"
   42      date: "2026-12-10"
   43      role: corroborating
   44  closed_sources: []
   45  evidence:
        … 1 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 46-48
   49    - quote: "CVE-2026-0342 Palo Alto PAN-OS Improper Verification of Cryptographic Signature Vulnerability"
   50      publisher: "CISA"
   51      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog"
   52  verification: single-source
   53  sourcing_note: >
   54    The vendor advisory is the only source for the exploitation report, and it speaks of exploit attempts on its own product without a count, a target or an actor. CISA added the flaw to its catalogue on 2026-12-10 without naming its evidence.
   55  confidence: medium
   56  references: ["2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release", "2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws"]
   57  deep_dive: false
   58  deep_dive_category: null
   59  org_triage: null
   60  classification:
   61    reliability: A
   62    credibility: 2
   63  watchlist_hit: false
   64  actions:
   65    - "Find every PAN-OS firewall and Panorama with an active SAML authentication profile (GlobalProtect portal or gateway, management interface, Captive Portal, authentication policy), then install the fixed hotfix for its branch or switch those services to a non-SAML profile until it is installed."
   66  updates:
   67    - at: "2026-12-11T04:47:29Z"
   68      run_id: 2026-12-11T0355Z-intel
   69      type: update
   70      summary: >
   71        Palo Alto Networks clarified on 2026-12-10 that SSL decryption is needed for its Threat IDs only for
   72        SAML traffic to a management interface and that they do not protect Captive Portal; CISA lists
   73        CVE-2026-0342 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
   74      fields: [body, cves, sources, sourcing_note, tags, evidence]
   75  migrated_from: null
   76  ---
   77  
   78  Palo Alto Networks published CVE-2026-0342 on 2026-12-09: improper validation of the signature in the SAML authentication feature of PAN-OS lets an unauthenticated user cause a denial of service by sending a specially crafted SAML response, or make unauthorized requests from the firewall to internal services, and repeated attempts make the firewall reboot and enter maintenance mode ([Palo Alto Networks PSIRT, 2026-12-09](https://security.paloaltonetworks.com/CVE-2026-0342)). The advisory rates it CVSS 4.0 8.3 with exploit maturity Attacked, weakness CWE-347, and says Palo Alto Networks has become aware of exploit attempts on unpatched PAN-OS devices without mitigations applied ([Palo Alto Networks PSIRT, 2026-12-09](https://security.paloaltonetworks.com/CVE-2026-0342)). It names no actor, victim or count.
   79  
   80  The flaw applies to PAN-OS on PA-Series and VM-Series firewalls and on Panorama; Cloud NGFW is not affected ([Palo Alto Networks PSIRT, 2026-12-09](https://security.paloaltonetworks.com/CVE-2026-0342)). Fixes are PAN-OS 12.2.4-h5, 12.1.11-h1, 11.2.16-h4, 11.1.16-h8 and 10.2.18-h16, with older-branch hotfixes, several of which the advisory marks with an ETA of 12/16 (no year printed), and unsupported releases need an upgrade to a supported fixed version ([Palo Alto Networks PSIRT, 2026-12-09](https://security.paloaltonetworks.com/CVE-2026-0342)). Prisma Access customers are by default provided with vulnerability profiles attached to Threat Signatures that mitigate the flaw, and may ask Palo Alto Networks for an on-demand upgrade ([Palo Alto Networks PSIRT, 2026-12-09](https://security.paloaltonetworks.com/CVE-2026-0342)).
   81  
   82  **Exposure:** an appliance is exposed when at least one SAML authentication profile is configured (Device > Authentication Profile, type SAML) and used by any authentication-enabled service: GlobalProtect portal or gateway, the firewall management interface, Captive Portal, authentication policy rules or Panorama management access ([Palo Alto Networks PSIRT, 2026-12-09](https://security.paloaltonetworks.com/CVE-2026-0342)). The advisory says the risk is partially minimized when management and Captive Portal access are restricted to trusted internal addresses ([Palo Alto Networks PSIRT, 2026-12-09](https://security.paloaltonetworks.com/CVE-2026-0342)).
   83  
   84  **Detection:** the observable the advisory states is a reboot into maintenance mode after repeated attempts, which belongs in device system logs and availability monitoring for any firewall with SAML authentication in use; it describes no log signature for the request itself or for the internal-service requests, so there is nothing more specific to hunt ([Palo Alto Networks PSIRT, 2026-12-09](https://security.paloaltonetworks.com/CVE-2026-0342)).
   85  
   86  **Defender takeaway:** inventory the appliances with an active SAML profile and install the hotfix for their branch, or move the affected services (GlobalProtect portals and gateways, management interfaces, Captive Portal, authentication policies) to a non-SAML profile, or use Threat Prevention coverage (Threat IDs 510056, 510059 and 510060, which need SSL decryption only for SAML traffic to a management interface and do not protect Captive Portal); do not wait for a branch whose hotfix carries the 12/16 ETA ([Palo Alto Networks PSIRT, 2026-12-09](https://security.paloaltonetworks.com/CVE-2026-0342)).
   87  
   88  ## Update — 2026-12-11T04:47:29Z
   89  
   90  Palo Alto Networks revised its advisory on 2026-12-10 to clarify the Threat Prevention coverage: SSL decryption is required for Threat IDs 510056, 510059 and 510060 only when inspecting SAML traffic to a management interface, including a management profile attached to a dataplane interface, and not for GlobalProtect portal, gateway or Clientless VPN, and the Threat IDs do not protect the User-ID Authentication Portal (Captive Portal), for which the advisory says to apply the workaround or upgrade ([Palo Alto Networks PSIRT, 2026-12-09](https://security.paloaltonetworks.com/CVE-2026-0342)). CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-10 ([CISA, 2026-12-10](https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10 +10 @@ discovered_at: "2026-12-10T04:46:33Z"
updated_at: [-null-]{+"2026-12-11T04:47:29Z"+}
@@ -19 +19 @@ immediate_action:
tags: [vulnerabilities, pre-auth, actively-exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -32 +32 @@ cves:
    status: [exploited, patch-available, [-mitigation-only]-]{+mitigation-only, cisa-kev]+}
@@ -39,0 +40,4 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -44,0 +49,3 @@ evidence:
  {+- quote: "CVE-2026-0342 Palo Alto PAN-OS Improper Verification of Cryptographic Signature Vulnerability"+}
{+    publisher: "CISA"+}
{+    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog"+}
@@ -47 +54 @@ sourcing_note: >
  The vendor advisory is the only [-source,-]{+source for the exploitation report,+} and it speaks of exploit attempts on its own product without a count, a target or an actor. [-CISA's catalogue did not list-]{+CISA added+} the flaw [-at the time of the check, and no national CERT relayed it yet.-]{+to its catalogue on 2026-12-10 without naming its evidence.+}
@@ -59 +66,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-11T04:47:29Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Palo Alto Networks clarified on 2026-12-10 that SSL decryption is needed for its Threat IDs only for+}
{+      SAML traffic to a management interface and that they do not protect Captive Portal; CISA lists+}
{+      CVE-2026-0342 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.+}
{+    fields: [body, cves, sources, sourcing_note, tags, evidence]+}
@@ -71 +86,5 @@ The flaw applies to PAN-OS on PA-Series and VM-Series firewalls and on Panorama;
… coverage (Threat IDs 510056, 510059 and 510060, which need SSL [-decryption);-]{+decryption only for SAML traffic to a management interface and do not protect Captive Portal);+} do not wait for a branch whose hotfix carries the …

{+## Update — 2026-12-11T04:47:29Z+}

{+Palo Alto Networks revised its advisory on 2026-12-10 to clarify the Threat … (95 words, whole in the current state above) … the flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-10 ([CISA, 2026-12-10](https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog)).+}
