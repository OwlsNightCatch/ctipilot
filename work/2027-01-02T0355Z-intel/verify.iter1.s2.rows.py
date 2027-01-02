import yaml
A="https://github.com/RocketChat/Rocket.Chat/security/advisories/GHSA-c4hh-x6mf-88r9"
V="https://www.vulncheck.com/advisories/meteor-before-3.3.4-3.4.3-and-3.5.4-prototype-pollution-via-ejson-escape"
O="https://blog.ostorlab.co/meteor-ddp-account-takeover-cve-2026-162163.html"
M="https://github.com/meteor/meteor"
R="https://github.com/RocketChat/Rocket.Chat"
FI="https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html"
OF="https://www.ouest-france.fr/societe/cyberattaque/le-site-de-traitement-des-permis-de-conduire-suspendu-par-prevention-apres-une-suspicion-de-cyberattaque-5c1893c0-04f3-11f2-9efb-48a3d252f214"
F24="https://www.france24.com/fr/france/20261231-sites-suspendus-donn%C3%A9es-vol%C3%A9es-les-services-publics-sous-une-vague-de-cyberattaques"
FB="https://frenchbreaches.com/alertes/bourges-cyberattaque-site-mairie-laurent-nunez-myc4h9nmkr9ijcdclch"
LF="https://www.lefigaro.fr/secteur/high-tech/un-pirate-revendique-une-vaste-cyberattaque-contre-le-ministere-du-logement-et-de-la-ville-20270101"
DG="https://www.impots.gouv.fr/actualite/indisponibilite-des-portails-de-la-dgfip-et-du-site-impotsgouvfr-du-31-decembre-2026-au-4"
REL="https://github.com/RocketChat/Rocket.Chat/releases/tag/9.1.3"
rows=[
("3dcd574628","ok",V,"contains a prototype pollution vulnerability in the EJSON $escape decoder that bypasses the restricted collection ID selector check"),
("b3169510d3","ok",A,"We have observed this vulnerability being exploited in the wild. Upgrade immediately."),
("a0992735f7","ok",O,"No public proof of concept or in-the-wild exploitation is reported."),
("a908b7c187","ok",A,"An attacker without an account can read a user's password reset token, set a new password and log in as that user, including as an administrator."),
("5455b19012","F4",REL,"GitHub release API for tag 9.1.3: published_at 2026-12-31T17:38:39Z; the advisory's Remediation names versions only, no release date"),
("0382a69439","ok",A,"Reset the passwords and two-factor authentication of privileged users, and revoke their sessions and personal access tokens."),
("5e0d4fd34c","ok",A,"Package: other Rocket.Chat · affected >= 9.1.0, < 9.1.3 · patched 9.1.3"),
("09c56c80c9","ok",O,"Both CVE records rate CVSS v4.0 9.3 Critical."),
("ec60bcc719","ok",A,"Published: 2027-01-01T16:48:40Z"),
("7c18b0afec","F3",A,"Two-factor authentication is not sufficient protection, because the same technique can be used to recover TOTP secrets."),
("5e9acf4395","ok",V,"Meteor before 3.3.4, 3.4 before 3.4.3, and 3.5 before 3.5.4 contains a prototype pollution vulnerability"),
("37422adf72","ok",A,"Disabling the **Password Reset** setting does not prevent exploitation."),
("ff3e1ab1e0","ok",O,"Upgrade the application to Meteor 3.4.4 or 3.5.5"),
("70a5410ea3","ok",A,"Review administrator accounts and recent password changes."),
("e6422437d4","ok",O,"If a reverse proxy or WAF records WebSocket frames, search for `requestLoginTokenForUser`, `$expr` and `__proto__` in the DDP messages."),
("7b8e854f4a","ok",A,"Upgrading does not remove an attacker who already has access."),
("1e21cd3fea","ok",A,"Rocket.Chat is affected by CVE-2026-162163, a vulnerability in the Meteor framework."),
("0f0d215371","ok",A,"The attacker calls `/users/updateAsync` repeatedly with queries against the stored token, and uses the responses to recover it one character at a time."),
("1833296779","ok",A,"If your server was exposed, also:"),
("6cff6572ff","ok",O,"Then review the accounts for unexpected password resets, new TOTP enrollments, new sessions and changed recovery addresses."),
("618e5eb277","ok",O,"A hit is a lead, not proof."),
("f52159a194","ok",M,"Use the same code whether you’re developing for web, iOS, Android, or desktop"),
("d9ad227f8e","ok",R,"open-source, secure, fully customizable communications platform developed in TypeScript for organizations with high standards of data protection"),
("25f5224963","ok",FI,"Une compromission de données a été caractérisée en fin de matinée"),
("50fbfe57b2","ok",FI,"vont fermer durant les trois prochains jours"),
("a63baa4271","ok",DG,"suspendre temporairement l’accès à ses applications exposées sur Internet"),
("9321c8c2a2","ok",F24,"il a affiché une page noire et le message \"Defaced by 0xRuby\""),
("1793189b63","ok",FI,"des données à caractère personnel\"* ont pu *\"être dérobées"),
("2898e0974f","ok",OF,"Nous avons eu une intrusion dans le système de France Titres"),
("8956be8571","ok",FI,"Le ministère de l'Intérieur confirme jeudi 31 décembre, dans un communiqué"),
("38701e43cd","ok",F24,"a également indiqué avoir demandé à l'Anssi de réévaluer, \"dans les meilleurs délais\", \"son appréciation\" sur le vote électronique"),
("7ec76d9b79","ok",FB,"À ce stade, aucune exfiltration de données personnelles des habitants n'a été confirmée."),
("629b8ad7b6","F13",LF,"Le pirate informatique, qui aurait déjà ciblé le cadastre et l’Assemblée nationale ces derniers jours, affirme avoir dérobé près de 1,5 milliard"),
]
out={"claims":[{"claim_id":c,"verdict":v,"source_url":u,"passage":p[:200]} for c,v,u,p in rows]}
open("work/2027-01-02T0355Z-intel/verification.iter1.s2.claims.yaml","w").write(yaml.safe_dump(out,allow_unicode=True,sort_keys=False,width=1000))
RC="2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated"
FR="2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits"
findings=[
{"code":"F4","category":"hallucinated-fact","class":"date","entry":RC,"claim_id":"5455b19012",
 "url_or_quote":"actions[0]: \"Upgrade every Rocket.Chat server now to the 1 January 2027 fixed release of its branch\"",
 "summary":"No cited page dates the fixed releases 1 January 2027, and the date is wrong. The advisory was published 2027-01-01 and its Remediation names versions only. The releases were published on 31 December 2026: GitHub release API published_at 2026-12-31T17:38:39Z for 9.1.3 and 18:01:11Z for 8.5.8 (also 31 December for 8.6.7 to 9.0.3; release records last updated 2027-01-01T16:50Z). An operator could take a 31 December build for a pre-fix one. Fix: delete '1 January 2027'."},
{"code":"F13","category":"analytical-link-as-fact","class":"attribution","entry":FR,"claim_id":"629b8ad7b6",
 "url_or_quote":"\"0xRuby claims about 13.3 million profiles from Housing Ministry applications; the ministry had not responded ([Le Figaro, 2027-01-01](...))\"",
 "summary":"The Le Figaro page names no pseudonym ('0xRuby' appears nowhere on it). It says 'Le pirate informatique, qui aurait déjà ciblé le cadastre et l’Assemblée nationale' and relays FrenchBreaches. Fix: add https://www.cyberattaque.org/cyberattaque-du-ministere-du-logement-133-millions-de-personnes-revendiquees/ (2027-01-01, read fresh: 'le hacker 0xRuby affirme avoir dérobé plus de 1,45 milliard d’enregistrements ... du ministère du Logement ... 13,3 millions de personnes') to sources and cite it for the name, or write 'A hacker claims'."},
{"code":"F3","category":"claim-not-supported","class":"modality","entry":RC,"claim_id":"7c18b0afec",
 "url_or_quote":"\"Two-factor authentication does not protect, because the same technique recovers TOTP secrets\"",
 "summary":"The advisory says 'Two-factor authentication is not sufficient protection, because the same technique can be used to recover TOTP secrets.' Both hedges are dropped. Fix: 'Two-factor authentication is not sufficient protection, because the same technique can recover TOTP secrets'. Same class, minor: headline, summary and actions[0] say 'there is no workaround' where the page says 'There is no known workaround'."},
{"code":"F8","category":"needs-more-research","class":"fix","entry":RC,
 "url_or_quote":"summary: \"Upgrade to the fixed release of your branch\"; actions[0]: \"fixed release of its branch\"; Exposure: \"below the fixed release of their branch\"",
 "summary":"Dropped condition that changes what to do. The advisory lists 'affected < 8.5.8 · patched 8.5.8' and no fix on any line below 8.5, so a 7.x or 8.0 to 8.4 server has no fixed release on its branch and must move to 8.5.8 or later. Ostorlab likewise: 'Meteor 2.x has to migrate to Meteor 3 first'. Fix: in actions[0] and summary add 'servers older than 8.5 move to 8.5.8 or later' (it can take the place of '1 January 2027' and '(advisory GHSA-c4hh-x6mf-88r9)'); optionally note the Meteor 2.x migration in Exposure."},
{"code":"F11","category":"editorial-advisory","entry":RC,
 "url_or_quote":"\"**Defender takeaway:** upgrading does not remove an attacker who already has access, so treat an exposed server as possibly compromised until the account review is done\"",
 "summary":"The account review is stated three times (Detection item 1, Defender takeaway, actions[1]); cut the takeaway or fold 'upgrading does not remove an attacker' into actions[1]. Also the second Exposure sentence ('Rocket.Chat servers below ... enabled') has no verb: add 'are affected'."},
{"code":"F11","category":"editorial-advisory","entry":RC,
 "url_or_quote":"\"search DDP messages for `__proto__`, `$expr` and `requestLoginTokenForUser`\"",
 "summary":"Ostorlab gives requestLoginTokenForUser as the method of the sibling CVE-2026-162164 (accounts-passwordless); the exploited path's method is /users/updateAsync (advisory and VulnCheck), which this item omits and only Triage names. Fix: name /users/updateAsync in the item and mark requestLoginTokenForUser as the CVE-2026-162164 marker."},
{"code":"F11","category":"editorial-advisory","entry":FR,
 "url_or_quote":"updates[0].summary: \"The Interior Ministry established on 31 December that data at France Titres had been compromised and that personal data may have been stolen, and is closing all its public websites for three days.\"",
 "summary":"The record summary states less than its section, which also reports the ANSSI e-voting reassessment, the Bourges website defacement and the 13.3 million Housing Ministry claim. Add one sentence for the Bourges defacement and the Housing Ministry claim (check 10d)."},
]
open("work/2027-01-02T0355Z-intel/verification.iter1.s2.findings.yaml","w").write(yaml.safe_dump(findings,allow_unicode=True,sort_keys=False,width=1000))
notes={"model":"Sonnet 5.6 (`claude-sonnet-5-6`)","deltas":[],
"coverage":"no missed angle found in this shard's two entries (whole-run checks 19 and 20 belong to shard s1)",
"retro":["The one costly step was checking the release date in actions[0]: release pages print no date in the extract, so it took the release feed and API.",
"A gate WARN for a date in actions[] that no cached page of the entry prints would catch this before verification."],
"telemetry":"webfetch_calls=0 websearch_calls=0 bridge_fetches=0 urls_checked=18"}
open("work/2027-01-02T0355Z-intel/verification.iter1.s2.notes.yaml","w").write(yaml.safe_dump(notes,allow_unicode=True,sort_keys=False,width=1000))
