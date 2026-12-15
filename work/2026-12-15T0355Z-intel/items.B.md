# S2#1
title: 'Czech Interior Ministry: deputy minister says the attack came through an internet-connected application
  of a trade union outside the ministry; internal network destroyed, rebuild may take weeks'
sources:
- url: https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/
  publisher: Deník.cz (ČTK wire)
  date: '2026-12-14'
  role: primary
- url: https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek
  publisher: forum24.cz (same ČTK wire, not independent)
  date: '2026-12-14'
  role: corroborating
- url: https://www.isvs.cz/co-se-z-utoku-na-vnitro-naucit/
  publisher: ISVS.CZ (Czech e-government trade press, commentary)
  date: '2026-12-15'
  role: corroborating
discovery_trace: 'first seen at: spawn brief re-check (Czech Interior Ministry recovery status) → news-search ''ministerstvo
  vnitra kyberútok'' --country CZ --langs cs --days 4 --resolve (lines of 2026-12-14 19:03Z Deník.cz and 18:42Z
  forum 24) → primary: ČTK wire as printed by Deník.cz, URL https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/
  ; commentary: ISVS.CZ, URL https://www.isvs.cz/co-se-z-utoku-na-vnitro-naucit/ (found through the same news-search)'
summary: 'Reopens the borderline drop of 2026-12-14 on its own condition (a named vector). Czech wire agency ČTK
  reports that Deputy Interior Minister Lukáš Klučka told journalists on Monday evening 2026-12-14, after an extraordinary
  session of the crisis staff, that the attack on the ministry''s systems came through an application of a trade
  union that operates outside the ministry, and that this application was connected to the external internet. According
  to Klučka the address of the account from which the attack was activated dates from 2014 and was last active in
  August 2025. The ministry''s own update of 2026-12-12 (carried by the store entry) said only that two vector hypotheses
  were being worked and that a link to the Microsoft flaws of that week was far from confirmed, so the entry''s
  current exposure text (the only reported vector being an unconfirmed Deník N claim of a Microsoft flaw) is now
  outdated.

  ČTK also reports, as statements of the minister and deputy minister: the weekend attack paralysed the Citizen
  Portal and "destroyed" the ministry''s internal network, the minister repeated that remediation and the build-out
  of a new internal network may take weeks, internet connections and the case-file (spisová služba) system remain
  down, the minister cannot yet confirm whether the attack came from the direction of China or Russia, and there
  are "indications" of a relation between this attack and the one discovered last year (started October 2023, ran
  unnoticed until February 2025, confirmed in June 2025; the ministry holds records for only three months). The
  State Security Council (Bezpečnostní rada státu) was to take up the situation on the morning of 2026-12-15. Prime
  Minister Babiš and former minister Rakušan dispute who knew what about the earlier incident; that dispute is political
  and not a technical finding.

  ISVS.CZ, a trade outlet, restates the same points as lessons for authorities and adds its own reading (not an
  official statement): the application belonged to an entity outside the department yet sat on the public internet,
  and after the 2023 to 2025 incident the ministry kept using the compromised infrastructure after removing the
  compromised administrator accounts and resetting administrator passwords, and is now building an entirely new
  network. The sources do not say whether the application was exploited through a software flaw or reached with
  valid credentials or a dormant account; the entry point class is therefore stated as an exposed third-party application,
  and the NemesIIS link remains unconfirmed.

  '
claims:
- text: 'ČTK: Klučka says the attack came through a trade-union application operating outside the ministry'
  kind: claim
  owner: Deputy Minister Lukáš Klučka, via ČTK
  source_url: https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek
  passage: Kybernetický útok z minulých dnů na systémy ministerstva vnitra přišel přes aplikaci odborového svazu,
    který působí mimo resort.
- text: The union application was connected to the external internet; the activating account's address dates from
    2014, last active August 2025
  kind: claim
  owner: Deputy Minister Lukáš Klučka, via ČTK
  source_url: https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek
  passage: Aplikace odborového svazu podle něj byla připojena k vnějšímu internetu.
- text: Account address dates from 2014 and was last active in August 2025
  kind: claim
  owner: Deputy Minister Lukáš Klučka, via ČTK
  source_url: https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek
  passage: Adresa účtu, ze kterého byl útok aktivován, pochází z roku 2014 a naposled byla aktivní v srpnu 2025.
- text: 'ČTK: the attack paralysed the Citizen Portal and destroyed the ministry''s internal network'
  kind: claim
  owner: ČTK
  source_url: https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/
  passage: Kyberútok ochromil o víkendu například Portál občana a zlikvidoval vnitřní síť resortu.
- text: 'Minister: remediation and building a new internal network may take weeks; internet connectivity and the
    case-file system remain down'
  kind: claim
  owner: Interior Minister Lubomír Metnar, via ČTK
  source_url: https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/
  passage: Ministr večer zopakoval, že náprava a výstavba nové vnitřní sítě ministerstva mohou trvat týdny.
- text: Internet connectivity and the case-file system remain non-functional
  kind: claim
  owner: ČTK
  source_url: https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/
  passage: Nadále nefunkční jsou připojení na internet, systém spisové služby a další.
- text: Minister cannot yet confirm whether the attack came from the direction of China or Russia
  kind: claim
  owner: Interior Minister Lubomír Metnar, via ČTK
  source_url: https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/
  passage: Podle ministra Lubomíra Metnara (za ANO) nelze zatím potvrdit, zda útok přišel ze směru například Číny
    či Ruska.
- text: 'Klučka: indications of a relation between this attack and the one revealed last year'
  kind: claim
  owner: Deputy Minister Lukáš Klučka, via ČTK
  source_url: https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/
  passage: existují indicie o vztahu aktuálního útoku k tomu loni odhalenému
- text: The ministry holds records of the earlier incident for only three months
  kind: claim
  owner: ČTK
  source_url: https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/
  passage: Ministerstvo o něm má záznamy pouze za tři měsíce.
- text: State Security Council to take up the situation on Tuesday morning 2026-12-15
  kind: fact
  owner: ČTK
  source_url: https://www.denik.cz/cesko/kyberutok-na-ministerstvo-vnitra-lukas-klucka-odborovy-svaz/
  passage: V úterý ráno se situací bude zabývat Bezpečnostní rada státu.
- text: 'ISVS.CZ: the application belonged to an entity outside the department yet was connected to the public internet'
  kind: assessment
  owner: ISVS.CZ editorial
  source_url: https://www.isvs.cz/co-se-z-utoku-na-vnitro-naucit/
  passage: Aplikace, přes kterou útok přišel, patřila subjektu mimo resort, a přesto byla připojená do veřejného
    internetu.
- text: 'ISVS.CZ: after the 2023 to 2025 incident the ministry kept using the compromised infrastructure, removing
    only the compromised administrator accounts and resetting administrator passwords'
  kind: claim
  owner: ISVS.CZ editorial
  source_url: https://www.isvs.cz/co-se-z-utoku-na-vnitro-naucit/
  passage: Ministerstvo po incidentu z let 2023 až 2025 napadenou infrastrukturu používalo dál, jen z ní odstranilo
    napadené administrátorské účty a změnilo hesla administrátorů.
evidence:
- quote: Kybernetický útok z minulých dnů na systémy ministerstva vnitra přišel přes aplikaci odborového svazu,
    který působí mimo resort.
  attribution: ČTK, reporting Deputy Minister Klučka
  source_url: https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek
- quote: Aplikace odborového svazu podle něj byla připojena k vnějšímu internetu.
  attribution: ČTK, reporting Deputy Minister Klučka
  source_url: https://www.forum24.cz/kyberutok-na-ministerstvo-vnitra-prisel-pres-aplikaci-odboroveho-svazu-tvrdi-namestek
region_nexus: Czech Republic (central-European peer government); Swiss public bodies run the same pattern of third-party
  and affiliate applications beside ministry networks, and rely on a single network for register and portal services
primary_sector_nexus: direct (national ministry running population-register, identity-document and citizen-portal
  services)
sector: public-sector
cves: []
techniques:
- T1190
- T1078
affected_products: []
entity_keys:
- incident:czech-interior-ministry-cyberattack-2026-12
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: MEDIUM
novelty: update-of:2026-12-12/czech-interior-ministry-shuts-down-its-network-after
extended_notes: 'Single source in the sense that ČTK is one wire (Deník.cz and forum24 print the same text); the
  statements are those of the owning authority''s deputy minister and minister, spoken to journalists, not a published
  ministry advisory. ISVS.CZ restates them with its own commentary. The ministry has not published a technical account;
  the Security Council session on the morning of 2026-12-15 may produce one.

  T1190 reflects "access through an internet-connected application"; T1078 reflects ISVS.CZ''s reading of a forgotten
  account and Klučka''s remark on an account dating from 2014. Neither source says which of the two (flaw or valid
  account) was used, so treat both as hunt hypotheses, not findings.

  Exposure hook for Swiss readers: inventory internet-facing applications of outside parties (associations, unions,
  suppliers, event or survey tools) that share a network segment or identity store with the administration, and
  dormant accounts that can still authenticate. The entry''s own Exposure and Detection paragraphs should be corrected:
  the NemesIIS link is still unconfirmed, but it is no longer the only reported vector.

  '

# S2#2
title: Canton of Neuchâtel pre-emptively took all internet-facing services offline for NemesIIS on 9 December (no
  compromise found) and again on 11 December after Microsoft's next urgent patch
sources:
- url: https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-nemesiis-les-services-en-ligne-du-canton-de-neuchatel-retablis
  publisher: Canton of Neuchâtel (DSDC press release)
  date: '2026-12-10'
  role: primary
- url: https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives
  publisher: Canton of Neuchâtel (DSDC press release)
  date: '2026-12-09'
  role: primary
- url: https://www.ne.ch/communiques-de-presse/nouvelle-vulnerabilite-detectee-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives
  publisher: Canton of Neuchâtel (DSDC press release)
  date: '2026-12-11'
  role: primary
- url: https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par
  publisher: ICTjournal
  date: '2026-12-10'
  role: corroborating
- url: https://www.arcinfo.ch/neuchatel-canton/les-cyberattaques-alimentees-a-lia-mettent-les-services-informatiques-neuchatelois-sous-pression-1525445
  publisher: ArcInfo (paywalled, lead only)
  date: '2026-12-14'
  role: corroborating
discovery_trace: 'first seen at: ArcInfo via S4 home-country press sweep (slice.S4.md, 2026-12-14 16:50Z ''Les cyberattaques
  alimentées à l''IA mettent les services informatiques neuchâtelois sous pression''), URL https://www.arcinfo.ch/neuchatel-canton/les-cyberattaques-alimentees-a-lia-mettent-les-services-informatiques-neuchatelois-sous-pression-1525445
  → pivot: news-search ''Neuchâtel SIEN sites suspendus cyberattaque'' --show-seen (ICTjournal 2026-12-10, Blick
  2026-12-09, Watson 2026-12-09) → ICTjournal URL https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par
  → pivot: canton press page https://www.ne.ch/medias/Pages/default.aspx (hrefs read from the cached HTML) → primary:
  the three ne.ch communiqués of 2026-12-09, -10 and -11'
summary: 'The store carries NemesIIS (CVE-2026-142748) and the out-of-band IIS update (CVE-2026-105519) but no Swiss
  public body''s response. The Canton of Neuchâtel''s own communiqués close that gap. On 2026-12-09 its IT service
  SIEN suspended all of the canton''s internet-exposed services pre-emptively: the cantonal site ne.ch, the single
  online counter (Guichet unique), the communal and para-state websites and line-of-business services exposed to
  the internet. According to the canton''s 2026-12-10 communiqué, BACS (OFCS) and Microsoft announced the NemesIIS
  flaws on 2026-12-09 at 00:17, the canton suspended access from 13:15 the same day, deployed the fixes on every
  affected system and restored everything overnight 9 to 10 December; the security analyses run during the interruption
  found neither exploitation nor compromise of systems or data, and SIEN keeps heightened monitoring for the coming
  days and weeks.

  On 2026-12-11 the canton again disabled its internet-facing services: its communiqué says Microsoft published
  a new urgent patch during the night of Thursday to Friday and that SIEN suspended all concerned services again,
  with some sites already reachable and no restoration time given. The communiqué names neither flaw nor product;
  the timing matches the out-of-band IIS update the store covers as CVE-2026-105519 (entry 2026-12-11), but that
  match is the reporter''s inference, not the canton''s statement. I found no restoration notice for 11 December
  in the pages read.

  ArcInfo''s lead of 2026-12-14 (article paywalled, only the lead was readable) says the canton''s IT service has
  decided three times since October to suspend official sites to protect them against AI that can detect and then
  attack vulnerabilities in the software it uses, and that the wave keeps growing. This is ArcInfo''s framing of
  the canton''s reasoning, not a statement in the canton''s communiqués, which cite only the Microsoft alerts. The
  event dates (9 to 11 December) precede the 72-hour developing window; the item is returned because an in-window
  source (ArcInfo, 2026-12-14) develops it and the store holds no canton response.

  '
claims:
- text: BACS (OFCS) and Microsoft announced NemesIIS on 2026-12-09 at 00:17
  kind: claim
  owner: Canton of Neuchâtel
  source_url: https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-nemesiis-les-services-en-ligne-du-canton-de-neuchatel-retablis
  passage: Le 9 décembre 2026 à 00h17, l'Office fédéral de la cybersécurité (OFCS) et Microsoft ont annoncé des
    vulnérabilités critiques sous le nom de code NemesIIS, affectant les serveurs de publication web.
- text: The canton suspended all internet-exposed services from 13:15 on 2026-12-09, including during patch deployment
  kind: fact
  owner: Canton of Neuchâtel
  source_url: https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-nemesiis-les-services-en-ligne-du-canton-de-neuchatel-retablis
  passage: le Canton de Neuchâtel avait pris la décision, à titre préventif, de suspendre l'accès à l'ensemble de
    ses services exposés sur internet dès le 9 décembre à 13h15
- text: Access to all sites and applications was restored in the night of 9 to 10 December 2026
  kind: fact
  owner: Canton of Neuchâtel
  source_url: https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-nemesiis-les-services-en-ligne-du-canton-de-neuchatel-retablis
  passage: L'accès à l’ensemble des sites et applications a été rétabli dans la nuit du 9 au 10 décembre 2026.
- text: Security analyses during the interruption found no exploitation of the flaw and no compromise of systems
    or data
  kind: claim
  owner: Canton of Neuchâtel
  source_url: https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-nemesiis-les-services-en-ligne-du-canton-de-neuchatel-retablis
  passage: Les analyses de sécurité menées durant l'interruption n'ont pas mis en évidence d'exploitation de la
    vulnérabilité ni de compromission des systèmes ou des données.
- text: 'Scope of the 9 December suspension: ne.ch, Guichet unique, communal and para-state websites and line-of-business
    services exposed to the internet'
  kind: fact
  owner: Canton of Neuchâtel
  source_url: https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives
  passage: Cela concerne notamment le site ne.ch, le Guichet Unique, les sites internet communaux et paraétatiques
    ainsi que des services métiers exposés sur internet.
- text: On 2026-12-11 Microsoft published a new urgent patch overnight and the canton again suspended its exposed
    services
  kind: fact
  owner: Canton of Neuchâtel
  source_url: https://www.ne.ch/communiques-de-presse/nouvelle-vulnerabilite-detectee-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives
  passage: Microsoft a publié un nouveau correctif urgent durant la nuit de jeudi à vendredi nécessitant pour le
    service informatique de l’entité neuchâteloise (SIEN) de prendre des mesures préventives
- text: 'ArcInfo: three suspensions since October to protect against AI able to detect and attack vulnerabilities;
    the wave keeps growing'
  kind: claim
  owner: ArcInfo
  source_url: https://www.arcinfo.ch/neuchatel-canton/les-cyberattaques-alimentees-a-lia-mettent-les-services-informatiques-neuchatelois-sous-pression-1525445
  passage: A trois reprises depuis octobre, le Service informatique de l’entité neuchâteloise a décidé de suspendre
    des sites officiels pour les protéger d’intelligences artificielles capables de détecter, puis d’attaquer des
    vulnérabilités dans les logiciels qu’il utilise.
- text: 'ICTjournal: the first communiqué named neither flaw nor product; the second confirmed NemesIIS and said
    all sites were restored in the night of 9 to 10 December'
  kind: claim
  owner: ICTjournal
  source_url: https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par
  passage: Dans son premier communiqué, le canton ne précisait ni les vulnérabilités concernées ni le produit Microsoft
    affecté.
evidence:
- quote: Les analyses de sécurité menées durant l'interruption n'ont pas mis en évidence d'exploitation de la vulnérabilité
    ni de compromission des systèmes ou des données.
  attribution: Canton of Neuchâtel, press release of 2026-12-10
  source_url: https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-nemesiis-les-services-en-ligne-du-canton-de-neuchatel-retablis
- quote: Microsoft a publié un nouveau correctif urgent durant la nuit de jeudi à vendredi nécessitant pour le service
    informatique de l’entité neuchâteloise (SIEN) de prendre des mesures préventives
  attribution: Canton of Neuchâtel, press release of 2026-12-11
  source_url: https://www.ne.ch/communiques-de-presse/nouvelle-vulnerabilite-detectee-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives
region_nexus: Switzerland, canton of Neuchâtel (SIEN hosts the cantonal site, the single online counter and the
  communal websites)
primary_sector_nexus: direct (cantonal administration, communal and para-state web services)
sector: public-sector
late: true
cves:
- CVE-2026-142748
cve_table:
- cve: CVE-2026-142748
  product: Microsoft .NET Framework (ASP.NET on IIS), NemesIIS
  cvss: 9.8 (Microsoft CNA, CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H)
  epss: not checked
  kev: added 2026-12-09, ransomware use known
  exploited: 'yes (MSRC exploited: Yes; CISA-ADP SSVC exploitation active)'
  affected: CNA ranges include .NET Framework 4.8 before 4.8.4813.0 and 4.8.1 before 4.8.9366.0, plus the 3.5 builds
    listed in the record
  fixed: per MSRC update-guide for CVE-2026-142748 (Microsoft security updates of 2026-12-08/09); the canton says
    fixes were deployed on all systems
  type: code injection (CWE-94), unauthenticated remote
  vector: network
  auth: none
  source: CVE Program record, CNA Microsoft (lookup); MSRC update guide
- cve: CVE-2026-105519
  product: Microsoft IIS (path equivalence)
  cvss: 8.1 (Microsoft CNA, AC:H)
  epss: not checked
  kev: added 2026-12-10
  exploited: yes (CISA-ADP SSVC exploitation active, as of 2026-12-10)
  affected: Windows and Visual Studio builds listed in the CNA record
  fixed: out-of-band update per MSRC; the canton does not name this CVE, timing match only
  type: path equivalence leading to code execution
  vector: network
  auth: none
  source: CVE Program record, CNA Microsoft (lookup); not named by the canton
techniques:
- T1190
affected_products:
- Microsoft IIS / .NET Framework ASP.NET (web publishing servers)
entity_keys: []
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
extended_notes: 'Transferable lesson for Swiss cantonal and communal IT: a canton with exposed shared hosting (communal
  and para-state sites on the same platform) took everything offline about 13 hours after the BACS and Microsoft
  announcement, patched, verified, and restored within about 12 hours, then repeated the exercise two days later
  on the next emergency patch. The cost was the unavailability of the cantonal portal and the single online counter.
  A defender can ask: what is our criterion and sign-off path for a pre-emptive shutdown of internet-facing IIS
  or ASP.NET hosts, who owns the communal sites hosted on the platform, and how fast can a verified restore run.

  The same entry should also tie to the 2026-12-11 entry (CVE-2026-105519) if the main agent accepts the timing
  inference. The canton''s 2026-10-21 shutdown (after a PHP flaw, per a La Télé listing line) and the 11 December
  restoration are not documented in the pages I read.

  Mechanism-based detection for the post-patch check is already in the NemesIIS entry (IIS access logs and w3wp
  child processes); the canton states only that its analyses found no exploitation.

  '

# S2#3
title: 'Primarschule Wilen (TG): the school''s own account of its Booba ransomware attack, discovered 21 November,
  data encrypted and restored, ransom demand refused'
sources:
- url: https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214
  publisher: Inside IT (quoting the school presidency)
  date: '2026-12-14'
  role: primary
discovery_trace: 'first seen at: inside-it-ch, probe item 2026-12-14 ''Cyberkriminelle greifen Primarschule Wilen
  an'', URL https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214 → primary (no pivot
  needed; the school presidency''s statement is quoted in the article, read with url --direct)'
summary: 'The store''s Booba entry carries the Wilen school from a Nau.ch and Keystone-SDA relay of 2026-12-11,
  which dated the attack to the Wednesday before that article from a leak-site index and quoted no detail. Inside
  IT now quotes Barbara Jaeger of the school presidency: the Primarschule Wilen in the canton of Thurgau discovered
  the attack on 21 November (so earlier than the index date the entry reports), data were encrypted, and devices
  and IT infrastructure were unusable or restricted for some days, while teaching largely continued. The school
  reported it to the police with its IT provider and filed a complaint against unknown persons, informed all relevant
  offices and authorities, and with the external IT firm strengthened several security measures.

  The school confirms it received a ransom demand and says it did not comply, and that the data could be restored.
  Booba Project claims to have taken a 28 GB data package and threatens publication on the dark web; the school
  says it is not yet clear whether teachers, pupils or students'' data left, which "various specialists" are still
  clarifying. Inside IT adds that Booba, first seen in June 2026, had published 95 victims by 14 December, three
  of them Swiss, that some researchers suspect a rebrand of the Frag ransomware (an unconfirmed suspicion, with
  no detailed analysis of group or malware yet), and that Booba''s victim notes pose as a "service provider" offering
  test decryption. Inside IT describes an attack on a primary school as a new phenomenon in Switzerland after BravoX
  against the Computerschule Bern and DragonForce against Ifage in Geneva earlier this year. The article names no
  entry vector.

  '
claims:
- text: The school discovered the attack on 21 November
  kind: claim
  owner: Primarschule Wilen school presidency (Barbara Jaeger), via Inside IT
  source_url: https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214
  passage: Die Primarschule Wilen im Kanton Thurgau hat am 21. November einen Angriff entdeckt
- text: Data were also encrypted; devices and IT infrastructure were unusable or restricted for some days
  kind: claim
  owner: Primarschule Wilen, via Inside IT
  source_url: https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214
  passage: Dabei wurden auch Daten verschlüsselt
- text: The ransom demand was not met and the data could be restored
  kind: claim
  owner: Primarschule Wilen, via Inside IT
  source_url: https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214
  passage: Die Daten konnten wiederhergestellt werden.
- text: Booba Project claims a 28 GB data package and threatens publication
  kind: claim
  owner: Booba Project, via Inside IT
  source_url: https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214
  passage: Die Cyberkriminellen behaupten, ein Datenpaket in der Grösse von 28 Gigabyte erbeutet zu haben
- text: Whether teachers' and pupils' data left is still unclear
  kind: claim
  owner: Primarschule Wilen, via Inside IT
  source_url: https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214
  passage: Im Fall der Primarschule Wilen ist noch unklar, ob ein möglicher Datenabfluss Lehrpersonen sowie Schülerinnen
    und Schülern betreffen könnte.
- text: Booba had published 95 victims by 14 December, three of them Swiss
  kind: claim
  owner: Inside IT
  source_url: https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214
  passage: Bis zum 14. Dezember hat sie 95 Opfer im Darknet publiziert
evidence:
- quote: Die Primarschule Wilen im Kanton Thurgau hat am 21. November einen Angriff entdeckt
  attribution: Inside IT, quoting the school presidency
  source_url: https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214
region_nexus: Switzerland, canton of Thurgau (communal primary school)
primary_sector_nexus: direct (communal school, a public body)
sector: public-sector
cves: []
techniques:
- T1486
affected_products: []
entity_keys:
- actor:booba
- incident:primarschule-wilen-booba-2026-12
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: MEDIUM
novelty: update-of:2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
borderline: true
borderline_reason: a small communal victim with no vector, but it adds the victim's own dated account (21 November
  discovery, encryption, ransom refused, restore) over a leak-site date, and Booba now has three Swiss victims.
  Reopen on a vector or a data-publication event.
extended_notes: 'The entry''s Update of 2026-12-12 dates the attack to the Wednesday before the 2026-12-11 article
  from ransomware.live; the school''s own date is 21 November, about two and a half weeks earlier, so the leak-site
  listing came well after discovery. Inside IT is paywalled for extract; the article body is in the embedded __NEXT_DATA__
  JSON and reads with url --direct.

  '

# S3#8
title: 'Unit 42 profiles Booba (CL-CRI-1316): about 100 claimed victims, Switzerland third among victim countries,
  no affiliate programme, credentials, RDP and VPN for entry'
sources:
- url: https://unit42.paloaltonetworks.com/booba-project-extortion/
  publisher: Palo Alto Networks Unit 42
  date: '2026-12-14'
  role: primary
discovery_trace: 'first seen at: unit42, URL https://unit42.paloaltonetworks.com/booba-project-extortion/ (probe
  item) → primary (no pivot needed)'
summary: 'Unit 42 tracks the Booba Project, Booba Team or Booba extortion group as cluster CL-CRI-1316 and reports
  it as a double-extortion operation first seen on a leak site in late June 2026, with intrusions dating from at
  least 28 May 2026 by a listed victim''s regulatory disclosure, rising from a handful of victims in the summer
  to nearly 100 claimed compromises by December. Unit 42 says the counts are leak-site tallies compiled by outside
  trackers, and that its case studies are synthesised from public regulatory filings and reporting rather than its
  own investigations. It lists victim countries in order of prevalence after the United States (about 70% of geographically
  identified victims) as Canada, Switzerland, France, Germany, Mexico, the UK, Russia, Spain and the Netherlands.
  About 30% of claimed targets are healthcare, over a dozen are municipal and county bodies and utilities, and school
  districts, a public university and law firms are also listed. Unit 42 says there is no sign of affiliate recruitment,
  so the group does not appear to run ransomware-as-a-service. It describes initial access and lateral movement
  as typically compromised credentials from infostealer logs, exposed RDP or compromised VPN access, with RDP and
  WMI for lateral movement, a Windows encryptor with a reported Linux variant and no public decryptor. The post
  adds that it is a profile built from public material and does not tie the group to a nation-state. For Swiss bodies
  the transferable points are the existing entry''s water-plant and local-government segmentation lesson, the store''s
  earlier Swiss primary-school case (Primarschule Wilen) among Booba''s victims, and Unit 42''s controls: clinical
  versus administrative segmentation, phishing-resistant MFA on VPN and vendor portals, no public RDP, exposed-credential
  monitoring, and tested offline immutable backups.

  '
claims:
- text: Unit 42 tracks the group as cluster CL-CRI-1316
  kind: fact
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/booba-project-extortion/
  passage: Unit 42 is tracking an emerging cybercriminal cluster designated CL-CRI-1316.
- text: Switzerland is the third most prevalent victim country, after the US and Canada, among geographically identified
    victims
  kind: claim
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/booba-project-extortion/
  passage: with additional victims reported (in order of prevalence) in Canada, Switzerland, France, Germany, Mexico,
    the UK, Russian Federation, Spain and the Netherlands.
- text: Unit 42 describes initial access as compromised credentials from infostealer logs, exposed RDP or compromised
    VPN access
  kind: assessment
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/booba-project-extortion/
  passage: Initial access and lateral movement typically rely on compromised credentials (obtained from infostealer
    logs), exposed Remote Desktop Protocol (RDP) instances or compromised VPN access.
- text: No sign of ransomware-as-a-service operation
  kind: assessment
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/booba-project-extortion/
  passage: This group does not appear to be using ransomware-as-a-service (RaaS) operations at this time.
- text: The victim counts are public leak-site tallies from external trackers
  kind: fact
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/booba-project-extortion/
  passage: These victim counts reflect public dark-web leak-site tallies aggregated by external researchers.
- text: Over a dozen municipal and county bodies have been targeted
  kind: claim
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/booba-project-extortion/
  passage: Over a dozen municipal and county bodies have been targeted.
- text: The group grew from a handful of victims in summer to nearly 100 claims by December
  kind: claim
  owner: Unit 42
  source_url: https://unit42.paloaltonetworks.com/booba-project-extortion/
  passage: surging from only a handful of victims in the summer to nearly 100 claimed compromises by December 2026.
region_nexus: Switzerland is named third among victim countries by prevalence; the store already carries a Swiss
  primary school (Wilen) and a French water utility among Booba's victims
primary_sector_nexus: direct
sector: healthcare
cves: []
techniques:
- T1078
- T1133
- T1021.001
- T1047
- T1486
affected_products:
- Windows and Linux hosts
- exposed RDP
- VPN and vendor portals
entity_keys:
- actor:booba
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: MEDIUM
novelty: update-of:2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
extended_notes: 'Unit 42''s own caveat limits the weight: it compiles public leak-site and regulatory material and
  says its case studies are illustrative. The new facts for the entry are the CL-CRI-1316 designation (an alias
  for the registry record), the Switzerland-third victim geography, the no-RaaS assessment and the entry-vector
  list. Treat the geography as Unit 42''s reading of leak-site data, not telemetry.

  '

