# review entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 14/14, evidence 15/15, updates 7/8, sections 5/8 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "France's tax authority DGFiP: intrusions through stolen agent and third-party credentials, CNIL notice counts over one million individuals and professionals"
    5  headline: "DGFiP stolen-credential intrusion: CNIL formal notice finds no MFA on two portals, personal PCs, no bulk-query alerts"
    6  summary: >
    7    France's Direction générale des Finances publiques confirmed on 2026-08-14 that intrusions in
    8    June and July 2026, using stolen credentials of a DGFiP agent and of an authorised third party,
    9    were used to view and extract data on 678,000 individuals and businesses. DGFiP says it cut the
   10    accounts when it detected the intrusions, but its access reviews at the time did not reveal that data had
   11    been stolen; only investigations opened after the attacker advertised the dataset on 2026-08-12
   12    established the theft.
   13    On 2026-12-10 the CNIL made public its formal notice to the ministry over two summer breaches, stating that data of more than one million individuals and professionals was stolen,
   14    and found no multi-factor authentication on two remote-access portals, agents' personal computers used for access, no segmentation between local services and no alerting on atypical behaviour;
   15    the ministry has six months to comply.
   16  discovered_at: "2026-08-15T04:47:00Z"
   17  updated_at: "2026-12-11T04:44:40Z"
   18  event_date: 2026-08-14
   19  run_id: 2026-08-15T0412Z-intel
   20  priority: notable
   21  immediate_action: null
   22  tags:
   23    - data-breach
   24    - identity
   25    - organized-crime
   26  regions:
   27    - europe
   28  sectors:
   29    - public-sector
   30    - education
   31  entities:
   32    - "incident:france-dgfip-tax-breach-2026-08"
   33    - "actor:zerobytes"
   34    - "incident:france-education-nationale-agent-training-breach-2026-07"
   35    - "incident:france-bloctel-breach-2026-08"
   36    - "actor:cybernox"
   37    - "actor:epsilon-hacking-collective"
   38    - "malware:wavestealer"
   39    - "report:anssi-dgfip-incident-report-2026-09"
   40  techniques:
   41    - T1078
   42    - T1199
   43    - T1119
   44  affected_products: []
   45  cves: []
   46  sources:
        … 14 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 47-102
  103  closed_sources: []
  104  evidence:
        … 15 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 105-151
  152  verification: multi-source
  153  sourcing_note: >
  154    The confirmed facts come from the Ministry of Economy and Finance's statement on its own
  155    incident, ANSSI's incident report and The Hacker News's reading of it, the CNIL's formal notice
  156    and the Paris prosecutor's office as ZATAZ reports it. The attacker's claims of more than two
  157    million taxpayers' data, a multi-factor-authentication bypass and retained access are
  158    press-reported assertions; the government disputed the retained-access claim and its statement
  159    addresses neither of the others.
  160  confidence: high
  161  references: []
  162  deep_dive: false
  163  deep_dive_category: null
  164  org_triage: null
  165  classification:
  166    reliability: A
  167    credibility: 1
  168  watchlist_hit: false
  169  actions: []
  170  updates:
  171  … 2026-08-21T06:45:00Z update: ZeroBytes, the actor behind the DGFiP tax-authority intrusion this pipeline covered on 2026-08-15, publicly claimed on 18 August to have taken 346 million raw lines from France's Ministry of National Education. Contacted directly by franceinfo, the minister's office confirmed the claim corresponds to the fraudulent intrusion the ministry had already disclosed on 31 July, and the ministry's own account of the exposed data adds a detail the earlier coverage did not carry: identity and professional information for staff who worked in an académie since 2001, with postal address, telephone number and French social-security number for a subset. The system holds no banking data, no passwords and no student data, and the ministry is continuing technical work on the actor's separate claim to hold student records. Separately, a third French government service lost 3 million phone numbers to a fraudulently accessed professional account — with no actor named by any source.
  194  … 2026-08-31T05:55:00Z update: The Ministry of National Education's precautionary access shutdown at affected académies is still disrupting the 2026 school-year start more than a month after the intrusion: as of 2026-08-30, Toulouse and Nantes remain significantly impacted, with professional mailboxes and family access to digital workspaces cut and academies falling back to paper and phone procedures. Teacher unions warn some classes may begin September without an assigned teacher because substitute-assignment orders are sent by email.
  205  … 2026-09-02T04:55:00Z update: ZATAZ reported on 2026-08-07 that the actor Cybernox claimed, jointly with a second handle, to have leaked a database tied to Bloctel containing exactly 3,032,386 phone numbers — a claim matching DGCCRF's 2026-08-12 disclosure of a leak affecting roughly 3 million phone numbers, 600,000 of them Bloctel registrants, in both scale and timing. Neither DGCCRF nor ZATAZ confirms Cybernox as the actor behind the DGFiP-adjacent Bloctel incident; this is a plausible correlation, not a confirmed attribution.
  216  … 2026-09-06T04:55:00Z update: France's Paris public prosecutor's office confirms two suspects tied to ZeroBytes were arrested in August 2026 over the campaign this entry tracks: an 18-year-old ("ChatNoir"), a presumed Epsilon-collective co-founder previously tied to the Free/LDLC/BFM-TV/RMC breaches, remanded in pretrial detention; and a 15-year-old ("Casquette"), released without charge pending forensic analysis of seized devices. The prosecutor's office names further claimed victims beyond this cluster's already-tracked DGFiP/Éducation nationale/Bloctel thread (France Travail, the French Handball Federation, Intermarché, SFR, Bureau Vallée, Pulsy). A third alias, xMetah, was not arrested and is suspected of a further leak posted after the arrests: the arrests have not ended the campaign.
  230  … 2026-09-30T04:52:00Z update: ANSSI published its incident report on the DGFiP intrusions on 2026-09-29. It names three failures: staff credentials stolen from personal equipment and used on portals with no strong authentication, sensitive applications reachable from the inter-ministry network without segmentation, and detection gaps at both DGFiP and ANSSI; The Hacker News, reading the full report, adds that the attack was unsophisticated, which is the opposite of the ministry's August explanation for the missed theft.
  240  … 2026-12-11T04:44:40Z update: The CNIL made public on 2026-12-10 its formal notice to the French finance ministry over the two summer DGFiP breaches, stating that data of more than one million individuals and professionals was stolen where DGFiP's August statement counted 678,000. It found no multi-factor authentication on two portals, personal computers used for access, no segmentation and no alerting, and gave the ministry six months to comply.
  250  … 2026-12-13T15:10:11Z correction: The earlier statement that the cluster involved no malware is corrected: the CNIL found spyware on agents' personal computers, and ANSSI's report, as The Hacker News reads it, points to infostealers for the DGFiP staff passwords. Uncited comparisons with Education Ministry and Żabka accounts and a three-case detection claim are removed (ANSSI names the ministry only as a third party from which lateral movement occurred), and the ten-year maximum is tied to the possible criminal-association charge.
  261    - at: "2026-12-20T15:15:13Z"
  262      run_id: 2026-12-20T1406Z-audit
  263      type: correction
  264      summary: >
  265        Four statements corrected: the ministry names credential misuse but does not say no vulnerability
  266        was exploited, the ANSSI sensor placement is The Hacker News's account, ZATAZ's victim list does not
  267        name Zéro Logement Vacant, and ZATAZ calls xMetah the gang's third man rather than an uninvolved
  268        individual.
  269      fields: [body, entities]
  270  migrated_from: null
  271  ---
  272  
  273  France's Ministry of Economy and Finance confirmed on 2026-08-14 that a malicious actor had obtained illegitimate access to the information system of the Direction générale des Finances publiques — the national tax authority — during June and July 2026, on the basis of credential impersonation of a DGFiP agent and of an authorised third party ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)). Investigations conducted since 2026-08-12 established that before the accesses were cut, they had been used to view and extract data on a total of 678,000 individuals and businesses: tax data including the reference taxable income, the family quotient and the withholding-tax rate, and for companies the registered name and SIREN identifier, along with cadastral data on the addresses and surface areas of properties. DGFiP states that users' own *Espaces Finances publiques* accounts were not compromised, and it notified the CNIL as soon as the data theft was identified ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)).
  274  
  275  By the ministry's account, DGFiP detected the intrusions and immediately cut off every account involved, and the access reviews carried out at that point did not reveal that data had been taken ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)). ANSSI's later report qualifies that: neither exfiltration wave was detected by DGFiP's or ANSSI's monitoring ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)), and a June password reset left one attacker session open on a second portal ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). What surfaced the exfiltration was external: an actor using the alias ZeroBytes advertised the dataset on a cybercrime forum on 2026-08-12 ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/) · [The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885)). ZeroBytes claimed data on more than 2 million taxpayers, access through stolen credentials and a multi-factor-authentication bypass, and retained access to DGFiP's systems, which it offered for sale; DGFiP disputed the retained-access claim the following day ([The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885)).
  276  
  277  The ministry describes the access as resting on the misuse of a DGFiP agent's and an authorised third party's credentials and names no software flaw ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)); by The Hacker News's reading of ANSSI's report, the DGFiP staff passwords were probably taken by infostealer malware from computers DGFiP did not manage ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)).
  278  
  279  **Triage:** a legitimate tax-administration account queries citizen and business records all day, so record access is not the signal. The discriminators are volume and shape against that account's own baseline — sustained bulk retrieval or export where the role's normal pattern is individual case lookups, activity outside the agent's working hours, and an authorised third-party account reaching record classes its contracted purpose never needed.
  280  
  281  **Defender takeaway:** cutting the compromised accounts is containment, not scoping. When a government record system is reached through valid credentials, the question that decides the incident's real size is what those sessions *read and exported* — bulk-query and export volumes per account, off-hours retrieval patterns, third-party accounts operating outside their normal scope — and that question has to be answered from query and data-access telemetry, not from the access-control review that follows an account takedown. An organisation that only verifies the accounts are closed can close an incident that is still open.
  282  
  283  ## Update — 2026-08-21T06:45:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 791 words, lines 283-298
  299  ## Update — 2026-08-31T05:55:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 329 words, lines 299-304
  305  ## Update — 2026-09-02T04:55:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 167 words, lines 305-308
  309  ## Update — 2026-09-06T04:55:00Z
  310  
  311  France's Paris public prosecutor's office confirms two arrests in the ZeroBytes cluster covered above. The first suspect, an 18-year-old resident of the Paris region, was arrested on 2026-08-18, is suspected of participating in the cyberattacks against the tax administration and of belonging to ZeroBytes, and was placed under judicial examination and pretrial detention two days later ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)). ZATAZ identifies him under the handle "ChatNoir," a presumed co-founder of the earlier Epsilon hacking collective, whose name already appears in prior proceedings tied to intrusions at Free, LDLC and the hijacked broadcast accounts of BFM-TV and RMC ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)). Epsilon's own 2023-2024 breaches separately include a database of more than four million Sport 2000 customer records, and the collective has been associated with WaveStealer, an infostealer sold cheaply on Telegram and Discord that harvests locally-stored credentials and session cookies ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)). A second suspect, a minor under 16, was arrested on 2026-08-26; after his police custody, he was released, with his computer equipment seized for forensic analysis ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)). ZATAZ names him under the handle "Casquette," aged 15, and describes him as a known associate of ChatNoir ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)). The first suspect is charged with unauthorized access to and persistence in an automated data-processing system containing personal data, an offence aggravated by acting as part of an organized group, alongside data modification, extraction, transmission and reproduction offences, and a possible charge of criminal association in preparation of an offence punishable by up to ten years' imprisonment; the investigation into a criminal association is ongoing ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)). The second suspect was released without indictment at this stage, pending the forensic analysis of his seized devices ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)).
  312  
  313  The prosecutor's office's own victim list extends materially beyond the DGFiP, Éducation nationale and Bloctel cases covered above: France Travail, the French Handball Federation, Intermarché, SFR, Bureau Vallée and Pulsy are named by the prosecutor, as ZATAZ reports, among the victims of attacks attributed to the group ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)). ZATAZ's own alias-mapping (built on account histories, observed relationships between users, pseudonym changes and overlapping activity periods rather than resemblance alone) traces the first suspect to a cluster of aliases including Saturne, near, Nears, ChatNoir7331 and blackcat, and the second to a separate cluster converging on xMetah, xReyna and F7001 ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)) — yet the same source calls xMetah the gang's "third man", whose account was not shut (see below), so this alias cluster's membership is itself unsettled. The timing corroborates the arrests: a message on the cluster's own forum records that "ChatNoir" stopped communicating around 18–19 August, matching his arrest window, and several ZeroBytes-adjacent forum accounts were subsequently banned or closed ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)). Neither correlation by itself proves which individual controlled which account.
  314  
  315  The arrests have not ended the campaign. The alias xMetah was not arrested, and ZATAZ assesses him as very likely responsible for a further data-leak post made on 2026-09-01, after both arrests ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)). That single fact is the operational takeaway: a loosely affiliated, multi-alias extortion cluster can lose two members to arrest, including one identified as a co-founder of its predecessor collective, and continue publishing new leaks days later under a surviving alias. Law-enforcement disruption of one identity is not disruption of the cluster.
  316  
  317  **Defender takeaway:** treat an arrest announcement against a named handle as a partial disruption signal, not a closure signal, for any ongoing extortion or leak campaign attributed to a multi-alias cluster: continue monitoring for fresh claims under the cluster's other known or newly surfacing aliases rather than standing down a watch once one member is in custody.
  318  
  319  ## Update — 2026-09-30T04:52:00Z
  320  
  321  France's ANSSI delivered its incident report on the DGFiP intrusions to the Prime Minister on 2026-09-24 and published it on 2026-09-29. It reconstructs two exfiltration waves between May and August 2026, one against the impots.gouv.fr platform and one against land-registry data, and names three failures ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)).
  322  
  323  **Identity.** The attackers stole and used legitimate DGFiP staff credentials; ANSSI ties the theft to those credentials having been used on personal equipment, combined with the absence of strong authentication on the portals that reach sensitive resources ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)). The Hacker News, reading the full report, adds that the passwords were probably taken by infostealer malware from computers DGFiP did not manage, that two portals asked for a password only, and that the accounts held no special privileges yet could reach a large amount of data ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)).
  324  
  325  **Architecture.** Sensitive applications were exposed on the Internet, or reachable from the inter-ministry network without segmentation, which allowed lateral movement from a third-party body's resources, in this case the Education ministry ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)).
  326  
  327  **Detection.** Neither wave was detected by DGFiP's or ANSSI's monitoring: DGFiP's teams did not supervise one of the portals used to exfiltrate and nothing correlated the suspicious signals ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)), and The Hacker News reports that ANSSI's sensors sit only at the inter-ministry network's entry and exit points and the Internet, without access to application logs ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). The Hacker News reports that the data was pulled from the E-Contact tool through the second portal using automated scraping tools that copy data page by page ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)), that a June password reset addressed the alert on the first portal but did not end the attacker's open session on the second, so data kept flowing for almost 16 more hours, and that no alert fired on data volume or per-user request counts, including the 11 GB moved in three days ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). It adds that the land-registry route went through a partner portal whose emailed one-time code was bypassed after a land surveyor's computer at a private firm was possibly compromised ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). It also reports that ANSSI's report calls the attack unsophisticated, which contrasts with the ministry's August statement that the theft escaped detection because of the attack's sophistication ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)).
  328  
  329  **Recommendations.** As summarised by The Hacker News, ANSSI recommends revoking every active session on all applications whenever a password is reset, reviewing a compromised account's activity from the likely date of compromise, using multifactor authentication whose second factor survives password theft (an emailed code is not enough if the same password opens the mailbox), monitoring every business application in a SIEM with quotas on records, requests and data volume, and refusing personal devices for work resources ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). ANSSI's own page says an action plan addressing the exploited failures has been agreed with DGFiP ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)).
  330  
  331  **Triage:** night-time logins, VPN or foreign-address connections and large volumes each cause false alarms alone; The Hacker News reports ANSSI's view that combined with a per-user request count they could have raised an alert ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)).
  332  
  333  **Defender takeaway:** a password-reset runbook has to end every active session on every portal, not only the one that alerted, and each business application needs per-user request and volume limits that alert on their own.
  334  
  335  ## Update — 2026-12-11T04:44:40Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 280 words, lines 335-342
  343  ## Correction — 2026-12-13T15:10:11Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 159 words, lines 343-348
  349  ## Correction — 2026-12-20T15:15:13Z
  350  
  351  The ministry's statement of 2026-08-14 says the access rested on the misuse of a DGFiP agent's and an authorised third party's credentials ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)); it does not say that no vulnerability was exploited, and ANSSI's report attributes the compromise to weaknesses in three areas ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)). That ANSSI's sensors sit only at the inter-ministry network's edges, without access to application logs, is The Hacker News's account ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)), not a statement on ANSSI's page. The prosecutor's victim list as ZATAZ reports it does not name Zéro Logement Vacant ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)), and ZATAZ calls xMetah the gang's "third man", not an uninvolved individual ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -36 +35,0 @@ entities:
[-  - "incident:zero-logement-vacant-breach-2026-08"-]
@@ -261,0 +261,9 @@ updates:
  {+- at: "2026-12-20T15:15:13Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Four statements corrected: the ministry names credential misuse but does not say no vulnerability+}
{+      was exploited, the ANSSI sensor placement is The Hacker News's account, ZATAZ's victim list does not+}
{+      name Zéro Logement Vacant, and ZATAZ calls xMetah the gang's third man rather than an uninvolved+}
{+      individual.+}
{+    fields: [body, entities]+}
@@ -269 +277 @@ By the ministry's account, DGFiP detected the intrusions and immediately cut off
The {+ministry describes the+} access [-path exploited no vulnerability: it used-]{+as resting on the misuse of+} a [-valid agent account-]{+DGFiP agent's+} and an authorised [-external-]{+third+} party's credentials {+and names no software flaw+} ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)); by The Hacker …
@@ -305 +313 @@ France's Paris public prosecutor's office confirms two arrests in the ZeroBytes
… materially beyond the DGFiP, Éducation nationale and Bloctel cases covered [-above — and beyond ZeroBytes' separately claimed Zéro Logement Vacant compromise:-]{+above:+} France Travail, the French Handball Federation, Intermarché, SFR, Bureau Vallée and Pulsy are named {+by the prosecutor, as ZATAZ reports,+} among the [-organizations-]{+victims of attacks attributed to+} the [-cluster claimed on dark-web forums-]{+group+} ([ZATAZ.COM, 2026-09-04](https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/)). ZATAZ's own alias-mapping (built on account histories, observed … cluster converging on xMetah, xReyna and F7001 ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)) — {+yet+} the same source [-separately treats-]{+calls+} xMetah [-as a distinct, uninvolved third individual-]{+the gang's "third man", whose account was not shut+} (see below), so this alias cluster's membership is itself unsettled. …
@@ -319 +327 @@ France's ANSSI delivered its incident report on the DGFiP intrusions to the Prim
… the portals used to exfiltrate and nothing correlated the suspicious [-signals,-]{+signals ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)),+} and {+The Hacker News reports that+} ANSSI's sensors sit only at the inter-ministry network's entry and exit points and the Internet, without access to application logs [-([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)).-]{+([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)).+} The Hacker News reports that the data was pulled from …
@@ -339,0 +348,4 @@ The ten-year maximum ZATAZ reports belongs to the offence prepared under the pos

{+## Correction — 2026-12-20T15:15:13Z+}

{+The ministry's statement of 2026-08-14 says the access rested on the misuse … (111 words, whole in the current state above) … calls xMetah the gang's "third man", not an uninvolved individual ([ZATAZ.COM, 2026-09-05](https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/)).+}
