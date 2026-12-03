# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (`news-search` in DE/FR/IT)? What changed in the obligations landscape per the standing policy watch in your brief (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 22 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 24 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 24 h, webfetch, rel A]
url https://www.enisa.europa.eu/news
notes …ecipe available. No in-window item recovered. | 2026-09-30 intel run: `extract` on /news now returns the featured-news block. | 2026-10-02 (2026-10-02T0404Z-intel): the /news listing is undated; per-item dates need `extract` on each article (frontmatter date), one fetch per item. | 2026-10-17 (2026-10-17T0256Z-intel): S2: extract returns the news listing, and extract of each item carries its date.

## heise-sec — heise Security [essential/active, essential, lookback 24 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: quiet, 0 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items heise-sec` lists them) — 6 in-window item(s), all already cited or triaged by an earlier fire

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 24 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: quiet, 0 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items inside-it-ch` lists them) — 7 in-window item(s), all already cited or triaged by an earlier fire

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus
notes …im-fokus|aktuelle-vorfaelle>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished). | 2026-11-25 intel fire (v4.25): bacs.admin.ch "im-fokus" and the card-split recipe (`url --direct` plus tag-stripping; slugs /de/26-<topic>-de and /de/26wNN-de) remain valid; the BACS AI-agent publication of 2026-11-24 came from it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle
notes …re no longer in class="card__title" on the listing; take hrefs and dates from `url --direct`, then `extract` each href for title and body. | 2026-11-15: recipe confirmed: `url --direct https://www.bacs.admin.ch/de/<medienmitteilungen|im-fokus|aktuelle-vorfaelle>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished).

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen
notes …e>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished). | 2026-11-23 run (2026-11-23T0355Z-intel): BACS listing recipe confirmed by S2: `url --direct https://www.bacs.admin.ch/de/<medienmitteilungen|im-fokus|aktuelle-vorfaelle>`, split on the card class, date in meta-info__item; newest Medienmitteilung 2026-11-05.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: partial, 0 unseen in-window item(s), 1 already cited, 19 triaged and dropped by an earlier fire (`--items netzwoche` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:00Z · the feed reaches back only to 2026-12-02T08:00Z: read the listing for what the source published between the lookback start and then
notes …-12 (2026-11-12T0255Z-intel): health_cmd set to the RSS feed (`feed https://www.netzwoche.ch/rss.xml` reads dated items); the homepage probe returned no security vocabulary. | 2026-11-15: `url https://www.netzwoche.ch/tags/cyberangriff` lists the newest Swiss cyber items (/news/<date>/<slug> hrefs) without a feed and `extract <article>` reads the body; WebFetch is no longer needed for the listing.

## nl-times — NL Times [standard/active, new, lookback 24 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items nl-times` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T14:30Z · the feed reaches back only to 2026-12-02T14:30Z: read the listing for what the source published between the lookback start and then
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 1 unseen in-window item(s), 1 already cited, 48 triaged and dropped by an earlier fire (`--items srf-news` lists them)
  - 2026-12-03 Attentäter von Fort Hood – Gericht erlaubt Erschiessung durch US-Militär – jetzt also doch? <https://www.srf.ch/news/international/usa/attentaeter-von-fort-hood-gericht-erlaubt-erschiessung-durch-us-militaer-jetzt-also-doch>
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 2 unseen in-window item(s), 37 triaged and dropped by an earlier fire (`--items tagesschau` lists them)
  - 2026-12-03 Kongress treibt Epstein-Aufarbeitung mit Gesetz voran <https://www.tagesschau.de/ausland/amerika/epstein-akten-gesetz-100.html>
  - 2026-12-03 Israelischer Historiker Moshe Zimmermann ist tot <https://www.tagesschau.de/ausland/asien/moshe-zimmermann-tot-100.html>
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 24 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss · recipe `sitemap https://polizeiticker.ch/news-sitemap.xml`
probe: new, 3 unseen in-window item(s), 32 triaged and dropped by an earlier fire (`--items polizeiticker-ch` lists them)
  - 2026-12-02 Belp BE – Fussgänger bei Kollision mit Auto verletzt <https://polizeiticker.ch/artikel/belp-be-fussgaenger-bei-kollision-mit-auto-verletzt-296665>
  - 2026-12-02 Herisau AR – Frau begeht Trickdiebstahl in Juweliergeschäft <https://polizeiticker.ch/artikel/herisau-ar-frau-begeht-trickdiebstahl-in-juweliergeschaeft-296663>
  - 2026-12-02 Kaltbrunn SG – Autofahrer flüchtet fahrunfähig und verunfallt <https://polizeiticker.ch/artikel/kaltbrunn-sg-autofahrer-fluechtet-fahrunfaehig-und-verunfallt-296661>
notes …nd current is the check). | 2026-12-03 probe and health read the news sitemap (two days, about 50 dated and titled items): the feed holds 20 items, about twelve hours, so every probe came back partial

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `--max-chars 100000 url --direct https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
notes …export sitemap the recipe uses, newest first with lastmod stamps, and content_scope is general-news because most releases are not cyber items. Grep the release slugs for cyber, hacker, daten or angriff before extracting any. | 2026-12-02 2026-12-02 (2026-12-02T2329Z-intel, S2): the export sitemap is 4.8 MB with every row twice; never print it, parse loc and lastmod with python and sort by lastmod.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen
notes …ontributing runs. | 2026-10-22 (main): content_scope: general-news, since the page is a general government press or audit listing whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope). | 2026-11-20 recipe: `extract` on the listing returns a CSS blob; use `url --direct`, regex href="(/medienmitteilungen/[^"]+)", then `extract` per item (S2).

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html
notes …richt.html); items surface via heise-sec or WebSearch. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due) | 2026-12-02 2026-12-02 (2026-12-02T2329Z-intel, S2): the listing still carries no item hrefs; working discovery: WebSearch with allowed_domains bsi.bund.de finds the Presse2026 item, which extract reads cleanly.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, rotation, lookback 24 h, bridge, rel B]
url https://www.cash.ch/news · recipe `url https://www.cash.ch/sitemap-news.xml`
notes …eral news outlet: the news sitemap carries dated titles of which few are security-related, so the health check's relevance test does not apply (`content_scope: general-news`); filter slugs for cyber|hack|datenabfluss|ransomware|erpress as before. | 2026-10-26 (S2): The news sitemap is https://www.cash.ch/sitemap-news.xml (dated items with titles); https://www.cash.ch/sitemaps/news.xml returns 404.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, rotation, lookback 24 h, bridge, rel B]
url https://www.cdt.ch/news/ticino
notes …2026-11-21 added as a candidate: Carried the USI Lugano communique and the 2026-11-20 interview with USI's chief operating officer (8,000+ people warned, data classes); cdt.ch reads cleanly with `extract`. Italian; translate. | 2026-11-22 run 2026-11-22T0355Z-intel: content_scope set to general-news: a regional daily whose listing is legitimately mostly non-security.

## cert-eu-blog — CERT-EU blog (AI agent security experiments) [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://cert.europa.eu/blog
notes …search on a blog outside the security-advisories feed the cert-eu record covers; the 2026-10-30 AI agent harness experiment is an Admiralty A primary. `extract` reads a post directly; the listing page was not verified. Promote to active after 3 contributing runs. | 2026-11-05 (promotion): cited by published entries from 10 distinct runs (digest sources.promotion_due), promoted candidate to active.

## cisa-news — CISA News [standard/active, rotation, lookback 24 h, webfetch, rel A]
url https://www.cisa.gov/news-events/news · feed https://www.cisa.gov/news.xml
probe: failed — feed unreadable: direct=(upstream HTTP 403 (Akamai refuses this container's egress, as on cisa.gov: read the page or feed with WebFetch, the reader outside the container)); jina returned no items
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …reader's fallback and judges it relevant (12:31Z sweep); it reports webfetch-only only while the pool is empty. (2026-09-30T0634Z-audit) | 2026-10-07 (S2): a WebFetch listing gives dated items. | 2026-10-19 intel run S2: `feed https://www.cisa.gov/news.xml` silently falls back to the jina reader and returns undated items; the dated listing reads with WebFetch https://www.cisa.gov/news-events/news.

## dsb-basel-stadt — Kanton Basel-Stadt, Datenschutzbeauftragte (news and binding instructions) [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.bs.ch/datenschutzbeauftragte
notes …sting the bs-ch-medienmitteilungen record sweeps. Low cadence. FETCH: `url --direct https://www.bs.ch/datenschutzbeauftragte`, regex href="(/news/[^"]+)", then `extract` per item. | 2026-11-26 intel run: source_health read the department page as content with no security vocabulary (a data-protection authority); content_scope general-news so the probe judges readability and recency, not vocabulary.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 24 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …d 2026-10-29: 224 items, newest 2026-10-28, none cyber-relevant in the window. Candidate: promote to active after 3 contributing runs. | 2026-11-07 run 2026-11-07T0256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it).
