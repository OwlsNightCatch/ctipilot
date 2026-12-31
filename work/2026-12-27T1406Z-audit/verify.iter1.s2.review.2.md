# review entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 14/14, evidence 15/15, updates 8/9, sections 6/9 (Read the file at those lines for any of them)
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
        … 14 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 47-102
  103  closed_sources: []
  104  evidence:
        … 15 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 105-151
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
  261  … 2026-12-20T15:15:13Z correction: Four statements corrected: the ministry names credential misuse but does not say no vulnerability was exploited, the edges-only sensor placement and the missing application-log access are The Hacker News's account, ZATAZ's victim list does not name Zéro Logement Vacant, and ZATAZ calls xMetah the gang's third man rather than an uninvolved individual.
  270    - at: "2026-12-27T15:02:57Z"
  271      run_id: 2026-12-27T1406Z-audit
  272      type: correction
  273      summary: >
  274        The CNIL's formal notice names the missing multi-factor authentication on two remote portals as one
  275        of the DGFiP's security failures.
  276      fields: [body]
  277  migrated_from: null
  278  ---
  279  
  280  France's Ministry of Economy and Finance confirmed on 2026-08-14 that a malicious actor had obtained illegitimate access to the information system of the Direction générale des Finances publiques — the national tax authority — during June and July 2026, on the basis of credential impersonation of a DGFiP agent and of an authorised third party ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)). Investigations conducted since 2026-08-12 established that before the accesses were cut, they had been used to view and extract data on a total of 678,000 individuals and businesses: tax data including the reference taxable income, the family quotient and the withholding-tax rate, and for companies the registered name and SIREN identifier, along with cadastral data on the addresses and surface areas of properties. DGFiP states that users' own *Espaces Finances publiques* accounts were not compromised, and it notified the CNIL as soon as the data theft was identified ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)).
  281  
  282  By the ministry's account, DGFiP detected the intrusions and immediately cut off every account involved, and the access reviews carried out at that point did not reveal that data had been taken ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)). ANSSI's later report qualifies that: neither exfiltration wave was detected by DGFiP's or ANSSI's monitoring ([ANSSI, 2026-09-29](https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/)), and a June password reset left one attacker session open on a second portal ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)). What surfaced the exfiltration was external: an actor using the alias ZeroBytes advertised the dataset on a cybercrime forum on 2026-08-12 ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/) · [The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885)). ZeroBytes claimed data on more than 2 million taxpayers, access through stolen credentials and a multi-factor-authentication bypass, and retained access to DGFiP's systems, which it offered for sale; DGFiP disputed the retained-access claim the following day ([The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885)).
  283  
  284  The ministry describes the access as resting on the misuse of a DGFiP agent's and an authorised third party's credentials and names no software flaw ([Ministère de l'Économie et des Finances, 2026-08-14](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/)); by The Hacker News's reading of ANSSI's report, the DGFiP staff passwords were probably taken by infostealer malware from computers DGFiP did not manage ([The Hacker News, 2026-09-29](https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html)).
  285  
  286  **Triage:** a legitimate tax-administration account queries citizen and business records all day, so record access is not the signal. The discriminators are volume and shape against that account's own baseline — sustained bulk retrieval or export where the role's normal pattern is individual case lookups, activity outside the agent's working hours, and an authorised third-party account reaching record classes its contracted purpose never needed.
  287  
  288  **Defender takeaway:** cutting the compromised accounts is containment, not scoping. When a government record system is reached through valid credentials, the question that decides the incident's real size is what those sessions *read and exported* — bulk-query and export volumes per account, off-hours retrieval patterns, third-party accounts operating outside their normal scope — and that question has to be answered from query and data-access telemetry, not from the access-control review that follows an account takedown. An organisation that only verifies the accounts are closed can close an incident that is still open.
  289  
  290  ## Update — 2026-08-21T06:45:00Z
  291  
  292  The earlier entry recorded that France's Direction générale des Finances publiques confirmed intrusions in June and July 2026 using stolen credentials of a DGFiP agent and of an authorised third party, and that only the attacker's sale listing — two months later — established that data on 678,000 individuals and businesses had gone. The delta is that the same actor's footprint now reaches a second French government system, and that the ministry involved has put its own words to what was taken.
  293  
  294  **The Education Ministry link.** ZeroBytes claimed on 18 August to have absorbed 346 million raw lines from the Ministry of National Education some weeks earlier, asserting it had been detected but not cut off. Contacted directly by franceinfo, the minister's office confirmed the claim corresponds to the fraudulent intrusion into one of its information systems that the ministry had already announced on 31 July ([franceinfo, 2026-08-18](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html)). The linkage of the two thefts to one actor comes from French media reporting rather than from any authority, and this entry carries it at that weight.
  295  
  296  What the ministry itself said about the data is the materially new fact. The information at risk concerns ministry staff who worked in an académie since 2001 — identity elements and professional information, status and functions — and for a portion of them the ministry adds contact details, postal address, telephone number and the French social-security number. It also draws a boundary: that information system contains no banking data, no passwords and no student data ([franceinfo, 2026-08-18](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html)). On the actor's separate assertion to hold student records, the ministry's position is that its technical examination continues — pending, not a denial. The social-security-number exposure is a detail the earlier DGFiP-only coverage did not carry, and it changes the downstream risk for the affected staff from contactability to identity fraud.
  297  
  298  **The third breach, and why it is not part of this story.** In the same period France's consumer-protection directorate disclosed a separate incident: "Un accès frauduleux à un compte professionnel a permis à un cybercriminel de récupérer des fichiers contenant 3 millions de numéros de téléphone, dont 600 000 inscrits sur Bloctel" — a fraudulent access to a professional account let a cybercriminal retrieve files containing 3 million phone numbers, 600,000 of them registered on the Bloctel telemarketing opt-out list ([DGCCRF, 2026-08-12](https://presse.economie.gouv.fr/la-dgccrf-met-en-garde-les-consommateurs-a-la-suite-dune-fuite-de-donnees-sur-bloctel/)). DGCCRF states no personal data such as name or address was disclosed, that the compromised account was blocked as soon as the incident was noticed and all professional accounts subsequently reviewed, and that the Bloctel database itself was not compromised.
  299  
  300  It is worth being explicit about what is *not* established, because the opposite was circulating: no source names an actor for Bloctel, and none ties it to ZeroBytes. The "same hacker" claim in international coverage rests on media reports tying one hacker to the tax and Education systems only ([OCCRP, 2026-08-20](https://www.occrp.org/en/news/french-authorities-investigate-widespread-government-data-breaches)). Nor does any source describe one investigation spanning all three; the national anti-cybercrime unit is placed on the DGFiP breach.
  301  
  302  **Triage:** across the intrusions where a mechanism is stated at all, the access is a legitimate account used by someone who should not have it — an agent's and an authorised third party's credentials at DGFiP, a professional account at DGCCRF. No source names an exploited vulnerability or a CVE anywhere in this cluster, and the spyware in the DGFiP case ran on agents' personal computers, outside the administration's own endpoints ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)). The discriminator is behavioural on the identity plane: a valid account performing bulk record retrieval at a volume and rate no human workflow generates, from a session that is otherwise unremarkable. The DGFiP case established the harder half of the problem — its own post-intrusion access reviews, run when the accounts were cut, did not reveal that data had already been taken. The Education Ministry case adds the same shape from the other side: the actor's claim to have been detected without being evicted is unaddressed by the ministry's published statements.
  303  
  304  **Defender takeaway:** for an administration whose exposure runs through authorised third parties, the control this cluster points at, beside the missing multi-factor authentication that the CNIL later named ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)), is **egress volume accounting on legitimate sessions** — knowing what a normal day's record access looks like per account and per third-party integration, so that a bulk export is visible while it happens rather than when a listing appears for sale. Two months elapsed between the DGFiP intrusions and the discovery that data had gone, and the discovery came from the criminal market, not from the victim. Where a third-party account holds query access to a personal-data system, the reviewable question is whether anyone would notice that account reading a hundred thousand records, and at DGFiP the answer was no: the theft surfaced only when the data was offered for sale.
  305  
  306  ## Update — 2026-08-31T05:55:00Z
  307  
  308  The delta here is operational, not technical. The Ministry of National Education's precautionary decision to cut network and mailbox access for affected académies, taken after the intrusion this entry already tracks, is still causing real disruption to the 2026 school-year start more than a month later. As of 2026-08-30, most académies report normal access restored, but Toulouse and Nantes remain significantly impacted: at Toulouse, professional mailboxes and applications stay cut "until further notice," family access to the digital workspace is also suspended, the rector describes it as an unprecedented start of term, and "full restoration could take around two weeks" — all translated from French ([ZATAZ.COM, 2026-08-30](https://www.zataz.com/cyberattaque-une-rentree-scolaire-sous-tension/)) — with the digital workspace targeted for relaunch on 7 September. Because substitute-teacher assignment orders are sent by email, the mailbox shutdown has left some substitute and contract teachers without an assigned school before term starts; teacher unions warn some classes may open in September with no assigned teacher: "we risk finding ourselves on 1 September with classes lacking teachers in quite a few schools" (translated from French) ([Thomas Cabioch, SNES-FSU Mayenne, via ICI/France Bleu, 2026-08-26](https://www.radiofrance.fr/francebleu/podcasts/l-invite-ici-mayenne/blocage-des-outils-informatiques-des-professeurs-devraient-manquer-a-l-appel-dans-certaines-classes-selon-le-snes-fsu-6927930)). Toulouse has fallen back to paper timetables and phone or messaging-app communication with families ([ZATAZ.COM, 2026-08-30](https://www.zataz.com/cyberattaque-une-rentree-scolaire-sous-tension/)). The ministry states payroll will still be paid on the usual schedule, and the Toulouse rector separately states all students will be accommodated in schools on the planned dates, allowing for possible last-minute adjustments — both translated from French ([ZATAZ.COM, 2026-08-30](https://www.zataz.com/cyberattaque-une-rentree-scolaire-sous-tension/)).
  309  
  310  **Defender takeaway:** a precautionary, security-driven access shutdown following a breach can itself become the primary operational-impact event, particularly where downstream HR and scheduling workflows — payroll routing, staff assignment, credential issuance — have no offline fallback built in. That is a business-continuity gap worth stress-testing before an incident forces the exercise, not during one: identify which HR and scheduling processes depend on email or a single digital workspace with no manual fallback, and pre-stage the paper or phone alternative for exactly the window between detection and full restoration.
  311  
  312  ## Update — 2026-09-02T04:55:00Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 161 words, lines 312-315
  316  ## Update — 2026-09-06T04:55:00Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 567 words, lines 316-325
  326  ## Update — 2026-09-30T04:52:00Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 510 words, lines 326-341
  342  ## Update — 2026-12-11T04:44:40Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 263 words, lines 342-349
  350  ## Correction — 2026-12-13T15:10:11Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 147 words, lines 350-355
  356  ## Correction — 2026-12-20T15:15:13Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 94 words, lines 356-359
  360  ## Correction — 2026-12-27T15:02:57Z
  361  
  362  The CNIL's formal notice names the missing multi-factor authentication on two remote portals as one of the DGFiP's security failures ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)). The takeaway of 21 August had set authentication aside in favour of monitoring export volumes: both controls apply. The substitute teachers affected by the mailbox shutdown were waiting for their assigned school, not for school days.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -269,0 +270,7 @@ updates:
  {+- at: "2026-12-27T15:02:57Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The CNIL's formal notice names the missing multi-factor authentication on two remote portals as one+}
{+      of the DGFiP's security failures.+}
{+    fields: [body]+}
@@ -289 +296 @@ The earlier entry recorded that France's Direction générale des Finances publi
… system contains no banking data, no passwords and no student [-data.-]{+data ([franceinfo, 2026-08-18](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html)).+} On the actor's separate assertion to hold student records, the …
@@ -297 +304 @@ It is worth being explicit about what is *not* established, because the opposite
… exposure runs through authorised third parties, the control this cluster [-keeps pointing at is not-]{+points at, beside the missing multi-factor+} authentication [-but-]{+that the CNIL later named ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip)), is+} **egress volume accounting on legitimate sessions** — knowing what a …
@@ -301 +308 @@ It is worth being explicit about what is *not* established, because the opposite
… mailbox shutdown has left some substitute and contract teachers without [-their-]{+an+} assigned school[-days-] before term starts; teacher unions warn some classes may open …
@@ -351,0 +359,4 @@ The ministry's statement of 2026-08-14 says the access rested on the misuse of a

{+## Correction — 2026-12-27T15:02:57Z+}

{+The CNIL's formal notice names the missing multi-factor authentication on two remote … (58 words, whole in the current state above) … mailbox shutdown were waiting for their assigned school, not for school days.+}
