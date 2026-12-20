import json
R = "2026-12-20T1406Z-audit"
N = "https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/"
NB = "https://www.n-able.com/blog/continuing-to-strengthen-n-central-version-2026-4-2-now-generally-available"
H = "https://www.huntress.com/blog/n-able-disables-cloud-services-following-disclosure-of-able2shell-exploit-chains"
def E(n): return "https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-%d" % n
V = "https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/"
G = "https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2r3w-c2vx-fv5g"
EV = E(133254)
BC = "https://www.bleepingcomputer.com/news/security/critical-xen-orchestra-auth-bypass-flaw-exploited-to-hijack-vm-servers/"
Z1 = "https://www.zataz.com/deux-suspects-interpelles-apres-le-piratage-du-fisc/"
Z2 = "https://www.zataz.com/zerobytes-deux-arrestations-et-des-alias-a-demeler/"
THN = "https://thehackernews.com/2026/09/french-tax-data-theft-using-stolen.html"
MIN = "https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-des-finances-publiques/"
ANSSI = "https://cyber.gouv.fr/actualites/lanssi-publie-le-rapport-dincident-sur-les-cyberattaques-ayant-touche-la-dgfip/"
MS = "https://mysites.guru/blog/balbooa-forms-unauthenticated-file-upload-flaw/"
BCL = "https://www.balbooa.com/help/joomla-forms-documentation/basics/changelog"
EP = "https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation"
EJ = "https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat"
LM = "https://www.lematin.ch/story/lausanne-les-transports-publics-lausannois-victimes-d-une-cyberattaque-103686313"
rows = [
("746cd499df","ok",NB,"While N-central 2026.4.2 completes remediation of the security issues reported in the November 9 disclosures, our work to strengthen the platform continues."),
("f33e2cc462","ok",N,"Upgrade your Agents and Probes to version 2026.4.2.8."),
("9a8c30b3d3","ok",N,"This release addresses the remaining security issues identified in the November 9 disclosures, completing the remediation of all reported issues."),
("41a8fcce76","ok",NB,"Upgrade path: Customers must first upgrade to N-central 2026.4 HF5 (build 2026.4.1.57) before upgrading to 2026.4.2."),
("f9171424f6","ok",H,"CVE-2026-129272 (9.3): A predictable appliance passcode lets a remote, unauthenticated attacker who knows or guesses an appliance ID impersonate that Agent or Probe."),
("165e5b9dd1","ok",H,"CVE-2026-129273 (8.6): Audit Export syslog injection leading to root command execution (requires product administrator)"),
("ab5d31932c","ok",H,"CVE-2026-129274 (8.7): Unauthenticated forged results for any customer's remote execution tasks"),
("d88f513fd4","ok",H,"CVE-2026-129275 (8.2): Unauthenticated download of any customer's Automation Manager policies, including embedded scripts and parameter values"),
("12e2db6f4d","ok",E(126961),"does not authenticate callers of the ServerMMS2 AssetDiscoSimplifiedInfoSubmit operation. A remote, unauthenticated attacker can overwrite the asset data recorded for any appliance."),
("06a0e8f57d","ok",E(126962),"does not authenticate callers of the MaintActionGet operation. A remote, unauthenticated attacker can read and cancel the pending maintenance actions of any appliance."),
("745a41034f","ok",E(126963),"A remote, unauthenticated attacker can alter the recorded state and times of Take Control remote control tasks and the associated audit log entries."),
("6fb9e818e8","ok",E(126964),"returns distinguishable responses for valid and invalid accounts. A remote, unauthenticated attacker can enumerate the email addresses of valid user accounts."),
("ec251fe09a","ok",E(126965),"A remote attacker, in some cases without authentication, can read device and patch data, test passwords of user accounts, send messages to managed agents"),
("8791ce60d6","ok",E(126966),"An authenticated user with view-only access to a device can set configuration that the Windows agent on that device acts on."),
("4081646331","ok",E(126967),"does not check permissions, lacks CSRF protection ... An authenticated attacker can inject arguments into the mail command executed on the server."),
("f5931a0113","ok",E(126968),"An authenticated attacker can upload a crafted service definition to read files accessible to the N-central service account or cause the server to make outbound requests."),
("d3e9145a56","ok",E(126969),"An authenticated attacker can cause the server to connect to arbitrary hosts, including loopback and internal addresses"),
("d6892ff054","ok",E(126970),"An attacker with the credentials of one appliance can forge responses on behalf of another appliance."),
("897e55d7b7","ok",E(126971),"An attacker able to supply or modify the update metadata received by the server can write files outside the download directory and execute code as the N-central service account."),
("fb402d63b7","ok",E(126972),"An attacker able to supply or modify the repository files received by the server can read files accessible to the N-central service account or cause the server to make outbound requests."),
("b1dd512988","ok",NB,"Action required: Upgrade your N-central server to version 2026.4.2 as soon as possible."),
("9736a17c62","ok",N,"Both hosted and on-premises customers must upgrade their Agents and Probes to apply the security updates in this release"),
("91c7e5e80b","ok",N,"Upgrade directly to 2026.4.2.8 from: 2026.4 (Hotfix 5, build 2026.4.1.57)"),
("074c03e14d","F3",E(126971),"CVE-2026-129286 text: An attacker able to supply or modify the update metadata received by the server can write files ... (no authentication statement; same shape on -129287; only the vector has PR:N)"),
("433e1ec6b0","F3",N,"customers running on-premises N-central deployments should upgrade their servers as soon as possible. Hosted N-central servers are upgraded by N-able."),
("c6fd2d6a5c","ok",NB,"Importantly, this release addresses the remaining security issues identified in the November 9 vulnerability disclosures"),
("483b2286b7","ok",N,"A vulnerability in N-central that could allow an authenticated attacker to remotely execute commands on managed Windows devices when legacy API protections are not enabled."),
("514c1a45d5","ok",N,"Published Time: 2026-12-14T18:24:45+00:00 Build Number:2026.4.2.8 (facts hold; second sentence narrates the edit, see F11 finding)"),
("f8f914f037","ok",G,"Xen Orchestra compromise can lead to arbitrary code execution on managed pools and a full XCP-ng node takeover as root."),
("566d98df1b","ok",V,"xo-server: version 5.213.1 (latest channel) - xo-server: version 5.211.2 (stable channel)"),
("4878f6e04b","ok",BC,"The company has released Xen Orchestra 6.9.1 (stable) and 6.10.0 (latest), including patched xo-server packages 5.211.2 and 5.213.1"),
("40f177841e","ok",V,"This vulnerability is actively exploited by a threat actor operating intially from"),
("d86c7364f2","ok",G,"Package: npm xo-server · affected 5.213.0 · patched 5.213.1 and 5.211.2 (KEV: CVE-2026-133469 added 2026-11-25)"),
("56f415a2aa","ok",BC,"date_published: 2026-11-10; Vates advisory published 2026-11-10; KEV added 2026-11-25; vendor PSIRT on own product, exploitation stated by Vates"),
("a18e4eb0b5","ok",V,"If Xen Orchestra was installed from source, it is strongly recommended to update to the latest `master`"),
("6b5880b71a","ok",EV,"This vulnerability is actively exploited in the wild. This vulnerability is fixed in 6.9.2 and 6.10.1. datePublished Nov 23, 2026; baseScore 9.8, 3.1"),
("8e83ec46bb","ok",V,"Xen Orchestra compromise can lead to arbitrary code execution on managed pools and a full XCP-ng node takeover as `root`. (detection lists /etc/ld.so.preload and /etc/cron.d/zz-ustar* files)"),
("9a0dfff811","ok",EV,"xo-server product_version 5.213.0, < 5.213.1 (and < 5.211.2 for the stable line)"),
("720e76c6a3","ok",G,"Fresh read: Summary, Details, Proof of concept and Impact sections carry no exploitation-in-the-wild statement; PoC: The object cookie returned 200 with unexpired token IDs"),
("837624de35","ok",EV,"xo-server product_version 5.213.0, < 5.213.1; Vates: This vulnerability is actively exploited by a threat actor; GHSA has no exploitation text"),
("5805760721","ok",Z1,"Le parquet cite également plusieurs autres organisations parmi les victimes des attaques attribuées au groupe. France Travail, la Fédération française de handball, Intermarché, SFR, Bureau Vallée et Pulsy"),
("9f28b416aa","ok",Z2,"On notera que le « 3ème homme » de la bande, xMetah, n’a pas eu son compte coupé."),
("58e769c997","ok",THN,"Its detection sensors sit only at the entry and exit points of the RIE and the internet, and the agency has no access to application logs."),
("6e4d432cc9","ok",MIN,"reposant sur des usurpations d'identifiants d'un agent de la DGFIP et d'un tiers habilité"),
("1674e76cf3","ok",ANSSI,"la compromission des systèmes d’information de la DGFiP est la conséquence de l’exploitation de faiblesses dans trois domaines"),
("0664075221","ok",THN,"ANSSI's own monitoring missed the theft too. Its detection sensors sit only at the entry and exit points of the RIE and the internet"),
("c1f445ef53","ok",ANSSI,"Du fait du placement de ses sondes de détection, de l'absence de marqueurs de compromission réseau pertinents ... (page names neither edges-only nor application logs)"),
("4f2d8b115f","F3",ANSSI,"Du fait du placement de ses sondes de détection ... l’ANSSI n’a pas été en mesure de détecter les comportements suspects."),
("aa3fd2eda9","ok",MS,"who replied the same day and released the fix in version 2.4.1 the next day, on 9 July 2026, crediting Phil Taylor as the reporter."),
("a57e027789","ok",BCL,"Uploaded files now receive randomly generated server-side filenames instead of preserving client filenames - Added CSRF protection to frontend file upload requests"),
("55b766de82","ok",MS,"saved under a name the attacker cannot predict, which defeats the classic double-extension trick."),
("a24dbc95ef","ok",MS,"a popular drag-and-drop form builder for Joomla, installed as the `com_baforms` component and used for contact, registration, and survey forms on thousands of sites."),
("c7ee4404e4","ok",MS,"disclosed it privately to Balbooa, and they responded the same day and shipped the fix in 2.4.1 within a day; no mention of Swiss or public-sector installations"),
("5c72aee956","ok",MS,"| 9 July 2026 | Forms 2.4.1 | The unauthenticated file upload described in this post | CVE-2026-56291 |"),
("8697218f88","ok",EP,"Countries: Finland, France, Germany, Italy, Japan, Netherlands, Poland, Romania, Singapore, Sweden, Switzerland, United Kingdom, United States"),
("050cb54fa8","ok",EJ,"Authorities from 12 countries, coordinated by Eurojust and Europol, took targeted action against Akira"),
("705245688c","ok",EP,"Authorities involved in the action day: ... Singapore: Singapore Police Force (SPF), Cyber Command ... Countries: Finland, France, Germany, Italy, Japan, Netherlands, Poland, Romania, Singapore"),
("8c1aed9779","ok",EJ,"Authorities from 12 countries (Eurojust) against Europol Countries list of 13 including Singapore (see F11 finding on the section)"),
("4462201011","ok",LM,"Si les bus et métros circulent normalement, plusieurs services d'information aux voyageurs sont hors service. (no source states an OT impact)"),
]
assert len(rows)==59, len(rows)
assert len(set(r[0] for r in rows))==59
out = ["claims:"]
for cid,v,u,p in rows:
    p=p[:200]
    out.append("  - " + json.dumps({"claim_id":cid,"verdict":v,"source_url":u,"passage":p}, ensure_ascii=False))
open("work/%s/verification.iter3.s2.claims.yaml"%R,"w").write("\n".join(out)+"\n")
print("rows",len(rows))
