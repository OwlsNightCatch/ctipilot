import yaml
scope = yaml.safe_load(open('scope.iter2.yaml'))['claims']
NCSC='https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json'
MITEL='https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0012'
APEX='https://accenture.github.io/cyber-intelligence/micollab-exploitation/'
BSI='https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4608.json'
SOC1='https://socradar.io/blog/babidighost-ai-augmented-cybercrime/'
SOC2='https://socradar.io/blog/babidighost-metabase-takeovers/'
VRT='https://www.vrt.be/vrtnws/nl/2026/11/25/gegevens-van-1-2-miljoen-vlamingen-gestolen-door-hackersgroep-gh/'
CCB='https://safeonweb.be/en/news/centre-cybersecurity-belgium-and-digitaal-vlaanderen-publish-list-municipalities-affected'
VVSG='https://www.vvsg.be/nieuwsoverzicht/datalek-bij-total-waste-solutions-vvsg-bundelt-informatie-en-vraagt-verdere'
SEC='https://secutec.com/nl/nieuws/hackersgroep-ghost-hunters-steelt-de-persoonsgegevens-van-12-miljoen-vlamingen-uit-82'
BACSDE='https://www.bacs.admin.ch/de/26-ki-agenten-1-de'
BACSEN='https://www.bacs.admin.ch/en/26-ki-agenten-1-en'
SRF1='https://www.srf.ch/news/schweiz/fuenf-bestaetigte-faelle-erstmals-cyberangriffe-mit-ki-agenten-in-der-schweiz'
SRF2='https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-hackt-sich-in-schweizer-systeme'
NETZ='https://www.netzwoche.ch/news/2026-12-02/ki-agenten-greifen-zehn-schweizer-institutionen-an'
RTS='https://www.rts.ch/info/suisse/2026/article/cybersecurite-5-cyberattaques-menees-par-l-ia-en-suisse-29428554.html'
ADV='https://shibboleth.net/community/advisories/secadv_20261130.txt'
ADVA='https://shibboleth.net/community/advisories/secadv_20261130a.txt'
FAQ='https://shibboleth.atlassian.net/wiki/x/JgDHXgE'
SWITCH='https://help.switch.ch/aai/guides/sp/'
CERTFR='https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/'
HEISE='https://www.heise.de/en/news/pCloud-reports-successful-attack-on-pCloud-Pass-11544361.html'
CLUBIC='https://www.clubic.com/actualite-642046-cyberattaque-contre-pcloud-pass-l-editeur-reconnait-que-les-pirates-ont-eu-acces-aux-coffres-forts-chiffres.html'

R = {
# Mitel
'3f7e2d781a': ('ok', NCSC, 'revision 1.0.1: "Opgeschaald naar High/High: Actief misbruik CVE-2026-133323 waargenomen, geboden security updates mogelijk niet voldoende."'),
'6a670ed632': ('ok', MITEL, 'Revision: 2.0; 2.0 | 2026-11-24 | Updated the CVE Numbers; table: 10.3 (10.3.0.18) and earlier. CERT-FR: "versions antérieures à 10.3.0.18"; BSI "<10.3.0.18"'),
'7d63ab22ab': ('ok', NCSC, '"signalen dat kwaadwillenden er mogelijk in geslaagd zijn om ook systemen die reeds upgedate zijn te compromitteren ... nog onbekend of dit plaatsvindt middels ... dezelfde of andere zero-day"'),
'57648c0a8a': ('F3', NCSC, 'page: "signalen dat kwaadwillenden er mogelijk in geslaagd zijn" (may have succeeded); action says "NCSC-NL reports signals that updated systems were compromised too" (hedge dropped)'),
'ba672b3648': ('ok', BSI, '"aggregate_severity": {"text": "kritisch"}; revision 2, 2026-11-25T23:00Z: "Aktive ausnutzung gemeldet, Bewertung angepasst, CVE\'s ergänzt"'),
'3a6ca614bb': ('ok', NCSC, 'Update: "Inmiddels is er actief misbruik bekend van in elk geval CVE-2026-133323. ... signalen dat kwaadwillenden ... systemen die reeds upgedate zijn ... zero-day kwetsbaarheden die nog niet verholpen zijn"'),
'4698e3a00b': ('ok', APEX, '"Reset the LDAP connector account and any Kerberoastable service accounts"; "Compare MiCollab logs against gateway, proxy, and WAF logs"; "image them first"; "patching alone will not close an intrusion"'),
'4dcb56a1a8': ('ok', NCSC, 'revision 1.0.1, 2026-12-01T09:58:18Z; Kans: high, Schade: high; summary text verbatim as quoted'),
'f8aa0f31c5': ('ok', NCSC, '"actief misbruik bekend van in elk geval CVE-2026-133323. Daarnaast ontvangt het NCSC signalen dat kwaadwillenden er mogelijk in geslaagd zijn om ook systemen die reeds upgedate zijn te compromitteren"'),
'df0a9fbc4b': ('ok', MITEL, 'Last Updated: 2026-11-24, Revision: 2.0; no statement on exploitation or on updated systems anywhere on the page'),
'4c0b24a375': ('ok', NCSC, 'derived from NCSC-NL: signals that already-updated systems may have been compromised; APEX: "currently patched organizations cannot assume they were not already compromised"'),
'7c3310dce2': ('ok', NCSC, 'record summary matches NCSC-NL revision 1.0.1 note and Interpretaties text; Mitel page unchanged at revision 2.0'),
# BabidiGhost
'084906330e': ('ok', SOC2, 'second evidence set "covers October 16 to November 25, 2026"; 1,093 takeovers out of 19,979 targets; Switzerland sweep Nov 21 to 25'),
'b69a8a4dd9': ('ok', VRT, '"De Bruyckere kan de cijfers niet bevestigen, maar het zou wel om die grootorde gaan"; "centrale server van een dienstverlener die gegevens van Vlaamse recyclageparken bewaart"'),
'65b7ec9df5': ('ok', CCB, 'list compiled by CCB, VCDV and external sources, as of 30/11/2026 15:00; supplier for recycling centres; no actor or link named; VVSG names Total Waste Solutions'),
'4797bac149': ('ok', VVSG, '"Op 30 november publiceerden het CCB en het VCDV een officiële lijst van gemeenten die getroffen zijn door het datalek bij Total Waste Solutions (TWS)"; list counts 143'),
'2f75f48d6c': ('ok', SEC, '"de gegevens van alle burgers waren niet van elkaar gescheiden, de toegang was onvoldoende beveiligd en de bestanden waren niet versleuteld"'),
'ef2a6e71ac': ('ok', SOC2, '"A second evidence set ... covers October 16 to November 25, 2026"'),
'6f2f531426': ('ok', CCB, '"compiled by combining information from the CCB, the Flemish Centre for Digital Security ... and external sources ... as of today (30/11/2026, 15:00)"; five provinces, 143 entries counted'),
'74e0ea3813': ('ok', CCB, '"The stolen data is offered for sale online ... pose as your local council or recycling centre, but also as a bank, a shop or a government department."'),
'428221df25': ('ok', VVSG, '"Hoewel het CCB zijn onderzoek heeft afgerond, blijft het onduidelijk welke gegevens van welke inwoners ... ook voor historische gegevens van de voorganger AIS."'),
'5d1926c82d': ('ok', SOC1, '"Their data sat on a central server run by a service provider for the region\'s recycling centers"; neither CCB nor VVSG page names an actor or intrusion path'),
'68e71d218b': ('ok', VRT, '"De Bruyckere kan de cijfers niet bevestigen, maar het zou wel om die grootorde gaan." (article dated 2026-11-25)'),
'da06a75d9c': ('ok', VVSG, 'record summary matches CCB list (143), VVSG naming of Total Waste Solutions, VCDV assume-all-stolen request incl. predecessor AIS'),
# BACS
'6a03abc5dc': ('ok', SRF2, 'BACS "bestätigt im Gespräch mit SRF Meldungen ... auf insgesamt zehn Institutionen": six cantonal (one successful), two finance (not), IT provider (yes), education (yes) = three'),
'a08ca8fc6b': ('ok', SRF2, '"sechs kantonale Behörden (davon sei ein Angriff erfolgreich gewesen)"; BACS confirms reports on ten institutions in conversation with SRF'),
'cc65ed7e5c': ('ok', SRF1, '"In vier von fünf Fällen seien Systeme erfolgreich gehackt worden" (indirect speech); RTS: "dans deux cas, les attaques ont réussi"; BACS page carries no count'),
'1750e2335f': ('ok', SRF2, 'ten institutions per SRF/BACS; SRF1: five confirmed cases, four of five hacked; BACS page: "In all cyberattacks known to the NCSC ... successful compromise"'),
'2e7799d67e': ('ok', BACSDE, '"Betroffen ... verschiedene Unternehmen sowie Betreiberinnen kritischer Infrastrukturen aus mindestens zwei Sektoren. In allen dem BACS bekannten Cyberangriffen führte der Einsatz von KI-Agenten zu einer erfolgreichen Kompromittierung"'),
'1af2a3ff0f': ('ok', BACSDE, '"setzten die Angreifer sogenannte «Agentic Offensive Frameworks» ein. ... KI-Agenten, welche beispielsweise eigenständig nach Schwachstellen suchen, passende Angriffswerkzeuge auswählen"'),
'8894b79c0f': ('ok', SRF1, '"drei Betreiberinnen kritischer Infrastrukturen ... «Wir haben aktuell fünf bestätigte Fälle ...» In vier von fünf Fällen seien Systeme erfolgreich gehackt worden"; RTS: three CI attacks, two successful'),
'595236312d': ('ok', SRF2, 'cantonal 6 (1 successful), two financial (not successful), IT-Service-Provider (erfolgreich), Bildungsinstitution (erfolgreich); "Die Namen gibt das Bundesamt ... nicht bekannt"'),
'91cda5ed27': ('ok', NETZ, '"zehn Institutionen aus vier Sektoren ... In drei Fällen seien die Angriffe erfolgreich gewesen"'),
'23eef673ba': ('ok', BACSEN, 'page carries no count of cases; SRF2 wrote "Meldungen" (reports) where SRF1 wrote "bestätigte Fälle"'),
'63900bfffc': ('F3', SRF2, 'page: logs verified the fast access to all files ("anhand der Systemprotokolle"); altered forms are "Spuren in unseren Systemen", not stated as log content (low confidence)'),
'f875058f73': ('ok', BACSDE, '"Anzahl über das Internet erreichbarer KI-Agenten wie «ARTEX» oder «CyberStrikeAI» seit Oktober 2026 nahezu verdoppelt"; "Standard- oder leicht erratbare Passwörter sowie bekannte Schwachstellen"'),
'1424bb7240': ('ok', SRF2, 'six cantonal authorities among ten; "Sicherheitslücke in einer Software, die wir üblicherweise zur Erstellung von Formularen verwenden"'),
'7d013f44a7': ('F3', SRF2, '"Wir konnten anhand der Systemprotokolle überprüfen, wie der Zugriff auf alle Dateien gleichzeitig und sehr schnell erfolgte. Der Hacker hat zudem ... Spuren ... indem er Formulare verändert hat" (low confidence)'),
'e0e0c4bccf': ('ok', BACSEN, '"Critical security updates for systems accessible via the internet should be installed as soon as possible, but no later than 24 hours after release."'),
'066309b24b': ('ok', BACSDE, 'geo-blocking / «Allow-Liste»; "Sämtliche internen Ressourcen, die über das Internet erreichbar sind ... konsequent und ausnahmslos mittels MFA oder Passkeys abgesichert"'),
'b4e652d038': ('ok', BACSEN, 'derived from BACS patch-within-24-hours and default/easily-guessed-password statements; no extrapolation to cantonal or communal estates remains'),
'73f1430b86': ('ok', SRF2, 'ten institutions; six cantonal (one successful), two financial (not), IT provider (yes), education (yes); "Die Namen gibt das Bundesamt für Cybersicherheit nicht bekannt"'),
'04c5164e1b': ('ok', NETZ, '"zehn Schweizer Institutionen aus vier Sektoren ... In drei Fällen waren die Angreifer erfolgreich" (laut SRF)'),
'a9f73e003b': ('ok', BACSEN, 'page date 2026-11-24, re-read 2026-12-02: no count; "In all cyberattacks known to the NCSC ... successful compromise"'),
'd0b3998ac2': ('F3', SRF2, '"Zugriff auf alle Dateien gleichzeitig und sehr schnell" from "Systemprotokolle"; forms altered are "Spuren in unseren Systemen" (low confidence); COO "operativer Direktor" ok'),
'e24460dfa3': ('ok', SRF2, '"Die Namen gibt das Bundesamt ... nicht bekannt. Die Universität Lugano hat sich selbst aus der Deckung gewagt."'),
'025bf03128': ('ok', SRF2, 'derived: six of ten institutions are cantonal authorities in SRF\'s list'),
'f8e5bb8cd2': ('ok', SRF2, 'record summary matches SRF list and sourcing; five earlier confirmed cases per SRF 2026-11-26'),
# Shibboleth
'afedcf5dca': ('ok', FAQ, '"The fix is part of OpenSAML 3.3.2"; "On Windows, the latest SP installer (3.6.1 or newer) will contain an updated saml DLL with the fix"; advisory: ECP "enabled by default"'),
'346f5ea9a0': ('ok', ADV, '"The attack vector is specific to the SAML 2 Enhanced Client/Proxy (ECP) endpoint, which is enabled by default."'),
'a230537719': ('ok', CERTFR, 'CERT-FR: "Shibboleth Service Provider versions antérieures à 3.6.1"; no CVE id on advisory, CERT-FR or FAQ; SWITCH: SP "to protect web services operated in the AAI"'),
'1b1c37bbb3': ('ok', ADV, 'critical; "unauthenticated attacker to forge sessions containing any information desired"; Update to V3.3.2; V3.6.1 on Windows; mitigation: disabling ECP profile; FAQ: libsaml13'),
'ce003bda4d': ('ok', FAQ, '"you MUST at least update the libsaml13 package"; "Updating shibboleth alone is not going to fix the issue"; "Shibboleth handler invoked at an unconfigured location."'),
'1b3fcf54d6': ('ok', ADV, '"critical message processing vulnerability that allows an unauthenticated attacker to forge sessions containing any information desired, defeating any access control measures in place"'),
'ba582b2506': ('ok', ADV, '"Under the right conditions, the forged messages can appear to come from any trusted Identity Provider and contain any data desired by the attacker."'),
'97f80c2492': ('ok', ADV, '"specific to the SAML 2 Enhanced Client/Proxy (ECP) endpoint, which is enabled by default. There is a similar bug in the SOAP endpoint(s) but those are not used to create sessions"'),
'c46c9e06e5': ('ok', FAQ, '"Updating “shibboleth” alone is not going to fix the issue"; "you MUST at least update the “libsaml13” package"; Windows SP 3.6.1 DLL'),
'e5e8189f66': ('ok', ADVA, '"correct further SQL injection vulnerabilities in the ODBC StorageService extension"; "Update to V3.6.1 (or later) of the Shibboleth Service Provider"'),
'e1ee4b5722': ('ok', FAQ, '"The ECP/PAOS endpoint is the important one to disable, and most do not use that feature. If you don\'t know if you use it or not, you almost certainly do not."'),
'7856244371': ('ok', SWITCH, '"install, configure and operate a Shibboleth Service Provider to protect web services operated in the AAI"'),
'f9c8b5bf3c': ('ok', FAQ, '"most do not use that feature"; ECP path /SAML2/ECP; derived discriminator follows from the mechanism (low risk)'),
'260c2b3ffa': ('ok', ADV, '"This is a *critical* vulnerability and MUST be patched or mitigated as documented below"'),
'80a3ed70a7': ('ok', ADV, 'no CVE id on either advisory text, the FAQ or the CERT-FR notice (grep of cached bodies: 0 matches)'),
# pCloud
'd9e4da8852': ('ok', CLUBIC, '"les attaquants ont ... pu accéder aux adresses mail des comptes concernés ainsi qu\'à une copie intégralement chiffrée"; heise: "gain access to an encrypted copy of pCloud Pass data"'),
'82450b2dda': ('ok', HEISE, '"pCloud says it detected and stopped the incident within hours on Friday, Nov. 27 ... gain access to an encrypted copy"'),
'38f9af6862': ('ok', CLUBIC, '"mail adressé aux personnes concernées ce lundi 30 novembre, que nous avons nous-mêmes reçu"; heise: "cannot be read with currently available decryption capabilities"'),
'e1641b93b5': ('ok', CLUBIC, 'mail of 2026-11-30; heise: "patched the security vulnerability used, but ... has not said which vulnerability"; Clubic: flaw and account count unknown'),
'89e37afb59': ('ok', HEISE, '"detected and stopped the incident within hours on Friday, Nov. 27"; "pCloud’s cloud storage was not affected"'),
'39ce3b604b': ('ok', CLUBIC, '"sans préciser si les pirates avaient pu y accéder sous leur forme chiffrée ... on ignore encore la nature de la faille ... tout comme le nombre de comptes concernés"'),
'6cdc73d9d5': ('ok', HEISE, '"the master password was not affected by the incident and did not fall into the attackers’ hands"'),
'3b947965dd': ('ok', CLUBIC, '"rien ne les empêche de tenter de retrouver les mots de passe maîtres hors ligne ... sans avoir à composer avec les limitations du nombre de tentatives de connexion ou la double authentification"'),
'060f7df878': ('ok', CLUBIC, '"modifier le mot de passe maître ... ne protège pas rétroactivement une éventuelle copie récupérée"; 2FA: la désactiver, reconfigurer, "générer de nouveaux codes de secours"'),
'3d74c18fd4': ('ok', HEISE, 'no cited source names a Swiss public body among the affected (heise and Clubic read in full)'),
}
rows=[]
for c in scope:
    cid=str(c['claim_id'])
    v,u,p=R[cid]
    rows.append({'claim_id':cid,'verdict':v,'source_url':u,'passage':p[:200]})
assert len(rows)==73 and set(R)==set(str(c['claim_id']) for c in scope)
yaml.safe_dump({'claims':rows},open('verification.iter2.claims.yaml','w'),allow_unicode=True,width=1000,sort_keys=False,default_flow_style=False)
print(len(rows), sum(1 for r in rows if r['verdict']!='ok'))
