import json
N="https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/"
I="https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/"
T="https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html"
S="https://status.ivanticloud.com/incidents/7s1snlgcr914"
C="https://www.cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-011.pdf"
R="https://www.rapid7.com/blog/post/inside-an-artex-operator-workflow-how-automation-scales-credential-theft-and-follow-on-access"
V="https://www.vulncheck.com/blog/hunting-for-artex"
U="https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/"
P="https://www.proofpoint.com/us/blog/threat-insight/security-brief-emerging-threats-artex-signatures-available-community"
rows=[
("329b507d3a","ok",N,"The vendor has also confirmed that a database containing credentials shared with Ivanti ITSM was accessed. It has received reports of those credentials being used against a limited number of environments."),
("64c70e4318","ok",I,"des attaquants ont accédé à une base contenant des identifiants confiés par ses clients. Certains de ces identifiants ont déjà servi à se connecter à des environnements Microsoft 365"),
("55568012cb","ok",T,"The campaign is being tracked by the tech giant under the moniker Storm-3429. Ivanti said: We are only aware of a handful of customers whose data may have been impacted"),
("db53be30c1","ok",T,"threat actors can combine compromised application credentials with AI-enabled tooling ... without requiring interactive user sign-ins. Rotate potentially exposed secrets."),
("fef6e710fa","ok",T,"start with Email & collaboration and Identity & access management ... recommended as the first rotations; IT-Connect: passez en revue celles des principaux de service depuis le 17 décembre"),
("24f37c5033","ok",S,"Investigating, Posted Dec 21, 2026 - 03:22 UTC; Update 'To contain a security incident, Ivanti has proactively suspended ITSM service.' (event 2026-12-21; B/2 fits vendor status plus independent Nomios telemetry)"),
("7a33fa8d73","ok",S,"To contain a security incident, Ivanti has proactively suspended ITSM service.; first post Dec 21, 2026 - 03:22 UTC"),
("ad3ce81dc6","ok",I,"Au total, 13 environnements sont à l'arrêt."),
("676201e364","ok",I,"Ivanti confirme qu'une base de données où étaient stockés des identifiants partagés par ses clients a été consultée."),
("5ea71050fc","ok",T,"\"We are only aware of a handful of customers whose data may have been impacted\" ... reports that \"credentials harvested during the attack have been used on a limited number of customers' environments.\""),
("7eb79e1d7e","ok",T,"The company has also corroborated Microsoft's assessment that the attack is automated, including ARTEX, adding there is no evidence of a zero-day vulnerability."),
("43162f3243","ok",T,"campaign that has targeted Ivanti's service principals and application integrations created under Entra ID tenants since December 19, 2026 ... tracked ... Storm-3429"),
("58d1620fbc","ok",N,"From approximately 01:38 UTC on 20 December 2026 ... confirmed successful authentication using existing application credentials, followed by suspicious Microsoft Graph activity."),
("49016fe82b","ok",I,"on ne sait pas encore comment les attaquants sont entrés ... rien ne permet de faire le lien : d'après l'éditeur, la version Cloud était d'ailleurs patchée depuis le 8 novembre."),
("fff7c88665","ok",T,"ADFS / SAML (Certificate private keys, PFX passwords) ... LDAP / Active Directory (Directory bind-account passwords) ... Salesforce ... start with Email & collaboration and Identity & access management"),
("136df40248","ok",N,"Using AADServicePrincipalSignInLogs, investigate: Successful authentication from previously unseen IP addresses ... at least 30 days of historical authentication."),
("b2a1386f58","ok",T,"Investigate unauthorized credential additions to applications."),
("c697846b06","ok",I,"dans Entra ID, passez en revue celles des principaux de service depuis le 17 décembre, ainsi que les requêtes Microsoft Graph associées"),
("699226090f","ok",N,"An unfamiliar geographical location does not necessarily indicate malicious activity. The important consideration is whether the authentication is unusual for that specific application."),
("665a173bda","ok",I,"17 décembre : première activité suspecte dans WAZ ... 20 décembre : des connexions suspectes sont repérées dans d'autres environnements ... 21 décembre : Ivanti ITSM est entièrement suspendu"),
("e170f5df27","F14",I,"tous les secrets confiés à Ivanti ITSM doivent être considérés comme potentiellement exposés (entry drops 'potentially'); THN: 'a handful of customers whose data may have been impacted'"),
("e4e66288ee","ok",N,"Rotate credentials: Follow Ivanti's guidance ... prioritising email and identity integrations ... review service-principal authentication and Microsoft Graph activity from at least 17 December."),
("d4ae330b78","F3",T,"THN has no database-access statement (only list item 'CMDB / Database imports'); status page says only 'Ivanti has proactively suspended ITSM service'; database fact is on Nomios and IT-Connect"),
("ef525dd7d6","ok",T,"\"The activity involved unauthorized access and use of application credentials used to access Microsoft Graph, conduct reconnaissance, search mailboxes, and establish persistent access,\" Microsoft said"),
("47587ac337","ok",C,"dont le correctif a été publié le 8 décembre 2026 à 19h, des tentatives ont été observées par le C4 dès 8h30 le 9 décembre 2026 ; Artex, Cairn, PentAGI ou Cyberstrike abaissent le niveau technique"),
("b043a4cdf9","ok",C,"Être en mesure d'isoler sans délai d'internet tout système d'information ... l'enchaînement extrêmement rapide des actions ... Il s'agit d'un des marqueurs les plus pertinents à ce jour."),
("ff28f77674","ok",R,"Rotating only the workflow application’s administrator password leaves downstream API keys, refresh tokens, mail passwords and service-account credentials exposed. [Unknown] The route into these n8n instances is not established."),
("3fb85b16c4","ok",V,"Only 414 records from 58 IPs carry evidence in the traffic itself that ties them to an agentic framework, and almost all of that is ARTEX. Old bugs dominate the volume. AI platforms are a steady target."),
("030a4d6005","ok",U,"Maintain at least 90 days of identity and directory logs and correlate separate bursts using shared sessions, tokens or naming patterns. Execute credential revocations, host rebuilds (never clean web servers in place) and secret rotations in synchronized waves"),
("f06bea682d","ok",P,"Proofpoint released a dozen Suricata network rules for Emerging Threats. These are indicator-based detections ... They can also detect legitimate penetration testing."),
("67f76572ff","ok",C,"Le 21/12/2026 ... Le Centre de Coordination des Crises Cyber (C4), composé de l’ANSSI, du COMCYBER, de la DGA, de la DGSE et de la DGSI; report page: Référence CERTFR-2026-CTI-011, 21 décembre 2026"),
("b0828f01f7","ok",R,"Platforms that hold secrets were the prize. Workflow automation, deployment tooling, AI gateways and enterprise integration stores concentrate many downstream identities in one place."),
("da9b7e4524","ok",U,"Rapid retry loops with slight parameter variations after errors ... dozens of unique, short-lived Base64-encoded payloads or single-use scripts (often 40 to over 100 per session) ... multiple distinct User-Agent families ... one-minute window"),
]
with open("work/2026-12-22T0355Z-intel/verification.iter2.s1.claims.yaml","w") as f:
    f.write("claims:\n")
    for cid,v,u,p in rows:
        p=p[:200]
        f.write("- {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n"%(json.dumps(cid),v,json.dumps(u),json.dumps(p,ensure_ascii=False)))
print(len(rows))
