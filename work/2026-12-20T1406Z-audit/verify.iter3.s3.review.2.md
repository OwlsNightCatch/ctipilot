# review entries/2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 4/5, evidence 4/4, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "CitrixBleed 2 (CVE-2025-5777) weaponised into a repeatable IAB kill chain ending in DragonForce ransomware (STAC3725)"
    5  headline: "Huntress reconstructs a productised CitrixBleed 2-to-DragonForce runbook: token theft, a registry-symlink SYSTEM escalation, then ransomware"
    6  summary: >
    7    Huntress reconstructed a single, mechanically similar intrusion chain across at least six unrelated organisations in H1 2026, which Huntress assesses is likely run by an initial-access broker (tracked by Sophos as STAC3725): pre-auth session-token theft via CitrixBleed 2 (CVE-2025-5777) on internet-facing Citrix NetScaler Gateway/AAA appliances, a portable registry-symlink local-privilege-escalation tool that abuses the Group Policy engine and the AppMgmt service to reach SYSTEM, ScreenConnect/Zoho Assist persistence, and — in the most progressed case — DragonForce ransomware. Any organisation running an unpatched NetScaler Gateway must patch and terminate all live sessions, because harvested tokens can survive a patch.
    8  discovered_at: "2026-07-10T04:36:19Z"
    9  updated_at: null
   10  event_date: "2026-07-09"
   11  run_id: 2026-07-10T0409Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [ransomware, vulnerabilities, actively-exploited, pre-auth, lpe, identity]
   15  regions: [global]
   16  sectors: []
   17  entities: [actor:dragonforce, campaign:stac3725-citrixbleed2-iab-dragonforce]
   18  techniques: [T1190, T1550.004, T1068, T1112, T1136.001, T1098, T1219, T1003, T1570, T1486, T1070]
   19  affected_products: ["Citrix NetScaler ADC", "Citrix NetScaler Gateway"]
   20  cves:
   21    - id: CVE-2025-5777
   22      cvss: "9.3"
   23      epss: null
   24      type: info-disclosure
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available, cisa-kev]
   28      affected: "NetScaler ADC and Gateway 14.1 before 14.1-43.56 and 13.1 before 13.1-58.32, NetScaler ADC 13.1-FIPS and NDcPP before 13.1-37.235 and 12.1-FIPS before 12.1-55.328, configured as Gateway (VPN virtual server, ICA Proxy, CVPN, RDP Proxy) or AAA virtual server; 12.1 and 13.0 are end of life and vulnerable, with no fixed build"
   29      fixed: "14.1-43.56, 13.1-58.32, 13.1-37.235-FIPS and NDcPP, 12.1-55.328-FIPS"
   30  sources:
   31    - url: "https://support.citrix.com/external/article/CTX693420/netscaler-adc-and-netscaler-gateway-secu.html"
   32      publisher: "Citrix (NetScaler security bulletin CTX693420)"
   33      date: null
   34      role: primary
        … 4 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 35-50
   51  closed_sources: []
   52  evidence:
        … 4 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 53-61
   62  verification: multi-source
   63  sourcing_note: null
   64  confidence: high
   65  references: []
   66  deep_dive: true
   67  deep_dive_category: firewall-vpn-rce
   68  org_triage: null
   69  classification:
   70    reliability: B
   71    credibility: 2
   72  watchlist_hit: false
   73  actions:
   74    - "Patch every internet-facing NetScaler ADC/Gateway to the fixed build in Citrix's NetScaler security bulletin for CVE-2025-5777 now, moving end-of-life 12.1 and 13.0 appliances to a supported version, and after patching terminate all active ICA and PCoIP sessions — tokens harvested via CVE-2025-5777 may remain valid after the patch."
   75  updates:
   76  … 2026-12-13T14:33:23Z update internal: CISA lists CVE-2025-5777 in its Known Exploited Vulnerabilities catalog, which the CVE status now records. Four actions were dropped, leaving the patch-and-terminate step: two restated the analysis's detection guidance (the gpupdate and AppMgmt sequence, the ns.log login-failure hunt), and two were standing practice rather than a task this finding starts (off-box log forwarding, a remote-management tool inventory).
   87    - at: "2026-12-20T15:25:21Z"
   88      run_id: 2026-12-20T1406Z-audit
   89      type: correction
   90      summary: >
   91        Huntress writes that harvested session tokens may give access after patching and names no victim
   92        sectors; Citrix's CTX693420 scores CVE-2025-5777 at CVSS 4.0 9.3, lists the fixed builds and calls
   93        versions 12.1 and 13.0 end of life and vulnerable; replaying a stolen session token maps to web
   94        session cookie use.
   95      fields: [actions, body, cves, sectors, sources, summary, techniques]
   96  migrated_from: null
   97  ---
   98  
   99  Across the first half of 2026 the Huntress Tactical Response unit worked at least six intrusions at unrelated organisations that reproduced the same seven-step kill chain so faithfully that analysts could predict the next artefact before pulling the log — the basis for their high-confidence assessment that an initial-access broker (IAB) has productised the path from an internet-facing Citrix box to domain-wide encryption, a cluster Sophos independently tracks as STAC3725 ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware); [Sophos X-Ops, 2026-04-16](https://www.sophos.com/en-us/blog/qemu-abused-to-evade-detection-and-enable-ransomware-delivery)). Initial access is pre-auth exploitation of CitrixBleed 2 (`CVE-2025-5777`), a memory over-read in NetScaler ADC/Gateway configured as a Gateway or AAA virtual server: a POST to the login endpoint (`/p/u/doAuthentication.do` and equivalents) with the login form variable present but empty makes the appliance serialise roughly 127 bytes of adjacent process memory into the response, and sprayed at volume this yields live session tokens (`T1190`, `T1550.004`). In one reconstructed case a user authenticated normally over LDAP+MFA from a known-good IP at 13:07 UTC; twenty-one minutes later the same session was driven from the attacker's IP with no successful authentication from that IP anywhere in the logs — token replay, with MFA already satisfied and therefore irrelevant ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)).
  100  
  101  The privilege-escalation primitive is what makes the cluster unmistakable, because the hijacked session often belongs to an unprivileged employee and the operator carries a portable, unsigned LPE tool (dropped to working paths such as `C:\temp` and renamed per victim, often inside a password-protected archive pulled from a public file-sharing service). The tool plants a `REG_LINK` `SymbolicLinkValue` under the RdpBus device-class key `{28d78fad-5a12-11d1-ae5b-0000f803a8c2}` that redirects into the Group Policy state hierarchy (`T1112`); running `gpupdate` forces the SYSTEM-context Group Policy engine to write through the planted link into a protected key, and `sc start AppMgmt` then makes the Service Control Manager relaunch the dropper as `NT AUTHORITY\SYSTEM`, which creates a backdoor administrator via `net user … /add` and `net localgroup Administrators … /add` (`T1068`, `T1136.001`, `T1098`). AppMgmt is chosen because it is always present, normally dormant, and plausibly related to policy processing. Before detonating, the tool snapshots the original key tree and restores it afterwards, leaving the registry indistinguishable from its pre-exploit state to erase the artefacts a responder would key on (`T1070`). Persistence then rides legitimate remote-management software — ScreenConnect and Zoho Assist, in one case Netbird plus Atera (`T1219`) — and in the most advanced case the operator used PsExec, Impacket and Mimikatz for lateral movement and credential access (`T1003`, `T1570`) before deploying DragonForce ransomware, contained to a single host (`T1486`). Huntress declines a firm DragonForce-affiliate-versus-IAB attribution given the tactic overlap, and ruled out an alternative NetScaler session-management race-condition flaw because the affected build and the required already-authenticated session to race against did not fit the evidence ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)).
  102  
  103  **Defender takeaway:** patch NetScaler to the fixed builds and, critically, terminate every live session afterwards — harvested tokens may survive the patch and give access after it ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)). On the appliance, the load-bearing detection is not the paired diagnostic breadcrumbs ("Login request is not expected to be encrypted", "X509 cert not found"), which Huntress calls necessary but nowhere near sufficient, but the binary/unprintable data leaking through the ns.log AAA `LOGIN_FAILED` User field and — the cleanest signal — an authenticated session that has no corresponding successful login event. A default Citrix behaviour also fingerprints the operator: published-desktop sessions auto-create client printer mappings that embed the client workstation name (the same attacker workstation names recurred case after case), correlatable by pivoting the `Microsoft-Windows-TerminalServices-LocalSessionManager/Operational` channel (source IP + session ID) against the `MetaFrameEvents` provider in the Application log (session ID + leaked client name) ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)). **Triage:** a NetScaler login flood looks like ordinary password spraying — the discriminator is that the "usernames" are leaked heap memory (unprintable bytes, X.509/ASN.1 fragments, internal `Citrix-ns-orig-srcip` proxy headers), not guessed account names; and on the endpoint, a `gpupdate` → `AppMgmt` start → new-SYSTEM-process → local-admin-creation sequence is the signal, whereas legitimate Group Policy refreshes do not spawn a fresh SYSTEM binary that creates an account ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)).
  104  
  105  ## Correction — 2026-12-20T15:25:21Z
  106  
  107  Huntress writes that harvested session tokens may give access even after patching, not that they always survive it, and that the intrusions hit unrelated organisations without naming their sectors ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)). Citrix's bulletin CTX693420 scores CVE-2025-5777 at CVSS 4.0 9.3 and fixes it in NetScaler ADC and Gateway 14.1-43.56 and 13.1-58.32, 13.1-37.235-FIPS and NDcPP and 12.1-55.328-FIPS, for appliances configured as Gateway or AAA virtual server, and says versions 12.1 and 13.0 are end of life and vulnerable, so those appliances need an upgrade to a supported version ([Citrix CTX693420](https://support.citrix.com/external/article/CTX693420/netscaler-adc-and-netscaler-gateway-secu.html)). Replaying a stolen session token maps to web session cookie use, not to application access token use.

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
  Huntress reconstructed a single, mechanically [-identical-]{+similar+} intrusion chain across at least six unrelated organisations in H1 2026, {+which Huntress assesses is likely+} run by an initial-access broker (tracked by Sophos as STAC3725): … NetScaler Gateway must patch and terminate all live sessions, because [-stolen-]{+harvested+} tokens {+can+} survive [-patching.-]{+a patch.+}
@@ -16 +16 @@ regions: [global]
sectors: [-[public-sector, energy, healthcare, finance, telco]-]{+[]+}
@@ -18 +18 @@ entities: [actor:dragonforce, campaign:stac3725-citrixbleed2-iab-dragonforce]
techniques: [T1190, [-T1550.001,-]{+T1550.004,+} T1068, T1112, T1136.001, T1098, T1219, T1003, T1570, T1486, T1070]
@@ -22 +22 @@ cves:
    cvss: [-null-]{+"9.3"+}
@@ -28,2 +28,2 @@ cves:
    affected: "NetScaler [-ADC/Gateway-]{+ADC and Gateway 14.1 before 14.1-43.56 and 13.1 before 13.1-58.32, NetScaler ADC 13.1-FIPS and NDcPP before 13.1-37.235 and 12.1-FIPS before 12.1-55.328,+} configured as[-a-] Gateway [-(VPN/ICA-Proxy/CVPN/RDP-Proxy)-]{+(VPN virtual server, ICA Proxy, CVPN, RDP Proxy)+} or AAA virtual [-server"-]
[-    fixed: "per Citrix's NetScaler security bulletin for CVE-2025-5777 (specific-]{+server; 12.1 and 13.0 are end of life and vulnerable, with no+} fixed [-builds not restated in the sources cited here)"-]{+build"+}
{+    fixed: "14.1-43.56, 13.1-58.32, 13.1-37.235-FIPS and NDcPP, 12.1-55.328-FIPS"+}
@@ -30,0 +31,4 @@ sources:
  {+- url: "https://support.citrix.com/external/article/CTX693420/netscaler-adc-and-netscaler-gateway-secu.html"+}
{+    publisher: "Citrix (NetScaler security bulletin CTX693420)"+}
{+    date: null+}
{+    role: primary+}
@@ -70 +74 @@ actions:
… fixed build in Citrix's NetScaler security bulletin for CVE-2025-5777 now, {+moving end-of-life 12.1 and 13.0 appliances to a supported version,+} and after patching terminate [-ALL-]{+all+} active [-ICA/PCoIP-]{+ICA+} and [-AAA-]{+PCoIP+} sessions — tokens harvested via CVE-2025-5777 {+may+} remain valid [-across-]{+after+} the patch."
@@ -82,0 +87,9 @@ updates:
  {+- at: "2026-12-20T15:25:21Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Huntress writes that harvested session tokens may give access after patching and names no victim+}
{+      sectors; Citrix's CTX693420 scores CVE-2025-5777 at CVSS 4.0 9.3, lists the fixed builds and calls+}
{+      versions 12.1 and 13.0 end of life and vulnerable; replaying a stolen session token maps to web+}
{+      session cookie use.+}
{+    fields: [actions, body, cves, sectors, sources, summary, techniques]+}
@@ -86 +99,5 @@ migrated_from: null
… and sprayed at volume this yields live session tokens (`T1190`, [-`T1550.001`).-]{+`T1550.004`).+} In one reconstructed case a user authenticated normally over LDAP+MFA …

{+The privilege-escalation primitive is what makes the cluster unmistakable, because the hijacked … (259 words, whole in the current state above) … already-authenticated session to race against did not fit the evidence ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)).+}

{+**Defender takeaway:** patch NetScaler to the fixed builds and, critically, terminate every … (213 words, whole in the current state above) … not spawn a fresh SYSTEM binary that creates an account ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)).+}
@@ -88 +105 @@ Across the first half of 2026 the Huntress Tactical Response unit worked at leas
[-The privilege-escalation primitive is what makes the cluster unmistakable, because the hijacked session usually belongs to an unprivileged employee and the operator carries a portable, unsigned LPE tool (dropped to working paths such as `C:\temp` and renamed per victim-]{+## Correction+} — [-`eng.exe`, `legal.exe`, `as.exe` — often inside a password-protected archive pulled from `temp.sh`). The tool plants a `REG_LINK` `SymbolicLinkValue` under the RdpBus device-class key `{28d78fad-5a12-11d1-ae5b-0000f803a8c2}` that redirects into the Group Policy state hierarchy (`T1112`); running `gpupdate` forces the SYSTEM-context Group Policy engine to write through the planted link into a protected key, and `sc start AppMgmt` then makes the Service Control Manager relaunch the dropper as `NT AUTHORITY\SYSTEM`, which creates a backdoor administrator via `net user … /add` and `net localgroup Administrators … /add` (`T1068`, `T1136.001`, `T1098`). AppMgmt is chosen because it is always present, normally dormant, and plausibly related to policy processing. Before detonating, the tool snapshots the original key tree and restores it afterwards, leaving the registry indistinguishable from its pre-exploit state to erase the artefacts a responder would key on (`T1070`). Persistence then rides legitimate remote-management software — ScreenConnect and Zoho Assist, in one case Netbird plus Atera (`T1219`) — and in the most advanced case the operator used PsExec, Impacket and Mimikatz for lateral movement and credential access (`T1003`, `T1570`) before deploying DragonForce ransomware, contained to a single host (`T1486`). Huntress declines a firm DragonForce-affiliate-versus-IAB attribution given the tactic overlap, and ruled out an alternative NetScaler session-management race-condition flaw because the affected build and the required already-authenticated session to race against did not fit the evidence.-]{+2026-12-20T15:25:21Z+}
@@ -90 +107 @@ The privilege-escalation primitive is what makes the cluster unmistakable, becau
[-**Defender takeaway:** patch NetScaler to the fixed builds and, critically, terminate every live session afterwards —-]{+Huntress writes that+} harvested {+session+} tokens [-survive the patch, which is the single most common post-patch reinfection path for this bug. On the appliance, the load-bearing detection is not the paired diagnostic breadcrumbs ("Login request is not expected to be encrypted", "X509 cert-]{+may give access even after patching,+} not[-found"), which Huntress calls necessary but nowhere near sufficient, but the binary/unprintable data leaking through the ns.log AAA `LOGIN_FAILED` User field and — the cleanest signal — an authenticated session-] that [-has no corresponding successful login event. A default Citrix behaviour also fingerprints the operator: published-desktop sessions auto-create client printer mappings-]{+they always survive it, and+} that[-embed-] the [-client workstation name (the same `WIN-` hostnames recurred case after case), correlatable by pivoting the `Microsoft-Windows-TerminalServices-LocalSessionManager/Operational` channel (source IP + session ID) against the `MetaFrameEvents` provider-]{+intrusions hit unrelated organisations without naming their sectors ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)). Citrix's bulletin CTX693420 scores CVE-2025-5777 at CVSS 4.0 9.3 and fixes it+} in[-the Application log (session ID + leaked client name). **Triage:** a-] NetScaler [-login flood looks like ordinary password spraying-]{+ADC and Gateway 14.1-43.56 and 13.1-58.32, 13.1-37.235-FIPS+} and [-is routinely dismissed-]{+NDcPP and 12.1-55.328-FIPS, for appliances configured+} as [-such — the discriminator is that the "usernames"-]{+Gateway or AAA virtual server, and says versions 12.1 and 13.0+} are [-leaked heap memory (unprintable bytes, X.509/ASN.1 fragments, internal `Citrix-ns-orig-srcip` proxy headers), not guessed account names;-]{+end of life+} and [-on the endpoint,-]{+vulnerable, so those appliances need an upgrade to+} a [-`gpupdate` → `AppMgmt` start → new-SYSTEM-process → local-admin-creation sequence within seconds is the signal, whereas legitimate Group Policy refreshes do not spawn-]{+supported version ([Citrix CTX693420](https://support.citrix.com/external/article/CTX693420/netscaler-adc-and-netscaler-gateway-secu.html)). Replaying+} a [-fresh SYSTEM binary that immediately creates an account.-]{+stolen session token maps to web session cookie use, not to application access token use.+}
