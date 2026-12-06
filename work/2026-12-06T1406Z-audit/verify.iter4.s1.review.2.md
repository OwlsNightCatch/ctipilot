# review entries/2026-10-15/fake-watchguard-vpn-client-site-credential-capture.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 2/2, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "A fake WatchGuard VPN download site captures the SSL VPN server, login and password in the browser and then serves the genuine signed installer, leaving no malicious file for endpoint tools to flag"
    5  headline: "Huntress: a lookalike VPN-client site harvests credentials, then hands over the real signed installer"
    6  summary: >
    7    Huntress describes a lookalike WatchGuard VPN download site, reached on 2026-10-07 by an administrator at a managed service provider through a Bing search result, that asks for the SSL VPN server, login and password,
    8    rejects the first submission so the victim types again, and only then downloads the genuine, validly signed WatchGuard installer from WatchGuard's own CDN. No malware is delivered, so endpoint controls have no file to flag, and few reputation engines flagged the domains.
    9  discovered_at: "2026-10-15T03:43:00Z"
   10  updated_at: null
   11  event_date: "2026-10-13"
   12  run_id: 2026-10-15T0256Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [phishing, identity]
   16  regions: [global]
   17  sectors: [technology]
   18  entities: ["actor:storm-2561", "product:watchguard-mobile-vpn-with-ssl"]
   19  techniques: [T1608.006, T1583.001, T1204.001]
   20  affected_products: ["WatchGuard Mobile VPN with SSL"]
   21  cves: []
   22  sources:
   23    - url: "https://www.huntress.com/blog/fake-watchguard-vpn-credential-phishing"
   24      publisher: "Huntress"
   25      date: "2026-10-13"
   26      role: primary
   27  closed_sources: []
   28  evidence:
        … 2 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 29-34
   35  verification: single-source
   36  sourcing_note: >
   37    Huntress, whose SOC investigated the incident, is the only source for this campaign iteration; its account of the January 2026 WatchGuard Secplicity report and the March 2026 Microsoft Threat Intelligence report on earlier iterations is relayed from its own page, not read at those sources.
   38    Huntress does not attribute this iteration to a named actor and says the evidence does not establish whether the same operators controlled the domain in January.
   39  confidence: medium
   40  references: []
   41  deep_dive: false
   42  deep_dive_category: null
   43  org_triage: null
   44  classification:
   45    reliability: B
   46    credibility: 2
   47  watchlist_hit: false
   48  actions: []
   49  updates:
   50    - at: "2026-12-06T15:04:56Z"
   51      run_id: 2026-12-06T1406Z-audit
   52      type: improvement
   53      internal: true
   54      summary: >
   55        The entry now links the actor it names, Storm-2561, through its new registry key.
   56      fields: [entities]
   57  migrated_from: null
   58  ---
   59  
   60  Huntress's SOC investigated an incident on 2026-10-07 in which an administrator at a managed service provider searched Bing for a WatchGuard VPN download with a typo in the query and clicked through the standard Bing result redirect to a lookalike site titled "WatchGuard Firebox VPN Client", which Huntress classes as search-engine poisoning rather than malvertising ([Huntress, 2026-10-13](https://www.huntress.com/blog/fake-watchguard-vpn-credential-phishing)). Choosing any download option opens a pop-up asking for Server, Login and Password; one unobfuscated JavaScript file of about 150 lines posts the typed values as JSON to a separate collector domain, tagged as the first or second attempt, and always rejects the first submission with an "incorrect data" message so that the victim types again or tries a second set of credentials ([Huntress, 2026-10-13](https://www.huntress.com/blog/fake-watchguard-vpn-credential-phishing)). Only after the second submission does the page fetch the real WatchGuard Mobile VPN with SSL installer from WatchGuard's own CDN, an Authenticode-signed file whose digest Huntress recomputed and found unmodified, so there is no trojanized installer or malicious DLL for endpoint defenses to flag ([Huntress, 2026-10-13](https://www.huntress.com/blog/fake-watchguard-vpn-credential-phishing)). The victim's browser history showed no download in the observed window, so Huntress judges the user probably did not finish both rounds but may have typed credentials in the first, and Managed Defender flagged the incident 21 seconds after the lookalike domain loaded ([Huntress, 2026-10-13](https://www.huntress.com/blog/fake-watchguard-vpn-credential-phishing)). Both domains were registered within the previous two months, few reputation engines flagged either as of 2026-10-08, and the lure domain was offline by 2026-10-13 ([Huntress, 2026-10-13](https://www.huntress.com/blog/fake-watchguard-vpn-credential-phishing)). Huntress places the iteration in a campaign that WatchGuard's Secplicity team described in January 2026 as lookalike download sites for WatchGuard, F5, Fortinet, SonicWall and Sophos clients, and that Microsoft tied in March 2026 to a financially motivated actor it tracks as Storm-2561; the new element is that the fake client is gone from the middle ([Huntress, 2026-10-13](https://www.huntress.com/blog/fake-watchguard-vpn-credential-phishing)).
   61  
   62  **Exposure:** administrators and users who find an SSL VPN client through a web search, as an administrator at a managed service provider did here; the lure here impersonates WatchGuard, and Huntress describes the same campaign against clients of five vendors ([Huntress, 2026-10-13](https://www.huntress.com/blog/fake-watchguard-vpn-credential-phishing)). The credentials of any VPN account typed into such a page, and the gateway address with them, are in the attacker's hands.
   63  
   64  **Detection:** no malicious file or process reaches the endpoint, so the signal is in web proxy and DNS telemetry (a visit that arrives from a search-result redirect to a domain that is not the vendor's, followed by a JSON POST to a second, recently registered domain; Huntress's Managed Defender did flag the browsing activity) and in VPN gateway authentication logs; Huntress advises watching for SSL VPN logins from hosting providers, unfamiliar ASNs and countries where the account has never connected ([Huntress, 2026-10-13](https://www.huntress.com/blog/fake-watchguard-vpn-credential-phishing)).
   65  
   66  **Triage:** a genuine VPN client also asks for server, login and password, but only inside the installed client at connect time; a browser form that collects the three values before any installer has run, on a domain that is not the vendor's, is the signal.
   67  
   68  **Defender takeaway:** if a user typed VPN credentials into a page found through search, reset every affected account and treat the VPN endpoint those credentials belong to as known to the attacker; enforce multi-factor authentication on the VPN, and publish and bookmark the official client download links in internal documentation so staff do not search for them ([Huntress, 2026-10-13](https://www.huntress.com/blog/fake-watchguard-vpn-credential-phishing)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -18 +18 @@ sectors: [technology]
entities: [-["product:watchguard-mobile-vpn-with-ssl"]-]{+["actor:storm-2561", "product:watchguard-mobile-vpn-with-ssl"]+}
@@ -49 +49,8 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-06T15:04:56Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      The entry now links the actor it names, Storm-2561, through its new registry key.+}
{+    fields: [entities]+}
