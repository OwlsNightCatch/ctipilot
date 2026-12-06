# review entries/2026-11-17/optimjack-poisoned-vendor-scripts-skimmer-iphone-router.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 12/13, updates 6/7, sections 5/6 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "OptimJack: poisoned scripts served by Optimizely, Kissmetrics, StorifyMe and minute-ly route iPhones to exploit-kit stages, the Optimizely files also carry a crypto clipper and card skimmer, and the University of Basel site loaded a poisoned StorifyMe widget on 2026-11-14"
    5  headline: "OptimJack: Optimizely names the exploited signup-flow flaw; Report URI counts 178 organisations, Zscaler 450+ domains"
    6  summary: >
    7    Optimizely says an unauthorized party exploited a flaw in its Web Experimentation account signup flow to impersonate users and add malicious JavaScript to some customer projects, fewer than 5% of its customers, and Report URI counts 178 organisations that served the code on 2026-11-16 while Zscaler ThreatLabz counts more than 450 domains; the Optimizely files carry a crypto clipper and card skimmer and were all clean again by 23:11 UTC that day. Ohey reports that scripts served by Kissmetrics and StorifyMe gained a loader from 2026-11-13 that routes iPhones to the Coruna and DarkSword exploit-kit stages and that minute-ly's loader was replaced outright; Hudson Rock names 21 web properties, among them the University of Basel's StorifyMe widget, and calls the iPhone stages delivery observations, not confirmed compromises. How the Kissmetrics, StorifyMe and minute-ly files were altered is unknown.
    8  discovered_at: "2026-11-17T04:38:00Z"
    9  updated_at: "2026-11-29T14:51:06Z"
   10  event_date: "2026-11-13"
   11  run_id: 2026-11-17T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [supply-chain, cryptocrime, mobile, actively-exploited, cisa-kev]
   15  regions: [global, switzerland]
   16  sectors: [education, finance, media, technology]
   17  entities: ["campaign:optimjack-poisoned-vendor-scripts-2026-11", "tool:coruna", "tool:darksword"]
   18  techniques: [T1195.002, T1190, T1189, T1059.007, T1115, T1565.002, T1056, T1539, T1113, T1657]
   19  affected_products: ["Optimizely", "Kissmetrics", "StorifyMe", "minute-ly", "Apple iOS"]
   20  cves:
   21    - id: CVE-2026-132224
   22      cvss: "7.1"
   23      epss: null
   24      type: logic-flaw
   25      vector: zero-click
   26      auth: post-auth
   27      status: [exploited, cisa-kev]
   28      affected: "Optimizely Web Experimentation, hosted service"
   29      fixed: "Closed by Optimizely in the hosted service on 2026-11-16"
   30  sources:
   31    - url: "https://www.infostealers.com/article/poisoned-scripts-on-bbc-zoom-and-other-major-websites-linked-to-iphone-exploit-loaders/"
   32      publisher: "Hudson Rock (InfoStealers)"
   33      date: "2026-11-16"
   34      role: primary
   35    - url: "https://ohey.ca/threats/ios-exploits/darksword/"
   36      publisher: "Ohey (Kirk), living page"
   37      date: "2026-11-17"
   38      role: primary
   39    - url: "https://amirulcyber.com/2026/11/16/optimjack-optimizely-skimmer/"
   40      publisher: "Amirul Cyber"
   41      date: "2026-11-16"
   42      role: corroborating
   43    - url: "https://status.optimizely.com/incidents/ftw0fh9wx43z"
   44      publisher: "Optimizely status page"
   45      date: "2026-11-18"
   46      role: primary
   47    - url: "https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/"
   48      publisher: "Report URI Blog (Scott Helme)"
   49      date: "2026-11-16"
   50      role: corroborating
   51    - url: "https://www.zscaler.com/blogs/security-research/attackers-exploit-optimizely-flaw-inject-malicious-javascript"
   52      publisher: "Zscaler ThreatLabz"
   53      date: "2026-11-18"
   54      role: corroborating
   55    - url: "https://ohey.ca/research/optimjack-iphone-exploit-router-for-rent/"
   56      publisher: "Ohey"
   57      date: "2026-11-19"
   58      role: corroborating
   59    - url: "https://pages.optimizely.com/rs/947-RKE-048/images/Security%20Incident%20Report%20-%20Optimizely%20Web%20Experimentation%20-%20Nov%2017%202026.pdf"
   60      publisher: "Optimizely (customer incident report)"
   61      date: "2026-11-20"
   62      role: primary
   63    - url: "https://krebsonsecurity.com/2026/11/attackers-used-optimizely-to-a-b-test-malware-on-top-websites/"
   64      publisher: "Krebs on Security"
   65      date: "2026-11-17"
   66      role: corroborating
   67    - url: "https://www.cisa.gov/news-events/alerts/2026/11/24/cisa-adds-three-known-exploited-vulnerabilities-catalog"
   68      publisher: "CISA"
   69      date: "2026-11-24"
   70      role: corroborating
   71    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   72      publisher: "CISA (Known Exploited Vulnerabilities catalogue)"
   73      date: "2026-11-24"
   74      role: corroborating
   75    - url: "https://www.optimizely.com/field-notes/articles/web-experimentation-security-incident-update"
   76      publisher: "Optimizely (public incident account)"
   77      date: "2026-11-25"
   78      role: corroborating
   79    - url: "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-129010"
   80      publisher: "ENISA EUVD (EUVD-2026-129010, CVE record for CVE-2026-132224)"
   81      date: "2026-11-18"
   82      role: corroborating
   83  closed_sources: []
   84  evidence:
        … 11 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 85-117
  118    - quote: "Each affected project was exposed from its first malicious change until we cleaned it, by 22:24 UTC on Nov. 16 at the latest."
  119      publisher: "Optimizely (public incident account)"
  120      source_url: "https://www.optimizely.com/field-notes/articles/web-experimentation-security-incident-update"
        … 1 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 121-123
  124  verification: multi-source
  125  sourcing_note: >
  126    Hudson Rock recovered the poisoned files itself and matched the archived responses Ohey supplied; Amirul Cyber and Report URI both reported the Optimizely injection on 2026-11-16, and Optimizely's own status entry confirms an exploited vulnerability on its side and, since 2026-11-18, names it as a weakness in the Web Experimentation account signup flow that let the attacker impersonate users on targeted accounts. Zscaler ThreatLabz states neither the vantage point nor the time window of its count of more than 450 domains, so it is not reconciled with Report URI's 178 organisations. The sources cite no statement from Kissmetrics, StorifyMe or minute-ly, and the iPhone-router reading of the stages is Ohey's, with Hudson Rock calling them delivery observations only. Ohey's page is a living reference with no dateline of its own, so its citations carry the nominal date 2026-11-17, while its text counts through 2026-11-18. Optimizely's public account of 2026-11-25 dates early test code in a small number of projects from 01:20 UTC, one in production at 03:54, before the main attack at 07:51 UTC; those times are consistent with Report URI's first injection at 04:21 UTC. The CVE record's CVSS 4.0 score is 7.1. The Optimizely report is cited as of its 2026-11-20 version (first issued 2026-11-17, corrected 2026-11-18, shortened 2026-11-20).
  127    CVE-2026-132224's authentication requirement (low privileges) follows the CNA record's vector; the cited pages say the attacker impersonated users on targeted customer accounts.
  128  confidence: medium
  129  references: ["2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits", "2026-11-05/apt29-watering-hole-ios-android-n-day-chains-kev"]
  130  deep_dive: false
  131  deep_dive_category: null
  132  org_triage: null
  133  classification:
  134    reliability: B
  135    credibility: 2
  136  watchlist_hit: false
  137  actions:
  138    - "List every page of your organisation's sites, and of the agencies that build them, that has loaded Optimizely project JavaScript since 2026-11-16, or Kissmetrics i.js, a StorifyMe widget or the minute-ly loader since 2026-11-13, capture the bytes the browser receives and compare them with the provider's own project content (a search for the loader's host name misses the variant that hides it in base64), and where a file carries the injected loader remove it, keep the response bytes as evidence and treat the payment, login and form pages that loaded an affected Optimizely file as exposed to card and session theft."
  139    - "If your organisation or an agency building its sites has an Optimizely Web Experimentation account, audit every Project JavaScript field for code nobody wrote and rotate the API tokens, session tokens and integration keys tied to it, because the attacker impersonated users on targeted accounts to edit that field."
  140    - "For every page that loaded an Optimizely snippet on 2026-11-16, review the card and cryptocurrency transactions made on it from 01:20 to 22:24 UTC, the span Optimizely gives from its earliest test code to the clean-up, and keep the web server, CDN, WAF and payment logs that cover the day, because Optimizely says the script was meant to take card details typed into a site's own forms and cryptocurrency transfers."
  141  updates:
  142  … 2026-11-18T04:57:41Z update: Optimizely's own status entry says an unauthorized party exploited a vulnerability in Experimentation to add the JavaScript to some customer projects, Report URI counts 178 organisations that served the code on 2026-11-16, and the Optimizely files carried the code from 2026-11-16 rather than 2026-11-13. The loader also hides in base64 where a host-name search misses it.
  152  … 2026-11-19T05:06:52Z update: Optimizely's status entry now names the flaw, a weakness in the Web Experimentation account signup flow used to impersonate users on targeted accounts, and says fewer than 5% of its customers were affected; Zscaler ThreatLabz counts more than 450 domains and 3,000 URLs serving the script and lists the customer clean-up steps.
  161  … 2026-11-22T14:54:05Z update: Report URI saw every infected Optimizely file clean from 23:11 UTC on 2026-11-16 and the collection server on a registrar hold from early 2026-11-17; Ohey reports the iPhone exploit router is rented out by channel code and its vendor-script loader was taken down on 17 and 18 November. Snippets served from customers' own host names were affected too, and the cookie theft runs only after a wallet address is swapped.
  171  … 2026-11-24T04:29:57Z improvement: Optimizely's own incident report gives its exposure window (07:51 to 22:24 UTC on 2026-11-16, later than Report URI's first sighting at 04:21 UTC), says the script was meant to take card details typed into sites' own forms and cryptocurrency transfers, withdraws its early advice to switch the snippet off and lists customer actions; Report URI counts 68 affected sites with no Content-Security-Policy and 50 with one that still allowed the theft.
  181  … 2026-11-25T04:47:09Z improvement: CISA listed CVE-2026-132224, an external control of critical state data flaw in Optimizely Web Experimentation, as exploited on 2026-11-24 and points to Optimizely's incident page in its catalogue record; the exploitation account, timeline and customer actions are unchanged.
  189  … 2026-11-29T14:51:06Z update: Optimizely's public account of 2026-11-25 names the entry point, a legacy free-trial sign-up flow now shut down, and starts the exposure at 01:20 UTC with early test code in a few projects, before the main attack at 07:51; it reports no confirmed card or crypto losses and no infected device, and has engaged Mandiant. The CVE record scores the sign-up flaw CVSS 4.0 7.1.
  198    - at: "2026-12-06T15:05:17Z"
  199      run_id: 2026-12-06T1406Z-audit
  200      type: improvement
  201      internal: true
  202      summary: >
  203        The evidence quote for the exposure window now comes from Optimizely's public update of 2026-11-25,
  204        which dates each project's exposure from its first malicious change (early test code from 01:20 UTC)
  205        to 22:24 UTC, instead of the superseded 07:51 to 22:24 UTC window.
  206      fields: [evidence]
  207  migrated_from: null
  208  ---
  209  
  210  Per Ohey, from 2026-11-13 the scripts served by Kissmetrics and StorifyMe gained a few lines that load a small router script for iPhones, and minute-ly's loader was replaced outright ([Ohey, 2026-11-17](https://ohey.ca/threats/ios-exploits/darksword/)). Optimizely's customer project files followed on 2026-11-16, when Report URI saw its first injection at 04:21 UTC and counted 188 infected snippets of 178 organisations, a floor ([Report URI, 2026-11-16](https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/)). Optimizely says an unauthorized party exploited a flaw in its Web Experimentation account signup flow on 2026-11-16 to impersonate users on targeted customer accounts and insert malicious JavaScript into their projects, that it closed the vulnerability within three hours of detection, that this was not a credentials breach and that fewer than 5% of its customers were affected ([Optimizely, 2026-11-18](https://status.optimizely.com/incidents/ftw0fh9wx43z)); Zscaler ThreatLabz counts more than 450 unique domains and more than 3,000 URLs serving the script ([Zscaler ThreatLabz, 2026-11-18](https://www.zscaler.com/blogs/security-research/attackers-exploit-optimizely-flaw-inject-malicious-javascript)). Hudson Rock names 21 web properties, among them BBC, Zoom, HSBC UAE and the University of Basel ([Hudson Rock, 2026-11-16](https://www.infostealers.com/article/poisoned-scripts-on-bbc-zoom-and-other-major-websites-linked-to-iphone-exploit-loaders/)). The Basel capture of 2026-11-14 recorded a poisoned StorifyMe web component ([Hudson Rock, 2026-11-16](https://www.infostealers.com/article/poisoned-scripts-on-bbc-zoom-and-other-major-websites-linked-to-iphone-exploit-loaders/)). How the Kissmetrics, StorifyMe and minute-ly files were altered, who operates the campaign and how many visitors loaded them are unknown ([Hudson Rock, 2026-11-16](https://www.infostealers.com/article/poisoned-scripts-on-bbc-zoom-and-other-major-websites-linked-to-iphone-exploit-loaders/)).
  211  
  212  The financial theft sits in the Optimizely files: Ohey says that on 2026-11-16 they switched to a script that swaps copied wallet addresses and skims card numbers in every browser and adds the router only on iPhones and iPads ([Ohey, 2026-11-17](https://ohey.ca/threats/ios-exploits/darksword/)). Hudson Rock describes the stealer as skimming card number, expiry and CVV from form and fetch POST bodies, and a conditional path that sends readable cookies with a page image only after a recorded wallet address matches ([Hudson Rock, 2026-11-16](https://www.infostealers.com/article/poisoned-scripts-on-bbc-zoom-and-other-major-websites-linked-to-iphone-exploit-loaders/)). In Hudson Rock's reading the router sends iOS 13 to 17 to a Coruna-associated entry and iOS 18 to 25 to a DarkSword-labelled one ([Hudson Rock, 2026-11-16](https://www.infostealers.com/article/poisoned-scripts-on-bbc-zoom-and-other-major-websites-linked-to-iphone-exploit-loaders/)), and Ohey states that DarkSword attacks iPhones running iOS 18.4 to 18.7.2 through Safari ([Ohey, 2026-11-17](https://ohey.ca/threats/ios-exploits/darksword/)); Hudson Rock calls them delivery observations, not demonstrated compromises ([Hudson Rock, 2026-11-16](https://www.infostealers.com/article/poisoned-scripts-on-bbc-zoom-and-other-major-websites-linked-to-iphone-exploit-loaders/)). 
  213  
  214  **Exposure:** any page that loads an Optimizely project snippet, whether from cdn.optimizely.com or from the customer's own host name ([Report URI, 2026-11-16](https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/)), Kissmetrics i.js, a StorifyMe widget or web component, or the minute-ly loader; Hudson Rock's advice is to verify what visitors actually receive ([Hudson Rock, 2026-11-16](https://www.infostealers.com/article/poisoned-scripts-on-bbc-zoom-and-other-major-websites-linked-to-iphone-exploit-loaders/)).
  215  
  216  **Detection:** web proxy and DNS telemetry for a vendor script that causes a further script load from a host unrelated to the vendor, payment-form POST bodies sent to an unfamiliar host, and response-body diffs of served third-party bundles; Content-Security-Policy script-src violation reports naming unknown hosts, which Amirul Cyber says stopped the payload on two affected sites ([Amirul Cyber, 2026-11-16](https://amirulcyber.com/2026/11/16/optimjack-optimizely-skimmer/)). After removal, review the provider-side project change history, API credentials and integrations, because the poisoned output does not show how the attacker got in ([Hudson Rock, 2026-11-16](https://www.infostealers.com/article/poisoned-scripts-on-bbc-zoom-and-other-major-websites-linked-to-iphone-exploit-loaders/)); Zscaler advises customers to review recent changes, user activity, account creation events and administrative access in the Optimizely account ([Zscaler ThreatLabz, 2026-11-18](https://www.zscaler.com/blogs/security-research/attackers-exploit-optimizely-flaw-inject-malicious-javascript)).
  217  
  218  **Defender takeaway:** inventory third-party scripts on public, payment and e-government pages now and verify what each serves; a DNS or network block alone does not remove the poisoned trusted script ([Hudson Rock, 2026-11-16](https://www.infostealers.com/article/poisoned-scripts-on-bbc-zoom-and-other-major-websites-linked-to-iphone-exploit-loaders/)), so keep the evidence, remove the file and set an allow-listed script-src policy.
  219  
  220  ## Update — 2026-11-18T04:57:41Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 260 words, lines 220-227
  228  ## Update — 2026-11-19T05:06:52Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 185 words, lines 228-231
  232  ## Update — 2026-11-22T14:54:05Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 152 words, lines 232-235
  236  ## Improvement — 2026-11-24T04:29:57Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 275 words, lines 236-241
  242  ## Improvement — 2026-11-25T04:47:09Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 61 words, lines 242-245
  246  ## Update — 2026-11-29T14:51:06Z
  247  
  248  Optimizely's public account of 2026-11-25 says the attacker found a flaw in a legacy free-trial sign-up flow, now shut down, created its own trial accounts and used brute force informed by public information to find the addresses of real users at customers, which let it impersonate them; impersonation was a legacy feature and has been removed ([Optimizely, 2026-11-25](https://www.optimizely.com/field-notes/articles/web-experimentation-security-incident-update)). Its timeline starts earlier than the customer report did: early test code landed in a small number of projects at 01:20 UTC on 2026-11-16, one in production at 03:54, the main attack began at 07:51, the card-skimming version appeared at 13:43 and every affected project was clean by 22:24, so each project's exposure ran from its first malicious change. Optimizely has engaged Mandiant, has not identified any confirmed card or crypto losses and has had no reports of an infected device, while saying it cannot see what the script captured in visitors' browsers ([Optimizely, 2026-11-25](https://www.optimizely.com/field-notes/articles/web-experimentation-security-incident-update)). The CVE record for the sign-up flaw, CVE-2026-132224, scores it CVSS 4.0 7.1 ([ENISA EUVD, 2026-11-18](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-129010)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -118,3 +118,3 @@ evidence:
  - quote: [-"during the exposure window (07:51 to-]{+"Each affected project was exposed from its first malicious change until we cleaned it, by+} 22:24 [-UTC,-]{+UTC on Nov.+} 16 [-November 2026)."-]{+at the latest."+}
    publisher: "Optimizely [-(customer-]{+(public+} incident [-report)"-]{+account)"+}
    source_url: [-"https://pages.optimizely.com/rs/947-RKE-048/images/Security%20Incident%20Report%20-%20Optimizely%20Web%20Experimentation%20-%20Nov%2017%202026.pdf"-]{+"https://www.optimizely.com/field-notes/articles/web-experimentation-security-incident-update"+}
@@ -197,0 +198,9 @@ updates:
  {+- at: "2026-12-06T15:05:17Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      The evidence quote for the exposure window now comes from Optimizely's public update of 2026-11-25,+}
{+      which dates each project's exposure from its first malicious change (early test code from 01:20 UTC)+}
{+      to 22:24 UTC, instead of the superseded 07:51 to 22:24 UTC window.+}
{+    fields: [evidence]+}
