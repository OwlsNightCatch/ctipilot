# review entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 12/14, evidence 15/15, updates 5/6, sections 5/6 (Read the file at those lines for any of them)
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
   20  priority: high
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
   36    - "incident:zero-logement-vacant-breach-2026-08"
   37    - "actor:cybernox"
   38    - "actor:epsilon-hacking-collective"
   39    - "malware:wavestealer"
   40    - "report:anssi-dgfip-incident-report-2026-09"
   41  techniques:
   42    - T1078
   43    - T1199
   44    - T1119
   45  affected_products: []
   46  cves: []
   47  sources:
        … 12 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 48-95
   96    - url: "https://www.cnil.fr/fr/mise-en-demeure-dgfip"
   97      publisher: "CNIL"
   98      date: "2026-12-10"
   99      role: corroborating
  100    - url: "https://www.silicon.fr/cybersecurite-1371/fuites-de-donnees-la-cnil-met-la-dgfip-en-demeure-sous-six-231019"
  101      publisher: "Silicon.fr"
  102      date: "2026-12-10"
  103      role: corroborating
  104  closed_sources: []
  105  evidence:
        … 15 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 106-152
  153  verification: multi-source
  154  sourcing_note: >
  155    The confirmed facts come from the French Ministry of Economy and Finance's own statement about
  156    its own incident. The attacker's own claims — a dataset of more than two million taxpayers, a
  157    multi-factor-authentication bypass, and retained access — are assertions reported by the press;
  158    the government disputed the retained-access claim and its published statement addresses neither
  159    of the others, and each is attributed to the source that carries it.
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
  240    - at: "2026-12-11T04:44:40Z"
  241      run_id: 2026-12-11T0355Z-intel
  242      type: update
  243      summary: >
  244        The CNIL made public on 2026-12-10 its formal notice to the French finance ministry over the two
  245        summer DGFiP breaches, stating that data of more than one million individuals and professionals was
  246        stolen where DGFiP's August statement counted 678,000. It found no multi-factor authentication on
  247        two portals, personal computers used for access, no segmentation and no alerting, and gave the
  248        ministry six months to comply.
  249      fields: [body, headline, sources, summary, title]
  250  migrated_from: null
  251  ---
  252  
  253  France's Ministry of Economy and Finance confirmed on 2026-08-14 that a malicious actor had obtained illegitimate access to the information system of the Direction générale des Finances publiques — the national tax authority — during June and July 2026, on the basis of credential impersonation of a DGFiP agent and of an authorised third party ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)). Investigations conducted since 2026-08-12 established that before the accesses were cut, they had been used to view and extract data on a total of 678,000 individuals and businesses: tax data including the reference taxable income, the family quotient and the withholding-tax rate, and for companies the registered name and SIREN identifier, along with cadastral data on the addresses and surface areas of properties. DGFiP states that users' own *Espaces Finances publiques* accounts were not compromised, and it notified the CNIL as soon as the data theft was identified ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)).
  254  
  255  The operationally interesting part is the sequence, and it is a failure mode worth copying into a playbook. By the ministry's account, DGFiP detected the intrusions and immediately cut off every account involved. ANSSI's later report qualifies that: neither exfiltration wave was detected by DGFiP's or ANSSI's monitoring ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)), and a June password reset left one attacker session open on a second portal ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)); the update below carries the detail. In the ministry's own words, the access reviews carried out at that point did not reveal that the intrusions had led to data theft, which it attributes to the sophistication of the attack. What surfaced the exfiltration was external: an actor using the alias ZeroBytes advertised the dataset on a cybercrime forum on 2026-08-12, and only the deep investigations that followed established the scope ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/) · [The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885)). Between containment and discovery lay roughly two months in which the organisation believed it had handled the incident. Two of the actor's claims go further than anything the government confirms, and the gap between them is worth holding onto. ZeroBytes advertised the database as containing details of more than 2 million French taxpayers and claimed the access was obtained using stolen credentials and a multi-factor-authentication bypass technique; it also claimed to retain access to DGFiP's systems and offered to sell that alongside the data ([The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885)). DGFiP disputed the claim that ZeroBytes retained access in its statement of the following day ([The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885)); its own published statement addresses neither that claim nor the multi-factor element, and records instead further precautionary cut-offs of access to sensitive information systems while investigations continue to determine the precise nature and volume of extracted data ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)).
  256  
  257  The access path carries no vulnerability: it is a valid agent account plus an authorised external party's credentials, which is the same shape as the compromised professional account at France's Ministère de l'Éducation nationale in July and the external service-provider account at Żabka. DGFiP's teams are working with the ministries' senior defence and security official and with ANSSI, and the authority will file a criminal complaint and contact each affected individual and business directly ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)).
  258  
  259  **Triage:** a legitimate tax-administration account queries citizen and business records all day, so record access is not the signal. The discriminators are volume and shape against that account's own baseline — sustained bulk retrieval or export where the role's normal pattern is individual case lookups, activity outside the agent's working hours, and an authorised third-party account reaching record classes its contracted purpose never needed.
  260  
  261  **Defender takeaway:** cutting the compromised accounts is containment, not scoping. When a government record system is reached through valid credentials, the question that decides the incident's real size is what those sessions *read and exported* — bulk-query and export volumes per account, off-hours retrieval patterns, third-party accounts operating outside their normal scope — and that question has to be answered from query and data-access telemetry, not from the access-control review that follows an account takedown. An organisation that only verifies the accounts are closed can close an incident that is still open.
  262  
  263  ## Update — 2026-08-21T06:45:00Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 784 words, lines 263-278
  279  ## Update — 2026-08-31T05:55:00Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 329 words, lines 279-284
  285  ## Update — 2026-09-02T04:55:00Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 167 words, lines 285-288
  289  ## Update — 2026-09-06T04:55:00Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 587 words, lines 289-298
  299  ## Update — 2026-09-30T04:52:00Z   … unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, 543 words, lines 299-314
  315  ## Update — 2026-12-11T04:44:40Z
  316  
  317  On 2026-12-10 the CNIL made public its formal notice (mise en demeure) to the ministry over two data breaches of summer 2026, at the e-contacts application and the professional cadastral-data server, and states that fiscal and cadastral data of more than one million individuals and professionals were stolen ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)); the ministry's August statement counted 678,000 individuals and businesses ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)). The CNIL's president gave the ministry six months to comply ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)).
  318  
  319  The findings are failures of control, not a new technique. The CNIL found that DGFiP applied none of the retention periods defined for e-contacts, that two remote-access portals lacked multi-factor authentication, that agents could use personal computers to reach ministry applications, which let the attacker install spyware on those devices and take over several agent accounts, that the lack of segmentation between local services let the attacker reach taxpayer data across the whole national territory, that part of the e-contacts requests were not traced, and that no alerting could detect atypical behaviour on the two portals and on e-contacts ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)).
  320  
  321  Silicon.fr, reading the decision, adds that nearly thirty agent accounts were compromised, some through infostealer malware on agents' personal computers, and that on the professional cadastral-data server (SPDC) the attacker took over the account of a chartered surveyor whose mailbox it controlled, protected by a password and a one-time code sent by e-mail, which the CNIL president's decision says cannot count as a possession factor ([Silicon.fr, 2026-12-10](https://www.silicon.fr/cybersecurite-1371/fuites-de-donnees-la-cnil-met-la-dgfip-en-demeure-sous-six-231019)). It also reports 1.42 million queries to the SPDC between 2026-07-28 and 2026-08-09, 82 a minute for 12 days, without an alert, DGFiP learning of the attack from the attacker's own claim ([Silicon.fr, 2026-12-10](https://www.silicon.fr/cybersecurite-1371/fuites-de-donnees-la-cnil-met-la-dgfip-en-demeure-sous-six-231019)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,7 +4,2 @@ kind: incident
title: [->-]
[-  France's-]{+"France's+} tax authority [-says it cut the intruders' accounts in June-]{+DGFiP: intrusions through stolen agent+} and [-July-]{+third-party credentials, CNIL notice counts over one million individuals+} and [-found-]{+professionals"+}
{+headline: "DGFiP stolen-credential intrusion: CNIL formal notice finds+} no [-data theft;-]
[-  it took the criminal's sale listing-]{+MFA on+} two [-months later to establish that 678,000 records had already-]
[-  gone-]
[-headline: >-]
[-  DGFiP confirms a 678,000-record theft via a stolen agent account and a third party's credentials-]
[-  — missed by its own post-intrusion access checks-]{+portals, personal PCs, no bulk-query alerts"+}
@@ -17,0 +13,3 @@ summary: >
  {+On 2026-12-10 the CNIL made public its formal notice to the ministry over two summer breaches, stating that data of more than one million individuals and professionals was stolen,+}
{+  and found no multi-factor authentication on two remote-access portals, agents' personal computers used for access, no segmentation between local services and no alerting on atypical behaviour;+}
{+  the ministry has six months to comply.+}
@@ -19 +17 @@ discovered_at: "2026-08-15T04:47:00Z"
updated_at: [-"2026-09-30T04:52:00Z"-]{+"2026-12-11T04:44:40Z"+}
@@ -97,0 +96,8 @@ sources:
  {+- url: "https://www.cnil.fr/fr/mise-en-demeure-dgfip"+}
{+    publisher: "CNIL"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.silicon.fr/cybersecurite-1371/fuites-de-donnees-la-cnil-met-la-dgfip-en-demeure-sous-six-231019"+}
{+    publisher: "Silicon.fr"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -233,0 +240,10 @@ updates:
  {+- at: "2026-12-11T04:44:40Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      The CNIL made public on 2026-12-10 its formal notice to the French finance ministry over the two+}
{+      summer DGFiP breaches, stating that data of more than one million individuals and professionals was+}
{+      stolen where DGFiP's August statement counted 678,000. It found no multi-factor authentication on+}
{+      two portals, personal computers used for access, no segmentation and no alerting, and gave the+}
{+      ministry six months to comply.+}
{+    fields: [body, headline, sources, summary, title]+}
@@ -239 +255 @@ France's Ministry of Economy and Finance confirmed on 2026-08-14 that a maliciou
… as containing details of more than 2 million French taxpayers[-— against the 678,000 the ministry has established —-] and claimed the access was obtained using stolen credentials and …
@@ -243,2 +258,0 @@ The access path carries no vulnerability: it is a valid agent account plus an au
[-**Defender takeaway:** cutting the compromised accounts is containment, not scoping. When a government record system is reached through valid credentials, the question that decides the incident's real size is what those sessions *read and exported* — bulk-query and export volumes per account, off-hours retrieval patterns, third-party accounts operating outside their normal scope — and that question has to be answered from query and data-access telemetry, not from the access-control review that follows an account takedown. An organisation that only verifies the accounts are closed can close an incident that is still open.-]

@@ -246,0 +261,2 @@ The access path carries no vulnerability: it is a valid agent account plus an au
{+**Defender takeaway:** cutting the compromised accounts is containment, not scoping. When a … (92 words, whole in the current state above) … the accounts are closed can close an incident that is still open.+}

@@ -297,0 +314,8 @@ France's ANSSI delivered its incident report on the DGFiP intrusions to the Prim

{+## Update — 2026-12-11T04:44:40Z+}

{+On 2026-12-10 the CNIL made public its formal notice (mise en demeure) … (78 words, whole in the current state above) … The CNIL's president gave the ministry six months to comply ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)).+}

{+The findings are failures of control, not a new technique. The CNIL … (101 words, whole in the current state above) … detect atypical behaviour on the two portals and on e-contacts ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)).+}

{+Silicon.fr, reading the decision, adds that nearly thirty agent accounts were compromised, … (101 words, whole in the current state above) … DGFiP learning of the attack from the attacker's own claim ([Silicon.fr, 2026-12-10](https://www.silicon.fr/cybersecurite-1371/fuites-de-donnees-la-cnil-met-la-dgfip-en-demeure-sous-six-231019)).+}
