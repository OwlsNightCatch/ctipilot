# review entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 7/7, updates 1/2, sections 0/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "DeadTag: re-registered domains of defunct analytics and advertising tags redirect visitors of thousands of sites, among them to a page that serves the Coruna and DarkSword iPhone exploit kits, which compromise a vulnerable device when the page opens"
    5  headline: "DeadTag: expired tag domains send visitors to iPhone exploit kits; opening the page is enough on vulnerable iOS"
    6  summary: >
    7    Report URI and iVerify report that an operator they call DeadTag buys the expired domains of old analytics and advertising tags that
    8    thousands of websites still load, so every page that carries the tag runs the operator's script, and sells the visitors on; Report URI
    9    counts more than 660 re-registered domains. For chosen iPhone visitors one chain ends at a page that serves the Coruna kit to iOS 13 to
   10    17.2.1 and a modified DarkSword kit to iOS 18.4 to 18.7, both of which attack the browser itself, so that opening the page compromises a
   11    vulnerable device and steals keychain passwords and crypto-wallet data. WhatsApp separately says its security teams detected malware infecting vulnerable
   12    iPhones on older iOS through a website visit and will require users on vulnerable iOS versions to update; it names no kit, but a WhatsApp spokesperson, speaking on background to
   13    The Hacker News, named DarkSword and Coruna as the major strains the company is concerned about.
   14  discovered_at: "2026-10-28T03:54:00Z"
   15  updated_at: "2026-12-06T14:56:07Z"
   16  event_date: "2026-10-22"
   17  run_id: 2026-10-28T0256Z-intel
   18  priority: notable
   19  immediate_action: null
   20  tags: [supply-chain, mobile, cryptocrime]
   21  regions: [global, europe]
   22  sectors: []
   23  entities: ["campaign:deadtag", "tool:coruna", "tool:darksword"]
   24  techniques: [T1584.001, T1189, T1203, T1555.001]
   25  affected_products: ["Apple iOS"]
   26  cves: []
   27  sources:
   28    - url: "https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/"
   29      publisher: "Report URI (Scott Helme)"
   30      date: "2026-10-22"
   31      role: primary
   32    - url: "https://www.iverify.com/blog/malvertising-coruna-darksword-iphone-exploits"
   33      publisher: "iVerify Threat Intelligence Team"
   34      date: "2026-10-21"
   35      role: primary
   36    - url: "https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher"
   37      publisher: "WhatsApp Help Center (notice headed November 2026; dated 2026-11-30 by The Hacker News)"
   38      date: "2026-11-30"
   39      role: corroborating
   40    - url: "https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html"
   41      publisher: "The Hacker News"
   42      date: "2026-12-01"
   43      role: corroborating
   44  closed_sources: []
   45  evidence:
        … 7 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 46-66
   67  verification: multi-source
   68  sourcing_note: >
   69    Report URI (web-delivery side) and iVerify (device side) published jointly and each from its own telemetry, so the two are one joint account
   70    with two vantage points rather than independent confirmation. Report URI's count of domains and its estimate of 135 million visits a month are
   71    its own and are stated as cautious; neither source attributes DeadTag, and Report URI reads the operator of the exploit kits as at least
   72    Chinese-speaking from code comments and infrastructure.
   73  confidence: high
   74  references: ["2026-09-30/star-blizzard-redflick-cosmicpulse-single-click-chain", "2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage"]
   75  deep_dive: false
   76  deep_dive_category: null
   77  org_triage: null
   78  classification:
   79    reliability: B
   80    credibility: 2
   81  watchlist_hit: false
   82  actions:
   83    - "List every third-party script domain on the public websites your organisation, its agencies and its hosting suppliers run, and remove or re-verify each whose provider has shut down, because DeadTag buys exactly those expired domains."
   84  updates:
   85  … 2026-12-02T04:51:49Z update: WhatsApp's Help Center says its security teams detected malware infecting vulnerable iPhones on older iOS through a website visit and that it will require users on vulnerable iOS versions to update; it names no kit, and The Hacker News reads the notice as likely related to Coruna and DarkSword.
   94    - at: "2026-12-06T14:56:07Z"
   95      run_id: 2026-12-06T1406Z-audit
   96      type: update
   97      summary: >
   98        A WhatsApp spokesperson, speaking on background to The Hacker News in its revision of 2026-12-05,
   99        confirmed that DarkSword and Coruna are the major strains the company is concerned about in
  100        communicating its forced iOS update to users, a link that until then rested on the outlet's own
  101        reading.
  102      fields: [body, summary]
  103  migrated_from: null
  104  ---
  105  
  106  Report URI and iVerify describe a campaign they name DeadTag: attackers buy the expired domains behind old analytics and advertising tags that thousands of websites still load, so every page that still carries the tag runs the operator's script without the site owner changing or noticing anything, and the operator sells the visitors those tags bring in ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). Report URI has identified more than 660 re-registered domains still embedded on thousands of sites and cautiously estimates 135 million visits a month ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). The script is about 2 KB, does nothing for search engines, scanners and other bots, asks the operator's server what to do with each visitor and redirects the chosen ones, and Report URI found that the operator stopped answering when it probed from data-centre addresses or returned too often from residential ones; destinations include scam pages, a fake VPN pop-up and, for iPhones, a page that serves two exploit kits ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).
  107  
  108  One chain ends at a fake prediction-market page that picks the kit by the visitor's iOS version, Coruna for iOS 13 to 17.2.1 and a modified "P7" variant of DarkSword for iOS 18.4 to 18.7; both attack the browser itself, so opening the page is enough to compromise a vulnerable device, and the spyware they install steals keychain passwords, crypto-wallet app data and device and account information and reports to one server; Report URI notes that Coruna and DarkSword are separate exploit kits that have been seen in different campaigns, and that here both send their stolen data to the same server, which it reads as one operator running both ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). iVerify reads DeadTag as mostly focused on European domains rather than .com ([iVerify, 2026-10-21](https://www.iverify.com/blog/malvertising-coruna-darksword-iphone-exploits)), and saw the P7 variant reach an employee's device at a customer organisation through a malicious Instagram ad while the employee was scrolling in the app ([iVerify, 2026-10-21](https://www.iverify.com/blog/malvertising-coruna-darksword-iphone-exploits)). The kit operator does not rely on DeadTag alone: Report URI found DarkSword loaders on hundreds of online shops on one e-commerce platform, PrestaShop ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).
  109  
  110  **Exposure:** any public website that still loads a script from a third-party domain whose provider no longer operates it, where the browser fetches nothing useful and the page looks normal, and any iPhone on iOS 13 to 17.2.1 or 18.4 to 18.7 that opens such a page ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).
  111  
  112  **Detection:** inventory the external script references of each public site and flag any whose domain has been re-registered or no longer belongs to its provider; Report URI recommends script monitoring that shows when a new script or domain appears on a page, and a Content Security Policy that controls which domains a site may load code from ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). A security scanner usually sees only an empty response from the malicious script, because the operator answers only selected visitors.
  113  
  114  **Defender takeaway:** remove dead third-party tags from every site you run, enforce a Content Security Policy and keep iPhones on the current iOS, with Lockdown Mode for people who may be targeted; for an iPhone that may have opened an affected page, Report URI advises restarting it, changing the passwords stored in its keychain and moving crypto assets to a new wallet ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).
  115  
  116  ## Update — 2026-12-02T04:51:49Z
  117  
  118  WhatsApp's Help Center says its security teams detected malware being used to infect vulnerable iPhones running older versions of iOS, which can happen simply by visiting an infected website, without downloading an app or clicking anything else, after which attackers can take over any app on the phone ([WhatsApp, 2026-11-30](https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher)). It logs out accounts that show signs of compromise and requires an iOS update before sign-in, shows an in-app warning, and over the coming weeks will require every user on a vulnerable iOS version to update, new registrations included, even where it has seen no sign of an attack; it says this is not a WhatsApp vulnerability and names no iOS version, flaw, exploit kit or number of accounts ([WhatsApp, 2026-11-30](https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher)). The Hacker News, which dates the announcement to Monday 2026-11-30, reads the notice and a similar Telegram warning as likely related to iOS exploit kits such as Coruna and DarkSword; the iOS ranges of those kits are not WhatsApp's definition of a vulnerable version ([The Hacker News, 2026-12-01](https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html)).
  119  
  120  ## Update — 2026-12-06T14:56:07Z
  121  
  122  The Hacker News revised its report on 2026-12-05: on background, a WhatsApp spokesperson told it that the company is still analysing but confirmed that DarkSword and Coruna are the major strains it is concerned about in asking users to update, which moves the link between WhatsApp's warning and the two kits from the outlet's reading to a company statement ([The Hacker News, 2026-12-01](https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -12,2 +12,2 @@ summary: >
  iPhones on older iOS through a website visit and will require users on vulnerable iOS versions to update; it names no kit, [-and-]{+but a WhatsApp spokesperson, speaking on background to+}
  The Hacker [-News reads the notice as-]
[-  likely related to Coruna-]{+News, named DarkSword+} and [-DarkSword.-]{+Coruna as the major strains the company is concerned about.+}
@@ -15 +15 @@ discovered_at: "2026-10-28T03:54:00Z"
updated_at: [-"2026-12-02T04:51:49Z"-]{+"2026-12-06T14:56:07Z"+}
@@ -93,0 +94,9 @@ updates:
  {+- at: "2026-12-06T14:56:07Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      A WhatsApp spokesperson, speaking on background to The Hacker News in its revision of 2026-12-05,+}
{+      confirmed that DarkSword and Coruna are the major strains the company is concerned about in+}
{+      communicating its forced iOS update to users, a link that until then rested on the outlet's own+}
{+      reading.+}
{+    fields: [body, summary]+}
@@ -109 +118,5 @@ One chain ends at a fake prediction-market page that picks the kit by the visito
WhatsApp's Help Center says its security teams detected malware being used to infect vulnerable iPhones running older versions of iOS, which can happen simply by visiting an infected website, without downloading an app or clicking anything else, after which attackers can take over any app on the phone ([WhatsApp, 2026-11-30](https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher)). It logs out accounts that show signs of compromise and requires an iOS update before sign-in, shows an in-app warning, and over the coming weeks will require every user on a vulnerable iOS version to update, new registrations included, even where it has seen no sign of an attack; it says this is not a WhatsApp vulnerability and names no iOS version, flaw, exploit kit or number of accounts ([WhatsApp, 2026-11-30](https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher)). The Hacker News, which dates the announcement to Monday 2026-11-30, reads the notice and a similar Telegram warning as likely related to iOS exploit kits such as Coruna and [-DarkSword, on its own inference;-]{+DarkSword;+} the iOS ranges of those kits are not WhatsApp's definition of a vulnerable version ([The Hacker News, 2026-12-01](https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html)).

{+## Update — 2026-12-06T14:56:07Z+}

{+The Hacker News revised its report on 2026-12-05: on background, a WhatsApp spokesperson told it that the company is still analysing but confirmed that DarkSword and Coruna are the major strains it is concerned about in asking users to update, which moves the link between WhatsApp's warning and the two kits from the outlet's reading to a company statement ([The Hacker News, 2026-12-01](https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html)).+}
