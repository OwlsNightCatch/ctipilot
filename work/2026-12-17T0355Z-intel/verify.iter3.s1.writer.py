import json
R="work/2026-12-17T0355Z-intel/"
V="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV"
A="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x"
N="https://security-hub.ncsc.admin.ch/#/posts/13385"
C="https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog"
CE="https://censys.com/advisory/cve-2026-131524/"
T="https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html"
LM="https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313"
M20="https://www.20min.ch/fr/story/lausanne-un-gros-couac-informatique-perturbe-les-tl-depuis-mardi-soir-103686234"
LFM="https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/lausanne-une-cyberattaque-perturbe-linformatique-des-tl/"
ICT="https://www.ictjournal.ch/news/2026-12-16/les-transports-publics-lausannois-a-leur-tour-victimes-dune-cyberattaque"
rows=[
("6c06ccd1fa",V,"could allow an unauthenticated, remote attacker to execute arbitrary code on an affected device."),
("e394fee353",V,"There are no workarounds that address this vulnerability."),
("b20eacb006",T,"It does not say who is attacking, how many organizations were hit, when the attacks began, or what the attacks achieved."),
("3ba750c4e2",V,"However, those releases do not include the fixes for the vulnerabilities that are described in the security advisory"),
("41f3c2280f",CE,"Upgrading closes the flaw but does not remove an attacker who is already on the device"),
("060e1fa280",A,"Cisco Secure Firewall ASA Software Release First Fixed Release 9.18 and earlier Migrate to a fixed release. 9.20 9.20.4.54 9.22 9.22.3.50 9.23 Migrate to a fixed release. 9.24 9.24.10.3"),
("a698fffa59",CE,"any device that ran a vulnerable release with SSL VPN or IKEv2 client services enabled should be investigated as potentially compromised"),
("0497c8a0d5",CE,"releases before 9.16.4.103 (9.16 and earlier), 9.18.4.94, 9.20.4.49, 9.22.3.26, 9.23.1.47, and 9.24.1.26, plus hot fix builds"),
("454d30b976",N,"CVE-2026-131525 CVSS: 7.4 (HIGH) - Companion SSL VPN authentication logic flaw allowing unauthenticated access via stale handle reuse"),
("e2dc1cbd01",N,"CVE-2026-131527 CVSS: 6.8 (MEDIUM) - Companion SSL VPN flaw allowing hijacking of in-progress logins without a password"),
("429f342ca8",N,"CVE-2026-131526 CVSS: 5.3 (MEDIUM) - Companion SSL VPN flaw allowing cancellation of another user's login attempt via predictable fields"),
("7e5f918025",N,"CVE-2026-131529 CVSS: 5.3 (MEDIUM) - Companion SSL VPN flaw allowing hijacking of pending VPN sessions via insufficient string comparison"),
("e1ec6cb20b",V,"2026-12-16: First Published: › 2026 December 16 16:00 GMT › Version 1.0:"),
("1830e66213",V,"This vulnerability is due to improper handling of an internal buffer."),
("73891d5067",V,"An attacker could exploit this vulnerability by sending crafted HTTP requests to an affected device."),
("f9341b8830",V,"In November 2026, the Cisco Product Security Incident Response Team (PSIRT) became aware of active exploitation of this vulnerability."),
("dbd09c1419",C,"CVE-2026-131524 · added 2026-12-16 · Cisco Secure Firewall Adaptive Security Appliance (ASA) Software (cisa-kev tool; alert dated 2026-12-16)"),
("b272576c3d",V,"For the most complete fix coverage, see the Fixed Software section in the security advisory"),
("0851161b8e",A,"The Cisco PSIRT is not aware of any public announcements or malicious use of the vulnerabilities that are described in this advisory."),
("3983ddeae7",A,"Hot fix: 10.1.1-E-1 for all other platforms"),
("2a9e08a955",V,"Cisco has confirmed that this vulnerability does not affect Cisco Secure FMC Software."),
("10189346cb",A,"are configured for authentication using digital certificates with Simple Certificate Enrollment Protocol (SCEP) enrollment disabled."),
("2c4ac939d6",A,"could allow an unauthenticated, remote attacker to hijack a pending VPN session of another user. This vulnerability is due to an insufficient string comparison."),
("c1c7f1b8b9",CE,"Cisco also notes that those releases do not include the fixes in its separate ASA and FTD SSL VPN advisory"),
("1de2177f47",CE,"Cisco has published no further detail on the mechanism."),
("008d7ac719",CE,"Cisco lists a device as affected only when it runs a vulnerable release and has SSL VPN enabled on an interface, or IKEv2 remote access VPN with client services enabled."),
("9df575e6e7",M20,"Le site internet, l’application TL, le service client ainsi que l’information en temps réel restent notamment affectés."),
("b6e2e2e220",LM,"Ces perturbations résultent de mesures de protection prises à la suite de la cyberattaque."),
("2a60703762",LFM,"ont indiqué mercredi matin les tl dans un communiqué de presse."),
("a19887cac6",ICT,"La nature de la cyberattaque et l’éventuelle compromission de données ne sont pas précisées à ce stade."),
("72398a4934",M20,"De fait, les premiers dysfonctionnements nous ont été signalés mardi soir, aux alentours de 21h30."),
("868d03232e",LM,"L'entreprise a confirmé mercredi matin dans un communiqué que certains de ses serveurs avaient été ciblés."),
("cdd1025114",M20,"Les TL confirment avoir détecté une cyberattaque mardi et avoir aussitôt pris des mesures pour sécuriser leurs systèmes informatiques."),
("85f2046f6f",LFM,"Cette situation est due à des mesures de protection prises à la suite d'une cyberattaque qui a ciblé certains serveurs de l'entreprise."),
("2b11c545e1",M20,"Ce sont toutefois ces mesures de protection qui perturbent encore plusieurs services ce mercredi."),
("48ec094598",M20,"«La menace est désormais contenue», assure l’entreprise."),
]
with open(R+"verification.iter3.s1.claims.yaml","w") as f:
    f.write("claims:\n")
    for cid,u,p in rows:
        f.write("- "+json.dumps({"claim_id":cid,"verdict":"ok","source_url":u,"passage":p},ensure_ascii=False)+"\n")
print(len(rows))
