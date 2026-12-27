import json
E="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864"
F="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867"
C="https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog"
B="https://ccb.belgium.be/advisories/warning-two-critical-vulnerabilities-pingidm-can-be-exploited-execute-arbitrary-scripts"
BC="https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/"
S="https://s-edv.com/news/konfipay-sicherheitsvorfall-dezember-2026-ebics-konten-pruefen"
P="https://www.cisbox.com/konfipay/"
rows=[
("70d92100b9","ok",E,"CVSS 4.0 base score 9.3, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:N."),
("9595e64d06","ok",C,"Accordingly, CISA has removed these vulnerabilities from the Catalog."),
("76c69f886d","ok",E,"# EUVD-2026-141864 (CVE-2026-80325, GHSA-f9ff-x25v-cjv6) Assigner: Ping Identity."),
("26660b54c9","ok",E,"allows an authenticated user to use policy object validation to execute arbitrary scripts on the IDM server."),
("3795594dd6","ok",E,"New installations of versions 8.1.2, 8.0.3, and 7.5.4 are unaffected by default, but upgrading to one of these versions requires a configuration update."),
("2cb6f929c4","ok",B,"PingIDM versions 8.1.0 to 8.1.1, 8.0.0 to 8.0.2, 7.5.0 to 7.5.3, 7.4.0 to 7.4.3 and 7.3.0 to 7.3.3 (CVE-2026-80325 and CVE-2026-80326)"),
("d173b60dff","ok",B,"PingIDM versions 7.2.0 to 7.2.2, 7.1.0 to 7.1.6 and 7.0.0 to 7.0.4 (CVE-2026-80326 only)"),
("efca8f5d6c","ok",B,"An authenticated user can use policy object validation to execute arbitrary scripts on the IDM server."),
("676ea65c9a","ok",F,"allows a lower privileged user to bypass field-level access controls through managed object copying."),
("5427aa8d25","ok",C,"Updated December 17, 2026 ... CISA has determined that there is insufficient evidence to support the continued inclusion of CVE-2026-80325 and CVE-2026-80326"),
("a08248e65e","ok",B,"These vulnerabilities are actively exploited in the wild. Patching as quickly as possible is essential"),
("2f7ff481b6","ok",E,"EPSS: 7.68. Exploited since Dec 4, 2026, 12:00:00 AM."),
("42198e3918","ok",F,"Improper Preservation of Permissions vulnerability in PingIDM allows a lower privileged user to bypass field-level access controls"),
("320d88335f","ok",C,"CISA has added three new vulnerabilities to its KEV Catalog, based on evidence of active exploitation."),
("798fcd4476","ok",B,"A lower-privileged user can bypass field-level access controls by copying managed objects."),
("9762dcbc38","ok",C,"CISA has removed these vulnerabilities from the Catalog."),
("0c368acf2a","ok",C,"**Updated December 17, 2026**"),
("2636ff8361","ok",B,"**Last update:** 07/12/2026 ... These vulnerabilities are actively exploited in the wild."),
("3fbedfc508","ok",C,"insufficient evidence to support the continued inclusion of CVE-2026-80325 and CVE-2026-80326 in the Known Exploited Vulnerabilities (KEV) Catalog."),
("af506c41cc","ok",BC,"EBICS-Zugänge sieht cisbox ausdrücklich als kompromittiert an."),
("1d74af06cc","ok",BC,"Unbefugte haben sich ab dem 17. Dezember 2026 Zugriff auf Teile der Plattform verschafft, Daten abgerufen und in Einzelfällen nicht autorisierte Zahlungen eingereicht."),
("32a808d488","F3",S,"Die Zahlungsplattform konfipay ist nach einem Sicherheitsvorfall abgeschaltet, das bestätigt die Statusseite am 25. Dezember 2026."),
("bc654cf38b","ok",BC,"und in Einzelfällen nicht autorisierte Zahlungen eingereicht. ... EBICS-Zugänge sieht cisbox ausdrücklich als kompromittiert an."),
("1403c6cbbb","ok",BC,"Alle Umsätze und offenen Aufträge seit dem 17. Dezember 2026 auf den mit konfipay verbundenen Bank- und PayPal-Konten durchsehen."),
("e3d45e0964","ok",BC,"Administratoren der Plattform bzw. Kunden wurden durch den Anbieter cisbox GmbH ... per Mail über folgendes in Kenntnis gesetzt."),
("bed346bac9","ok",BC,"betrifft der Vorfall Namen und E-Mail-Adressen von Benutzern, Bankverbindungen und EBICS-Zugänge, auf die Unbefugte zugreifen konnten."),
("1b5f2e545d","ok",S,"Die Einzelheiten zu Zeitraum, EBICS und Zahlungen stammen bisher nur aus dem Bericht über die Kundenmitteilung, die Statusseite bestätigt sie nicht."),
("b8e6c51caf","ok",P,"Banken in Deutschland, Österreich, der Schweiz, Liechtenstein und den Niederlanden sowie PayPal, direkt integriert."),
("84c8b4298b","ok",S,"weist das deutsche Portal für den 24. Dezember durchgehend als offline aus, das Schweizer Portal für einen Teil des Tages."),
("0ce2f46f6c","ok",BC,"Kontobewegungen prüfen: Alle Umsätze und offenen Aufträge seit dem 17. Dezember 2026"),
("315706f809","ok",BC,"Dringende Zahlungen direkt bei der Bank einreichen – vorher prüfen, ob sie nicht bereits über konfipay ausgeführt wurden."),
("e3072b96ba","ok",BC,"Unbefugte haben sich ab dem 17. Dezember 2026 Zugriff auf Teile der Plattform verschafft, Daten abgerufen"),
("cefa35c679","ok",BC,"am 23. Dezember 2026 komplett vom Netz genommen, missbrauchte Zugänge gesperrt, den Austausch der EBICS-Schlüssel eingeleitet sowie beteiligte Banken und das Landeskriminalamt"),
("192e428a9b","ok",S,"Offen bleiben der Weg der Angreifer, der Umfang der abgeflossenen Daten und die Höhe möglicher Schäden."),
("0dd3d2b58c","ok",BC,"Ein Blog-Leser hat mich über einen Sicherheitsvorfall bei der Banking-Plattform Konfipay (Nachfolger von WinData) informiert."),
("27aa275263","ok",BC,"Unbefugte haben sich ab dem 17. Dezember 2026 Zugriff auf Teile der Plattform verschafft"),
]
with open("work/2026-12-27T0355Z-intel/verification.iter1.s3.claims.yaml","w") as f:
    f.write("claims:\n")
    for cid,v,u,p in rows:
        assert len(p)<=200,(cid,len(p))
        f.write("- "+json.dumps({"claim_id":cid,"verdict":v,"source_url":u,"passage":p},ensure_ascii=False)+"\n")

K="2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised"
I="2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm"
findings=[
{"code":"F3","category":"claim-not-supported","class":"scope","entry":K,"claim_id":"32a808d488",
 "url_or_quote":"the operator's status page confirms only the outage, as S-EDV reads it",
 "summary":"S-EDV says the status page confirms more than an outage: 'Die Zahlungsplattform konfipay ist nach einem Sicherheitsvorfall abgeschaltet, das bestätigt die Statusseite am 25. Dezember 2026' and 'Die Systeme wurden vorsorglich abgeschaltet, interne und externe Fachleute untersuchen den Vorfall. Ob und in welchem Umfang Daten betroffen sind, werde geprüft.' Fix sourcing_note and the body sentence 'confirms the outage': the operator confirms a security incident, a precautionary shutdown and an investigation, but not the period, EBICS or payment details."},
{"code":"F8","category":"needs-more-research","entry":K,
 "url_or_quote":"**Exposure:** konfipay customers.",
 "summary":"Missing decision in BornCity's item: 'konfipay agiert als Auftragsdatenverarbeiter ... Daher kann und dürfte der Vorfall für die Kunden selbst eine Meldepflicht nach Art. 33 DSGVO ... auslösen (72-Stunden-Frist ab Kenntnis)'. An affected customer must assess its own breach notification now (S-EDV repeats it, attributed to BornCity). Add one clause attributed to BornCity (konfipay processes data for customers, who may have their own notification duty); it can replace 'and the status page showed the Swiss portal offline for part of 24 December'."},
{"code":"F8","category":"needs-more-research","class":"version","entry":I,
 "url_or_quote":"**Exposure:** PingIDM on a release listed for either flaw",
 "summary":"This correction cut every affected range and fix statement from the analysis (word diff: 'CVE-2026-80325 affects PingIDM 7.3.0 to 7.3.3 ... upgrading to one of them requires a configuration update'), so no prose says which releases are 'listed' or what fixes them; they survive only in cves[] and actions[0]. The cited EUVD records carry them. Name the ranges in the Exposure line (7.3.0 to 8.1.1 releases listed for both flaws; 7.0.0 to 7.2.2 releases for CVE-2026-80326 only; 8.1.2/8.0.3/7.5.4 need the configuration update on upgrade); it can replace the Defender takeaway."},
{"code":"F11","category":"editorial-advisory","entry":I,
 "url_or_quote":"**Defender takeaway:** the deadline that rested on the KEV listing no longer applies; schedule these by who can log in to the IDM server, and keep the configuration update in the plan.",
 "summary":"The entry states no deadline and a KEV due date never bound Swiss readers (check 18: no KEV/BOD due date as a reason to act; the CISA page says BOD 26-04 applies only to FCEB agencies); the configuration-update clause repeats actions[0]. Cut the takeaway, or reduce it to 'schedule these by who can log in to the IDM server'."},
{"code":"F11","category":"editorial-advisory","entry":I,
 "url_or_quote":"CISA added both to its Known Exploited Vulnerabilities catalog with this alert",
 "summary":"'this alert' has no antecedent in the prose (the sentence that named the 4 December listing was cut). Write 'with its alert of 4 December'."},
{"code":"F11","category":"editorial-advisory","class":"revision","entry":I,
 "url_or_quote":"ENISA's records still carry an exploited-since date of 4 December",
 "summary":"A current-state clause on a revised page cited by its 2 December publication date; both EUVD records print 'updated Dec 21, 2026', after CISA's removal. Write 'ENISA's records, updated 21 December, still carry ...'."},
{"code":"F11","category":"editorial-advisory","entry":K,
 "url_or_quote":"**Detection:** unauthorised payments or open orders on connected bank and PayPal accounts since 17 December",
 "summary":"The Detection line repeats actions[0] ('check every transaction and open order on connected bank and PayPal accounts since 17 December') with nothing added. Cut one of the two (the line)."},
{"code":"F11","category":"editorial-advisory","class":"revision","entry":K,
 "url_or_quote":"cisbox's product page lists Swiss and Liechtenstein banks among those integrated",
 "summary":"Current-state clause on a page revised in place (published 2025-03-11, modified 2026-12-23) cited by the 2025 date. Add 'as of 27 December' (or name the 23 December revision) in the prose."},
]
with open("work/2026-12-27T0355Z-intel/verification.iter1.s3.findings.yaml","w") as f:
    for x in findings:
        f.write("- "+json.dumps(x,ensure_ascii=False)+"\n")
notes={
"model":"Sonnet 5.6 (`claude-sonnet-5-6`)",
"deltas":[],
"coverage":"no missed angle found for this shard's two entries (whole-run checks belong to s1). Brief question, CVE-2026-80326 status [patch-available]: supported. The CVE record tags Ping's download page as [patch] (the cited EUVD record lists the same URL), CCB advises installing updates for both flaws, and the affected ranges stop below 8.1.2/8.0.3/7.5.4; 'No fixed version named in the CVE record' is accurate.",
"retro":["The konfipay status page is a script shell that no rung rendered (jina credit exhausted), so the operator's wording could be checked only through S-EDV; a captured copy of its text in the body cache would settle it."],
"telemetry":"webfetch_calls=0 websearch_calls=0 bridge_fetches=6 urls_checked=8",
}
with open("work/2026-12-27T0355Z-intel/verification.iter1.s3.notes.yaml","w") as f:
    for k,v in notes.items():
        f.write(k+": "+json.dumps(v,ensure_ascii=False)+"\n")
