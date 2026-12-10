# review entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md against 91098b5e37fa886adc72c0ab0830c5799de1c850 for 2026-12-10T0355Z-intel: current state and every change whole; collapsed: sources 2/2, evidence 2/2, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-145693, Microsoft Exchange Server OWA: cross-site scripting flaw exploited, no security update yet (CVSS 9.3)"
    5  headline: "Exchange OWA flaw CVE-2026-145693 exploited, no update yet; confirm the May emergency mitigation is in place"
    6  summary: >
    7    CVE-2026-145693, a cross-site scripting flaw in Outlook on the web of on-premises Exchange Server (CVSS 9.3), is exploited according to Microsoft, and no security update exists yet for Exchange Server Subscription Edition.
    8    Microsoft's protection is the emergency mitigation it released for CVE-2026-42897: automatic through the Exchange EM Service on the June 2026 build or newer, or applied with the Exchange on-premises Mitigation Tool.
    9  discovered_at: "2026-12-07T04:14:46Z"
   10  updated_at: null
   11  event_date: "2026-12-06"
   12  run_id: 2026-12-07T0356Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [vulnerabilities, actively-exploited, pre-auth, no-patch]
   16  regions: [global]
   17  sectors: [technology]
   18  entities: ["product:microsoft-exchange-server"]
   19  techniques: [T1566, T1203, T1114.002]
   20  affected_products: ["Microsoft Exchange Server Subscription Edition", "Microsoft Exchange Server 2016", "Microsoft Exchange Server 2019"]
   21  cves:
   22    - id: CVE-2026-145693
   23      cvss: "9.3"
   24      epss: null
   25      type: xss
   26      vector: user-interaction
   27      auth: pre-auth
   28      status: [exploited, no-patch, mitigation-only, cisa-kev]
   29      affected: "Exchange Server Subscription Edition at any update level; Exchange 2016 and 2019 are out of support"
   30      fixed: "No security update yet; emergency mitigation through the Exchange EM Service (June 2026 build or newer) or the Exchange on-premises Mitigation Tool"
   31  sources:
        … 2 sources record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 32-39
   40  closed_sources: []
   41  evidence:
        … 2 evidence record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 42-47
   48  verification: single-source
   49  sourcing_note: >
   50    Microsoft speaks for its own product, and its security-guide record and the Exchange Team post are one assessor. The exploitation status is Microsoft's own statement; neither page names an actor, a victim or a start date.
   51  confidence: high
   52  references:
   53    - 2026-05-18/cve-2026-42897-exchange-owa-em-service-auto-mitigation-depen
   54  deep_dive: false
   55  deep_dive_category: null
   56  org_triage: null
   57  classification:
   58    reliability: A
   59    credibility: 2
   60  watchlist_hit: false
   61  actions:
   62    - "On every Exchange Server Subscription Edition server, confirm the CVE-2026-42897 emergency mitigation is applied (Exchange Health Checker, EEMS section); where it is not, enable the EM Service on a June 2026 or newer build or run the Exchange on-premises Mitigation Tool with the CVE-2026-42897 option, and keep it until Microsoft ships the security update."
   63  updates:
   64    - at: "2026-12-10T04:52:48Z"
   65      run_id: 2026-12-10T0355Z-intel
   66      type: update
   67      internal: true
   68      summary: >
   69        CISA lists CVE-2026-145693 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   70        records.
   71      fields: [cves]
   72  migrated_from: null
   73  ---
   74  
   75  Microsoft's Security Update Guide, released on 2026-12-06, lists CVE-2026-145693 as a cross-site scripting flaw in Outlook on the web (OWA) of on-premises Exchange Server, scored CVSS 3.1 9.3 by Microsoft as the CNA, not publicly disclosed and exploited ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)). An unauthenticated attacker sends a crafted email to a mailbox, and when the user views it in OWA the attacker's script runs in that user's session and can read or send mail as that user ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)). The Exchange Team states that exploitation has been detected and that the script runs if certain interaction conditions are met ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)).
   76  
   77  Exchange Server Subscription Edition (SE) at any update level is affected, Exchange Online is not, and Exchange 2016 and 2019 are out of support and should be considered "permanently vulnerable" ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)). No security update exists yet; Microsoft says it will release one for Exchange SE in the future ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)).
   78  
   79  The mitigation is the one Microsoft released for CVE-2026-42897 in May 2026: the Exchange Team calls it exactly the same, says it is re-enabling it, and says servers that still have it in place are already mitigated ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)). With the Exchange Emergency Mitigation (EM) Service enabled, which is the default, on a server at the June 2026 build or newer, the mitigation is already published and applied automatically, while the EM Service cannot check for new mitigations on an older build ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)). Where the EM Service cannot be used, for example in disconnected or air-gapped environments, the Exchange on-premises Mitigation Tool is run on each non-Edge server with its CVE-2026-42897 option ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)). The mitigation does not protect OWA sessions opened in Internet Explorer or in Edge's Internet Explorer mode, because those browsers do not support Content Security Policy ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)).
   80  
   81  **Exposure:** Exchange Server SE at any update level whose users open mail in OWA; the mitigation is what Microsoft offers until the security update ships, and the Exchange Health Checker's EEMS section shows the EM Service state and the mitigations applied ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)). Users who open OWA in Internet Explorer or its IE mode stay exposed even where it is applied ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)).
   82  
   83  **Detection:** Microsoft's two pages publish no indicators for this flaw. The first check is configuration state, the mitigation list in the Health Checker report. The script runs inside the victim's own OWA session ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)), so it surfaces as mailbox reads and sends by that user's own account with no separate sign-in: look in mailbox audit and OWA access logs for sends or bulk reads that follow a message from an external sender opened in OWA.
   84  
   85  **Triage:** these documented effects of the mitigation are not signs of an attack: OWA Print Calendar does not work, inline images might not display, the OWACalendar.Proxy health set might show unhealthy and published calendars might fail with error 500 ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)).
   86  
   87  **Defender takeaway:** confirm today that every Exchange SE server has the mitigation applied, enable the EM Service on a June 2026 or newer build or run the mitigation tool where it cannot be used, and keep the mitigation until Microsoft ships the update ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 91098b5e37fa886adc72c0ab0830c5799de1c850: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -28 +28 @@ cves:
    status: [exploited, no-patch, [-mitigation-only]-]{+mitigation-only, cisa-kev]+}
@@ -63 +63,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-10T04:52:48Z"+}
{+    run_id: 2026-12-10T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-145693 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves]+}
