# S4#1
title: 'Operation Dystopia: Europol, Eurojust and the Swiss Office of the Attorney General take down part of Akira''s
  infrastructure; one arrest in Romania, more than 300 servers and domains seized or disrupted'
sources:
- url: https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ
  publisher: Swiss Office of the Attorney General and fedpol (admin.ch)
  date: '2026-12-14'
  role: primary
- url: https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat
  publisher: Eurojust
  date: '2026-12-14'
  role: primary
- url: https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation
  publisher: Europol
  date: '2026-12-14'
  role: primary
- url: https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/
  publisher: BleepingComputer
  date: '2026-12-14'
  role: corroborating
- url: https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-supports-europol-takedown-of-akira-ransomware-infrastructure
  publisher: Bitdefender
  date: '2026-12-14'
  role: corroborating
- url: https://www.lemagit.fr/actualites/366655861/Ransomware-Akira-frappe-par-une-operation-judiciaire-internationale
  publisher: LeMagIT
  date: '2026-12-14'
  role: corroborating
- url: https://databreaches.net/2026/12/14/international-operation-dystopia-hits-moonservice-ransomware-group-akiras-hosting-provider/
  publisher: DataBreaches.net (machine translation of the Dutch police release)
  date: '2026-12-14'
  role: corroborating
- url: https://www.inside-it.ch/europol-und-fedpol-gelingt-schlag-gegen-akira-bande-20261214
  publisher: Inside IT
  date: '2026-12-14'
  role: corroborating
discovery_trace: 'first seen at: bitdefender-threat-debrief, URL https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-supports-europol-takedown-of-akira-ransomware-infrastructure
  (also bleepingcomputer probe, lemagit probe, databreaches-net probe, home-country press sweep Inside IT / imTicker
  / 20 Minuten) → pivot: BleepingComputer links Europol and the Swiss admin.ch release → primary: Swiss OAG/fedpol
  release URL https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ, Eurojust URL https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat,
  Europol URL https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation'
summary: 'Europol, Eurojust and judicial and police authorities from twelve countries, Switzerland among them, announced
  on 2026-12-14 the results of an action day held on 2026-12-09 against the Akira ransomware group, which Europol
  calls the first broadly coordinated action against it. A Ukrainian national suspected of building and administering
  the hosting infrastructure Akira and other criminal groups rented was arrested in Romania on the basis of a Swiss
  Office of the Attorney General (OAG) arrest warrant; the Swiss OAG says it widened its criminal proceeding, open
  since April 2024 against persons unknown for ransomware attacks on Swiss companies between May 2023 and October
  2026, to this person in October 2026. Authorities report more than 300 servers and domains seized or disrupted,
  more than 750 servers imaged, more than 600 abuse notifications, more than EUR 3 million in cryptocurrency and
  fiat seized, logs, wallets and communications recovered, and more than 1,650 victim notifications sent by Germany.
  The Dutch police say they took down the bulletproof hosting provider m00nservice at six Dutch data-centre locations
  (12 servers seized) and that follow-up arrests cannot be ruled out. Eurojust states Akira gains access with stolen
  login credentials or by exploiting vulnerabilities, steals and encrypts data, and presses victims by e-mail, phone
  calls or by pressuring employees; it counts more than 12,000 victims and more than EUR 355 million in losses,
  about EUR 224 million of it since September 2025. The OAG says more than 200 Swiss companies have been victims;
  Inside IT names Erowa Systems, the commune of Vétroz, Publica and Ruag among them. LeMagIT reports Akira''s leak
  "showcase" site still answered after the action while its negotiation and stolen-data disclosure infrastructure
  was unavailable; Europol''s and Bitdefender''s wording is that Akira can set up new servers, so the arrest and
  seizures are a disruption, not an end of the group (Bitdefender''s assessment). Europol says Akira shares members
  with Conti, Karakurt and Schoolboys; Bitdefender, Intel 471, Group-IB and Qintel supported the action.

  '
claims:
- text: More than 200 Swiss companies have been victims of Akira, per the Swiss OAG
  kind: claim
  owner: Swiss Office of the Attorney General
  source_url: https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ
  passage: More than 200 Swiss companies have already fallen victim to this group.
- text: Swiss OAG widened its proceeding to the arrested hosting provider in October 2026
  kind: fact
  owner: Swiss Office of the Attorney General
  source_url: https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ
  passage: In October 2026, having identified an individual suspected of making an extensive IT infrastructure available
    to the group, the OAG extended the criminal proceedings to this person.
- text: Swiss OAG arrest warrant underlies the arrest in Romania
  kind: fact
  owner: Swiss Office of the Attorney General
  source_url: https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ
  passage: 'Switzerland played a key role: an arrest warrant issued by the OAG had been issued against the arrested
    individual.'
- text: 300+ servers and domains seized or disrupted
  kind: fact
  owner: Swiss Office of the Attorney General
  source_url: https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ
  passage: The operations resulted in the seizure or the disruption of more than 300 servers and domains
- text: Akira gains access by stolen credentials or exploiting vulnerabilities
  kind: claim
  owner: Eurojust
  source_url: https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat
  passage: the Akira group tries to gain access to computer networks by using stolen login credentials or exploiting
    vulnerabilities in the networks
- text: Akira demands ransom by e-mail, phone calls or pressuring employees
  kind: claim
  owner: Eurojust
  source_url: https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat
  passage: The criminals then demand ransom payments through emails, phone calls or by pressuring employees.
- text: Germany sent more than 1,650 victim notifications
  kind: fact
  owner: Eurojust
  source_url: https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat
  passage: Over 1650 victim notifications sent by Germany
- text: Over 12,000 victims and EUR 355 million in losses
  kind: claim
  owner: Eurojust
  source_url: https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat
  passage: The ransomware affected over 12 000 victims worldwide ranging from governmental organisations to large
    companies and resulted in losses of more than EUR 355 million.
- text: Private partners named by Europol
  kind: fact
  owner: Europol
  source_url: https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation
  passage: Operational actions were also supported by private industry partners Bitdefender, Intel 471, Group-IB,
    and Qintel.
- text: Romanian prosecutors say the suspect built and maintained Akira's technical infrastructure
  kind: claim
  owner: Romanian prosecutors (DIICOT) as relayed by BleepingComputer
  source_url: https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/
  passage: the suspect allegedly joined the ransomware gang in August 2025 and was responsible for building and
    maintaining its technical infrastructure
- text: Akira leak showcase site still answers, negotiation and data-disclosure infrastructure unavailable
  kind: claim
  owner: LeMagIT
  source_url: https://www.lemagit.fr/actualites/366655861/Ransomware-Akira-frappe-par-une-operation-judiciaire-internationale
  passage: Son site vitrine répond toujours présent. Son infrastructure de négociation est en revanche indisponible,
    de même que celle de divulgation de données volées.
- text: Dutch police took down the bulletproof host m00nservice
  kind: fact
  owner: Dutch police (Politie), machine-translated by DataBreaches.net
  source_url: https://databreaches.net/2026/12/14/international-operation-dystopia-hits-moonservice-ransomware-group-akiras-hosting-provider/
  passage: The Zeeland-West-Brabant Cybercrime Team took down the bulletproof hosting provider m00nservice
- text: Akira is particularly active in Switzerland
  kind: claim
  owner: Inside IT
  source_url: https://www.inside-it.ch/europol-und-fedpol-gelingt-schlag-gegen-akira-bande-20261214
  passage: Die Ransomware-Bande Akira ist auch in der Schweiz besonders aktiv.
evidence:
- quote: More than 200 Swiss companies have already fallen victim to this group.
  attribution: Swiss Office of the Attorney General (OAG) / fedpol
  source_url: https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ
- quote: the Akira group tries to gain access to computer networks by using stolen login credentials or exploiting
    vulnerabilities in the networks
  attribution: Eurojust
  source_url: https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat
region_nexus: 'Switzerland: the Swiss OAG and fedpol took part, the arrest rests on a Swiss warrant, and the OAG
  counts more than 200 Swiss victims (the PK Softech and Publica case sits inside the same Akira proceeding per
  the existing entry); EU-wide JIT of nine states'
primary_sector_nexus: 'direct: Akira victims named for Switzerland include a commune (Vétroz) and the federal pension
  fund''s supplier chain (Publica via PK Softech); Eurojust lists governmental organisations among the 12,000 victims'
sector: public-sector
cves: []
techniques:
- T1078
- T1190
- T1486
- T1657
affected_products: []
entity_keys:
- actor:akira
new_entities:
- key: incident:operation-dystopia-akira-takedown-2026-12
  type: incident
  name: Operation Dystopia (Akira takedown, December 2026)
  aliases:
  - Operation Dystopia
  summary: 'Europol- and Eurojust-coordinated action day of 2026-12-09 against Akira''s infrastructure, announced
    2026-12-14: one arrest in Romania on a Swiss warrant, 300+ servers and domains seized or disrupted (Europol,
    Eurojust, Swiss OAG).'
- key: actor:m00nservice
  type: actor
  name: m00nservice
  aliases: []
  summary: Bulletproof hosting provider that the Dutch police say Akira and other criminal groups used and that
    they took down at six Dutch data-centre locations (Politie, 2026-12-14).
relation_suggestions:
- subject: actor:akira
  object: actor:m00nservice
  basis: The Dutch police say Akira used the bulletproof hosting provider m00nservice, and Europol says the arrested
    man provided bulletproof hosting to Akira and other groups (Politie, Europol, 2026-12-14)
- subject: actor:akira
  object: incident:operation-dystopia-akira-takedown-2026-12
  basis: Europol and Eurojust name Akira as the target of the 2026-12-09 action day (2026-12-14)
verification: MULTI-SOURCE
confidence: HIGH
novelty: new
extended_notes: 'Defender angle (assessment, mine): the action removes part of the rented infrastructure and gives
  investigators 750 imaged servers, logs and wallets, so expect further notifications from police and BACS channels
  to Akira victims, including organisations that do not yet know they were hit (Germany alone sent 1,650). Treat
  any law-enforcement or BACS notice naming Akira as an indication of a past or active intrusion and hunt for the
  initial-access pair Eurojust names: valid accounts on VPN and edge authentication logs, and exploited edge devices;
  the existing store entry on Akira''s Safe-Mode-boot EDR blinding (entries/2026-08-17) covers the endpoint side.
  LeMagIT and Bitdefender both caution that the brand can rebuild: Conti-lineage groups have rebranded after earlier
  takedowns. Not stated by any source: whether the PK Softech intrusion data was among the seized material. Bitdefender
  counts 1,749 claimed victims on Akira''s leak site since April 2023 (Bitdefender Labs), Eurojust more than 12,000
  victims in total.

  '

# S4#2
title: PK Softech tells watson it must assume all its customers are affected; eight pension institutions have now
  named the supplier, public-sector funds among them
sources:
- url: https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein
  publisher: watson.ch
  date: '2026-12-14'
  role: primary
- url: https://www.finanzen.ch/nachrichten/konjunktur/cyberangriff-auf-pk-softech-alle-kunden-koennten-betroffen-sein-1036839479
  publisher: finanzen.ch (AWP)
  date: '2026-12-14'
  role: corroborating
- url: https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
  publisher: Publica
  date: '2026-12-14'
  role: corroborating
discovery_trace: 'first seen at: home-country press sweep (Watson 2026-12-14 05:13Z and finanzen.ch 15:01Z) → primary:
  watson.ch URL https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein
  (quotes PK Softech''s reply to watson) and Publica page URL https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
  (victim channel changed ''Stand: 14.12.2026'')'
summary: 'The existing entry carries Publica''s 2026-12-07 analysis (test data of all insured persons, pseudonymised
  rather than anonymised, data stolen and data sets destroyed). New on 2026-12-14: asked by watson, PK Softech says
  for the first time that, since the scope of the data that left is still unknown, it must assume all its customers
  are affected, and it does not disclose how many pension funds it serves. Watson counts eight institutions that
  have publicly named their link to the supplier: Publica (about 110,000 active insured and pensioners, plus former
  insured), Migros-Pensionskasse (about 75,000; PK Softech says a small part of its insured persons'' data was on
  the hacked infrastructure), Pensionskasse Post (almost 68,000), Pensionskasse Stadt Zürich (about 63,000), Bernische
  Pensionskasse (about 60,000), Pensionskasse SHP (about 16,000), Pensionskasse der Stadt Zug (about 1,900) and
  Pensionskasse Spital Netz Bern (about 1,000). Watson notes that the Spital Netz Bern case shows funds without
  a direct software contract are affected when their external administrators use the supplier''s software. The State
  Secretariat for Security Policy told watson that protection and support measures were put in place for federal
  employees with an elevated protection need. Publica''s page, updated ''Stand: 14.12.2026'', still reports no indication
  that the data has been published on the darknet.

  '
claims:
- text: PK Softech tells watson it must assume all customers are affected
  kind: claim
  owner: PK Softech AG, quoted by watson.ch
  source_url: https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein
  passage: Die gehackte Baselbieter IT-Firma PK Softech AG erklärte auf Anfrage von watson erstmals, sie müsse davon
    ausgehen, dass «alle unsere Kundinnen und Kunden betroffen sind».
- text: Full PK Softech wording, relayed by AWP
  kind: claim
  owner: PK Softech AG, relayed by AWP/finanzen.ch
  source_url: https://www.finanzen.ch/nachrichten/konjunktur/cyberangriff-auf-pk-softech-alle-kunden-koennten-betroffen-sein-1036839479
  passage: Da der genaue Umfang der abgeflossenen Daten nach wie vor nicht bekannt ist, müssen wir davon ausgehen,
    dass alle unsere Kundinnen und Kunden betroffen sind
- text: Eight institutions have publicly named their link to the supplier
  kind: fact
  owner: watson.ch
  source_url: https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein
  passage: 'Bislang haben acht Institutionen öffentlich über ihre Verbindung zur gehackten Firma informiert:'
- text: Funds without a direct software contract are affected via their external administrators
  kind: assessment
  owner: watson.ch
  source_url: https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein
  passage: Der Fall der Pensionskasse Spital Netz Bern (PKSNB) zeigt, dass nicht nur Kassen mit eigenem, direktem
    Software-Vertrag betroffen sind, sondern auch kleinere und mittlere Vorsorgeeinrichtungen, sofern deren externe
    Verwaltungen die Software der gehackten Firma einsetzten.
- text: Sepos confirms protective measures for federal employees with elevated protection need
  kind: claim
  owner: State Secretariat for Security Policy, quoted by watson.ch
  source_url: https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein
  passage: bestätigt das Staatssekretariat für Sicherheitspolitik (Sepos) gegenüber watson, dass für Bundesangestellte
    mit erhöhtem Schutzbedarf konkrete Schutz- und Begleitmassnahmen ergriffen wurden.
- text: Publica still has no indication of darknet publication as of 14.12.2026
  kind: fact
  owner: Publica
  source_url: https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
  passage: Aktuell liegen uns keine Hinweise vor, dass Daten aus dem Cyberangriff auf den Softwarelieferanten von
    Publica im Darkweb veröffentlicht wurden.
evidence:
- quote: Da der genaue Umfang der abgeflossenen Daten nach wie vor nicht bekannt ist, müssen wir davon ausgehen,
    dass alle unsere Kundinnen und Kunden betroffen sind
  attribution: PK Softech AG, relayed by AWP
  source_url: https://www.finanzen.ch/nachrichten/konjunktur/cyberangriff-auf-pk-softech-alle-kunden-koennten-betroffen-sein-1036839479
region_nexus: 'Switzerland: federal pension fund Publica, cantonal funds (Bern), municipal funds (Zurich, Zug) and
  a public hospital group''s fund'
primary_sector_nexus: 'direct: pension funds of the federal administration, cantons, cities and public hospitals'
sector: public-sector
cves: []
techniques: []
affected_products: []
entity_keys:
- incident:pk-softech-publica-cyberattack-2026-09
- actor:akira
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: MEDIUM
novelty: update-of:2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow
extended_notes: 'Delta over the entry (checked 2026-12-15): the entry names the Bernische Pensionskasse, BLVK, Pensionskasse
  Post, Pensionskasse Stadt Zürich and Zug, but not PK Softech''s ''all customers'' wording of 2026-12-14, nor Migros-Pensionskasse,
  Pensionskasse SHP and Pensionskasse Spital Netz Bern as named institutions, nor the Sepos protection measures.
  The Swiss OAG release on the Akira takedown (see the Operation Dystopia item) does not name PK Softech: the link
  to the Akira proceeding rests on the existing entry''s Federal Prosecutor statement.

  '

# S4#3
title: 'HashiCorp HCP Terraform: restoration planned for 2026-12-14 evening, customers must re-enable operations
  for their tenant'
sources:
- url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
  publisher: HashiCorp (HCSEC-2026-64, updated 2026-12-14 19:31 UTC)
  date: '2026-12-14'
  role: primary
discovery_trace: 'first seen at: S4 slice victim-channel changes (revision-watch-victim), URL https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
  → primary (no pivot needed)'
summary: 'HashiCorp''s bulletin HCSEC-2026-64 gained a 2026-12-14 (19:31 UTC) update: it says it is preparing HCP
  Terraform service restoration and expects return to service by 8 pm Eastern on Monday 2026-12-14. After the suspension
  it is implementing a feature that requires customers to re-enable operations for their tenant, so that customers
  resume at their own discretion and control. The bulletin''s earlier updates, already in the entry, say a small
  subset of customers was affected and notified directly (2026-12-11) and that self-hosted Vault and Terraform are
  not impacted. The page names no new vector, scope figure or credential-rotation instruction. For a defender who
  runs HCP Terraform this means a tenant that was dark since 2026-12-09 comes back disabled until an administrator
  acts, so the re-enable decision is the moment to review stored workspace variables, variable sets, run-task and
  VCS tokens and the audit trail, and to check whether HashiCorp notified the organisation''s security contact (my
  inference from the 2026-12-11 statement, not an instruction from HashiCorp).

  '
claims:
- text: Restoration expected 8pm Eastern on 2026-12-14
  kind: claim
  owner: HashiCorp
  source_url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
  passage: We expect return to service will be achieved by 8pm Eastern/5pm Pacific on Monday December 14, 2026.
- text: Customers must re-enable operations for their tenant
  kind: fact
  owner: HashiCorp
  source_url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
  passage: we are implementing a feature that will require customers to re-enable operations for their tenant
- text: Only a small subset of customers impacted, notified directly (2026-12-11 update)
  kind: claim
  owner: HashiCorp
  source_url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
  passage: A small subset of customers have been impacted, and we have notified those customers directly.
evidence: []
region_nexus: global SaaS; Swiss public bodies that run infrastructure-as-code through HCP Terraform are exposed
  (no Swiss body named)
primary_sector_nexus: indirect
sector: public-sector
cves: []
techniques: []
affected_products:
- HCP Terraform
entity_keys:
- incident:hashicorp-ci-compromise-2026-12
- product:terraform
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: HIGH
novelty: update-of:2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
extended_notes: 'Single source: the vendor''s own bulletin, which is the owner of the claim. The page does not say
  how many customers were affected or whether any credential-rotation instruction exists beyond direct notices.

  '

