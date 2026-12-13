# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 39 records (window 170 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 170 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items cert-at` lists them)
  - 2026-12-10 Weitere kritische Sicherheitslücke in Microsoft Internet Information Services (IIS) - aktiv ausgenutzt - Updates verfügbar <https://www.cert.at/de/warnungen/2026/12/weitere-kritische-sicherheitslucke-in-microsoft-internet-information-services-iis-aktiv-ausgenutzt-updates-verfugbar>
notes …ww.cert.at/cert-at.de.blog.rss_2.0.xml. Sweep `warnings` AND `current` each run; drill with `extract <item link>`. Warnings cadence 2-6 weeks so quiet periods are partly real. (2026-09-29T2134Z-audit)

## enisa — ENISA [essential/active, essential, lookback 170 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items enisa` lists them) — 1 in-window item(s), all already cited or triaged by an earlier fire (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 170 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 3 unseen in-window item(s), 17 triaged and dropped by an earlier fire (`--items heise-sec` lists them) · the feed reaches back only to 2026-12-09T11:03Z: read the listing for what the source published between the lookback start and then
  - 2026-12-13 Cyberangriff auf britische Atomenergiebehörde UKAEA <https://www.heise.de/news/Cyberangriff-auf-britische-Atomenergiebehoerde-UKAEA-11558733.html>
  - 2026-12-09 Linux-Lücke lässt lokale Apps fremde TCP-Ports kapern <https://www.heise.de/news/Linux-Luecke-laesst-lokale-Apps-fremde-TCP-Ports-kapern-11554777.html>
  - 2026-12-09 Anonymisierendes Linux: Tails 7.19 warnt vor vollem persistentem Speicher <https://www.heise.de/news/Anonymisierendes-Linux-Tails-7-19-warnt-vor-vollem-persistentem-Speicher-11554451.html>
notes …le 11469864, served via trafilatura-direct). The older 'only jina drill works' note is superseded; the reader is no longer needed for heise bodies. (2026-09-29 operator-directed setup review) | 2026-10-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 170 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: partial, 0 unseen in-window item(s), 2 already cited, 18 triaged and dropped by an earlier fire (`--items inside-it-ch` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-09T11:16Z · the feed reaches back only to 2026-12-09T11:16Z: read the listing for what the source published between the lookback start and then
notes …N at props.pageProps.post.post.managed.published.elements[0].data.rawState.blocks[*].text. | 2026-11-06 (S2): `extract` of an article returns only the paywall teaser; the full body is in the page's __NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 170 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 170 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 170 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 170 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 14 unseen in-window item(s), 35 triaged and dropped by an earlier fire (`--items csirt-acn-it` lists them) · the 6 with a security word in the title lead, newest first within each group
  - 2026-12-08 NemesIIS: Rilevato sfruttamento della vulnerabilità in Microsoft .NET Framework <https://www.acn.gov.it/portale/w/nemesiis-rilevato-sfruttamento-della-vulnerabilita-in-microsoft-.net-framework> [covered? microsoft net framework → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-07 Risolta vulnerabilità in Mattermost <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-mattermost-2>
  - 2026-12-07 Rilevata vulnerabilità in TeamViewer <https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-teamviewer> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution]
  - 2026-12-07 FreeRDP: disponibili PoC per lo sfruttamento delle CVE-2026-145059 e CVE-2026-145068 <https://www.acn.gov.it/portale/w/freerdp-disponibili-poc-per-lo-sfruttamento-delle-cve-2026-145059-e-cve-2026-145068>
  - 2026-12-07 Microsoft: rilevato sfruttamento in rete della CVE-2026-145693 <https://www.acn.gov.it/portale/w/microsoft-rilevato-sfruttamento-in-rete-della-cve-2026-145693> [covered? CVE-2026-145693 → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-07 Risolte vulnerabilità nei chipset MediaTek <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-nei-chipset-mediatek-3>
  - 2026-12-10 Aggiornamenti di sicurezza per dispositivi Google Pixel <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-per-dispositivi-google-pixel-9>
  - 2026-12-09 Adobe: aggiornamenti di sicurezza <https://www.acn.gov.it/portale/w/adobe-aggiornamenti-di-sicurezza-30>
  - 2026-12-09 Ivanti December Security Update <https://www.acn.gov.it/portale/w/ivanti-december-security-update-1>
  - 2026-12-09 Kubernetes: aggiornamenti di sicurezza <https://www.acn.gov.it/portale/w/kubernetes-aggiornamenti-di-sicurezza>
  - 2026-12-09 Aggiornamenti Mensili Microsoft <https://www.acn.gov.it/portale/w/aggiornamenti-mensili-microsoft-27>
  - 2026-12-09 Aggiornamenti di sicurezza Android <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-android-17>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items csirt-acn-it`
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 170 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 2 unseen in-window item(s), 24 triaged and dropped by an earlier fire (`--items dcod-ch` lists them)
  - 2026-12-13 Kodak relance le microfilm pour sauvegarder les données <https://dcod.ch/2026/12/13/kodak-relance-microfilm-sauvegarde-donnees/>
  - 2026-12-13 Expresso du 13 décembre : Ledger signale une faille de signature <https://dcod.ch/2026/12/13/expresso-13-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 170 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 1 unseen in-window item(s), 8 triaged and dropped by an earlier fire (`--items ncsc-ie` lists them)
  - 2026-12-09 Critical Vulnerability Microsoft .NET (CVE-2026-142748-Updated) <https://www.ncsc.gov.ie/pdfs/2612100340_CVE-2026-142748.pdf> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 170 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 2 unseen in-window item(s), 18 triaged and dropped by an earlier fire (`--items netzwoche` lists them) · the feed reaches back only to 2026-12-10T10:34Z: read the listing for what the source published between the lookback start and then
  - 2026-12-13 Was Batterien von Computerchips lernen können <https://www.netzwoche.ch/news/2026-12-13/was-batterien-von-computerchips-lernen-koennen>
  - 2026-12-13 Quantencomputer rechnen genauer - ohne zusätzliche Rechenschritte <https://www.netzwoche.ch/news/2026-12-13/quantencomputer-rechnen-genauer-ohne-zusaetzliche-rechenschritte>
notes …> hrefs) without a feed and `extract <article>` reads the body; WebFetch is no longer needed for the listing. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 170 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-13T08:15Z: read the listing for what the source published between the lookback start and then
  - 2026-12-13 Dutch police find no signs of sabotage on German rail link <https://nltimes.nl/2026/12/13/dutch-police-find-signs-sabotage-german-rail-link>
  - 2026-12-13 Video: Woman injured in an apartment fire in Dutch village of Gytsjerk <https://nltimes.nl/2026/12/13/video-woman-injured-apartment-fire-dutch-village-gytsjerk>
  - 2026-12-13 Municipalities expect disturbances similar to previous years despite fireworks ban <https://nltimes.nl/2026/12/13/municipalities-expect-disturbances-similar-previous-years-despite-fireworks-ban>
  - 2026-12-13 One in five Dutch municipalities relaxes parking rules to make room for affordable homes <https://nltimes.nl/2026/12/13/one-five-dutch-municipalities-relaxes-parking-rules-make-room-affordable-homes>
  - 2026-12-13 'Unknown perpetrators' suspected of sabotage on newly opened Netherlands-Germany railway <https://nltimes.nl/2026/12/13/unknown-perpetrators-suspected-sabotage-newly-opened-netherlands-germany-railway>
  - 2026-12-13 More than 11,000 Dutch smart homes vulnerable to hacking because of security flaw <https://nltimes.nl/2026/12/13/11000-dutch-smart-homes-vulnerable-hacking-security-flaw>
  - 2026-12-13 NS starts new timetable Sunday with direct Groningen-Rotterdam, Amsterdam peak services <https://nltimes.nl/2026/12/13/ns-starts-new-timetable-sunday-direct-groningen-rotterdam-amsterdam-peak-services>
  - 2026-12-13 Video: Three injured in overnight house fire in Houten <https://nltimes.nl/2026/12/13/video-three-injured-overnight-house-fire-houten>
  - 2026-12-13 Seven of 13 trains cancelled as suspected sabotage disrupts new Netherlands-Germany line <https://nltimes.nl/2026/12/13/seven-13-trains-cancelled-suspected-sabotage-disrupts-new-netherlands-germany-line>
  - 2026-12-13 Amsterdam to introduce year-round homeless shelters with €8 million investment <https://nltimes.nl/2026/12/13/amsterdam-introduce-year-round-homeless-shelters-eur8-million-investment>
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 170 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 2 unseen in-window item(s), 18 triaged and dropped by an earlier fire (`--items swisscybersecurity-net` lists them) · the feed reaches back only to 2026-12-08T11:50Z: read the listing for what the source published between the lookback start and then
  - 2026-12-13 Wie KI die Spielregeln des digitalen Vertrauens verändert <https://www.swisscybersecurity.net/news/2026-12-13/wie-ki-die-spielregeln-des-digitalen-vertrauens-veraendert>
  - 2026-12-08 Trauer um Claude <https://www.swisscybersecurity.net/netzwitzig/2026-12-08/trauer-um-claude>
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zataz — ZATAZ.COM [standard/active, new, lookback 170 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 3 unseen in-window item(s), 18 triaged and dropped by an earlier fire (`--items zataz` lists them)
  - 2026-12-13 Nouvelle cyber attaque au Ministére des Finances, l’IA accélère les intrusions <https://www.zataz.com/nouvelle-cyber-attaque-au-finistere-des-finances-lia-accelere-les-intrusions/>
  - 2026-12-07 Football : une nouvelle fausse billetterie imite la FFF <https://www.zataz.com/football-une-nouvelle-fausse-billetterie-imite-la-fff/>
  - 2026-12-07 GTA 6 sur PC, des domaines suspects imitent Rockstar <https://www.zataz.com/gta-6-sur-pc-des-domaines-suspects-imitent-rockstar/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## cert-lv — CERT.LV (Latvia national CERT) [standard/active, new, lookback 170 h, bridge, rel A]
url https://cert.lv/lv/zinas · feed https://cert.lv/lv/feed/atom/zinas
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items cert-lv` lists them)
  - 2026-12-09 Latvija un Kanāda stiprina sadarbību kiberdrošībā: CERT.LV dalās pieredzē starptautiskā forumā Otavā <https://cert.lv/lv/2026/12/latvija-un-kanada-stiprina-sadarbibu-kiberdrosiba-cert-lv-dalas-pieredze-starptautiska-foruma-otava>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-11-17). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## golem-security — Golem.de Security [standard/candidate, new, lookback 170 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 10 unseen in-window item(s), 27 triaged and dropped by an earlier fire (`--items golem-security` lists them)
  - 2026-12-13 Zahlungsdienstleister gehackt: Ryanair-Datenpanne betrifft 500.000 Kunden <https://www.golem.de/news/zahlungsdienstleister-gehackt-ryanair-datenpanne-betrifft-500-000-kunden-2612-216320.html>
  - 2026-12-13 Hacking: Spieleklassiker lenken KI-Modelle von Angriffen ab <https://www.golem.de/news/hacking-spieleklassiker-lenken-ki-modelle-von-angriffen-ab-2612-216322.html>
  - 2026-12-08 Klage in den USA: Delta soll individuelle Flugpreise per KI berechnen <https://www.golem.de/news/klage-in-den-usa-delta-soll-individuelle-flugpreise-per-ki-berechnen-2612-216114.html>
  - 2026-12-08 Keine Anmeldung nötig: Kritische Teamviewer-Lücke ermöglicht Schadcodeausführung <https://www.golem.de/news/keine-anmeldung-noetig-kritische-teamviewer-luecke-ermoeglicht-schadcodeausfuehrung-2612-216111.html> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution]
  - 2026-12-08 Anzeige: KI-Souveränität bei Modellwahl und Betrieb <https://www.golem.de/news/anzeige-ki-souveraenitaet-bei-modellwahl-und-betrieb-2612-216105.html>
  - 2026-12-07 Kinderschutz-Vergleich: Trump-Regierung will Triumphbogen mit Tiktok-Geld bezahlen <https://www.golem.de/news/kinderschutz-vergleich-trump-regierung-will-triumphbogen-mit-tiktok-geld-bezahlen-2612-216099.html>
  - 2026-12-07 Künstliche Intelligenz: Metas KI-Assistent Muse in Deutschland gestartet <https://www.golem.de/news/kuenstliche-intelligenz-metas-ki-assistent-muse-in-deutschland-gestartet-2612-216095.html>
  - 2026-12-07 US-Geheimdienst: NSA will KI-gestützte Kryptografieforschung einschränken <https://www.golem.de/news/us-geheimdienst-nsa-will-ki-gestuetzte-kryptografieforschung-einschraenken-2612-216077.html>
  - 2026-12-07 Microsoft warnt: Kritische Exchange-Lücke wird aktiv ausgenutzt <https://www.golem.de/news/microsoft-warnt-kritische-exchange-luecke-wird-aktiv-ausgenutzt-2612-216076.html>
  - 2026-12-07 Anzeige: eufy SoloCam S340 Solar-Außenkamera ohne Abo für unter 110 Euro bei Amazon <https://www.golem.de/news/anzeige-eufy-solocam-s340-solar-aussenkamera-ohne-abo-fuer-unter-110-euro-bei-amazon-2612-216071.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 170 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: partial, 0 unseen in-window item(s), 1 already cited, 19 triaged and dropped by an earlier fire (`--items ictjournal-ch` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-08T13:44Z · the feed reaches back only to 2026-12-08T13:44Z: read the listing for what the source published between the lookback start and then
notes …public-sector incidents surface here first. RECIPE: `feed https://www.ictjournal.ch/rss.xml 20` (direct, newest 2026-09-29 at probe) then `extract <link>`; general IT news, so filter to security items. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 170 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 2 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items nzz-technologie` lists them)
  - 2026-12-13 INTERVIEW - Kim Stanley Robinson über künstliche Intelligenz: «Die Welt ist einem Hype verfallen» <https://www.nzz.ch/feuilleton/kim-stanley-robinson-ueber-kuenstliche-intelligenz-die-welt-ist-einem-hype-verfallen-ld.10041678>
  - 2026-12-13 Noch vor wenigen Jahren klangen Computerstimmen künstlich. Wie wurden sie so gut? <https://www.nzz.ch/technologie/noch-vor-wenigen-jahren-klangen-computerstimmen-kuenstlich-wie-wurden-sie-so-gut-ld.10013396>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 170 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 26 unseen in-window item(s), 34 triaged and dropped by an earlier fire (`--items news-admin-ch` lists them)
  - 2026-12-11 Kommission zur Verhütung von Folter: Wiederwahl von vier Mitgliedern <https://www.admin.ch/de/newnsb/8mqVw1gwPb14>
  - 2026-12-11 Information der Bevölkerung in Schutzräumen: Weiterbetrieb des Notfallradios über UKW (FM) <https://www.admin.ch/de/newnsb/d0Q6esnrdjNC>
  - 2026-12-11 Bundesrat passt Sachplan Militär an <https://www.admin.ch/de/newnsb/3xOLtjWtUOB0>
  - 2026-12-11 Bundesrat startet Vernehmlassung zu sieben Strassenverkehrsverordnungen <https://www.admin.ch/de/newnsb/GqjqWFfGEEYY>
  - 2026-12-11 Zugang zu weltraumbezogenen Leistungen: Verfassungs- und Gesetzesgrundlage für Beyond Gravity in der Vernehmlassung <https://www.admin.ch/de/newnsb/WUwTluLztvGM>
  - 2026-12-11 Umwelt Schweiz 2026: Fortschritte, aber auch grosse Herausforderungen <https://www.admin.ch/de/newnsb/loIFfh24hYZf>
  - 2026-12-11 Bundesrat will Unternehmen bei Bauvorhaben entlasten <https://www.admin.ch/de/newnsb/UTgqIm0L6TzE>
  - 2026-12-11 Bundesrat eröffnet die Vernehmlassung zum Vertrag über das Designrecht <https://www.admin.ch/de/newnsb/JkuS4NMRCCdJ>
  - 2026-12-11 Bundesrat vereinfacht Meldeverfahren für Dienstleistungserbringende aus der EU <https://www.admin.ch/de/newnsb/SmH8gi3ESM3x>
  - 2026-12-11 Bundesrat verabschiedet Botschaft zu Änderungen des Mehrwertsteuergesetzes <https://www.admin.ch/de/newnsb/7cFS4ATsyqvP>
  - 2026-12-11 Bundesrat will Publikationsrecht modernisieren <https://www.admin.ch/de/newnsb/hS8Xs0PZRZFd>
  - 2026-12-11 Solidaritätsbeitrag für Opfer von fürsorgerischen Zwangsmassnahmen: Akten werden länger aufbewahrt <https://www.admin.ch/de/newnsb/IWd58pTMAyp1>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items news-admin-ch`
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 170 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 19 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items rts-info-regions-rss` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-13 Le nouveau tram lausannois vit dimanche son premier jour d'exploitation <https://www.rts.ch/info/regions/vaud/2026/article/lausanne-le-nouveau-tram-lausannois-mis-en-exploitation-29446508.html?rts_source=rss_t>
  - 2026-12-13 La gauche demande un encadrement strict de la construction des centres de données dans le Jura <https://www.rts.ch/info/regions/jura/2026/article/data-centers-dans-le-jura-la-gauche-exige-un-cadre-strict-29446630.html?rts_source=rss_t>
  - 2026-12-13 Un calendrier pour ne pas passer les Fêtes seul à Genève <https://www.rts.ch/info/regions/geneve/2026/article/geneve-un-calendrier-pour-ne-pas-passer-les-fetes-seul-29446710.html?rts_source=rss_t>
  - 2026-12-13 Légende du chant lyrique, la mezzo-soprano Anne Sofie von Otter chante Noël à Guin (FR) <https://www.rts.ch/info/culture/musiques/2026/article/anne-sofie-von-otter-chante-noel-en-recital-a-guin-fr-29437755.html?rts_source=rss_t>
  - … 15 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 170 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 13 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items swissinfo-ger` lists them) · the feed reaches back only to 2026-12-07T10:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-09 Mit Marco Chiesa zieht das charmante Gesicht der SVP in den Bundesrat ein <https://www.swissinfo.ch/ger/schweizer-politik/mit-marco-chiesa-zieht-das-charmante-gesicht-der-svp-in-den-bundesrat-ein/92514098?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-09 "Marco Chiesa ist der lachende Dritte" <https://www.swissinfo.ch/ger/schweizer-politik/marco-chiesa-ist-der-lachende-dritte/92512002?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-09 Ist Tränengas schädlich für die gynäkologische Gesundheit von Frauen? <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/ist-tr%c3%a4nengas-sch%c3%a4dlich-f%c3%bcr-die-gyn%c3%a4kologische-gesundheit-von-frauen/92504763?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items swissinfo-ger`
notes …ts Keystone-SDA headlines with hrefs and `extract` reads each article. | 2026-11-12 (S2): neither listing carries dates; the dated cash.ch news sitemap (https://www.cash.ch/sitemap-news.xml) is the working route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 170 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 81 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items cash-ch-awp` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-13 Cybervorfall bei britischer Atombehörde "unter Kontrolle" <https://www.cash.ch/news/cybervorfall-bei-britischer-atombehorde-unter-kontrolle-992551>
  - 2026-12-13 Serbien trauert um 13 Tote nach Explosion in Rüstungsfabrik <https://www.cash.ch/news/serbien-trauert-um-13-tote-nach-explosion-in-rustungsfabrik-992564>
  - 2026-12-13 Susanne Wille und die SRG: Mit digitalem Wachstum in die Zukunft <https://www.cash.ch/news/susanne-wille-und-die-srg-mit-digitalem-wachstum-in-die-zukunft-992553>
  - 2026-12-13 Letzte Wahl der Midterms: Republikaner siegen in Louisiana <https://www.cash.ch/news/letzte-wahl-der-midterms-republikaner-siegen-in-louisiana-992552>
  - … 77 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Seit Jahren gibt es Debatten um ein Feuerwerksverbot - und mittlerweile auch deutliche Mehrheiten dafür. Warum es trotzdem noch nicht Realität ist und wie es Realität werden könnte. <https://www.rbb24.de/politik/beitrag/2026/12/berlin-brandenburg-boellerverbot-feuerwerk-silvester-faq.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 170 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 43 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items vrt-nws` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-13 Politie in Duitsland onderzoekt mogelijke sabotage op nieuwe spoorlijn naar Nederland <https://vrtnws.be/p.qENkbkBol>
  - 2026-12-13 Israël gaat diplomatieke aanwezigheid in Ierland en Spanje herstellen: "Einde van boycotbeleid" <https://vrtnws.be/p.DYMZjMAxX>
  - 2026-12-13 Vijf leerlingen uit Voeren zingen mee in het koor van André Rieu in Maastricht <https://vrtnws.be/p.LNWodxvmM>
  - 2026-12-13 Lange heg aan rand van Meerdaalwoud in Bierbeek moet akkervogels helpen overleven <https://vrtnws.be/p.WkjJ3QM31>
  - … 39 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 170 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 7 unseen in-window item(s), 1 already cited, 27 triaged and dropped by an earlier fire (`--items watson-ch-digital` lists them)
  - 2026-12-13 Cybervorfall bei britischer Atombehörde «unter Kontrolle» <https://www.watson.ch/digital/international/254917279-cybervorfall-bei-britischer-atombehoerde-unter-kontrolle>
  - 2026-12-13 Diese «GTA VI»-Qualität wird noch zu reden geben (Achtung Spoiler zum 1. Akt) <https://www.watson.ch/digital/games/274127405-gta-vi-diese-szene-wird-in-die-geschichte-eingehen>
  - 2026-12-13 Basler Forschende entwickeln ressourcensparende KI <https://www.watson.ch/schweiz/digital/190446301-forschende-der-universitaet-basel-entwickeln-ressourcensparende-ki-basil>
  - 2026-12-07 «GTA» schon durch? Dann spiel «Rayman Legends Retold»! <https://www.watson.ch/digital/reviews/846670882-game-test-darum-ist-rayman-legends-retold-besser-als-das-original>
  - 2026-12-07 Reisen buchen, Mails schreiben – Metas KI «Muse» startet <https://www.watson.ch/digital/datenschutz/223230983-meta-bringt-persoenlichen-ki-assistenten-muse-in-die-schweiz>
  - 2026-12-07 Wie Bitcoin, Ethereum und Co. die KI-Bedrohung meistern wollen <https://www.watson.ch/wirtschaft/digital/817190290-entwickler-von-bitcoin-und-co-reagieren-auf-ki-sicherheitswarnungen>
  - 2026-12-07 Musk gibt Chip-Defekt bei vier Millionen Teslas zu – und hat den Schuldigen gefunden <https://www.watson.ch/digital/auto/500895652-debakel-fuer-tesla-musk-gibt-chip-defekt-bei-vier-millionen-teslas-zu>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 170 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 11 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items onlinereports-ch` lists them)
  - 2026-12-13 Verkehrskontrolle im Baselbiet: 30 Lenker verzeigt <https://onlinereports.ch/a/verkehrskontrolle-im-baselbiet-30-lenker-verzeigt>
  - 2026-12-13 27-Jähriger in Basel mit Stichwaffe angegriffen und beraubt <https://onlinereports.ch/a/27-jaehriger-in-basel-mit-stichwaffe-angegriffen-und-beraubt>
  - 2026-12-08 Schwer verletzte Frau im Keller: Tat geschah wohl erst am Sonntag <https://onlinereports.ch/a/schwer-verletzte-frau-im-keller-tat-geschah-wohl-erst-am-sonntag>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items onlinereports-ch`
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  La domenica del Corriere La battaglia di fine anno <https://www.cdt.ch/news/ticino/la-battaglia-di-fine-anno-446811>
  -  Gambarogno «I battelli devono tornare in servizio al più presto, vogliamo una risposta dalle autorità cantonali» <https://www.cdt.ch/news/ticino/i-battelli-devono-tornare-in-servizio-al-piu-presto-vogliamo-una-risposta-dalle-autorita-cantonali-447087>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 170 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 170 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mVChZt: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …ead directly from the container (feed 3 items dated 2026-11-18/19, extract trafilatura-direct on the newest article). The 2026-12-03 HTTP 400 was transient. | 2026-12-05 (2026-12-05T0355Z-intel) sweep and re-probe: the tunnel to verfassungsschutz.de closed mid-exchange 8 times; the intermittent in-container TLS drop recorded since 2026-10-31, a transport block that never demotes; no recipe change.

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, rotation, lookback 170 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html · feed https://www.bsi.bund.de/SiteGlobals/Functions/RSSFeed/RSSNewsfeed/RSSNewsfeed_Presse_Veranstaltungen.xml
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mVChZ)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes ….promotion_due) | 2026-12-02 2026-12-02 (2026-12-02T2329Z-intel, S2): the listing still carries no item hrefs; working discovery: WebSearch with allowed_domains bsi.bund.de finds the Presse2026 item, which extract reads cleanly. | 2026-12-03 (platform review): the BSI press and events feed carries every press release with its date, so the probe reads it. Most releases are consumer awareness items.

## cyberattaque-org — Cyberattaque.org [standard/active, rotation, lookback 170 h, webfetch, rel C, health webfetch-only: read it with `WebFetch`]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: failed — feed unreadable: direct=(Connection reset by peer), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …tion (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-11 2026-12-11 (2026-12-11T0355Z-intel): the feed and every article page reset the connection on url --direct and fail on extract; WebFetch with the outbound-links template reads the feed and article pages, so fetch_method is webfetch.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 170 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 170 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## lab52 — Lab52 (S2 Grupo) [standard/active, rotation, lookback 170 h, rss, rel B]
url https://lab52.io/blog/ · feed https://lab52.io/blog/feed/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mVChZt: balance exhausted (HTTP 402); anonymous free tier: HTTP 422 — generate a n)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …og is still down, and until then a Lab52 report reaches the fires through the outlets that relay it (WebSearch site:lab52.io). | 2026-12-12 2026-12-12 intel run: readable again through the jina reader (feed returns items, newest 2026-10-05, 68 days old, so the blog is quiet, not down); direct and WebFetch transport still fail. Kept active, quiet count 13: demote at the next audit if still no post.

## latele-ch — La Télé (latele.ch) [standard/candidate, rotation, lookback 170 h, bridge, rel C]
url https://latele.ch/articles
notes …Added 2026-12-12T0356Z-intel: carries Keystone-ATS dispatches and the canton of Neuchâtel's own statements (Neuchâtel shutdown 2026-12-09 and follow-ups); article pages read with extract, some headline URLs do not resolve through news-resolve. | 2026-12-13 general-news regional press: the listing has no security vocabulary by design, scope set to general-news (2026-12-13 health sweep)

## lupa-cz — Lupa.cz (Czech IT and security trade press) [standard/candidate, rotation, lookback 170 h, bridge, rel C]
url https://www.lupa.cz/aktuality/ · recipe `extract https://www.lupa.cz/aktuality/`
notes …ntry, since the DIA notice it replaced returns 404. Peer-government incident coverage for central Europe, Czech-language article pages read with extract. | 2026-12-13 general-news Czech IT trade press: the content check finds no security vocabulary on the listing, so the scope is general-news (2026-12-13 health sweep) | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 170 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.
