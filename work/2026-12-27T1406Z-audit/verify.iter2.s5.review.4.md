# review entries/2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/4, evidence 0/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Abacus Research AG, ERP supplier to Swiss municipalities, confirms a ransomware attack it stopped before encryption and stolen contact data"
    5  headline: "Abacus says a ransomware attack it stopped before encryption accompanied its 2026-12-09 intrusion; no ransom paid"
    6  summary: >
    7    Abacus Research AG, the eastern Swiss ERP vendor that counted about 570 Swiss municipalities and cities and six cantonal administrations among its customers in its figures for 2021, said on 2026-12-14 that the attack it reported on 2026-12-09 was accompanied by a ransomware attack whose encryption it prevented, that it faced a ransom demand and paid none, and that its mail server was attacked and contact information of its staff and sales partners taken. It says Abacus ERP customer systems are not affected and, to its present knowledge, no customer data was taken.
    8  discovered_at: "2026-12-20T15:57:44Z"
    9  updated_at: null
   10  event_date: "2026-12-09"
   11  run_id: 2026-12-20T1406Z-audit
   12  priority: notable
   13  immediate_action: null
   14  tags: [ransomware, supply-chain, data-breach]
   15  regions: [switzerland]
   16  sectors: [technology, public-sector]
   17  entities: ["incident:abacus-research-cyberattack-2026-12"]
   18  techniques: [T1486, T1657, T1114]
   19  affected_products: []
   20  cves: []
   21  sources:
   22    - url: "https://www.abacus.ch/cyberangriff"
   23      publisher: "Abacus Research AG (incident notices of 2026-12-09 to 2026-12-14, behind a password login as of 2026-12-27)"
   24      date: "2026-12-14"
   25      role: primary
        … 1 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 26-29
   30    - url: "https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff"
   31      publisher: "Netzwoche"
   32      date: "2026-12-16"
   33      role: corroborating
        … 1 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 34-37
   38  closed_sources: []
   39  evidence:
   40    - quote: "the attack went along with a ransomware attack. (translated from German)"
   41      original: "ging der Angriff mit einer Ransomware-Attacke einher."
   42      publisher: "Netzwoche, on Abacus's notice of 2026-12-14"
   43      source_url: "https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff"
   44    - quote: "some e-mails and contact information of employees and sales partners left in the attack on the mail server (translated from German)"
   45      original: "beim Angriff auf den Mailserver einige E-Mails sowie Kontaktinformationen von Mitarbeitenden und Vertriebspartnern abgeflossen seien."
   46      publisher: "Netzwoche, on a second Abacus notice of 2026-12-14"
   47      source_url: "https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff"
   48  verification: single-source-victim
   49  sourcing_note: >
   50    Every statement about the attack is Abacus's own, as Netzwoche and IT Reseller relay its notices, and Abacus does not say what its AI-supported label rests on. The customer figures are Abacus's own for 2021, with no current count in any source.
   51  confidence: medium
   52  references: []
   53  deep_dive: false
   54  deep_dive_category: null
   55  org_triage: null
   56  classification:
   57    reliability: B
   58    credibility: 2
   59  watchlist_hit: false
   60  actions: []
   61  updates:
   62    - at: "2026-12-31T07:44:21Z"
   63      run_id: 2026-12-27T1406Z-audit
   64      type: improvement
   65      summary: >
   66        Abacus's incident page is behind a password login as of 27 December 2026, so its notices are cited
   67        as Netzwoche reports them.
   68      fields: [body, evidence, sources, sourcing_note]
   69  ---
   70  
   71  Abacus Research AG said in its first notice on 2026-12-09 that an AI-supported cyberattack on the company was under way, that it had informed the Federal Office for Cyber Security (BACS) and the Federal Data Protection and Information Commissioner, that a number of internal servers had been taken off the network, and that customers were affected only in its e-business and EDI services for the automated exchange of documents between business partners, not in the Abacus ERP software ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)). A second notice of 2026-12-14 said that some e-mails and contact information of employees and sales partners had left in the attack on the mail server ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)). The closing notice says the attack was accompanied by a ransomware attack, that Abacus prevented the encryption of its servers, and that it faced a ransom demand and paid no ransom ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)). Abacus says that to its present knowledge no customer data was taken and that it rebuilt the EDI and e-business services in a new environment under round-the-clock monitoring by its security operations centre, reinforced by an external team ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)); customers' ERP software, the Abacus mobile apps and the AbaClock time recording are not affected ([IT Reseller, 2026-12-11](https://www.itreseller.ch/Artikel/106804/Cyberangriff_auf_Abacus_E-Business-_und_EDI-Dienste_bleiben_offline.html)). The notices name no access vector and no actor. The ground for public bodies is the supply chain: by Abacus's figures for 2021, its customers included about 570 municipalities and cities and six cantonal administrations ([Netzwoche, 2022-02-15](https://www.netzwoche.ch/news/2022-02-15/abacus-vergroessert-kundenstamm-im-bereich-oeffentlicher-verwaltungen)).
   72  
   73  **Exposure:** municipalities, cantons and firms that exchange invoices or orders through Abacus's EDI and e-business services, and Abacus's sales partners, whose contact information Abacus says was taken ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)).
   74  
   75  **Defender takeaway:** no change for Abacus ERP installations on the vendor's statement that customer systems are not affected; an Abacus customer or partner firm should confirm through a known channel any unexpected request that arrives in the name of Abacus staff or an Abacus sales partner, since their contact information is in the attacker's hands ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)).
   76  
   77  ## Improvement — 2026-12-31T07:44:21Z
   78  
   79  Abacus's incident page is behind a password login as of 27 December 2026 ([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)), so its notices are cited as Netzwoche reports them. The closing notice of 14 December says that the attack went along with ransomware, that the encryption was prevented and that no ransom was paid ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -23 +23 @@ sources:
    publisher: "Abacus Research AG (incident notices of 2026-12-09 to [-2026-12-14)"-]{+2026-12-14, behind a password login as of 2026-12-27)"+}
@@ -29,0 +30,4 @@ sources:
  {+- url: "https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff"+}
{+    publisher: "Netzwoche"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -36,8 +40,8 @@ evidence:
  - quote: [-"The-]{+"the+} attack [-was accompanied by-]{+went along with+} a ransomware attack. (translated from German)"
    original: [-"Der-]{+"ging der+} Angriff [-war begleitet von einem Ransomware-Angriff."-]{+mit einer Ransomware-Attacke einher."+}
    publisher: [-"Abacus Research AG (incident notices-]{+"Netzwoche, on Abacus's notice+} of [-2026-12-09 to 2026-12-14)"-]{+2026-12-14"+}
    source_url: [-"https://www.abacus.ch/cyberangriff"-]{+"https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff"+}
  - quote: [-"However,-]{+"some e-mails and+} contact information of[-Abacus-] employees and[-of its-] sales partners [-has been taken.-]{+left in the attack on the mail server+} (translated from German)"
    original: [-"Es sind jedoch-]{+"beim Angriff auf den Mailserver einige E-Mails sowie+} Kontaktinformationen von Mitarbeitenden[-der Abacus-] und [-ihrer Vertriebspartner entwendet worden."-]{+Vertriebspartnern abgeflossen seien."+}
    publisher: [-"Abacus Research AG (incident notices-]{+"Netzwoche, on a second Abacus notice+} of [-2026-12-09 to 2026-12-14)"-]{+2026-12-14"+}
    source_url: [-"https://www.abacus.ch/cyberangriff"-]{+"https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff"+}
@@ -46 +50 @@ sourcing_note: >
  Every statement about the attack is Abacus's own, [-from its incident page, which-]{+as Netzwoche and+} IT Reseller [-relays in part,-]{+relay its notices,+} and Abacus does not say what its AI-supported label rests on. The customer figures are Abacus's own for [-2021 as Netzwoche reported them,-]{+2021,+} with no current count in any source.
@@ -57 +61,8 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    summary: >+}
{+      Abacus's incident page is behind a password login as of 27 December 2026, so its notices are cited+}
{+      as Netzwoche reports them.+}
{+    fields: [body, evidence, sources, sourcing_note]+}
@@ -60 +71,5 @@ updates: []
… documents between business partners, not in the Abacus ERP software [-([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)).-]{+([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)).+} A {+second+} notice of 2026-12-14 [-added-]{+said+} that [-the company's mail server had been attacked too: because it was monitored only a few-]{+some+} e-mails [-left, but-]{+and+} contact information of[-Abacus-] employees and[-of its-] sales partners [-was taken ([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)).-]{+had left in the attack on the mail server ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)).+} The closing notice[-the same evening-] says the attack was accompanied by a ransomware attack, that [-the alarm in the night of Wednesday 2026-12-09 and a quick internal reaction-]{+Abacus+} prevented the encryption of its servers, and that [-Abacus-]{+it+} faced a ransom demand and paid no ransom [-([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)).-]{+([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)).+} Abacus says that to its present knowledge no customer data … by its security operations centre, reinforced by an external team [-([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff));-]{+([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff));+} customers' ERP software, the Abacus mobile apps and the AbaClock …

{+**Exposure:** municipalities, cantons and firms that exchange invoices or orders through Abacus's EDI and e-business services, and Abacus's sales partners, whose contact information Abacus says was taken ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)).+}

{+**Defender takeaway:** no change for Abacus ERP installations on the vendor's statement … (57 words, whole in the current state above) … partner, since their contact information is in the attacker's hands ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)).+}
@@ -62 +77 @@ Abacus Research AG said in its first notice on 2026-12-09 that an AI-supported c
[-**Exposure:** municipalities, cantons and firms that exchange invoices or orders through Abacus's EDI and e-business services, and Abacus's sales partners, whose contact information Abacus says was taken ([Abacus Research AG, 2026-12-14](https://www.abacus.ch/cyberangriff)).-]{+## Improvement — 2026-12-31T07:44:21Z+}
@@ -64 +79 @@ Abacus Research AG said in its first notice on 2026-12-09 that an AI-supported c
[-**Defender takeaway:** no change for Abacus ERP installations on the vendor's statement that customer systems are not affected; an Abacus customer or partner firm should confirm through-]{+Abacus's incident page is behind+} a [-known channel any unexpected request that arrives in the name-]{+password login as+} of [-Abacus staff or an Abacus sales partner, since their contact information is in the attacker's hands-]{+27 December 2026+} ([Abacus Research AG, [-2026-12-14](https://www.abacus.ch/cyberangriff)).-]{+2026-12-14](https://www.abacus.ch/cyberangriff)), so its notices are cited as Netzwoche reports them. The closing notice of 14 December says that the attack went along with ransomware, that the encryption was prevented and that no ransom was paid ([Netzwoche, 2026-12-16](https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff)).+}
