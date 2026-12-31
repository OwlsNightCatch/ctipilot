# review entries/2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 5/5, evidence 4/4, updates 2/3, sections 0/1 (Read the file at those lines for any of them)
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
        … 5 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 31-50
   51  closed_sources: []
   52  evidence:
        … 4 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 53-61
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
   87  … 2026-12-20T15:25:21Z correction: Huntress writes that harvested session tokens may give access after patching and names no victim sectors; Citrix's CTX693420 scores CVE-2025-5777 at CVSS 4.0 9.3, lists the fixed builds and calls versions 12.1 and 13.0 end of life and vulnerable; replaying a stolen session token maps to web session cookie use.
   96    - at: "2026-12-27T15:10:03Z"
   97      run_id: 2026-12-27T1406Z-audit
   98      type: improvement
   99      internal: true
  100      summary: >
  101        Huntress ties the lateral-movement tooling to the cases that progressed, and DragonForce to the most
  102        progressed one.
  103      fields: [body]
  104  migrated_from: null
  105  ---
  106  
  107  Across the first half of 2026 the Huntress Tactical Response unit worked at least six intrusions at unrelated organisations that reproduced the same seven-step kill chain so faithfully that analysts could predict the next artefact before pulling the log — the basis for their high-confidence assessment that an initial-access broker (IAB) has productised the path from an internet-facing Citrix box to domain-wide encryption, a cluster Sophos independently tracks as STAC3725 ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware); [Sophos X-Ops, 2026-04-16](https://www.sophos.com/en-us/blog/qemu-abused-to-evade-detection-and-enable-ransomware-delivery)). Initial access is pre-auth exploitation of CitrixBleed 2 (`CVE-2025-5777`), a memory over-read in NetScaler ADC/Gateway configured as a Gateway or AAA virtual server: a POST to the login endpoint (`/p/u/doAuthentication.do` and equivalents) with the login form variable present but empty makes the appliance serialise roughly 127 bytes of adjacent process memory into the response, and sprayed at volume this yields live session tokens (`T1190`, `T1550.004`). In one reconstructed case a user authenticated normally over LDAP+MFA from a known-good IP at 13:07 UTC; twenty-one minutes later the same session was driven from the attacker's IP with no successful authentication from that IP anywhere in the logs — token replay, with MFA already satisfied and therefore irrelevant ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)).
  108  
  109  The privilege-escalation primitive is what makes the cluster unmistakable, because the hijacked session often belongs to an unprivileged employee and the operator carries a portable, unsigned LPE tool (dropped to working paths such as `C:\temp` and renamed per victim, often inside a password-protected archive pulled from a public file-sharing service). The tool plants a `REG_LINK` `SymbolicLinkValue` under the RdpBus device-class key `{28d78fad-5a12-11d1-ae5b-0000f803a8c2}` that redirects into the Group Policy state hierarchy (`T1112`); running `gpupdate` forces the SYSTEM-context Group Policy engine to write through the planted link into a protected key, and `sc start AppMgmt` then makes the Service Control Manager relaunch the dropper as `NT AUTHORITY\SYSTEM`, which creates a backdoor administrator via `net user … /add` and `net localgroup Administrators … /add` (`T1068`, `T1136.001`, `T1098`). AppMgmt is chosen because it is always present, normally dormant, and plausibly related to policy processing. Before detonating, the tool snapshots the original key tree and restores it afterwards, leaving the registry indistinguishable from its pre-exploit state to erase the artefacts a responder would key on (`T1070`). Persistence then rides legitimate remote-management software — ScreenConnect and Zoho Assist, in one case Netbird plus Atera (`T1219`) — and in the cases that progressed the operator used PsExec, Impacket and Mimikatz for lateral movement and credential access (`T1003`, `T1570`). In the most progressed case it then deployed DragonForce ransomware, contained to a single host (`T1486`). Huntress declines a firm DragonForce-affiliate-versus-IAB attribution given the tactic overlap, and ruled out an alternative NetScaler session-management race-condition flaw because the affected build and the required already-authenticated session to race against did not fit the evidence ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)).
  110  
  111  **Defender takeaway:** patch NetScaler to the fixed builds and, critically, terminate every live session afterwards — harvested tokens may survive the patch and give access after it ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)). On the appliance, the load-bearing detection is not the paired diagnostic breadcrumbs ("Login request is not expected to be encrypted", "X509 cert not found"), which Huntress calls necessary but nowhere near sufficient, but the binary/unprintable data leaking through the ns.log AAA `LOGIN_FAILED` User field and — the cleanest signal — an authenticated session that has no corresponding successful login event. A default Citrix behaviour also fingerprints the operator: published-desktop sessions auto-create client printer mappings that embed the client workstation name (the same attacker workstation names recurred case after case), correlatable by pivoting the `Microsoft-Windows-TerminalServices-LocalSessionManager/Operational` channel (source IP + session ID) against the `MetaFrameEvents` provider in the Application log (session ID + leaked client name) ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)). **Triage:** a NetScaler login flood looks like ordinary password spraying — the discriminator is that the "usernames" are leaked heap memory (unprintable bytes, X.509/ASN.1 fragments, internal `Citrix-ns-orig-srcip` proxy headers), not guessed account names; and on the endpoint, a `gpupdate` → `AppMgmt` start → new-SYSTEM-process → local-admin-creation sequence is the signal, whereas legitimate Group Policy refreshes do not spawn a fresh SYSTEM binary that creates an account ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)).
  112  
  113  ## Correction — 2026-12-20T15:25:21Z
  114  
  115  Huntress writes that harvested session tokens may give access even after patching, not that they always survive it, and that the intrusions hit unrelated organisations without naming their sectors ([Huntress, 2026-07-09](https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware)). Citrix's bulletin CTX693420 scores CVE-2025-5777 at CVSS 4.0 9.3 and fixes it in NetScaler ADC and Gateway 14.1-43.56 and 13.1-58.32, 13.1-37.235-FIPS and NDcPP and 12.1-55.328-FIPS, for appliances configured as Gateway or AAA virtual server, and says versions 12.1 and 13.0 are end of life and vulnerable, so those appliances need an upgrade to a supported version ([Citrix CTX693420](https://support.citrix.com/external/article/CTX693420/netscaler-adc-and-netscaler-gateway-secu.html)). Replaying a stolen session token maps to web session cookie use, not to application access token use.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -95,0 +96,8 @@ updates:
  {+- at: "2026-12-27T15:10:03Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      Huntress ties the lateral-movement tooling to the cases that progressed, and DragonForce to the most+}
{+      progressed one.+}
{+    fields: [body]+}
@@ -101 +109 @@ Across the first half of 2026 the Huntress Tactical Response unit worked at leas
… one case Netbird plus Atera (`T1219`) — and in the [-most advanced case-]{+cases that progressed+} the operator used PsExec, Impacket and Mimikatz for lateral movement and credential access (`T1003`, [-`T1570`) before deploying-]{+`T1570`). In the most progressed case it then deployed+} DragonForce ransomware, contained to a single host (`T1486`). Huntress declines …
