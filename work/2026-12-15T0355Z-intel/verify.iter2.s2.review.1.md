# review entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md against 4deca8cb30a3f11e30ef24249d8694d56786546f for 2026-12-15T0355Z-intel: current state and every change whole; collapsed: sources 46/48, evidence 53/53, updates 21/22, sections 20/21 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "PK Softech, software supplier of Swiss pension funds: malware and a data outflow putting Publica and PKZH member data at risk; Federal Prosecutor investigating"
    5  headline: "PK Softech apparently kept Publica data it had promised in writing to delete; Tamedia says Akira holds about 100 GB"
    6  summary: >
    7    PK Softech AG, the software supplier of Publica and other Swiss pension funds, says unknown attackers used malware to reach part of its IT and that data must be assumed to have left; the Federal Prosecutor's Office is investigating and has added the case to its criminal proceeding against Akira. Tamedia reports that Akira holds about 100 GB and demands ransom, while PK Softech and the federal bodies say no concrete ransom demand reached them; Publica now assumes personal data left, says all its current and former insured persons and pensioners could be affected and that which persons' data left cannot be determined, and the City of Zurich fund says its inquiries indicate its insured persons' test data was stolen. Cantonal police warn that criminals could use leaked personal and financial data for investment-fraud calls.
    8  discovered_at: "2026-10-09T03:41:00Z"
    9  updated_at: "2026-12-15T04:37:10Z"
   10  event_date: "2026-10-08"
   11  run_id: 2026-10-09T0255Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [data-breach, supply-chain, ransomware]
   15  regions: [switzerland]
   16  sectors: [public-sector]
   17  entities: ["incident:pk-softech-publica-cyberattack-2026-09", "actor:akira"]
   18  techniques: [T1199, T1486, T1657]
   19  affected_products: []
   20  cves: []
   21  sources:
        … 46 sources record(s) unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, lines 22-205
  206    - url: "https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein"
  207      publisher: "watson.ch"
  208      date: "2026-12-14"
  209      role: corroborating
  210    - url: "https://www.finanzen.ch/nachrichten/konjunktur/cyberangriff-auf-pk-softech-alle-kunden-koennten-betroffen-sein-1036839479"
  211      publisher: "finanzen.ch (AWP)"
  212      date: "2026-12-14"
  213      role: corroborating
  214  closed_sources: []
  215  evidence:
        … 53 evidence record(s) unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, lines 216-426
  427  verification: multi-source
  428  sourcing_note: >
  429    The Confederation's release, the supplier's notice and the pension funds' own notices agree on the intrusion, and each
  430    fund's statement about its own data is its own. The federal assessment and the naming of the security organs rest on
  431    one confidential note that SonntagsBlick says it read, and the Akira attribution and ransom demand rest on Tamedia's
  432    paywalled report, relayed by Inside IT, which adds that the Federal Prosecutor's Office confirmed the exfiltration by Akira; the Prosecutor's Office has since confirmed to watson.ch that a
  433    notorious extortion gang is behind the attack and that the case joins its Akira proceeding, while Publica's own newsletter of 2026-10-22 says the Akira group is being associated with the attack; Publica's own page of 2026-11-10 states that the supplier received general extortion letters, while a concrete demand and Akira as its sender rest on press reports. The January deletion pledge and its failure rest on the same Tamedia reporting, with Publica's confirmation of the sequence as Inside IT reports it. No source names an access
  434    vector, and the Cybercrimepolice warning names no company, which SwissCybersecurity.net reads as this incident. The assumed
  435    scope of practically all federal and federally affiliated staff and the on-site inspection of 7 October rest on the same
  436    paywalled Tages-Anzeiger report as relayed by Netzwoche, one chain. The IPCT's figures and data fields are its own, from its letter of
  437    2026-10-23, and the fund says its checks are partial and still evolving. The EDÖB's account of its own proceeding is its own press release,
  438    which Der Bund relays.
  439  confidence: high
  440  references: []
  441  deep_dive: false
  442  deep_dive_category: null
  443  org_triage: null
  444  classification:
  445    reliability: B
  446    credibility: 2
  447  watchlist_hit: false
  448  actions:
  449    - "Tell the helpdesk, HR and payroll teams of every body whose staff are insured with Publica (including the federal administration and the ETH domain), which tells all its current and former insured persons and pensioners to assume their data is affected, or with the Pensionskasse Stadt Zürich, which says its inquiries indicate data of its insured persons and pensioners was stolen, that AHV number, date of birth, address, salary and IBAN may now be known to criminals and must not count as proof of identity, and route requests that quote them, a request to change a payout account included, to a call-back on a known number; for staff insured with Pensionskasse Post, the Bernische Pensionskasse (which still assumes its insured persons' data is not affected but cannot exclude it), the Ticino cantonal fund IPCT (which found data of about 1,800 of its insured persons on the attacked server and writes to all its insured because it cannot exclude more), the Pensionskasse der Stadt Zug (which reports an elevated but unconfirmed risk that its insured persons' data left), a fund administered or advised by Libera AG or the Bernische Lehrerversicherungskasse apply the same rule until those funds report the scope; also tell insured staff that cantonal police warn of investment-fraud calls from people who know their salary and pension details, which prove nothing about the caller."
  450    - "If your organisation's pension administration, HR or payroll runs on PK Softech software, is being migrated to it or tested on it, or your staff are insured with Pensionskasse Post, ask the supplier or the fund in writing whether your data, test data included, was in the affected environment, project, test and migration copies included, and what it holds outside the productive system."
  451  updates:
  452  … 2026-10-10T03:48:33Z update: The supplier's customers are now named: the Bernische Pensionskasse (canton of Bern staff and three cantonal universities) says its supplier is the same company that serves Publica, the Bernische Lehrerversicherungskasse and Pensionskasse Post report the supplier incident, and Inside IT lists Migros-Pensionskasse and Syngenta Pensionskasse among the customers. None of the funds has confirmed which member data left.
  458  … 2026-10-13T03:38:20Z improvement: Publica's own page of 2026-10-08 lists civil status and the IBAN among the data that could be affected and says its investigation indicates personal data of insured persons has presumably left. The AWP agency relays the software firm's position that it knows data left but not yet whether personal data is among it, that it may be business data, and that the volume is rather small.
  464  … 2026-10-15T03:48:00Z update: The Pensionskasse Stadt Zürich, the City of Zurich's pension fund, says on 2026-10-13 that it currently uses another provider, plans to move to PK Softech's system in early 2027 and is checking whether data from migration tests was affected. Publica's page says as of 2026-10-14 that it has no indications that data from the attack was published on the darkweb.
  470  … 2026-10-16T04:11:00Z update: Cantonal police warn that criminals could use the leaked salary and pension data to phone insured persons with investment-fraud offers, SwissCybersecurity.net ties the warning to PK Softech, and the Zurich cantonal fund BVK says its PK Softech software runs in its own data centre so it is not directly affected; PK Softech can neither confirm nor rule out further affected customers, and the Ticino fund listed as a customer has made no statement.
  479  … 2026-10-17T03:35:30Z update: The Pensionskasse Stadt Zürich, the City of Zurich's pension fund, now says in its notice of 2026-10-15 that its inquiries indicate personal data of its insured persons and pensioners, handed to PK Softech as test data for a planned 2027 switch, was stolen, and that which fields were taken is still being clarified. Pensionskasse Post says in its notice of the same date that personal data did leave and no longer repeats its earlier anonymisation statement, though it is still unclear whether its insured persons' data is among it.
  485  … 2026-10-18T14:00:04Z correction internal: The 2026-10-10 update said each of the five pension funds Inside IT lists is checking with PK Softech for a possible data outflow; Inside IT says only some of them have so far announced such a check.
  494  … 2026-10-20T03:39:20Z update: SonntagsBlick reports, from a confidential federal information note, that the Confederation rates the incident as serious and says the security organs of the Confederation are particularly affected, which it glosses as the Federal Intelligence Service, the Defence Group and fedpol, that the Federal Council was briefed on 2026-10-14 and that the cantons were informed; the Finance Department confirms only the briefing. NZZ adds that the pension consultancy Libera AG is also affected, that the Bernische Pensionskasse now says it must be assumed personal data left, and that Publica ran no regular on-site audits at the supplier.
  500  … 2026-10-21T03:47:07Z update: Tamedia reports, and Inside IT relays, that the Akira ransomware group holds about 100 GB of the pension data of well over 100,000 current and former federal employees, with employer details of staff under cover identity among it, and demands ransom; neither the Confederation nor Publica confirms the actor or the demand.
  509  … 2026-10-22T03:47:53Z update: Netzwoche, relaying Tages-Anzeiger, reports that the Federal Council and the security authorities now assume data on practically all current and former federal and federally affiliated staff left, federal judges and former Federal Council members among them, and that an on-site inspection at PK Softech on 2026-10-07 established the outflow of security-relevant data; neither the Confederation nor Publica has confirmed the actor, the demand or the scope.
  519  … 2026-10-23T03:40:13Z update: The supplier's written pledge to delete Publica's 2019 migration data was apparently not kept, Inside IT relays that the Federal Prosecutor's Office confirmed Akira exfiltrated data, though that is second-hand and neither the Confederation nor Publica has itself named the actor, and the Ticino cantonal fund IPCT says all its insured could potentially be involved but has no evidence yet that data was taken.
  529  … 2026-10-24T03:41:16Z update: The Ticino cantonal fund IPCT says in a letter of 2026-10-23 that data of about 1,800 of its insured persons (about 1,700 who left in 2024 and 2025, with exit-benefit amounts and IBANs, and about 80 on disability pensions) sat on the attacked supplier server for two ongoing projects; it has no certain evidence the data were taken but finds it plausible, and it writes to all insured because it cannot exclude more.
  539  … 2026-10-25T03:37:54Z update: The Federal Data Protection and Information Commissioner (EDÖB) opened a formal investigation against PK Softech on 2026-10-22, after an informal inquiry at Publica on 2026-10-14, and states that data of several pension funds, Publica among them, was exfiltrated; the investigation is to establish which personal data the funds handed to the supplier, on what legal basis, and how much left.
  549  … 2026-10-30T03:55:40Z correction: The entry said that neither the Confederation nor Publica had named the actor. Publica's own newsletter of 2026-10-22 says the Akira group is being associated with the attack, and that Publica filed a criminal complaint with the Federal Prosecutor's Office on 2026-10-15; the summary, the sourcing note and the paragraph on the Akira reporting now say so, a population figure was trimmed from the analysis, and the demand and the Prosecutor's Office confirmation still rest on press reports.
  560  … 2026-11-04T03:32:27Z update: The Pensionskasse Stadt Zürich suspended its planned 2027 move to PK Softech's administration system; PK Softech, quoted by watson.ch, cannot rule out that non-pseudonymised data was temporarily present in project work, and the Federal Prosecutor's Office has added the case to its criminal proceeding against the Akira group.
  569  … 2026-11-08T14:03:55Z correction: The Bernische Pensionskasse's own notices say it does not know, and can neither confirm nor rule out, whether its insured persons' data left, and it assumes only that more data left the supplier than first thought, while the NZZ quoted it more broadly; its letter also says ransomware was installed at the supplier on 2026-09-29, and watson.ch found no PK Softech entry on Akira's leak site a month after the attack. Inside IT names the supplier's customers in its own voice, citing AWP only for PK Softech's statement, and the September 2025 deletion request is Publica's statement to watson.ch.
  581  … 2026-11-10T03:43:46Z update: The Pensionskasse der Stadt Zug, whose administrator Libera AG uses PK Softech software, said on 2026-11-09 that there is an elevated, not yet confirmed risk that its insured persons' data left the supplier, and has informed its insured persons and the Federal Data Protection and Information Commissioner.
  590  … 2026-11-11T03:54:22Z update: PK Softech and the State Secretariat for Security Policy said on 2026-11-10 that no concrete ransom demand reached the supplier or the federal bodies, that the supplier never contacted the attackers, that the Confederation paid nothing and that there is still no indication of publication on the darkweb, which qualifies the press report that Akira demands ransom.
  599  … 2026-11-12T04:28:00Z update: Publica's own page of 2026-11-10 says the supplier received general extortion letters immediately after the attack, never made concrete with an amount or payment deadline, while PK Softech's page names no letter; watson.ch reports that PK Softech ignores the negotiation-chat prompt Akira left in its network, and SRF's report of a concrete demand with a threat to publish remains unconfirmed by the supplier, Publica and the federal bodies.
  605  … 2026-11-15T14:56:39Z correction: The Bernische Pensionskasse's notice PDF no longer resolves, so its citations now point to the fund's notice page, which carries the 9 October notice; that page does not say the supplier is the same company that serves Publica, so that fact is now cited to AWP, which reports it. A Keystone-SDA quote's German original now reads Darknet as the page does, a superseded gloss on the fund's earlier statement was dropped, and the section notes how two statements on fraudulent contacts differ in scope.
  616  … 2026-12-10T04:59:06Z update: The Federal Council's written answer to Question 26.8086 says that Publica currently assumes personal data left its supplier's test environment, lists the data categories and groups at risk, and says analyses found the test data only pseudonymised and not fully anonymised, whereas the supplier had stated it was anonymised, and that Publica had not technically checked the supplier's anonymisation process.
  626  … 2026-12-13T15:12:36Z update: Publica's data analysis of 2026-12-07 found that data was stolen and data sets destroyed at the supplier and that which persons' data left cannot be determined; it now assumes personal data left and advises all current and former insured persons and pensioners to assume they are affected. The Bernische Pensionskasse still assumes its insured persons' data is not affected but cannot exclude it.
  636    - at: "2026-12-15T04:37:10Z"
  637      run_id: 2026-12-15T0355Z-intel
  638      type: update
  639      summary: >
  640        PK Softech told watson.ch (reported 2026-12-14) that, since the scope of the data that left is still
  641        unknown, it must assume all its customers are affected; watson.ch names the Pensionskasse SHP and
  642        the Pensionskasse Spital Netz Bern among the funds that have disclosed a link to the supplier.
  643      fields: [sources, body]
  644  migrated_from: null
  645  ---
  646  
  647  The Confederation says an external software supplier of the federal pension fund Publica detected a cyberattack at the end of September ([Swiss Federal Administration, 2026-10-08](https://www.admin.ch/de/newnsb/FjG4XOIms04s)); the supplier, PK Softech AG, says unknown persons used malware to reach part of its IT infrastructure ([PK Softech, 2026-10-08](https://pksoftech.ch/de/newsreader/Cyberangriff-auf-die-PKSoftechAG)). The Bernische Pensionskasse's letter of 14 October dates the incident to 2026-09-29 and says software that encrypts data (ransomware) was installed (translated from German) ([BPK, 2026-10-30](https://bpk.ch/hauptnavigation/cybervorfall)); no source names an access vector. The Federal Prosecutor's Office has confirmed to watson.ch that a notorious extortion gang is behind the attack ([watson.ch, 2026-11-03](https://www.watson.ch/schweiz/digital/705538861-pk-softech-ag-und-publica-ransomware-attacke-wirft-neue-fragen-auf)), and Tamedia's Tages-Anzeiger reports that the Akira ransomware group holds about 100 GB of pension data on well over 100,000 current and former federal employees, including staff of the security authorities ([Tages-Anzeiger, 2026-10-20](https://www.tagesanzeiger.ch/akira-gruppe-alt-bundesraete-von-hacker-angriff-betroffen-181002064025)).
  648  
  649  Publica's analysis of the data still available found that data was stolen and data sets destroyed at the supplier, that the data set presumably affected held test data of all current and former insured persons and pensioners, pseudonymised rather than anonymised, and that which persons' data actually left cannot be determined ([Publica, 2026-12-07](https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten)). It now assumes personal data left, which may include AHV numbers, salary and pension data and, for pensioners, IBANs, advises all of them to assume they are affected, and has no confirmed indication of misuse or darkweb publication ([Publica newsletter, 2026-12-07](https://www.publica.ch/de/dokumente/cybervorfall-erkenntnisse-zum-datenabfluss)). PK Softech had confirmed in writing in January 2026 that it deleted the data of the 2019 migration, which the Tages-Anzeiger reports apparently did not happen ([Tages-Anzeiger, 2026-10-21](https://www.tagesanzeiger.ch/akira-hacker-erpressen-loesegeld-mit-publica-daten-654128340841); [Inside IT, 2026-10-22](https://www.inside-it.ch/publica-wollte-pensionskassendaten-loeschen-lassen-20261022)). The Pensionskasse Stadt Zürich says its inquiries indicate that personal data of its insured persons and pensioners, handed over as test data, was stolen ([PKZH, 2026-10-15](https://www.pkzh.ch/de/aktuelles/cyberangriff-softech.html)); the Ticino fund IPCT found data of about 1,800 persons on the attacked server ([IPCT, 2026-10-23](https://www.ipct.ch/Attacco-informatico-criminale-presso-un-fornitore-di-software-dell-IPCT-Lettera-inviata-a-tutti-gli-assicurati-IPCT-b03fe500?i=1)); and the Bernische Pensionskasse still assumes its insured persons' data is not affected but cannot exclude it ([BPK, 2026-12-10](https://bpk.ch/hauptnavigation/cybervorfall)).
  650  
  651  **Exposure:** a body whose staff are insured with Publica, which insures federal administration and ETH domain staff ([watson.ch, 2026-10-08](https://www.watson.ch/schweiz/digital/228405160-pensionskasse-des-bundes-cyberangriff-auf-publica-softwarefirma)), with a fund named above, the Bernische Lehrerversicherungskasse ([BLVK, 2026-10-08](https://blvk.ch/wp-content/uploads/2026/10/20261008_Cyberangriff-auf-Softwarelieferant-von-der-BLV.pdf)), the Pensionskasse der Stadt Zug ([Inside IT, 2026-11-09](https://www.inside-it.ch/auch-pensionskasse-zug-von-pk-softech-hack-betroffen-20261109)) or a fund that Libera AG manages ([NZZ, 2026-10-17](https://www.nzz.ch/wirtschaft/immer-mehr-betroffene-pensionskassen-die-daten-von-ueber-100-000-versicherten-koennten-nun-bei-cyberkriminellen-sein-ld.10035090)), or whose pension administration runs on PK Softech software ([Inside IT, 2026-10-09](https://www.inside-it.ch/weitere-pensionskassen-pruefen-datenabfluesse-20261009)).
  652  
  653  **Detection:** Publica warns that misuse of the data cannot be ruled out and asks members to watch for unusual e-mails, calls or messages ([watson.ch, 2026-10-08](https://www.watson.ch/schweiz/digital/228405160-pensionskasse-des-bundes-cyberangriff-auf-publica-softwarefirma)), so the telemetry to watch is mail-gateway logs and the helpdesk, HR and payroll call and ticket records of affected bodies for contact that cites an AHV number, a salary, a partner's details or an IBAN.
  654  
  655  **Defender takeaway:** Publica now advises all its current and former insured persons and pensioners to assume their data is affected ([Publica newsletter, 2026-12-07](https://www.publica.ch/de/dokumente/cybervorfall-erkenntnisse-zum-datenabfluss)), so the AHV number, date of birth, address, salary and IBAN of anyone insured with Publica or a fund above should not serve as proof of identity, and a request that quotes them, a payout-account change included, deserves a call-back through a known number. An organisation that runs PK Softech software should ask the supplier in writing which personal data it holds outside the productive system: the exposed data at Publica, IPCT and the Pensionskasse Stadt Zürich was test, project or migration data held at the supplier ([Publica, 2026-12-07](https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten); [IPCT, 2026-10-23](https://www.ipct.ch/Attacco-informatico-criminale-presso-un-fornitore-di-software-dell-IPCT-Lettera-inviata-a-tutti-gli-assicurati-IPCT-b03fe500?i=1); [PKZH, 2026-10-15](https://www.pkzh.ch/de/aktuelles/cyberangriff-softech.html)).
  656  
  657  ## Update — 2026-10-10T03:48:33Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 386 words, lines 657-660
  661  ## Improvement — 2026-10-13T03:38:20Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 141 words, lines 661-664
  665  ## Update — 2026-10-15T03:48:00Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 190 words, lines 665-668
  669  ## Update — 2026-10-16T04:11:00Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 279 words, lines 669-674
  675  ## Update — 2026-10-17T03:35:30Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 408 words, lines 675-682
  683  ## Update — 2026-10-20T03:39:20Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 352 words, lines 683-688
  689  ## Update — 2026-10-21T03:47:07Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 301 words, lines 689-694
  695  ## Update — 2026-10-22T03:47:53Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 139 words, lines 695-698
  699  ## Update — 2026-10-23T03:40:13Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 391 words, lines 699-706
  707  ## Update — 2026-10-24T03:41:16Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 361 words, lines 707-712
  713  ## Update — 2026-10-25T03:37:54Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 175 words, lines 713-716
  717  ## Correction — 2026-10-30T03:55:40Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 94 words, lines 717-720
  721  ## Update — 2026-11-04T03:32:27Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 122 words, lines 721-724
  725  ## Correction — 2026-11-08T14:03:55Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 179 words, lines 725-728
  729  ## Update — 2026-11-10T03:43:46Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 135 words, lines 729-732
  733  ## Update — 2026-11-11T03:54:22Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 204 words, lines 733-737
  738  ## Update — 2026-11-12T04:28:00Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 211 words, lines 738-741
  742  ## Correction — 2026-11-15T14:56:39Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 116 words, lines 742-745
  746  ## Update — 2026-12-10T04:59:06Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 189 words, lines 746-751
  752  ## Update — 2026-12-13T15:12:36Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 236 words, lines 752-757
  758  ## Update — 2026-12-15T04:37:10Z
  759  
  760  PK Softech told watson.ch, as finanzen.ch relays, that because the exact scope of the data that left is still unknown it must assume that all its customers are affected, and it does not disclose how many pension funds it serves ([finanzen.ch (AWP), 2026-12-14](https://www.finanzen.ch/nachrichten/konjunktur/cyberangriff-auf-pk-softech-alle-kunden-koennten-betroffen-sein-1036839479); [watson.ch, 2026-12-14](https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein)). Watson counts eight institutions that have publicly disclosed their link to the supplier and adds the Pensionskasse SHP and the Pensionskasse Spital Netz Bern to the funds named above; the Spital Netz Bern case shows that funds without a direct software contract are also affected where their external administrators use the supplier's software ([watson.ch, 2026-12-14](https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein)). For the Migros-Pensionskasse, PK Softech says that data of a small part of its insured persons and pensioners was held on the hacked infrastructure ([watson.ch, 2026-12-14](https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein)).
  761  
  762  The state secretariat for security policy (SEPOS) confirmed to watson.ch that concrete protective and support measures were taken for federal employees with elevated protection need and gives no detail for security reasons ([watson.ch, 2026-12-14](https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein)). Publica's page, with its status of 2026-12-14, reports no indication of a publication of data on the dark web ([Publica, 2026-12-07](https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 4deca8cb30a3f11e30ef24249d8694d56786546f: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-10-09T03:41:00Z"
updated_at: [-"2026-12-13T15:12:36Z"-]{+"2026-12-15T04:37:10Z"+}
@@ -205,0 +206,8 @@ sources:
  {+- url: "https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein"+}
{+    publisher: "watson.ch"+}
{+    date: "2026-12-14"+}
{+    role: corroborating+}
{+  - url: "https://www.finanzen.ch/nachrichten/konjunktur/cyberangriff-auf-pk-softech-alle-kunden-koennten-betroffen-sein-1036839479"+}
{+    publisher: "finanzen.ch (AWP)"+}
{+    date: "2026-12-14"+}
{+    role: corroborating+}
@@ -627,0 +636,8 @@ updates:
  {+- at: "2026-12-15T04:37:10Z"+}
{+    run_id: 2026-12-15T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      PK Softech told watson.ch (reported 2026-12-14) that, since the scope of the data that left is still+}
{+      unknown, it must assume all its customers are affected; watson.ch names the Pensionskasse SHP and+}
{+      the Pensionskasse Spital Netz Bern among the funds that have disclosed a link to the supplier.+}
{+    fields: [sources, body]+}
@@ -740,0 +757,6 @@ The Bernische Pensionskasse wrote on 2026-12-10 that it continues to assume its

{+## Update — 2026-12-15T04:37:10Z+}

{+PK Softech told watson.ch, as finanzen.ch relays, that because the exact scope … (126 words, whole in the current state above) … insured persons and pensioners was held on the hacked infrastructure ([watson.ch, 2026-12-14](https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein)).+}

{+The state secretariat for security policy (SEPOS) confirmed to watson.ch that concrete … (55 words, whole in the current state above) … indication of a publication of data on the dark web ([Publica, 2026-12-07](https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten)).+}
