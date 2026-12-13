# review entries/2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 3/4, evidence 3/4, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "CitrixBleed 2 (CVE-2025-5777) weaponised into a repeatable IAB kill chain ending in DragonForce ransomware (STAC3725)"
    5  headline: "Huntress reconstructs a productised CitrixBleed 2-to-DragonForce runbook: token theft, a registry-symlink SYSTEM escalation, then ransomware"
    6  summary: >
    7    Huntress reconstructed a single, mechanically identical intrusion chain across at least six unrelated organisations in H1 2026, run by an initial-access broker (tracked by Sophos as STAC3725): pre-auth session-token theft via CitrixBleed 2 (CVE-2025-5777) on internet-facing Citrix NetScaler Gateway/AAA appliances, a portable registry-symlink local-privilege-escalation tool that abuses the Group Policy engine and the AppMgmt service to reach SYSTEM, ScreenConnect/Zoho Assist persistence, and — in the most progressed case — DragonForce ransomware. Any organisation running an unpatched NetScaler Gateway must patch and terminate all live sessions, because stolen tokens survive patching.
    8  discovered_at: "2026-07-10T04:36:19Z"
    9  updated_at: null
   10  event_date: "2026-07-09"
   11  run_id: 2026-07-10T0409Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [ransomware, vulnerabilities, actively-exploited, pre-auth, lpe, identity]
   15  regions: [global]
   16  sectors: [public-sector, energy, healthcare, finance, telco]
   17  entities: [actor:dragonforce, campaign:stac3725-citrixbleed2-iab-dragonforce]
   18  techniques: [T1190, T1550.001, T1068, T1112, T1136.001, T1098, T1219, T1003, T1570, T1486, T1070]
   19  affected_products: ["Citrix NetScaler ADC", "Citrix NetScaler Gateway"]
   20  cves:
   21    - id: CVE-2025-5777
   22      cvss: null
   23      epss: null
   24      type: info-disclosure
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available, cisa-kev]
   28      affected: "NetScaler ADC/Gateway configured as a Gateway (VPN/ICA-Proxy/CVPN/RDP-Proxy) or AAA virtual server"
   29      fixed: "per Citrix's NetScaler security bulletin for CVE-2025-5777 (specific fixed builds not restated in the sources cited here)"
   30  sources:
        … 3 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 31-42
   43    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   44      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   45      date: "2025-07-10"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
        … 3 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 49-54
   55    - quote: "Citrix NetScaler ADC and Gateway Out-of-Bounds Read Vulnerability"
   56      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   57      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   58  verification: multi-source
   59  sourcing_note: null
   60  confidence: high
   61  references: []
   62  deep_dive: true
   63  deep_dive_category: firewall-vpn-rce
   64  org_triage: null
   65  classification:
   66    reliability: B
   67    credibility: 2
   68  watchlist_hit: false
   69  actions:
   70    - "Patch every internet-facing NetScaler ADC/Gateway to the fixed build in Citrix's NetScaler security bulletin for CVE-2025-5777 now, and after patching terminate ALL active ICA/PCoIP and AAA sessions — tokens harvested via CVE-2025-5777 remain valid across the patch."
   71  updates:
   72    - at: "2026-12-13T14:33:23Z"
   73      run_id: 2026-12-13T1406Z-audit
   74      type: update
   75      internal: true
   76      summary: >
   77        CISA lists CVE-2025-5777 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   78        records. Four actions were dropped, leaving the patch-and-terminate step: two restated the
   79        analysis's detection guidance (the gpupdate and AppMgmt sequence, the ns.log login-failure hunt),
   80        and two were standing practice rather than a task this finding starts (off-box log forwarding, a
   81        remote-management tool inventory).
   82      fields: [actions, cves, sources, evidence]
   83  migrated_from: null
   84  ---
   85  
   86  Across the first half of 2026 the Huntress Tactical Response unit worked at least six intrusions at unrelated organisations that reproduced the same seven-step kill chain so faithfully that analysts could predict the next artefact before pulling the log — the basis for their high-confidence assessment that an initial-access broker (IAB) has productised the path from an internet-facing Citrix box to domain-wide encryption, a cluster Sophos independently tracks as STAC3725 ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware); [Sophos X-Ops, 2026-04-16](https://www.sophos.com/en-us/blog/qemu-abused-to-evade-detection-and-enable-ransomware-delivery)). Initial access is pre-auth exploitation of CitrixBleed 2 (`CVE-2025-5777`), a memory over-read in NetScaler ADC/Gateway configured as a Gateway or AAA virtual server: a POST to the login endpoint (`/p/u/doAuthentication.do` and equivalents) with the login form variable present but empty makes the appliance serialise roughly 127 bytes of adjacent process memory into the response, and sprayed at volume this yields live session tokens (`T1190`, `T1550.001`). In one reconstructed case a user authenticated normally over LDAP+MFA from a known-good IP at 13:07 UTC; twenty-one minutes later the same session was driven from the attacker's IP with no successful authentication from that IP anywhere in the logs — token replay, with MFA already satisfied and therefore irrelevant ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)).
   87  
   88  The privilege-escalation primitive is what makes the cluster unmistakable, because the hijacked session usually belongs to an unprivileged employee and the operator carries a portable, unsigned LPE tool (dropped to working paths such as `C:\temp` and renamed per victim — `eng.exe`, `legal.exe`, `as.exe` — often inside a password-protected archive pulled from `temp.sh`). The tool plants a `REG_LINK` `SymbolicLinkValue` under the RdpBus device-class key `{28d78fad-5a12-11d1-ae5b-0000f803a8c2}` that redirects into the Group Policy state hierarchy (`T1112`); running `gpupdate` forces the SYSTEM-context Group Policy engine to write through the planted link into a protected key, and `sc start AppMgmt` then makes the Service Control Manager relaunch the dropper as `NT AUTHORITY\SYSTEM`, which creates a backdoor administrator via `net user … /add` and `net localgroup Administrators … /add` (`T1068`, `T1136.001`, `T1098`). AppMgmt is chosen because it is always present, normally dormant, and plausibly related to policy processing. Before detonating, the tool snapshots the original key tree and restores it afterwards, leaving the registry indistinguishable from its pre-exploit state to erase the artefacts a responder would key on (`T1070`). Persistence then rides legitimate remote-management software — ScreenConnect and Zoho Assist, in one case Netbird plus Atera (`T1219`) — and in the most advanced case the operator used PsExec, Impacket and Mimikatz for lateral movement and credential access (`T1003`, `T1570`) before deploying DragonForce ransomware, contained to a single host (`T1486`). Huntress declines a firm DragonForce-affiliate-versus-IAB attribution given the tactic overlap, and ruled out an alternative NetScaler session-management race-condition flaw because the affected build and the required already-authenticated session to race against did not fit the evidence.
   89  
   90  **Defender takeaway:** patch NetScaler to the fixed builds and, critically, terminate every live session afterwards — harvested tokens survive the patch, which is the single most common post-patch reinfection path for this bug. On the appliance, the load-bearing detection is not the paired diagnostic breadcrumbs ("Login request is not expected to be encrypted", "X509 cert not found"), which Huntress calls necessary but nowhere near sufficient, but the binary/unprintable data leaking through the ns.log AAA `LOGIN_FAILED` User field and — the cleanest signal — an authenticated session that has no corresponding successful login event. A default Citrix behaviour also fingerprints the operator: published-desktop sessions auto-create client printer mappings that embed the client workstation name (the same `WIN-` hostnames recurred case after case), correlatable by pivoting the `Microsoft-Windows-TerminalServices-LocalSessionManager/Operational` channel (source IP + session ID) against the `MetaFrameEvents` provider in the Application log (session ID + leaked client name). **Triage:** a NetScaler login flood looks like ordinary password spraying and is routinely dismissed as such — the discriminator is that the "usernames" are leaked heap memory (unprintable bytes, X.509/ASN.1 fragments, internal `Citrix-ns-orig-srcip` proxy headers), not guessed account names; and on the endpoint, a `gpupdate` → `AppMgmt` start → new-SYSTEM-process → local-admin-creation sequence within seconds is the signal, whereas legitimate Group Policy refreshes do not spawn a fresh SYSTEM binary that immediately creates an account.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -8,0 +9 @@ discovered_at: "2026-07-10T04:36:19Z"
{+updated_at: null+}
@@ -26 +27 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -41,0 +43,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2025-07-10"+}
{+    role: corroborating+}
@@ -49,0 +55,3 @@ evidence:
  {+- quote: "Citrix NetScaler ADC and Gateway Out-of-Bounds Read Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -53 +60,0 @@ confidence: high
[-update_of: null-]
@@ -64,4 +71,12 @@ actions:
{+updates:+}
  - [-"Hunt NetScaler ns.log for a burst of AAA LOGIN_FAILED events carrying binary/unprintable User values from a single source IP, and for any authenticated session driven from an IP that has no preceding successful authentication."-]
[-  - "Forward NetScaler logs off-box to a SIEM before hunting — on-device ns.log rotates fast enough to lose-]{+at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2025-5777 in its Known Exploited Vulnerabilities catalog, which+} the [-evidence."-]
[-  - "Alert on-]{+CVE status now+}
{+      records. Four actions were dropped, leaving the patch-and-terminate step: two restated the+}
{+      analysis's detection guidance (the+} gpupdate [-followed closely by an-]{+and+} AppMgmt [-(Application Management) service start-]{+sequence, the ns.log login-failure hunt),+}
      and {+two were standing practice rather than+} a [-new SYSTEM-context process, and on net user / net localgroup Administrators account creation outside change management."-]
[-  - "Inventory endpoints for unexpected ScreenConnect, Zoho Assist, Netbird or Atera installs not tied to-]{+task this finding starts (off-box log forwarding,+} a
      [-sanctioned RMM deployment."-]{+remote-management tool inventory).+}
{+    fields: [actions, cves, sources, evidence]+}
