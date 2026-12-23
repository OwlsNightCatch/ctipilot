# S4#1
title: 'Dicker Data: stolen credentials plus Temporary Access Passes gave delegated-admin access to Microsoft tenancies
  of CSP partners'
sources:
- url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
  publisher: Dicker Data
  date: '2026-12-20'
  role: primary
- url: https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy
  publisher: Dicker Data
  date: '2026-12-22'
  role: corroborating
- url: https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-cloud-partner-environments-at-dicker-data/
  publisher: BleepingComputer
  date: '2026-12-22'
  role: corroborating
discovery_trace: 'first seen at: bleepingcomputer probe, URL https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-cloud-partner-environments-at-dicker-data/
  -> primary: Dicker Data statement, URL https://www.dickerdata.com.au/blog/cyber-security-incident-update -> Dicker
  Data check guide, URL https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy'
summary: 'Dicker Data, an Australian distributor and Microsoft Cloud Solution Provider, says an unauthorised party
  signed in to its CSP management environments with stolen credentials on 19 and 20 December 2026 (statement first
  published 20 December, revised 22 December) and bypassed the enforced MFA with Temporary Access Passes (T1078.004,
  T1556.006).

  Using delegated administrative access it created user accounts, assigned administrator privileges and reset passwords
  in several of 62 targeted tenancies run by 53 partners (T1199, T1136.003, T1098.003); the company has found no
  evidence of data theft so far.

  It revoked sessions, rotated keys and tokens, disabled Temporary Access Pass creation, restricted admin access
  to approved network locations and began removing default GDAP access to partner tenancies.

  It warns that additional admin accounts or app registrations may persist independently of Dicker Data in affected
  tenancies until removed (a stated possibility, not a confirmed finding).

  Its check guide says Entra ID Free keeps sign-in and audit logs for only seven days (19 December entries start
  to disappear on 26 December), and advises filtering sign-ins on Cross tenant access type = Service provider, reviewing
  Microsoft Azure CLI sign-ins, unrecognised authentication methods including Temporary Access Passes, admin role
  assignments, app secrets and consent events.

  '
claims:
- text: Unauthorised access to the CSP management environments on 19 and 20 December 2026
  kind: claim
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
  passage: On 19 and 20 December 2026, an unauthorised third party gained access to Dicker Data's Microsoft Cloud
    Solution Provider (CSP) management environments.
- text: 62 tenancies managed by 53 partners were targeted
  kind: claim
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
  passage: 62 Microsoft tenancies, managed by 53 partners, were targeted.
- text: Several tenancies accessed, no evidence of data theft to date
  kind: claim
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
  passage: Several affected tenancies were accessed. To date, we have found no evidence that data was stolen or
    lost.
- text: Stolen credentials and Temporary Access Passes bypassed enforced MFA
  kind: claim
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
  passage: They bypassed the multi-factor authentication (MFA) enforced across our tenancies by using Temporary
    Access Passes, a Microsoft sign-in feature.
- text: Delegated admin access used to create accounts, assign admin privileges and reset passwords
  kind: claim
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
  passage: They then used our delegated administrative access to create user accounts, assign administrator privileges
    and reset user passwords in the affected tenancies.
- text: TAP creation temporarily disabled
  kind: fact
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
  passage: Temporarily disabled the creation of Temporary Access Passes.
- text: Default GDAP access to partner tenancies being removed
  kind: fact
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
  passage: Commenced the proactive removal of default Microsoft GDAP access to partner tenancies, as this level
    of access exceeds what our services require.
- text: Persistence may remain in affected tenancies
  kind: assessment
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
  passage: the unauthorised party may have established independent means of access to affected tenancies, such as
    additional administrator accounts or application registrations
- text: Entra ID Free retains sign-in and audit logs for seven days; 19 December entries start to vanish on 26 December
  kind: fact
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy
  passage: Tenancies on the free edition of Entra ID keep sign-in and audit logs for only seven days. Entries from
    19 December start to disappear on 26 December
- text: Partner sign-ins can be found by filtering Cross tenant access type to Service provider
  kind: fact
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy
  passage: filter Cross tenant access type to Service provider.
- text: Review Microsoft Azure CLI sign-ins nobody expected
  kind: fact
  owner: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy
  passage: Look for the application Microsoft Azure CLI where nobody on your team or at your provider was using
    it.
evidence:
- quote: They bypassed the multi-factor authentication (MFA) enforced across our tenancies by using Temporary Access
    Passes, a Microsoft sign-in feature.
  attribution: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
- quote: They then used our delegated administrative access to create user accounts, assign administrator privileges
    and reset user passwords in the affected tenancies.
  attribution: Dicker Data
  source_url: https://www.dickerdata.com.au/blog/cyber-security-incident-update
region_nexus: Australia; no Swiss victim named, the CSP delegated-admin path applies to any Microsoft 365 tenant
  managed by a reseller or MSP
primary_sector_nexus: indirect (public bodies buying Microsoft 365 through CSPs or MSPs)
sector: technology
cves: []
techniques:
- T1199
- T1078.004
- T1556.006
- T1136.003
- T1098.003
affected_products:
- Microsoft Entra ID
- Microsoft 365
entity_keys:
- product:microsoft-entra-id
new_entities:
- key: incident:dicker-data-csp-compromise-2026-12
  type: incident
  name: Dicker Data CSP management environment compromise (December 2026)
  aliases:
  - Dicker Data breach
  summary: Unauthorised access on 19 and 20 December 2026 to Dicker Data's Microsoft CSP management environments,
    using stolen credentials and Temporary Access Passes, with delegated admin used against partner tenancies (Dicker
    Data, 2026-12-20).
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: HIGH
novelty: new
extended_notes: 'Transferable action: in tenants administered by a reseller or MSP, review GDAP relationships and
  roles, remove unused default access, alert on Temporary Access Pass creation for privileged users, and export
  Entra logs before retention expires. Out of nexus, so the value is the technique (TAP used to get past enforced
  MFA inside a partner environment). The check guide also lists indicators; none are carried here.

  '

# S4#2
title: 'Vaudoise: personal data taken through an application connected to its systems by attackers using AI agents'
sources:
- url: https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498
  publisher: blue News (Keystone-SDA)
  date: '2026-12-22'
  role: primary
- url: https://www.finews.ch/news/versicherungen/75179-serie-von-cyberangriffen-schweizer-finanzplatz-maerki-baumann-avaloq-und-abacus-vaudoise-datendiebstahl-kuenstliche-intelligenz
  publisher: finews.ch
  date: '2026-12-22'
  role: corroborating
- url: https://www.lematin.ch/story/cyberattaque-la-vaudoise-assurances-victime-d-un-vol-de-donnees-par-ia-103690233
  publisher: Le Matin
  date: '2026-12-22'
  role: corroborating
discovery_trace: 'first seen at: home-country press sweep (slice.S4), titles at cash.ch, finews.ch, bluewin.ch ->
  primary: company statement relayed by Keystone-SDA (blue News), URL https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498;
  vaudoise.ch/de/info-data is named by finews but could not be read (connection reset, WebFetch 503)'
summary: 'Vaudoise Versicherungen, a Lausanne insurer, said on 22 December 2026 that criminals using AI agents took
  personal data through an application connected to its systems; it learned of the incident on 10 December, disabled
  the affected access, restored all systems and informed the authorities.

  The data is mainly contact data of customers, former customers, insured persons and injured parties (names, addresses,
  e-mail, phone, birth dates, policyholder numbers) plus a limited amount of claims data; Le Matin, citing the insurer''s
  FAQ, adds banking information. Customer-area passwords were not taken.

  The insurer states no victim count, says investigations continue and warns of phishing and identity abuse; people
  whose claims data was taken get a letter.

  No source names the application, how it was accessed or an actor.

  '
claims:
- text: Criminals used AI agents to take personal data via an application connected to Vaudoise's systems
  kind: claim
  owner: Vaudoise (relayed by blue News / Keystone-SDA)
  source_url: https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498
  passage: Kriminelle haben mithilfe von KI-Agenten über eine mit den Systemen des Versicherers verbundene Anwendung
    personenbezogene Daten entwendet.
- text: Incident known on 10 December, access disabled, authorities informed
  kind: claim
  owner: Vaudoise (relayed by blue News)
  source_url: https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498
  passage: Nach Bekanntwerden des Vorfalls am 10. Dezember habe die Vaudoise die betroffenen Zugänge deaktiviert
    und die zuständigen Behörden informiert.
- text: No customer-area passwords taken
  kind: claim
  owner: Vaudoise (relayed by blue News)
  source_url: https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498
  passage: Passwörter aus dem Kundenbereich seien hingegen nicht entwendet worden.
- text: 'Data classes: names, addresses, e-mail, phone, birth dates, policyholder numbers, limited claims data'
  kind: claim
  owner: Vaudoise (relayed by finews)
  source_url: https://www.finews.ch/news/versicherungen/75179-serie-von-cyberangriffen-schweizer-finanzplatz-maerki-baumann-avaloq-und-abacus-vaudoise-datendiebstahl-kuenstliche-intelligenz
  passage: Bei den gestohlenen Daten handelt es sich hauptsächlich um Namen, Adressen, E-Mail-Adressen, Telefonnummern,
    Geburtsdaten und Versicherungsnehmernummern. In begrenztem Umfang sind auch Informationen aus Schadenmeldungen
    betroffen.
- text: Banking information is also among the data, per the insurer's FAQ
  kind: claim
  owner: Le Matin citing the Vaudoise FAQ
  source_url: https://www.lematin.ch/story/cyberattaque-la-vaudoise-assurances-victime-d-un-vol-de-donnees-par-ia-103690233
  passage: Des informations bancaires figurent également parmi les données concernées, selon la FAQ publiée par
    l’assureur.
evidence:
- quote: Kriminelle haben mithilfe von KI-Agenten über eine mit den Systemen des Versicherers verbundene Anwendung
    personenbezogene Daten entwendet.
  attribution: blue News (Keystone-SDA), relaying Vaudoise
  source_url: https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498
region_nexus: Switzerland (Lausanne insurer)
primary_sector_nexus: indirect (Swiss residents and public-sector staff may be customers; same AI-agent attack wave
  BACS reports)
sector: finance
cves: []
techniques: []
affected_products: []
entity_keys: []
new_entities:
- key: incident:vaudoise-assurances-cyberattack-2026-12
  type: incident
  name: Vaudoise Assurances data theft (December 2026)
  aliases:
  - Vaudoise Cyberangriff
  summary: Theft of customer and claimant data through an application connected to Vaudoise's systems, attributed
    by the company to criminals using AI agents, noticed on 10 December 2026 and disclosed on 22 December (Keystone-SDA
    via blue News, 2026-12-22).
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: HIGH
novelty: new
extended_notes: 'Three outlets relay one company statement, so this is one source. finews frames it as part of a
  series of Swiss financial-sector incidents (Maerki Baumann, Avaloq, Abacus); those are older or covered. No technique
  is assigned because no access method is stated.

  '

# S4#3
title: Axpo confirms theft of Polish customer data and Axpo Group employee names and e-mail addresses
sources:
- url: https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/cyberattack-update--customer-data-in-poland-and-data-of-axpo-gro.html
  publisher: Axpo
  date: '2026-12-22'
  role: primary
- url: https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf
  publisher: Axpo
  date: '2026-12-22'
  role: primary
- url: https://www.nau.ch/news/wirtschaft/axpo-cyberangriff-betrifft-daten-von-mitarbeitenden-67218581
  publisher: Nau.ch (Keystone-SDA)
  date: '2026-12-22'
  role: corroborating
discovery_trace: 'first seen at: home-country press sweep (slice.S4), nau.ch -> pivot: Axpo newsroom listing https://www.axpo.com/ch/de/newsroom/medienmitteilungen.html
  -> primary: Axpo follow-up release and its PDF (dated 22.12.2026)'
summary: 'In a follow-up release of 22 December 2026, Axpo (Switzerland''s largest electricity producer, owned by
  the north-eastern cantons) says customer data in Poland was stolen and that it is informing the affected people,
  and that Axpo Group employee data was also stolen, limited to non-sensitive details such as names and e-mail addresses.

  Axpo says there are no more signs of unauthorised activity in its systems, that it keeps monitoring them with
  external specialists, and that grids, power plants and electricity and gas supply are not affected.

  It gives no vector, actor or volume.

  '
claims:
- text: No further signs of unauthorised activity in Axpo systems
  kind: claim
  owner: Axpo
  source_url: https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/cyberattack-update--customer-data-in-poland-and-data-of-axpo-gro.html
  passage: Es gibt keine Hinweise mehr auf unberechtigte Aktivitäten in unseren Systemen.
- text: Customer data in Poland was stolen
  kind: claim
  owner: Axpo
  source_url: https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/cyberattack-update--customer-data-in-poland-and-data-of-axpo-gro.html
  passage: Es wurden Kundendaten in Polen gestohlen. Axpo informiert derzeit die betroffenen Personen.
- text: Axpo Group employee data (names, e-mail addresses) stolen
  kind: claim
  owner: Axpo
  source_url: https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/cyberattack-update--customer-data-in-poland-and-data-of-axpo-gro.html
  passage: Daten von Mitarbeitenden der Axpo Gruppe wurden ebenfalls gestohlen. Die gestohlenen Daten beschränken
    sich jedoch auf nicht sensible Angaben wie Namen und E-Mail-Adressen.
- text: Grids and power plants not affected
  kind: claim
  owner: Axpo
  source_url: https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/cyberattack-update--customer-data-in-poland-and-data-of-axpo-gro.html
  passage: Netze und Kraftwerke sind nicht betroffen und laufen reibungslos.
- text: Release is dated 22 December 2026
  kind: fact
  owner: Axpo
  source_url: https://www.axpo.com/content/dam/axpo19/master/files-master/261222%20MM%20Axpo%20Cyber%20DE.pdf
  passage: Medienmitteilung 22.12.2026
region_nexus: Switzerland (cantonal-owned energy utility); Poland for customer data
primary_sector_nexus: indirect (energy utility owned by cantons)
sector: energy
cves: []
techniques: []
affected_products: []
entity_keys:
- incident:axpo-cyberattack-2026-12
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: HIGH
novelty: update-of:2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms
extended_notes: 'Meets the reopen condition of the earlier Axpo drops only in part (scope and data classes, no vector).
  The entry states no scope; this adds it. Exposure to the reader: phishing against Axpo staff addresses.

  '

