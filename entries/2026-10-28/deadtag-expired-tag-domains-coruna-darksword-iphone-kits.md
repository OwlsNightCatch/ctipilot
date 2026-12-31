---
schema: 1
kind: threat
title: "DeadTag: re-registered domains of defunct analytics and advertising tags redirect visitors of thousands of sites, among them to a page that serves the Coruna and DarkSword iPhone exploit kits, which compromise a vulnerable device when the page opens"
headline: "DeadTag: expired tag domains send visitors to iPhone exploit kits; opening the page is enough on vulnerable iOS"
summary: >
  Report URI and iVerify report that an operator they call DeadTag buys the expired domains of old analytics and advertising tags that
  thousands of websites still load, so every page that carries the tag runs the operator's script, and sells the visitors on; Report URI
  counts more than 660 re-registered domains. For chosen iPhone visitors one chain ends at a page that serves the Coruna kit to iOS 13 to
  17.2.1 and a modified DarkSword kit to iOS 18.4 to 18.7, both of which attack the browser itself, so that opening the page compromises a
  vulnerable device and steals keychain passwords and crypto-wallet data. WhatsApp separately says its security teams detected malware infecting vulnerable
  iPhones on older iOS through a website visit and will require users on vulnerable iOS versions to update; it names no kit, but a WhatsApp spokesperson, speaking on background to
  The Hacker News, named DarkSword and Coruna as the major strains the company is concerned about.
discovered_at: "2026-10-28T03:54:00Z"
updated_at: "2026-12-31T04:47:44Z"
event_date: "2026-10-22"
run_id: 2026-10-28T0256Z-intel
priority: notable
immediate_action: null
tags: [supply-chain, mobile, cryptocrime]
regions: [global, europe]
sectors: []
entities: ["campaign:deadtag", "tool:coruna", "tool:darksword"]
techniques: [T1584.001, T1189, T1203, T1555.001, T1102.001, T1027.003]
affected_products: ["Apple iOS"]
cves: []
sources:
  - url: "https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/"
    publisher: "Report URI (Scott Helme)"
    date: "2026-10-22"
    role: primary
  - url: "https://www.iverify.com/blog/malvertising-coruna-darksword-iphone-exploits"
    publisher: "iVerify Threat Intelligence Team"
    date: "2026-10-21"
    role: primary
  - url: "https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher"
    publisher: "WhatsApp Help Center (notice headed November 2026; dated 2026-11-30 by The Hacker News)"
    date: "2026-11-30"
    role: corroborating
  - url: "https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html"
    publisher: "The Hacker News"
    date: "2026-12-01"
    role: corroborating
  - url: "https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos"
    publisher: "iVerify"
    date: "2026-12-29"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Attackers are buying up the expired domains behind old analytics and advertising tags that thousands of websites still load, and they're selling the visitors those tags bring in."
    publisher: "Report URI (Scott Helme)"
    source_url: "https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/"
  - quote: "Simply opening the page is enough for your device to be compromised."
    publisher: "Report URI (Scott Helme)"
    source_url: "https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/"
  - quote: "Audit your third-party tags."
    publisher: "Report URI (Scott Helme)"
    source_url: "https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/"
  - quote: "Based on current findings, DeadTag appears to be mostly focused on European domains versus .com"
    publisher: "iVerify Threat Intelligence Team"
    source_url: "https://www.iverify.com/blog/malvertising-coruna-darksword-iphone-exploits"
  - quote: "iVerify caught the P7 variant of DarkSword delivered through a malicious Instagram ad themed around the World Cup."
    publisher: "iVerify Threat Intelligence Team"
    source_url: "https://www.iverify.com/blog/malvertising-coruna-darksword-iphone-exploits"
  - quote: "Our security teams have detected malware being used to infect vulnerable iPhones running older versions of iOS."
    publisher: "WhatsApp Help Center"
    source_url: "https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher"
  - quote: "This can happen simply by visiting an infected website, without downloading an app or clicking anything else."
    publisher: "WhatsApp Help Center"
    source_url: "https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher"
verification: multi-source
sourcing_note: >
  Report URI (web-delivery side) and iVerify (device side) published jointly and each from its own telemetry, so the two are one joint account
  with two vantage points rather than independent confirmation. Report URI's count of domains and its estimate of 135 million visits a month are
  its own and are stated as cautious; neither source attributes DeadTag, and Report URI reads the operator of the exploit kits as at least
  Chinese-speaking from code comments and infrastructure.
confidence: high
references: ["2026-09-30/star-blizzard-redflick-cosmicpulse-single-click-chain", "2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "List every third-party script domain on the public websites your organisation, its agencies and its hosting suppliers run, and remove or re-verify each whose provider has shut down, because DeadTag buys exactly those expired domains."
updates:
  - at: "2026-12-02T04:51:49Z"
    run_id: 2026-12-02T0355Z-intel
    type: update
    summary: >
      WhatsApp's Help Center says its security teams detected malware infecting vulnerable iPhones on
      older iOS through a website visit and that it will require users on vulnerable iOS versions to
      update; it names no kit, and The Hacker News reads the notice as likely related to Coruna and
      DarkSword.
    fields: [evidence, sources, summary]
  - at: "2026-12-06T14:56:07Z"
    run_id: 2026-12-06T1406Z-audit
    type: update
    summary: >
      A WhatsApp spokesperson, speaking on background to The Hacker News in its revision of 2026-12-05,
      confirmed that DarkSword and Coruna are the major strains the company is concerned about in
      communicating its forced iOS update to users, a link that until then rested on the outlet's own
      reading.
    fields: [body, summary]
  - at: "2026-12-31T04:47:44Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    summary: >
      iVerify reports that the DarkSword-derived P7 stealer hides its server list in logo images. The firm
      saw thousands of infected iPhones in late December and names fixed iOS releases and bucket hostnames
      to search DNS and proxy logs for.
    fields: [sources, techniques, body]
migrated_from: null
---

Report URI and iVerify describe a campaign they name DeadTag: attackers buy the expired domains behind old analytics and advertising tags that thousands of websites still load, so every page that still carries the tag runs the operator's script without the site owner changing or noticing anything, and the operator sells the visitors those tags bring in ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). Report URI has identified more than 660 re-registered domains still embedded on thousands of sites and cautiously estimates 135 million visits a month ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). The script is about 2 KB, does nothing for search engines, scanners and other bots, asks the operator's server what to do with each visitor and redirects the chosen ones, and Report URI found that the operator stopped answering when it probed from data-centre addresses or returned too often from residential ones; destinations include scam pages, a fake VPN pop-up and, for iPhones, a page that serves two exploit kits ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).

One chain ends at a fake prediction-market page that picks the kit by the visitor's iOS version, Coruna for iOS 13 to 17.2.1 and a modified "P7" variant of DarkSword for iOS 18.4 to 18.7; both attack the browser itself, so opening the page is enough to compromise a vulnerable device, and the spyware they install steals keychain passwords, crypto-wallet app data and device and account information and reports to one server; Report URI notes that Coruna and DarkSword are separate exploit kits that have been seen in different campaigns, and that here both send their stolen data to the same server, which it reads as one operator running both ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). iVerify reads DeadTag as mostly focused on European domains rather than .com ([iVerify, 2026-10-21](https://www.iverify.com/blog/malvertising-coruna-darksword-iphone-exploits)), and saw the P7 variant reach an employee's device at a customer organisation through a malicious Instagram ad while the employee was scrolling in the app ([iVerify, 2026-10-21](https://www.iverify.com/blog/malvertising-coruna-darksword-iphone-exploits)). The kit operator does not rely on DeadTag alone: Report URI found DarkSword loaders on hundreds of online shops on one e-commerce platform, PrestaShop ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).

**Exposure:** any public website that still loads a script from a third-party domain whose provider no longer operates it, where the browser fetches nothing useful and the page looks normal, and any iPhone on iOS 13 to 17.2.1 or 18.4 to 18.7 that opens such a page ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).

**Detection:** inventory the external script references of each public site and flag any whose domain has been re-registered or no longer belongs to its provider; Report URI recommends script monitoring that shows when a new script or domain appears on a page, and a Content Security Policy that controls which domains a site may load code from ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)). A security scanner usually sees only an empty response from the malicious script, because the operator answers only selected visitors.

**Defender takeaway:** remove dead third-party tags from every site you run, enforce a Content Security Policy and keep iPhones on the current iOS, with Lockdown Mode for people who may be targeted; for an iPhone that may have opened an affected page, Report URI advises restarting it, changing the passwords stored in its keychain and moving crypto assets to a new wallet ([Report URI, 2026-10-22](https://blog.report-uri.com/deadtag-how-forgotten-website-tags-became-a-delivery-network-for-iphone-spyware/)).

## Update — 2026-12-02T04:51:49Z

WhatsApp's Help Center says its security teams detected malware being used to infect vulnerable iPhones running older versions of iOS, which can happen simply by visiting an infected website, without downloading an app or clicking anything else, after which attackers can take over any app on the phone ([WhatsApp, 2026-11-30](https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher)). It logs out accounts that show signs of compromise and requires an iOS update before sign-in, shows an in-app warning, and over the coming weeks will require every user on a vulnerable iOS version to update, new registrations included, even where it has seen no sign of an attack; it says this is not a WhatsApp vulnerability and names no iOS version, flaw, exploit kit or number of accounts ([WhatsApp, 2026-11-30](https://faq.whatsapp.com/239772381906374/?cms_platform=iphone&helpref=platform_switcher)). The Hacker News, which dates the announcement to Monday 2026-11-30, reads the notice and a similar Telegram warning as likely related to iOS exploit kits such as Coruna and DarkSword; the iOS ranges of those kits are not WhatsApp's definition of a vulnerable version ([The Hacker News, 2026-12-01](https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html)).

## Update — 2026-12-06T14:56:07Z

The Hacker News revised its report on 2026-12-05: on background, a WhatsApp spokesperson told it that the company is still analysing but confirmed that DarkSword and Coruna are the major strains it is concerned about in asking users to update, which moves the link between WhatsApp's warning and the two kits from the outlet's reading to a company statement ([The Hacker News, 2026-12-01](https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html)).

## Update — 2026-12-31T04:47:44Z

iVerify reports that the DarkSword-derived P7 stealer now reads its command-and-control list from the pixels of logo images on public cloud storage. The firm saw thousands of infected iPhones in more than 90 countries, France and Germany among those with many, sending data to the kit's customers in late December. One loader covers iOS 18.0 to 18.7 and also names files for iOS 26; the flaws the stealer relies on were fixed by iOS 26.3 and 18.7.7. iVerify recommends iOS 27.3.1, 18.7.13 where iOS 27 cannot run, or 16.7.16 or 15.8.8 on older iPhones, and searching DNS and proxy logs from 19 June 2026 for the bucket hostnames it lists; no match does not clear a phone ([iVerify, 2026-12-29](https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos)).
