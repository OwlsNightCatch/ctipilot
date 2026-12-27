---
schema: 1
kind: incident
title: "France's tax authority DGFiP: intrusions through stolen agent and third-party credentials, CNIL notice counts over one million individuals and professionals"
headline: "DGFiP stolen-credential intrusion: CNIL formal notice finds no MFA on two portals, personal PCs, no bulk-query alerts"
summary: >
  France's Direction générale des Finances publiques confirmed on 2026-08-14 that intrusions in
  June and July 2026, using stolen credentials of a DGFiP agent and of an authorised third party,
  were used to view and extract data on 678,000 individuals and businesses. DGFiP says it cut the
  accounts when it detected the intrusions, but its access reviews at the time did not reveal that data had
  been stolen; only investigations opened after the attacker advertised the dataset on 2026-08-12
  established the theft.
  On 2026-12-10 the CNIL made public its formal notice to the ministry over two summer breaches, stating that data of more than one million individuals and professionals was stolen,
  and found no multi-factor authentication on two remote-access portals, agents' personal computers used for access, no segmentation between local services and no alerting on atypical behaviour;
  the ministry has six months to comply.
discovered_at: "2026-08-15T04:47:00Z"
updated_at: "2026-12-11T04:44:40Z"
event_date: 2026-08-14
run_id: 2026-08-15T0412Z-intel
priority: notable
immediate_action: null
tags:
  - data-breach
  - identity
  - organized-crime
regions:
  - europe
sectors:
  - public-sector
  - education
entities:
  - "incident:france-dgfip-tax-breach-2026-08"
  - "actor:zerobytes"
  - "incident:france-education-nationale-agent-training-breach-2026-07"
  - "incident:france-bloctel-breach-2026-08"
  - "actor:cybernox"
  - "actor:epsilon-hacking-collective"
  - "malware:wavestealer"
  - "report:anssi-dgfip-incident-report-2026-09"
techniques:
  - T1078
  - T1199
  - T1119
affected_products: []
cves: []
sources:
  - url: "https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/"
    publisher: "Ministère de l'Économie et des Finances"
    date: 2026-08-14
    role: primary
  - url: "https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885"
    publisher: The Register
    date: 2026-08-14
    role: corroborating
  - url: "https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html"
    publisher: franceinfo
    date: 2026-08-18
    role: primary
  - url: "https://presse.economie.gouv.fr/la-dgccrf-met-en-garde-les-consommateurs-a-la-suite-dune-fuite-de-donnees-sur-bloctel/"
    publisher: "DGCCRF / Ministère de l'Économie et des Finances"
    date: 2026-08-12
    role: primary
  - url: "https://www.occrp.org/en/news/french-authorities-investigate-widespread-government-data-breaches"
    publisher: OCCRP
    date: 2026-08-20
    role: corroborating
  - url: "https://www.zataz.com/cyberattaque-une-rentree-scolaire-sous-tension/"
    publisher: "ZATAZ.COM (Damien Bancal)"
    date: "2026-08-30"
    role: corroborating
  - url: "https://www.radiofrance.fr/francebleu/podcasts/l-invite-ici-mayenne/blocage-des-outils-informatiques-des-professeurs-devraient-manquer-a-l-appel-dans-certaines-classes-selon-le-snes-fsu-6927930"
    publisher: "ICI / France Bleu (Radio France)"
    date: "2026-08-26"
    role: corroborating
  - url: "https://www.zataz.com/cybernox-multiplie-les-revendications-de-fuites-en-france/"
    publisher: "ZATAZ.COM (Damien Bancal)"
    date: "2026-08-07"
    role: corroborating
  - url: "https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/"
    publisher: "ZATAZ.COM (Damien Bancal)"
    date: "2026-09-04"
    role: corroborating
  - url: "https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/"
    publisher: "ZATAZ.COM (Damien Bancal)"
    date: "2026-09-05"
    role: corroborating
  - url: "https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/"
    publisher: "ANSSI (cyber.gouv.fr)"
    date: "2026-09-29"
    role: primary
  - url: "https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html"
    publisher: "The Hacker News"
    date: "2026-09-29"
    role: corroborating
  - url: "https://www.cnil.fr/fr/mise-en-demeure-dgfip"
    publisher: "CNIL"
    date: "2026-12-10"
    role: corroborating
  - url: "https://www.silicon.fr/cybersecurite-1371/fuites-de-donnees-la-cnil-met-la-dgfip-en-demeure-sous-six-231019"
    publisher: "Silicon.fr"
    date: "2026-12-10"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Mercredi 12 et jeudi 13 août 2026, un acteur malveillant a revendiqué des accès illégitimes au système d'information de la Direction générale des Finances publiques (DGFiP), intervenus en juin et juillet 2026, reposant sur des usurpations d'identifiants d'un agent de la DGFIP et d'un tiers habilité."
    publisher: "Ministère de l'Économie et des Finances"
  - quote: "Néanmoins, les contrôles d'accès réalisés à cette occasion n'ont pas permis de détecter que ces intrusions avaient conduit à des vols de données, en raison de la sophistication de l'attaque."
    publisher: "Ministère de l'Économie et des Finances"
  - quote: "Les données susceptibles d'avoir été exfiltrées concernent les agents du ministère ayant exercé en académie depuis 2001."
    publisher: "Ministère de l'Education nationale, quoted by franceinfo"
  - quote: "Pour une partie d'entre eux s'y ajoutent des coordonnées, adresse postale et numéro de téléphone, ainsi que le numéro de sécurité sociale"
    publisher: "Ministère de l'Education nationale, quoted by franceinfo"
  - quote: "Ce système d'information ne contient ni données bancaires, ni mots de passe, ni données relatives aux élèves."
    publisher: "Ministère de l'Education nationale, quoted by franceinfo"
  - quote: "Un accès frauduleux à un compte professionnel a permis à un cybercriminel de récupérer des fichiers contenant 3 millions de numéros de téléphone, dont 600 000 inscrits sur Bloctel."
    publisher: DGCCRF
  - quote: "Full restoration could take around two weeks."
    original: "Le rétablissement complet pourrait nécessiter environ deux semaines."
    publisher: "ZATAZ.COM"
    source_url: "https://www.zataz.com/cyberattaque-une-rentree-scolaire-sous-tension/"
  - quote: "We risk finding ourselves on 1 September with classes lacking teachers in quite a few schools."
    original: "On risque de se retrouver au 1ᵉʳ septembre avec des classes sans professeurs dans pas mal d'établissements scolaires"
    publisher: "ICI / France Bleu (Radio France)"
    source_url: "https://www.radiofrance.fr/francebleu/podcasts/l-invite-ici-mayenne/blocage-des-outils-informatiques-des-professeurs-devraient-manquer-a-l-appel-dans-certaines-classes-selon-le-snes-fsu-6927930"
  - quote: "These hacks must be treated as claims published by Cybernox. A line displayed on an underground forum does not demonstrate that an organization itself suffered a full intrusion. (translated from French)"
    original: "Ces piratages doivent être traités comme des revendications publiées par Cybernox. Une ligne affichée sur un forum clandestin ne démontre pas qu'une organisation a elle-même subi une intrusion totale."
    publisher: "ZATAZ.COM"
    source_url: "https://www.zataz.com/cybernox-multiplie-les-revendications-de-fuites-en-france/"
  - quote: "the first suspect was arrested on 18 August. Aged 18 and resident in the Paris region, he is suspected of having taken part in the cyberattacks against the tax administration and of belonging to"
    original: "le premier suspect a été arrêté le 18 août. Âgé de 18 ans et domicilié en région parisienne, il est soupçonné d’avoir participé aux cyberattaques contre l’administration fiscale et d’appartenir à"
    publisher: "ZATAZ.COM (Damien Bancal)"
    source_url: "https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/"
  - quote: "A second suspect was arrested on 26 August. He is a minor under 16."
    original: "Un deuxième suspect a été arrêté le 26 août. Il s’agit d’un mineur âgé de moins de 16 ans."
    publisher: "ZATAZ.COM (Damien Bancal)"
    source_url: "https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/"
  - quote: "After his police custody, he was released."
    original: "Après sa garde à vue, il a été libéré."
    publisher: "ZATAZ.COM (Damien Bancal)"
    source_url: "https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/"
  - quote: "Neither of these exfiltration waves was detected, either by DGFiP's monitoring or by ANSSI's (translated from French)"
    original: "Aucune de ces deux vagues d’exfiltration n’a été détectée, ni par les moyens de supervision de la DGFiP ni par ceux de l’ANSSI"
    publisher: "ANSSI"
    source_url: "https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/"
  - quote: "The illegitimate recovery of these credentials followed their use on personal equipment, coupled with the absence of strong authentication on the portals giving access to sensitive resources (translated from French)"
    original: "La récupération illégitime de ces identifiants est consécutive à leur utilisation sur des équipements personnels couplée à l’absence d’authentification forte sur les portails donnant accès à des ressources sensibles."
    publisher: "ANSSI"
    source_url: "https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/"
  - quote: "The reset addressed the alert on PIGP but did not terminate the attacker's open session on ADER."
    publisher: "The Hacker News"
    source_url: "https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html"
verification: multi-source
sourcing_note: >
  The confirmed facts come from the Ministry of Economy and Finance's statement on its own
  incident, ANSSI's incident report and The Hacker News's reading of it, the CNIL's formal notice
  and the Paris prosecutor's office as ZATAZ reports it. The attacker's claims of more than two
  million taxpayers' data, a multi-factor-authentication bypass and retained access are
  press-reported assertions; the government disputed the retained-access claim and its statement
  addresses neither of the others.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 1
watchlist_hit: false
actions: []
updates:
  - at: "2026-08-21T06:45:00Z"
    run_id: 2026-08-21T0410Z-intel
    type: update
    summary: >
      ZeroBytes, the actor behind the DGFiP tax-authority intrusion this pipeline covered on
      2026-08-15, publicly claimed on 18 August to have taken 346 million raw lines from France's
      Ministry of National Education. Contacted directly by franceinfo, the minister's office
      confirmed the claim corresponds to the fraudulent intrusion the ministry had already disclosed
      on 31 July, and the ministry's own account of the exposed data adds a detail the earlier
      coverage did not carry: identity and professional information for staff who worked in an
      académie since 2001, with postal address, telephone number and French social-security number for
      a subset. The system holds no banking data, no passwords and no student data, and the ministry
      is continuing technical work on the actor's separate claim to hold student records. Separately,
      a third French government service lost 3 million phone numbers to a fraudulently accessed
      professional account — with no actor named by any source.
    fields:
      - entities
      - evidence
      - references
      - sectors
      - sources
      - body
    merged_from: 2026-08-21/zerobytes-france-education-ministry-bloctel-unattributed
  - at: "2026-08-31T05:55:00Z"
    run_id: 2026-08-31T0411Z-intel
    type: update
    summary: >
      The Ministry of National Education's precautionary access shutdown at affected académies is
      still disrupting the 2026 school-year start more than a month after the intrusion: as of
      2026-08-30, Toulouse and Nantes remain significantly impacted, with professional mailboxes
      and family access to digital workspaces cut and academies falling back to paper and phone
      procedures. Teacher unions warn some classes may begin September without an assigned teacher
      because substitute-assignment orders are sent by email.
    fields: [entities, sources, evidence, body]
  - at: "2026-09-02T04:55:00Z"
    run_id: 2026-09-02T0411Z-intel
    type: update
    summary: >
      ZATAZ reported on 2026-08-07 that the actor Cybernox claimed, jointly with a second handle,
      to have leaked a database tied to Bloctel containing exactly 3,032,386 phone numbers — a
      claim matching DGCCRF's 2026-08-12 disclosure of a leak affecting roughly 3 million phone
      numbers, 600,000 of them Bloctel registrants, in both scale and timing. Neither DGCCRF nor
      ZATAZ confirms Cybernox as the actor behind the DGFiP-adjacent Bloctel incident; this is a
      plausible correlation, not a confirmed attribution.
    fields: [entities, sources, evidence, body]
  - at: "2026-09-06T04:55:00Z"
    run_id: 2026-09-06T0409Z-intel
    type: update
    summary: >
      France's Paris public prosecutor's office confirms two suspects tied to ZeroBytes were
      arrested in August 2026 over the campaign this entry tracks: an 18-year-old ("ChatNoir"), a
      presumed Epsilon-collective co-founder previously tied to the Free/LDLC/BFM-TV/RMC
      breaches, remanded in pretrial detention; and a 15-year-old ("Casquette"), released without
      charge pending forensic analysis of seized devices. The prosecutor's office names further
      claimed victims beyond this cluster's already-tracked DGFiP/Éducation nationale/Bloctel
      thread (France Travail, the French Handball Federation, Intermarché, SFR, Bureau Vallée,
      Pulsy). A third alias, xMetah, was not arrested and is suspected of a further leak posted
      after the arrests: the arrests have not ended the campaign.
    fields: [updated_at, entities, sources, evidence, body]
  - at: "2026-09-30T04:52:00Z"
    run_id: 2026-09-30T0404Z-intel
    type: update
    summary: >
      ANSSI published its incident report on the DGFiP intrusions on 2026-09-29. It names three failures: staff
      credentials stolen from personal equipment and used on portals with no strong authentication, sensitive
      applications reachable from the inter-ministry network without segmentation, and detection gaps at both DGFiP
      and ANSSI; The Hacker News, reading the full report, adds that the attack was unsophisticated, which is the
      opposite of the ministry's August explanation for the missed theft.
    fields: [title, summary, entities, techniques, sources, evidence, body]
  - at: "2026-12-11T04:44:40Z"
    run_id: 2026-12-11T0355Z-intel
    type: update
    summary: >
      The CNIL made public on 2026-12-10 its formal notice to the French finance ministry over the two
      summer DGFiP breaches, stating that data of more than one million individuals and professionals was
      stolen where DGFiP's August statement counted 678,000. It found no multi-factor authentication on
      two portals, personal computers used for access, no segmentation and no alerting, and gave the
      ministry six months to comply.
    fields: [body, headline, sources, summary, title, priority]
  - at: "2026-12-13T15:10:11Z"
    run_id: 2026-12-13T1406Z-audit
    type: correction
    summary: >
      The earlier statement that the cluster involved no malware is corrected: the CNIL found spyware on
      agents' personal computers, and ANSSI's report, as The Hacker News reads it, points to infostealers
      for the DGFiP staff passwords. Uncited comparisons with Education Ministry and Żabka accounts and a
      three-case detection claim are removed (ANSSI names the ministry only as a third party from which
      lateral movement occurred), and the ten-year maximum is tied to the possible criminal-association
      charge.
    fields: [body, sourcing_note]
  - at: "2026-12-20T15:15:13Z"
    run_id: 2026-12-20T1406Z-audit
    type: correction
    summary: >
      Four statements corrected: the ministry names credential misuse but does not say no vulnerability
      was exploited, the edges-only sensor placement and the missing application-log access are The Hacker News's account, ZATAZ's victim list does not
      name Zéro Logement Vacant, and ZATAZ calls xMetah the gang's third man rather than an uninvolved
      individual.
    fields: [body, entities]
  - at: "2026-12-27T15:02:57Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    summary: >
      The CNIL's formal notice names the missing multi-factor authentication on two remote portals as one
      of the DGFiP's security failures.
    fields: [body]
migrated_from: null
---

France's Ministry of Economy and Finance confirmed on 2026-08-14 that a malicious actor had obtained illegitimate access to the information system of the Direction générale des Finances publiques — the national tax authority — during June and July 2026, on the basis of credential impersonation of a DGFiP agent and of an authorised third party ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)). Investigations conducted since 2026-08-12 established that before the accesses were cut, they had been used to view and extract data on a total of 678,000 individuals and businesses: tax data including the reference taxable income, the family quotient and the withholding-tax rate, and for companies the registered name and SIREN identifier, along with cadastral data on the addresses and surface areas of properties. DGFiP states that users' own *Espaces Finances publiques* accounts were not compromised, and it notified the CNIL as soon as the data theft was identified ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)).

By the ministry's account, DGFiP detected the intrusions and immediately cut off every account involved, and the access reviews carried out at that point did not reveal that data had been taken ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)). ANSSI's later report qualifies that: neither exfiltration wave was detected by DGFiP's or ANSSI's monitoring ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)), and a June password reset left one attacker session open on a second portal ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). What surfaced the exfiltration was external: an actor using the alias ZeroBytes advertised the dataset on a cybercrime forum on 2026-08-12 ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/) · [The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885)). ZeroBytes claimed data on more than 2 million taxpayers, access through stolen credentials and a multi-factor-authentication bypass, and retained access to DGFiP's systems, which it offered for sale; DGFiP disputed the retained-access claim the following day ([The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885)).

The ministry describes the access as resting on the misuse of a DGFiP agent's and an authorised third party's credentials and names no software flaw ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)); by The Hacker News's reading of ANSSI's report, the DGFiP staff passwords were probably taken by infostealer malware from computers DGFiP did not manage ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)).

**Triage:** a legitimate tax-administration account queries citizen and business records all day, so record access is not the signal. The discriminators are volume and shape against that account's own baseline — sustained bulk retrieval or export where the role's normal pattern is individual case lookups, activity outside the agent's working hours, and an authorised third-party account reaching record classes its contracted purpose never needed.

**Defender takeaway:** cutting the compromised accounts is containment, not scoping. When a government record system is reached through valid credentials, the question that decides the incident's real size is what those sessions *read and exported* — bulk-query and export volumes per account, off-hours retrieval patterns, third-party accounts operating outside their normal scope — and that question has to be answered from query and data-access telemetry, not from the access-control review that follows an account takedown. An organisation that only verifies the accounts are closed can close an incident that is still open.

## Update — 2026-08-21T06:45:00Z

The earlier entry recorded that France's Direction générale des Finances publiques confirmed intrusions in June and July 2026 using stolen credentials of a DGFiP agent and of an authorised third party, and that only the attacker's sale listing — two months later — established that data on 678,000 individuals and businesses had gone. The delta is that the same actor's footprint now reaches a second French government system, and that the ministry involved has put its own words to what was taken.

**The Education Ministry link.** ZeroBytes claimed on 18 August to have absorbed 346 million raw lines from the Ministry of National Education some weeks earlier, asserting it had been detected but not cut off. Contacted directly by franceinfo, the minister's office confirmed the claim corresponds to the fraudulent intrusion into one of its information systems that the ministry had already announced on 31 July ([franceinfo, 2026-08-18](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html)). The linkage of the two thefts to one actor comes from French media reporting rather than from any authority, and this entry carries it at that weight.

What the ministry itself said about the data is the materially new fact. The information at risk concerns ministry staff who worked in an académie since 2001 — identity elements and professional information, status and functions — and for a portion of them the ministry adds contact details, postal address, telephone number and the French social-security number. It also draws a boundary: that information system contains no banking data, no passwords and no student data ([franceinfo, 2026-08-18](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html)). On the actor's separate assertion to hold student records, the ministry's position is that its technical examination continues — pending, not a denial. The social-security-number exposure is a detail the earlier DGFiP-only coverage did not carry, and it changes the downstream risk for the affected staff from contactability to identity fraud.

**The third breach, and why it is not part of this story.** In the same period France's consumer-protection directorate disclosed a separate incident: "Un accès frauduleux à un compte professionnel a permis à un cybercriminel de récupérer des fichiers contenant 3 millions de numéros de téléphone, dont 600 000 inscrits sur Bloctel" — a fraudulent access to a professional account let a cybercriminal retrieve files containing 3 million phone numbers, 600,000 of them registered on the Bloctel telemarketing opt-out list ([DGCCRF, 2026-08-12](https://presse.economie.gouv.fr/la-dgccrf-met-en-garde-les-consommateurs-a-la-suite-dune-fuite-de-donnees-sur-bloctel/)). DGCCRF states no personal data such as name or address was disclosed, that the compromised account was blocked as soon as the incident was noticed and all professional accounts subsequently reviewed, and that the Bloctel database itself was not compromised.

It is worth being explicit about what is *not* established, because the opposite was circulating: no source names an actor for Bloctel, and none ties it to ZeroBytes. The "same hacker" claim in international coverage rests on media reports tying one hacker to the tax and Education systems only ([OCCRP, 2026-08-20](https://www.occrp.org/en/news/french-authorities-investigate-widespread-government-data-breaches)). Nor does any source describe one investigation spanning all three; the national anti-cybercrime unit is placed on the DGFiP breach.

**Triage:** across the intrusions where a mechanism is stated at all, the access is a legitimate account used by someone who should not have it — an agent's and an authorised third party's credentials at DGFiP, a professional account at DGCCRF. No source names an exploited vulnerability or a CVE anywhere in this cluster, and the spyware in the DGFiP case ran on agents' personal computers, outside the administration's own endpoints ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)). The discriminator is behavioural on the identity plane: a valid account performing bulk record retrieval at a volume and rate no human workflow generates, from a session that is otherwise unremarkable. The DGFiP case established the harder half of the problem — its own post-intrusion access reviews, run when the accounts were cut, did not reveal that data had already been taken. The Education Ministry case adds the same shape from the other side: the actor's claim to have been detected without being evicted is unaddressed by the ministry's published statements.

**Defender takeaway:** for an administration whose exposure runs through authorised third parties, the control this cluster points at, beside the missing multi-factor authentication that the CNIL later named ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)), is **egress volume accounting on legitimate sessions** — knowing what a normal day's record access looks like per account and per third-party integration, so that a bulk export is visible while it happens rather than when a listing appears for sale. Two months elapsed between the DGFiP intrusions and the discovery that data had gone, and the discovery came from the criminal market, not from the victim. Where a third-party account holds query access to a personal-data system, the reviewable question is whether anyone would notice that account reading a hundred thousand records, and at DGFiP the answer was no: the theft surfaced only when the data was offered for sale.

## Update — 2026-08-31T05:55:00Z

The delta here is operational, not technical. The Ministry of National Education's precautionary decision to cut network and mailbox access for affected académies, taken after the intrusion this entry already tracks, is still causing real disruption to the 2026 school-year start more than a month later. As of 2026-08-30, most académies report normal access restored, but Toulouse and Nantes remain significantly impacted: at Toulouse, professional mailboxes and applications stay cut "until further notice," family access to the digital workspace is also suspended, the rector describes it as an unprecedented start of term, and "full restoration could take around two weeks" — all translated from French ([ZATAZ.COM, 2026-08-30](https://www.zataz.com/cyberattaque-une-rentree-scolaire-sous-tension/)) — with the digital workspace targeted for relaunch on 7 September. Because substitute-teacher assignment orders are sent by email, the mailbox shutdown has left some substitute and contract teachers without an assigned school before term starts; teacher unions warn some classes may open in September with no assigned teacher: "we risk finding ourselves on 1 September with classes lacking teachers in quite a few schools" (translated from French) ([Thomas Cabioch, SNES-FSU Mayenne, via ICI/France Bleu, 2026-08-26](https://www.radiofrance.fr/francebleu/podcasts/l-invite-ici-mayenne/blocage-des-outils-informatiques-des-professeurs-devraient-manquer-a-l-appel-dans-certaines-classes-selon-le-snes-fsu-6927930)). Toulouse has fallen back to paper timetables and phone or messaging-app communication with families ([ZATAZ.COM, 2026-08-30](https://www.zataz.com/cyberattaque-une-rentree-scolaire-sous-tension/)). The ministry states payroll will still be paid on the usual schedule, and the Toulouse rector separately states all students will be accommodated in schools on the planned dates, allowing for possible last-minute adjustments — both translated from French ([ZATAZ.COM, 2026-08-30](https://www.zataz.com/cyberattaque-une-rentree-scolaire-sous-tension/)).

**Defender takeaway:** a precautionary, security-driven access shutdown following a breach can itself become the primary operational-impact event, particularly where downstream HR and scheduling workflows — payroll routing, staff assignment, credential issuance — have no offline fallback built in. That is a business-continuity gap worth stress-testing before an incident forces the exercise, not during one: identify which HR and scheduling processes depend on email or a single digital workspace with no manual fallback, and pre-stage the paper or phone alternative for exactly the window between detection and full restoration.

## Update — 2026-09-02T04:55:00Z

A plausible, unconfirmed link has surfaced for the third breach this entry has so far declined to attribute. ZATAZ reported on 2026-08-07 — five days before DGCCRF's public warning — that an actor using the handle Cybernox, jointly with a second handle presented as "don't call me," claimed to have leaked a database tied to Bloctel, France's telemarketing opt-out registry, containing exactly 3,032,386 phone numbers ([ZATAZ.COM, 2026-08-07](https://www.zataz.com/cybernox-multiplie-les-revendications-de-fuites-en-france/)). That figure and timing are consistent with DGCCRF's own disclosure of a leak affecting roughly 3 million phone numbers, 600,000 of them Bloctel registrants, taken via a fraudulently accessed professional account. ZATAZ's own reporting is explicit that this does not establish attribution: "these hacks must be treated as claims published by Cybernox. A line displayed on an underground forum does not demonstrate that an organization itself suffered a full intrusion" (translated from French) ([ZATAZ.COM, 2026-08-07](https://www.zataz.com/cybernox-multiplie-les-revendications-de-fuites-en-france/)). Neither DGCCRF nor ZATAZ names Cybernox as the actor behind the DGFiP-adjacent Bloctel incident, so this entry records the correlation without upgrading it to attribution.

## Update — 2026-09-06T04:55:00Z

France's Paris public prosecutor's office confirms two arrests in the ZeroBytes cluster covered above. The first suspect, an 18-year-old resident of the Paris region, was arrested on 2026-08-18, is suspected of participating in the cyberattacks against the tax administration and of belonging to ZeroBytes, and was placed under judicial examination and pretrial detention two days later ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)). ZATAZ identifies him under the handle "ChatNoir," a presumed co-founder of the earlier Epsilon hacking collective, whose name already appears in prior proceedings tied to intrusions at Free, LDLC and the hijacked broadcast accounts of BFM-TV and RMC ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)). Epsilon's own 2023-2024 breaches separately include a database of more than four million Sport 2000 customer records, and the collective has been associated with WaveStealer, an infostealer sold cheaply on Telegram and Discord that harvests locally-stored credentials and session cookies ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)). A second suspect, a minor under 16, was arrested on 2026-08-26; after his police custody, he was released, with his computer equipment seized for forensic analysis ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)). ZATAZ names him under the handle "Casquette," aged 15, and describes him as a known associate of ChatNoir ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)). The first suspect is charged with unauthorized access to and persistence in an automated data-processing system containing personal data, an offence aggravated by acting as part of an organized group, alongside data modification, extraction, transmission and reproduction offences, and a possible charge of criminal association in preparation of an offence punishable by up to ten years' imprisonment; the investigation into a criminal association is ongoing ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)). The second suspect was released without indictment at this stage, pending the forensic analysis of his seized devices ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)).

The prosecutor's office's own victim list extends materially beyond the DGFiP, Éducation nationale and Bloctel cases covered above: France Travail, the French Handball Federation, Intermarché, SFR, Bureau Vallée and Pulsy are named by the prosecutor, as ZATAZ reports, among the victims of attacks attributed to the group ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)). ZATAZ's own alias-mapping (built on account histories, observed relationships between users, pseudonym changes and overlapping activity periods rather than resemblance alone) traces the first suspect to a cluster of aliases including Saturne, near, Nears, ChatNoir7331 and blackcat, and the second to a separate cluster converging on xMetah, xReyna and F7001 ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)) — yet the same source calls xMetah the gang's "third man", whose account was not shut (see below), so this alias cluster's membership is itself unsettled. The timing corroborates the arrests: a message on the cluster's own forum records that "ChatNoir" stopped communicating around 18–19 August, matching his arrest window, and several ZeroBytes-adjacent forum accounts were subsequently banned or closed ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)). Neither correlation by itself proves which individual controlled which account.

The arrests have not ended the campaign. The alias xMetah was not arrested, and ZATAZ assesses him as very likely responsible for a further data-leak post made on 2026-09-01, after both arrests ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)). That single fact is the operational takeaway: a loosely affiliated, multi-alias extortion cluster can lose two members to arrest, including one identified as a co-founder of its predecessor collective, and continue publishing new leaks days later under a surviving alias. Law-enforcement disruption of one identity is not disruption of the cluster.

**Defender takeaway:** treat an arrest announcement against a named handle as a partial disruption signal, not a closure signal, for any ongoing extortion or leak campaign attributed to a multi-alias cluster: continue monitoring for fresh claims under the cluster's other known or newly surfacing aliases rather than standing down a watch once one member is in custody.

## Update — 2026-09-30T04:52:00Z

France's ANSSI delivered its incident report on the DGFiP intrusions to the Prime Minister on 2026-09-24 and published it on 2026-09-29. It reconstructs two exfiltration waves between May and August 2026, one against the impots.gouv.fr platform and one against land-registry data, and names three failures ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)).

**Identity.** The attackers stole and used legitimate DGFiP staff credentials; ANSSI ties the theft to those credentials having been used on personal equipment, combined with the absence of strong authentication on the portals that reach sensitive resources ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)). The Hacker News, reading the full report, adds that the passwords were probably taken by infostealer malware from computers DGFiP did not manage, that two portals asked for a password only, and that the accounts held no special privileges yet could reach a large amount of data ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)).

**Architecture.** Sensitive applications were exposed on the Internet, or reachable from the inter-ministry network without segmentation, which allowed lateral movement from a third-party body's resources, in this case the Education ministry ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)).

**Detection.** Neither wave was detected by DGFiP's or ANSSI's monitoring: DGFiP's teams did not supervise one of the portals used to exfiltrate and nothing correlated the suspicious signals ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)), and The Hacker News reports that ANSSI's sensors sit only at the inter-ministry network's entry and exit points and the Internet, without access to application logs ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). The Hacker News reports that the data was pulled from the E-Contact tool through the second portal using automated scraping tools that copy data page by page ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)), that a June password reset addressed the alert on the first portal but did not end the attacker's open session on the second, so data kept flowing for almost 16 more hours, and that no alert fired on data volume or per-user request counts, including the 11 GB moved in three days ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). It adds that the land-registry route went through a partner portal whose emailed one-time code was bypassed after a land surveyor's computer at a private firm was possibly compromised ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). It also reports that ANSSI's report calls the attack unsophisticated, which contrasts with the ministry's August statement that the theft escaped detection because of the attack's sophistication ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)).

**Recommendations.** As summarised by The Hacker News, ANSSI recommends revoking every active session on all applications whenever a password is reset, reviewing a compromised account's activity from the likely date of compromise, using multifactor authentication whose second factor survives password theft (an emailed code is not enough if the same password opens the mailbox), monitoring every business application in a SIEM with quotas on records, requests and data volume, and refusing personal devices for work resources ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). ANSSI's own page says an action plan addressing the exploited failures has been agreed with DGFiP ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)).

**Triage:** night-time logins, VPN or foreign-address connections and large volumes each cause false alarms alone; The Hacker News reports ANSSI's view that combined with a per-user request count they could have raised an alert ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)).

**Defender takeaway:** a password-reset runbook has to end every active session on every portal, not only the one that alerted, and each business application needs per-user request and volume limits that alert on their own.

## Update — 2026-12-11T04:44:40Z

On 2026-12-10 the CNIL made public its formal notice (mise en demeure) to the ministry over two data breaches of summer 2026, at the e-contacts application and the professional cadastral-data server, and states that fiscal and cadastral data of more than one million individuals and professionals were stolen ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)); the ministry's August statement counted 678,000 individuals and businesses ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)). The CNIL's president gave the ministry six months to comply ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)).

The findings are failures of control, not a new technique. The CNIL found that DGFiP applied none of the retention periods defined for e-contacts, that two remote-access portals lacked multi-factor authentication, that agents could use personal computers to reach ministry applications, which let the attacker install spyware on those devices and take over several agent accounts, that the lack of segmentation between local services let the attacker reach taxpayer data across the whole national territory, that part of the e-contacts requests were not traced, and that no alerting could detect atypical behaviour on the two portals and on e-contacts ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)).

Silicon.fr, reading the decision, adds that nearly thirty agent accounts were compromised, some through infostealer malware on agents' personal computers, and that on the professional cadastral-data server (SPDC) the attacker took over the account of a chartered surveyor whose mailbox it controlled, protected by a password and a one-time code sent by e-mail, which the CNIL president's decision says cannot count as a possession factor ([Silicon.fr, 2026-12-10](https://www.silicon.fr/cybersecurite-1371/fuites-de-donnees-la-cnil-met-la-dgfip-en-demeure-sous-six-231019)). It also reports 1.42 million queries to the SPDC between 2026-07-28 and 2026-08-09, 82 a minute for 12 days, without an alert, DGFiP learning of the attack from the attacker's own claim ([Silicon.fr, 2026-12-10](https://www.silicon.fr/cybersecurite-1371/fuites-de-donnees-la-cnil-met-la-dgfip-en-demeure-sous-six-231019)).

## Correction — 2026-12-13T15:10:11Z

The section of 2026-08-21 said the cluster involved no malware. The CNIL found that agents could reach ministry applications from personal computers, which let the attacker install spyware on those devices and take over several agent accounts ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)), and The Hacker News, reading ANSSI's report, says the DGFiP staff passwords were probably taken by infostealer malware from computers DGFiP did not manage ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). ANSSI names the Education Ministry only as a third party from which lateral movement occurred, no cited source compares the DGFiP access path with a Żabka supplier account, and of the French cases only DGFiP's is documented as going undetected while data was taken ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)).

The ten-year maximum ZATAZ reports belongs to the offence prepared under the possible criminal-association charge, not to the charges together ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)). OCCRP's account links media reports tying one hacker to the tax and Education systems and does not describe a French broadcast report ([OCCRP, 2026-08-20](https://www.occrp.org/en/news/french-authorities-investigate-widespread-government-data-breaches)).

## Correction — 2026-12-20T15:15:13Z

The ministry's statement of 2026-08-14 says the access rested on the misuse of a DGFiP agent's and an authorised third party's credentials ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)); it does not say that no vulnerability was exploited, and ANSSI's report attributes the compromise to weaknesses in three areas ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)). That ANSSI's sensors sit only at the inter-ministry network's edges, without access to application logs, is The Hacker News's account ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)), not a statement on ANSSI's page. The prosecutor's victim list as ZATAZ reports it does not name Zéro Logement Vacant ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)), and ZATAZ calls xMetah the gang's "third man", not an uninvolved individual ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)).

## Correction — 2026-12-27T15:02:57Z

The CNIL's formal notice names the missing multi-factor authentication on two remote portals as one of the DGFiP's security failures ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)). The takeaway of 21 August had set authentication aside in favour of monitoring export volumes: both controls apply. The substitute teachers affected by the mailbox shutdown were waiting for their assigned school, not for school days.
