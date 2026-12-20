# review entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 7/8, evidence 3/3, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Operation Dystopia: Europol, Eurojust and the Swiss Attorney General's office disrupt part of Akira's infrastructure, one arrest in Romania on a Swiss warrant"
    5  headline: "Operation Dystopia hits Akira: one arrest in Romania on a Swiss warrant, 300+ servers and domains seized or disrupted"
    6  summary: >
    7    Authorities from 12 countries by Eurojust's count (13 in Europol's own list), coordinated by Eurojust and Europol, announced on 2026-12-14 an action day held on 2026-12-09 against the Akira ransomware group: one suspect arrested in Romania on a Swiss Office of the Attorney General warrant, more than 300 servers and domains seized or disrupted, and more than 750 servers imaged.
    8    The Swiss office counts more than 200 Swiss companies among Akira's victims, and Eurojust says victims are notified by their national authorities.
    9  discovered_at: "2026-12-15T04:30:21Z"
   10  updated_at: null
   11  event_date: "2026-12-09"
   12  run_id: 2026-12-15T0355Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [ransomware, law-enforcement]
   16  regions: [switzerland, europe, global]
   17  sectors: [public-sector]
   18  entities: ["actor:akira", "incident:operation-dystopia-akira-takedown-2026-12", "actor:m00nservice"]
   19  techniques: [T1078, T1190, T1486, T1657]
   20  affected_products: []
   21  cves: []
   22  sources:
        … 2 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 23-30
   31    - url: "https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation"
   32      publisher: "Europol"
   33      date: "2026-12-14"
   34      role: primary
        … 5 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 35-54
   55  closed_sources: []
   56  evidence:
        … 3 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 57-65
   66  verification: multi-source
   67  sourcing_note: "The Swiss Office of the Attorney General and Eurojust own the announcement and the US Department of Justice owns the US figures and the court-document history; the Dutch police account reaches it through a machine translation on DataBreaches.net, and the suspect's age, nationality and role come from BleepingComputer relaying Europol and Romanian prosecutors. Europol's own release lists the 13 participating countries."
   68  confidence: high
   69  references: ["2026-08-17/akira-safe-mode-boot-edr-blinding-sonicwall-vpn", "2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow"]
   70  deep_dive: false
   71  deep_dive_category: null
   72  org_triage: null
   73  classification:
   74    reliability: A
   75    credibility: 2
   76  watchlist_hit: false
   77  actions: []
   78  updates:
   79  … 2026-12-17T04:44:39Z improvement: The US Justice Department's release of 2026-12-14 adds the US figures for the same action (at least 1,830 confirmed US attacks, and about USD 400 million paid by US victims according to the FBI) and says unsealed court documents trace Akira, which emerged around April 2023, to earlier ransom-note brands including Conti and Karakurt.
   88    - at: "2026-12-20T15:15:13Z"
   89      run_id: 2026-12-20T1406Z-audit
   90      type: improvement
   91      summary: >
   92        Europol's release of 2026-12-14 lists 13 participating countries, Singapore among them, where
   93        Eurojust counts 12.
   94      fields: [sources, sourcing_note, summary, body]
   95  migrated_from: null
   96  ---
   97  
   98  Eurojust reports that authorities from 12 countries, coordinated by Eurojust and Europol, took targeted action against Akira during a coordinated action day on 9 December: one suspect was arrested in Romania, more than 300 servers and domains used for Akira's operations were seized or disrupted, more than 750 servers were imaged, more than 600 abuse notifications were sent, more than EUR 3 million in cryptocurrency and fiat currency was seized and Germany sent more than 1,650 victim notifications ([Eurojust, 2026-12-14](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat)). The Swiss Office of the Attorney General (OAG), which took part directly with fedpol, says the arrest rests on a warrant it issued: in October 2026 it extended its criminal proceeding, open since April 2024 after ransomware attacks on Swiss companies between May 2023 and October 2026, to an individual suspected of making extensive IT infrastructure available to the group ([Swiss OAG and fedpol, 2026-12-14](https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ)). The OAG says more than 200 Swiss companies have already fallen victim to the group ([Swiss OAG and fedpol, 2026-12-14](https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ)). The Dutch police say they took down the bulletproof hosting provider m00nservice, which Akira used, with searches at six data-centre locations in the Netherlands and 12 servers seized, and that more arrests cannot be ruled out ([DataBreaches.net, 2026-12-14](https://databreaches.net/2026/12/14/international-operation-dystopia-hits-moonservice-ransomware-group-akiras-hosting-provider/)). BleepingComputer, relaying Europol and Romanian prosecutors, reports that the arrested suspect is a 25-year-old Ukrainian national whom Europol describes as a bulletproof hosting provider for Akira and other cybercrime groups, and who allegedly joined Akira in August 2025 to build and maintain its technical infrastructure ([BleepingComputer, 2026-12-14](https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/)).
   99  
  100  Eurojust describes Akira as trying to gain access with stolen login credentials or by exploiting vulnerabilities in the networks, then stealing and encrypting files and demanding ransom by email, phone calls or pressure on employees, and counts more than 12,000 victims worldwide ([Eurojust, 2026-12-14](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat)). LeMagIT reports that after the action Akira's "showcase" site still answered while its negotiation infrastructure and its stolen-data disclosure infrastructure were unavailable, the latter having shown instability before 9 December ([LeMagIT, 2026-12-14](https://www.lemagit.fr/actualites/366655861/Ransomware-Akira-frappe-par-une-operation-judiciaire-internationale)), whereas BleepingComputer says the group continues to operate and its data-leak extortion site remains online ([BleepingComputer, 2026-12-14](https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/)). Bitdefender, one of the private partners, writes that Akira can set up new servers but investigators already have the evidence ([Bitdefender, 2026-12-14](https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-supports-europol-takedown-of-akira-ransomware-infrastructure)).
  101  
  102  **Exposure:** organisations in Akira's victim set, which the OAG puts at more than 200 Swiss companies and which Eurojust says includes governmental organisations; victims are notified by their national authorities, and Eurojust notes that fewer than 20 percent of ransomware victims report the incident to authorities ([Swiss OAG and fedpol, 2026-12-14](https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ); [Eurojust, 2026-12-14](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat)).
  103  
  104  **Detection:** authentication logs for valid accounts used from unfamiliar addresses and the patch state of network-facing systems cover the two access routes Eurojust names, stolen login credentials and exploited vulnerabilities ([Eurojust, 2026-12-14](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat)).
  105  
  106  **Defender takeaway:** if a national authority notifies your organisation as an Akira victim, start the compromise assessment on those two access routes at once; the action disrupts part of the group's infrastructure and does not end it, since Bitdefender notes Akira can set up new servers ([Eurojust, 2026-12-14](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat); [Bitdefender, 2026-12-14](https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-supports-europol-takedown-of-akira-ransomware-infrastructure)).
  107  
  108  ## Improvement — 2026-12-17T04:44:39Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 134 words, lines 108-111
  112  ## Improvement — 2026-12-20T15:15:13Z
  113  
  114  Europol's own release of 2026-12-14 lists 13 participating countries, Singapore among them, where Eurojust counts 12 ([Europol, 2026-12-14](https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
  Authorities from 12 [-countries,-]{+countries by Eurojust's count (13 in Europol's own list),+} coordinated by Eurojust and Europol, announced on 2026-12-14 an action …
@@ -30,0 +31,4 @@ sources:
  {+- url: "https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation"+}
{+    publisher: "Europol"+}
{+    date: "2026-12-14"+}
{+    role: primary+}
@@ -63 +67 @@ verification: multi-source
… from BleepingComputer relaying Europol and Romanian prosecutors. Europol's own release [-could not be read."-]{+lists the 13 participating countries."+}
@@ -83,0 +88,7 @@ updates:
  {+- at: "2026-12-20T15:15:13Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: improvement+}
{+    summary: >+}
{+      Europol's release of 2026-12-14 lists 13 participating countries, Singapore among them, where+}
{+      Eurojust counts 12.+}
{+    fields: [sources, sourcing_note, summary, body]+}
@@ -99,0 +111,4 @@ The US Department of Justice's release of 2026-12-14, the US side of the same ac

{+## Improvement — 2026-12-20T15:15:13Z+}

{+Europol's own release of 2026-12-14 lists 13 participating countries, Singapore among them, where Eurojust counts 12 ([Europol, 2026-12-14](https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation)).+}
