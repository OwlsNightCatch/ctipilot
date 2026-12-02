import json
M="https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012"
NL="https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json"
AP="https://accenture.github.io/cyber-intelligence/micollab-exploitation/"
BSI="https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4608.json"
KEV="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
SO="https://safeonweb.be/en/news/centre-cybersecurity-belgium-and-digitaal-vlaanderen-publish-list-municipalities-affected"
VV="https://www.vvsg.be/nieuwsoverzicht/datalek-bij-total-waste-solutions-vvsg-bundelt-informatie-en-vraagt-verdere"
VRT="https://www.vrt.be/vrtnws/nl/2026/11/25/gegevens-van-1-2-miljoen-vlamingen-gestolen-door-hackersgroep-gh/"
SE="https://secutec.com/nl/nieuws/hackersgroep-ghost-hunters-steelt-de-persoonsgegevens-van-12-miljoen-vlamingen-uit-82"
S1="https://socradar.io/blog/babidighost-ai-augmented-cybercrime/"
S2="https://socradar.io/blog/babidighost-metabase-takeovers/"
Z1="https://www.zataz.com/blackhatsect0r-phishing-bancaire-extorsion-et-industrie/"
BD="https://www.bacs.admin.ch/de/26-ki-agenten-1-de"
BE="https://www.bacs.admin.ch/en/26-ki-agenten-1-en"
SRF1="https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz"
RTS="https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html"
SRF2="https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme"
NW="https://www.netzwoche.ch/news/2026-12-02/ki-agenten-greifen-zehn-schweizer-institutionen-an"
SH="https://shibboleth.net/community/advisories/secadv_20261130.txt"
SHa="https://shibboleth.net/community/advisories/secadv_20261130a.txt"
FAQ="https://shibboleth.atlassian.net/wiki/x/JgDHXgE"
CF="https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/"
SW="https://help.switch.ch/aai/guides/sp/"
HE="https://www.heise.de/en/news/pCloud-reports-successful-attack-on-pCloud-Pass-11544361.html"
CL="https://www.clubic.com/actualite-642046-cyberattaque-contre-pcloud-pass-l-editeur-reconnait-que-les-pirates-ont-eu-acces-aux-coffres-forts-chiffres.html"

R={}
def ok(i,u,p): R[i]=("ok",u,p)
def bad(i,v,u,p): R[i]=(v,u,p)

ok("3f7e2d781a",NL,"Inmiddels is er actief misbruik bekend van in elk geval CVE-2026-133323. Daarnaast ontvangt het NCSC signalen dat kwaadwillenden er mogelijk in geslaagd zijn om ook systemen die reeds upgedate zijn")
ok("6a670ed632",NL,"\"number\": \"1.0.1\", \"summary\": \"Opgeschaald naar High/High: Actief misbruik CVE-2026-133323 waargenomen, geboden security updates mogelijk niet voldoende.\"")
ok("7d63ab22ab",KEV,"CVE-2026-133323 dateAdded 2026-11-25; CVE-2026-133303, -133275, -133311, -133324 dateAdded 2026-11-25 (KEV JSON)")
bad("ae841b42d3","ok",AP,"Treat a suspected compromise as a directory compromise. Reset the LDAP connector account and any Kerberoastable service accounts [...] rotate administrator, SIP trunk, and file-share credentials")
ok("ba672b3648",BSI,"aggregate_severity kritisch; revision 2 (2026-11-25T23:00Z): \"Aktive ausnutzung gemeldet, Bewertung angepasst, CVE's ergänzt\"")
ok("3a6ca614bb",NL,"ob dit plaatsvindt middels misbruik van dezelfde of andere zero-day kwetsbaarheden die nog niet verholpen zijn")
ok("4698e3a00b",AP,"Take forensic images of MiCollab and Border Gateway servers before patching or rebuilding them; Compare MiCollab logs against gateway, proxy, and WAF logs; Treat a suspected compromise as a directory compromise")
ok("4dcb56a1a8",NL,"\"date\": \"2026-12-01T09:58:18.083577Z\", \"number\": \"1.0.1\"; Kans high, Schade high; revision summary quoted verbatim")
ok("f8aa0f31c5",NL,"Inmiddels is er actief misbruik bekend van in elk geval CVE-2026-133323. [...] Momenteel is nog onbekend of dit plaatsvindt middels misbruik van dezelfde of andere zero-day kwetsbaarheden")
ok("df0a9fbc4b",M,"Advisory ID: MISA-2026-0012 First Issue Date: 2026-11-16 Last Updated: 2026-11-24 Revision: 2.0 (no exploitation statement in the page)")
ok("4c0b24a375",NL,"derived from NCSC-NL text on systems that were already updated versus APEX's earlier-intrusion point; follows from the cited pages")
ok("7c3310dce2",NL,"Opgeschaald naar High/High [...] signalen dat kwaadwillenden er mogelijk in geslaagd zijn om ook systemen die reeds upgedate zijn te compromitteren")
ok("084906330e",S2,"Switzerland sweep | Nov 21 to 25 | 2,422 Metabase hosts, 166 Odoo servers, 35,000 subdomains | Several confirmed; no health insurer breached; 1,093 takeovers")
bad("7d5a2ba274","F4",S1,"the server belonged to a service provider that keeps visitor data for Flemish recycling centers, and the stolen data covers about 1.2 million people across 82 Flemish municipalities")
ok("65b7ec9df5",S2,"1,093 Metabase super-admin takeovers out of 19,979 targeted instances; Activity window October 16 to November 25, 2026; Switzerland sweep Nov 21 to 25")
ok("08e7b06bc5",VRT,"Het parket van Oost-Vlaanderen heeft een onderzoek gestart naar de grootschalige hacking bij 82 gemeenten.")
ok("4797bac149",VV,"Op 30 november publiceerden het CCB en het VCDV een officiële lijst van gemeenten [...] datalek bij Total Waste Solutions (TWS), een leverancier van software voor recyclageparken.")
ok("2f75f48d6c",SE,"de gegevens van alle burgers waren niet van elkaar gescheiden, de toegang was onvoldoende beveiligd en de bestanden waren niet versleuteld")
ok("ef2a6e71ac",S2,"A second evidence set, recovered from the host where his AI agent actually ran, covers October 16 to November 25, 2026")
ok("4f3e9c8cdf",SE,"Eis van IT-leveranciers dat de gegevens van verschillende klanten strikt van elkaar gescheiden worden. (Aanbevelingen van Secutec en SOCRadar)")
bad("76e9208796","F3",SO,"It reflects the information available as of today (30/11/2026, 15:00). [page metadata: Published Time: Tue, 01 Dec 2026 14:25:52 GMT]")
ok("74e0ea3813",SO,"The stolen data is offered for sale online and may fall into the hands of cybercriminals and fraudsters. [...] pose as your local council or recycling centre, but also as a bank, a shop or a government department.")
ok("428221df25",VV,"Hoewel het CCB zijn onderzoek heeft afgerond, blijft het onduidelijk welke gegevens van welke inwoners de daders precies buitmaakten. [...] Dat geldt ook voor historische gegevens van de voorganger AIS.")
bad("4067fc0b0f","F4",S1,"the server belonged to a service provider that keeps visitor data for Flemish recycling centers (SOCRadar, joint analysis with Secutec); VRT also: centrale server van een dienstverlener die gegevens van Vlaamse recyclageparken bewaart")
bad("2253ba3972","F5",VRT,"De Bruyckere kan de cijfers niet bevestigen, maar het zou wel om die grootorde gaan. [no inline citation in the section; VRT date 2026-11-25]")
ok("da06a75d9c",VV,"Het VCDV vraagt betrokken besturen om er uit voorzorg van uit te gaan dat alle gegevens die ze ooit via de betrokken toepassing met TWS deelden, waarschijnlijk gestolen zijn.")
ok("6a03abc5dc",SRF2,"sechs kantonale Behörden (davon sei ein Angriff erfolgreich gewesen), zwei Finanzunternehmen (nicht erfolgreich), ein IT-Service-Provider (erfolgreich), eine Bildungsinstitution (erfolgreich)")
ok("a08ca8fc6b",SRF2,"bestätigt im Gespräch mit SRF Meldungen von KI-Cyberattacken auf insgesamt zehn Institutionen")
ok("cc65ed7e5c",SRF2,"Das Bundesamt für Cybersicherheit (Bacs) bestätigt im Gespräch mit SRF Meldungen von KI-Cyberattacken auf insgesamt zehn Institutionen")
bad("4e731717a4","F3",SRF1,"«Wir haben aktuell fünf bestätigte Fälle von Angriffen mit KI-Agenten.» [...] In vier von fünf Fällen seien Systeme erfolgreich gehackt worden. (indirect speech, SRF text)")
ok("2e7799d67e",BD,"In allen dem BACS bekannten Cyberangriffen führte der Einsatz von KI-Agenten zu einer erfolgreichen Kompromittierung der IT-Systeme des Opfers.")
ok("1af2a3ff0f",BD,"sogenannte «Agentic Offensive Frameworks» einsetzen. Dabei handelt es sich um KI-Agenten, welche beispielsweise eigenständig nach Schwachstellen suchen, passende Angriffswerkzeuge auswählen")
ok("8894b79c0f",RTS,"Trois de ces attaques ont ainsi visé des infrastructures critiques; dans deux cas, les attaques ont réussi.")
ok("595236312d",SRF2,"sechs kantonale Behörden (davon sei ein Angriff erfolgreich gewesen), zwei Finanzunternehmen (nicht erfolgreich), ein IT-Service-Provider (erfolgreich) und eine Bildungsinstitution (erfolgreich).")
ok("91cda5ed27",NW,"zehn Institutionen aus vier Sektoren [...] In drei Fällen seien die Angriffe erfolgreich gewesen.")
ok("23eef673ba",BE,"BACS EN page dated 2026-11-24 carries no case count; \"In all cyberattacks known to the NCSC, the use of AI agents led to the successful compromise\"")
ok("63900bfffc",SRF2,"«Ein automatisierter Agent hat unser Netzwerk durchforstet und eine Sicherheitslücke in einer Software entdeckt, die wir üblicherweise zur Erstellung von Formularen verwenden.»")
ok("f875058f73",BD,"Zudem hat sich die Anzahl über das Internet erreichbarer KI-Agenten wie «ARTEX» oder «CyberStrikeAI» seit Oktober 2026 nahezu verdoppelt.")
ok("1424bb7240",SRF2,"sechs kantonale Behörden [...] eine Sicherheitslücke in einer Software, die wir üblicherweise zur Erstellung von Formularen verwenden")
ok("7d013f44a7",SRF2,"Wir konnten anhand der Systemprotokolle überprüfen, wie der Zugriff auf alle Dateien gleichzeitig und sehr schnell erfolgte. [...] indem er Formulare verändert hat.")
ok("e0e0c4bccf",BE,"Critical security updates for systems accessible via the internet should be installed as soon as possible, but no later than 24 hours after release.")
ok("066309b24b",BD,"Sämtliche internen Ressourcen, die über das Internet erreichbar sind, wie z. B. Webmail, VPN usw.. sollten konsequent und ausnahmslos mittels Multi-Faktor-Authentisierung (MFA) oder Passkeys abgesichert werden.")
ok("01b453b9dd",SRF2,"derived recommendation; entry point of the Lugano case is a form-building software flaw (SRF 2026-12-02); see advisory finding on extrapolation to cantonal and communal estates")
ok("73f1430b86",SRF2,"Die Namen gibt das Bundesamt für Cybersicherheit nicht bekannt. [...] sechs kantonale Behörden (davon sei ein Angriff erfolgreich gewesen)")
ok("04c5164e1b",NW,"zehn Institutionen aus vier Sektoren betroffen sind. In drei Fällen seien die Angriffe erfolgreich gewesen.")
ok("a9f73e003b",BE,"BACS EN page, date 2026-11-24, re-read 2026-12-02: no count; \"In all cyberattacks known to the NCSC, the use of AI agents led to the successful compromise\"")
ok("d0b3998ac2",SRF2,"Alan Valnegri, der operative Direktor der Università della Svizzera italiana, sagt: «Ein automatisierter Agent hat unser Netzwerk durchforstet und eine Sicherheitslücke in einer Software [...]»")
ok("e24460dfa3",SRF2,"Die Namen gibt das Bundesamt für Cybersicherheit nicht bekannt. Die Universität Lugano hat sich selbst aus der Deckung gewagt.")
ok("025bf03128",SRF2,"sechs kantonale Behörden (davon sei ein Angriff erfolgreich gewesen) of ten institutions")
ok("f8e5bb8cd2",SRF2,"bestätigt im Gespräch mit SRF Meldungen von KI-Cyberattacken auf insgesamt zehn Institutionen: sechs kantonale Behörden [...]")
ok("afedcf5dca",SH,"Update to V3.3.2 (or later) of the OpenSAML library [...] included in a V3.6.1 release of the Service Provider software on Windows.")
ok("346f5ea9a0",SH,"The attack vector is specific to the SAML 2 Enhanced Client/Proxy (ECP) endpoint, which is enabled by default.")
ok("a230537719",CF,"Shibboleth Service Provider versions antérieures à 3.6.1 (no CVE id on the notice; Shibboleth advisory names none)")
ok("1b1c37bbb3",SH,"critical message processing vulnerability that allows an unauthenticated attacker to forge sessions containing any information desired, defeating any access control measures in place")
ok("ce003bda4d",FAQ,"you MUST at least update the \"libsaml13\" package [...] Updating \"shibboleth\" alone is not going to fix the issue; \"Shibboleth handler invoked at an unconfigured location.\"")
ok("1b3fcf54d6",SH,"a critical message processing vulnerability that allows an unauthenticated attacker to forge sessions containing any information desired, defeating any access control measures in place")
ok("ba582b2506",SH,"Under the right conditions, the forged messages can appear to come from any trusted Identity Provider and contain any data desired by the attacker.")
ok("97f80c2492",SH,"There is a similar bug in the SOAP endpoint(s) but those are not used to create sessions and so exploitation is of much less value")
ok("c46c9e06e5",FAQ,"On Windows, the latest SP installer (3.6.1 or newer) will contain an updated saml DLL; Updating \"shibboleth\" alone is not going to fix the issue")
ok("0bbdb83aeb",CF,"Systèmes affectés - Shibboleth Service Provider versions antérieures à 3.6.1")
ok("6abbe6a023",FAQ,"We believe there is evidence that can usually be seen in web access logs but are holding off on publishiing that detail until a short bit of time has passed")
ok("e5e8189f66",SHa,"Update to V3.6.1 (or later) of the Shibboleth Service Provider [...] SQL injection vulnerabilities in the ODBC StorageService extension")
ok("e1ee4b5722",FAQ,"The ECP/PAOS endpoint is the important one to disable, and most do not use that feature. If you don't know if you use it or not, you almost certainly do not.")
ok("2807989977",FAQ,"you can observe that string near the top of the log produced by shibd [...] OpenSAML-C 3.3.2, Shibboleth 3.6.1")
ok("7856244371",SW,"protect web services operated in the AAI (Switch edu-ID Federation); The Service Provider can protect any web server content by enforcing user authentication with AAI.")
ok("fca8a6aecc",FAQ,"We believe there is evidence that can usually be seen in web access logs [...] https://hostname/Shibboleth.sso/SAML2/ECP")
bad("2d38f6751e","F3",FAQ,"while you can prevent the \"new\" issuance of material needed for the attack to work, that doesn't mean there aren't older messages in the hands of attackers already. Changing an IdP's signing key is the only real defense against that")
ok("f9c8b5bf3c",FAQ,"The ECP/PAOS endpoint is the important one to disable, and most do not use that feature.")
ok("260c2b3ffa",SH,"This is a *critical* vulnerability and MUST be patched or mitigated as documented below")
ok("fa0065fe0c",FAQ,"comment out several lines dealing with ECP/PAOS and SOAP; \"Shibboleth handler invoked at an unconfigured location.\"; Red Hat 6, 7: There isn't one.")
ok("80a3ed70a7",CF,"no CVE id in secadv_20261130, secadv_20261130a or the CERT-FR notice (Risques: Contournement de la politique de sécurité, Injection SQL)")
ok("49f62c55a3",SH,"the forged messages can appear to come from any trusted Identity Provider (derived from mechanism, labelled as such)")
bad("56497f0439","F3",CL,"Mais s'ils en ont récupéré des copies, rien ne les empêche de tenter de retrouver les mots de passe maîtres hors ligne; pu accéder [...] à une copie intégralement chiffrée")
bad("f4f7dc3e9d","F3",HE,"the attackers were able to view some customers' email addresses and gain access to an encrypted copy of pCloud Pass data")
ok("8d93b9818c",HE,"pCloud adds that the fully encrypted copy cannot be read with currently available decryption capabilities.")
ok("b5507a7623",CL,"dans un mail adressé aux personnes concernées ce lundi 30 novembre, que nous avons nous-mêmes reçu [...] l'éditeur confirme désormais que c'est bien le cas")
ok("ebe1734b84",HE,"pCloud says it detected and stopped the incident within hours on Friday, Nov. 27.")
ok("ecd13c55e3",CL,"les attaquants ont, dans l'intervalle, pu accéder aux adresses mail des comptes concernés ainsi qu'à une copie intégralement chiffrée des données")
ok("7aee9a306f",HE,"pCloud says it stopped the IT incident and patched the security vulnerability used [...] pCloud also ended all active sessions. [...] pCloud's cloud storage was not affected.")
ok("405c44001f",CL,"on ignore encore la nature de la faille qui a permis aux pirates de pénétrer les infrastructures du service, tout comme le nombre de comptes concernés")
ok("f12f8f7a93",CL,"sans avoir à composer avec les limitations du nombre de tentatives de connexion ou la double authentification [...] PBKDF2 dans le cas de pCloud Pass")
ok("1b4a7f2a08",HE,"pCloud adds that the fully encrypted copy cannot be read with currently available decryption capabilities.")
ok("1dea2b9b87",HE,"pCloud will never ask for the master password or recovery words.")
ok("609d1f0a5c",HE,"affected users should change the passwords for their most important accounts, such as email and online banking accounts")
bad("fc410ee88a","F3",CL,"modifier le mot de passe maître de son coffre-fort ne protège pas rétroactivement une éventuelle copie récupérée par les pirates")
ok("25f1894b87",HE,"no Swiss public body named in heise or Clubic")
ok("87dcdde680",CL,"derived exposure statement; Clubic: la résistance des coffres-forts [...] dépend donc de la solidité des mots de passe maîtres")

import re
scope=open('work/2026-12-02T1135Z-intel/scope.iter1.yaml').read()
ids=re.findall(r'claim_id: (\w+)',scope)
missing=[i for i in ids if i not in R]
extra=[i for i in R if i not in ids]
print("scope",len(ids),"rows",len(R),"missing",missing,"extra",extra)
with open('work/2026-12-02T1135Z-intel/verification.iter1.claims.yaml','w') as f:
    f.write("claims:\n")
    for i in ids:
        v,u,p=R[i]
        p=p[:200]
        f.write("  - {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n"%(i,v,json.dumps(u),json.dumps(p,ensure_ascii=False)))
