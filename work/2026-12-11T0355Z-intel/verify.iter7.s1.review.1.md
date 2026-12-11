# review entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 3/5, evidence 2/3, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-145693, Microsoft Exchange Server OWA: cross-site scripting flaw exploited, no security update yet (CVSS 9.3)"
    5  headline: "Exchange OWA flaw CVE-2026-145693 exploited, no update yet; confirm the May emergency mitigation is in place"
    6  summary: >
    7    CVE-2026-145693, a cross-site scripting flaw in Outlook on the web of on-premises Exchange Server (CVSS 9.3), is exploited according to Microsoft, and no security update with a permanent fix exists yet for Exchange Server Subscription Edition, the December 2026 security updates included.
    8    Microsoft's protection is the emergency mitigation it released for CVE-2026-42897: automatic through the Exchange EM Service on the June 2026 build or newer, or applied with the Exchange on-premises Mitigation Tool.
    9  discovered_at: "2026-12-07T04:14:46Z"
   10  updated_at: "2026-12-11T04:38:57Z"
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
   30      fixed: "No permanent fix yet, and the December 2026 security updates do not carry it; emergency mitigation through the Exchange EM Service (June 2026 build or newer) or the Exchange on-premises Mitigation Tool"
   31  sources:
        … 3 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 32-43
   44    - url: "https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442"
   45      publisher: "Microsoft Exchange Team Blog"
   46      date: "2026-12-08"
   47      role: corroborating
   48    - url: "https://techcommunity.microsoft.com/blog/exchange/released-exchange-subscription-edition-se-cumulative-update-1/4581076"
   49      publisher: "Microsoft Exchange Team Blog"
   50      date: "2026-12-10"
   51      role: corroborating
   52  closed_sources: []
   53  evidence:
        … 2 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 54-59
   60    - quote: "No, the permanent fix for CVE-2026-145693 is not yet available. This is coming in a future Exchange SE update. Until then, mitigation is required."
   61      publisher: "Microsoft Exchange Team Blog"
   62      source_url: "https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442"
   63  verification: single-source
   64  sourcing_note: >
   65    Microsoft speaks for its own product, and its security-guide record and the Exchange Team post are one assessor. The exploitation status is Microsoft's own statement; neither page names an actor, a victim or a start date.
   66  confidence: high
   67  references:
   68    - 2026-05-18/cve-2026-42897-exchange-owa-em-service-auto-mitigation-depen
   69  deep_dive: false
   70  deep_dive_category: null
   71  org_triage: null
   72  classification:
   73    reliability: A
   74    credibility: 2
   75  watchlist_hit: false
   76  actions:
   77    - "On every Exchange Server Subscription Edition server, confirm the CVE-2026-42897 emergency mitigation is applied (Exchange Health Checker, EEMS section); where it is not, enable the EM Service on a June 2026 or newer build or run the Exchange on-premises Mitigation Tool with its -CVE parameter set to CVE-2026-145693, and keep it until Microsoft ships the security update."
   78  updates:
   79  … 2026-12-10T06:05:46Z update: The Exchange Team revised its blog on 2026-12-07 and 2026-12-08: the Exchange on-premises Mitigation Tool script is fully updated and is run with its CVE parameter set to CVE-2026-145693, while Microsoft's security update guide, last revised 2026-12-06, still names CVE-2026-42897 for the tool. CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 2026-12-07.
   88    - at: "2026-12-11T04:38:57Z"
   89      run_id: 2026-12-11T0355Z-intel
   90      type: update
   91      summary: >
   92        The Exchange Team's post on the December 2026 Exchange security updates says the permanent fix for
   93        CVE-2026-145693 is not yet available and mitigation is still required. Exchange SE CU1 was released
   94        on 2026-12-10 and, per Microsoft's revised record, must be followed by the December 2026 security
   95        update.
   96      fields: [body, cves, evidence, sources, summary]
   97  migrated_from: null
   98  ---
   99  
  100  Microsoft's Security Update Guide, released on 2026-12-06, lists CVE-2026-145693 as a cross-site scripting flaw in Outlook on the web (OWA) of on-premises Exchange Server, scored CVSS 3.1 9.3 by Microsoft as the CNA, not publicly disclosed and exploited ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)). An unauthenticated attacker sends a crafted email to a mailbox, and when the user views it in OWA the attacker's script runs in that user's session and can read or send mail as that user ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)). The Exchange Team states that exploitation has been detected and that the script runs if certain interaction conditions are met ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)).
  101  
  102  Exchange Server Subscription Edition (SE) at any update level is affected, Exchange Online is not, and Exchange 2016 and 2019 are out of support and should be considered "permanently vulnerable" ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)). No security update exists yet; Microsoft says it will release one for Exchange SE in the future ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)).
  103  
  104  The mitigation is the one Microsoft released for CVE-2026-42897 in May 2026: the Exchange Team calls it exactly the same, says it is re-enabling it, and says servers that still have it in place are already mitigated ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)). With the Exchange Emergency Mitigation (EM) Service enabled, which is the default, on a server at the June 2026 build or newer, the mitigation is already published and applied automatically, while the EM Service cannot check for new mitigations on an older build ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)). Where the EM Service cannot be used, for example in disconnected or air-gapped environments, the Exchange on-premises Mitigation Tool is run on each non-Edge server with `-CVE CVE-2026-145693` ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)). The mitigation does not protect OWA sessions opened in Internet Explorer or in Edge's Internet Explorer mode, because those browsers do not support Content Security Policy ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)).
  105  
  106  **Exposure:** Exchange Server SE at any update level whose users open mail in OWA; the mitigation is what Microsoft offers until the security update ships, and the Exchange Health Checker's EEMS section shows the EM Service state and the mitigations applied ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)). Users who open OWA in Internet Explorer or its IE mode stay exposed even where it is applied ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)).
  107  
  108  **Detection:** Microsoft's two pages publish no indicators for this flaw. The first check is configuration state, the mitigation list in the Health Checker report. The script runs inside the victim's own OWA session ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)), so it surfaces as mailbox reads and sends by that user's own account with no separate sign-in: look in mailbox audit and OWA access logs for sends or bulk reads that follow a message from an external sender opened in OWA.
  109  
  110  **Triage:** these documented effects of the mitigation are not signs of an attack: OWA Print Calendar does not work, inline images might not display, the OWACalendar.Proxy health set might show unhealthy and published calendars might fail with error 500 ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)).
  111  
  112  **Defender takeaway:** confirm today that every Exchange SE server has the mitigation applied, enable the EM Service on a June 2026 or newer build or run the mitigation tool where it cannot be used, and keep the mitigation until Microsoft ships the update ([Microsoft Exchange Team Blog, 2026-12-06](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588)).
  113  
  114  ## Update — 2026-12-10T06:05:46Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 81 words, lines 114-117
  118  ## Update — 2026-12-11T04:38:57Z
  119  
  120  The Exchange Team's post on the December 2026 Exchange security updates, updated on 2026-12-10, says the permanent fix for CVE-2026-145693 is not yet available, that it is coming in a future Exchange SE update, and that until then mitigation is required ([Microsoft Exchange Team Blog, 2026-12-08](https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442)). Installing the December updates does not replace the emergency mitigation.
  121  
  122  Exchange SE Cumulative Update 1 was released on 2026-12-10 and contains Exchange SE security changes only up to October 2026 ([Microsoft Exchange Team Blog, 2026-12-10](https://techcommunity.microsoft.com/blog/exchange/released-exchange-subscription-edition-se-cumulative-update-1/4581076)). Microsoft's record for the flaw, revised to 1.1 on 2026-12-10, adds an FAQ that asks whether Exchange SE with CU1 installed is protected and answers no, saying you must then install the December 2026 security update ([Microsoft MSRC, 2026-12-06](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693)), while the Exchange Team post says that update does not address this flaw ([Microsoft Exchange Team Blog, 2026-12-08](https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… 9.3), is exploited according to Microsoft, and no security update {+with a permanent fix+} exists yet for Exchange Server Subscription [-Edition.-]{+Edition, the December 2026 security updates included.+}
@@ -10 +10 @@ discovered_at: "2026-12-07T04:14:46Z"
updated_at: [-"2026-12-10T06:05:46Z"-]{+"2026-12-11T04:38:57Z"+}
@@ -30 +30 @@ cves:
    fixed: "No {+permanent fix yet, and the December 2026+} security [-update yet;-]{+updates do not carry it;+} emergency mitigation through the Exchange EM Service (June 2026 build …
@@ -43,0 +44,8 @@ sources:
  {+- url: "https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442"+}
{+    publisher: "Microsoft Exchange Team Blog"+}
{+    date: "2026-12-08"+}
{+    role: corroborating+}
{+  - url: "https://techcommunity.microsoft.com/blog/exchange/released-exchange-subscription-edition-se-cumulative-update-1/4581076"+}
{+    publisher: "Microsoft Exchange Team Blog"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -51,0 +60,3 @@ evidence:
  {+- quote: "No, the permanent fix for CVE-2026-145693 is not yet available. This is coming in a future Exchange SE update. Until then, mitigation is required."+}
{+    publisher: "Microsoft Exchange Team Blog"+}
{+    source_url: "https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442"+}
@@ -76,0 +88,9 @@ updates:
  {+- at: "2026-12-11T04:38:57Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      The Exchange Team's post on the December 2026 Exchange security updates says the permanent fix for+}
{+      CVE-2026-145693 is not yet available and mitigation is still required. Exchange SE CU1 was released+}
{+      on 2026-12-10 and, per Microsoft's revised record, must be followed by the December 2026 security+}
{+      update.+}
{+    fields: [body, cves, evidence, sources, summary]+}
@@ -96,0 +117,6 @@ The Exchange Team revised its blog on 2026-12-07 and again on 2026-12-08, saying

{+## Update — 2026-12-11T04:38:57Z+}

{+The Exchange Team's post on the December 2026 Exchange security updates, updated … (56 words, whole in the current state above) … Blog, 2026-12-08](https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442)). Installing the December updates does not replace the emergency mitigation.+}

{+Exchange SE Cumulative Update 1 was released on 2026-12-10 and contains Exchange … (82 words, whole in the current state above) … that update does not address this flaw ([Microsoft Exchange Team Blog, 2026-12-08](https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442)).+}
