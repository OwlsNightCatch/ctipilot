# review entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 7/7, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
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
   15  updated_at: "2026-12-31T04:47:44Z"
   16  event_date: "2026-10-22"
   17  run_id: 2026-10-28T0256Z-intel
   18  priority: notable
   19  immediate_action: null
   20  tags: [supply-chain, mobile, cryptocrime]
   21  regions: [global, europe]
   22  sectors: []
   23  entities: ["campaign:deadtag", "tool:coruna", "tool:darksword"]
   24  techniques: [T1584.001, T1189, T1203, T1555.001, T1102.001, T1027.003]
   25  affected_products: ["Apple iOS"]
   26  cves: []
   27  sources:
        … 4 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 28-43
   44    - url: "https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos"
   45      publisher: "iVerify"
   46      date: "2026-12-29"
   47      role: corroborating
   48  closed_sources: []
   49  evidence:
        … 7 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 50-70
   71  verification: multi-source
   72  sourcing_note: >
   73    Report URI (web-delivery side) and iVerify (device side) published jointly and each from its own telemetry, so the two are one joint account
   74    with two vantage points rather than independent confirmation. Report URI's count of domains and its estimate of 135 million visits a month are
   75    its own and are stated as cautious; neither source attributes DeadTag, and Report URI reads the operator of the exploit kits as at least
   76    Chinese-speaking from code comments and infrastructure.
   77  confidence: high
   78  references: ["2026-09-30/star-blizzard-redflick-cosmicpulse-single-click-chain", "2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage"]
   79  deep_dive: false
   80  deep_dive_category: null
   81  org_triage: null
   82  classification:
   83    reliability: B
   84    credibility: 2
   85  watchlist_hit: false
   86  actions:
   87    - "List every third-party script domain on the public websites your organisation, its agencies and its hosting suppliers run, and remove or re-verify each whose provider has shut down, because DeadTag buys exactly those expired domains."
   88  updates:
   89  … 2026-12-02T04:51:49Z update: WhatsApp's Help Center says its security teams detected malware infecting vulnerable iPhones on older iOS through a website visit and that it will require users on vulnerable iOS versions to update; it names no kit, and The Hacker News reads the notice as likely related to Coruna and DarkSword.
   98  … 2026-12-06T14:56:07Z update: A WhatsApp spokesperson, speaking on background to The Hacker News in its revision of 2026-12-05, confirmed that DarkSword and Coruna are the major strains the company is concerned about in communicating its forced iOS update to users, a link that until then rested on the outlet's own reading.
  107    - at: "2026-12-31T04:47:44Z"
  108      run_id: 2026-12-31T0355Z-intel
  109      type: update
  110      summary: >
  111        iVerify reports that the DarkSword-derived P7 stealer hides its server list in logo images. The firm
  112        saw thousands of infected iPhones in late December and names fixed iOS releases and bucket hostnames
  113        to search DNS and proxy logs for.
  114      fields: [sources, techniques, body]
  115  migrated_from: null
  116  ---
  117  
  118  Report URI and iVerify describe a campaign they name DeadTag: attackers buy the expired domains behind old analytics and advertising tags that thousands of websites still load, so every page that still carries the tag runs the operator's script without the site owner changing or noticing anything, and the operator sells the visitors those tags bring in ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). Report URI has identified more than 660 re-registered domains still embedded on thousands of sites and cautiously estimates 135 million visits a month ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). The script is about 2 KB, does nothing for search engines, scanners and other bots, asks the operator's server what to do with each visitor and redirects the chosen ones, and Report URI found that the operator stopped answering when it probed from data-centre addresses or returned too often from residential ones; destinations include scam pages, a fake VPN pop-up and, for iPhones, a page that serves two exploit kits ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).
  119  
  120  One chain ends at a fake prediction-market page that picks the kit by the visitor's iOS version, Coruna for iOS 13 to 17.2.1 and a modified "P7" variant of DarkSword for iOS 18.4 to 18.7; both attack the browser itself, so opening the page is enough to compromise a vulnerable device, and the spyware they install steals keychain passwords, crypto-wallet app data and device and account information and reports to one server; Report URI notes that Coruna and DarkSword are separate exploit kits that have been seen in different campaigns, and that here both send their stolen data to the same server, which it reads as one operator running both ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). iVerify reads DeadTag as mostly focused on European domains rather than .com ([iVerify, 2026-10-21](https://www.iverify.com/blog/malvertising-coruna-darksword-iphone-exploits)), and saw the P7 variant reach an employee's device at a customer organisation through a malicious Instagram ad while the employee was scrolling in the app ([iVerify, 2026-10-21](https://www.iverify.com/blog/malvertising-coruna-darksword-iphone-exploits)). The kit operator does not rely on DeadTag alone: Report URI found DarkSword loaders on hundreds of online shops on one e-commerce platform, PrestaShop ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).
  121  
  122  **Exposure:** any public website that still loads a script from a third-party domain whose provider no longer operates it, where the browser fetches nothing useful and the page looks normal, and any iPhone on iOS 13 to 17.2.1 or 18.4 to 18.7 that opens such a page ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).
  123  
  124  **Detection:** inventory the external script references of each public site and flag any whose domain has been re-registered or no longer belongs to its provider; Report URI recommends script monitoring that shows when a new script or domain appears on a page, and a Content Security Policy that controls which domains a site may load code from ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). A security scanner usually sees only an empty response from the malicious script, because the operator answers only selected visitors.
  125  
  126  **Defender takeaway:** remove dead third-party tags from every site you run, enforce a Content Security Policy and keep iPhones on the current iOS, with Lockdown Mode for people who may be targeted; for an iPhone that may have opened an affected page, Report URI advises restarting it, changing the passwords stored in its keychain and moving crypto assets to a new wallet ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).
  127  
  128  ## Update — 2026-12-02T04:51:49Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 161 words, lines 128-131
  132  ## Update — 2026-12-06T14:56:07Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 59 words, lines 132-135
  136  ## Update — 2026-12-31T04:47:44Z
  137  
  138  iVerify reports that the DarkSword-derived P7 stealer now reads its command-and-control list from the pixels of logo images on public cloud storage. The firm saw thousands of infected iPhones in more than 90 countries, France and Germany among those with many, sending data to the kit's customers in late December. One loader covers iOS 18.0 to 18.7 and also names files for iOS 26; the flaws the stealer relies on were fixed by iOS 26.3 and 18.7.7. iVerify recommends iOS 27.3.1, 18.7.13 where iOS 27 cannot run, or 16.7.16 or 15.8.8 on older iPhones, and searching DNS and proxy logs from 19 June 2026 for the bucket hostnames it lists; no match does not clear a phone ([iVerify, 2026-12-29](https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -15 +15 @@ discovered_at: "2026-10-28T03:54:00Z"
updated_at: [-"2026-12-06T14:56:07Z"-]{+"2026-12-31T04:47:44Z"+}
@@ -24 +24 @@ entities: ["campaign:deadtag", "tool:coruna", "tool:darksword"]
techniques: [T1584.001, T1189, T1203, [-T1555.001]-]{+T1555.001, T1102.001, T1027.003]+}
@@ -43,0 +44,4 @@ sources:
  {+- url: "https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos"+}
{+    publisher: "iVerify"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -102,0 +107,8 @@ updates:
  {+- at: "2026-12-31T04:47:44Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      iVerify reports that the DarkSword-derived P7 stealer hides its server list in logo images. The firm+}
{+      saw thousands of infected iPhones in late December and names fixed iOS releases and bucket hostnames+}
{+      to search DNS and proxy logs for.+}
{+    fields: [sources, techniques, body]+}
@@ -122,0 +135,4 @@ The Hacker News revised its report on 2026-12-05: on background, a WhatsApp spok

{+## Update — 2026-12-31T04:47:44Z+}

{+iVerify reports that the DarkSword-derived P7 stealer now reads its command-and-control list … (119 words, whole in the current state above) … hostnames it lists; no match does not clear a phone ([iVerify, 2026-12-29](https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos)).+}
