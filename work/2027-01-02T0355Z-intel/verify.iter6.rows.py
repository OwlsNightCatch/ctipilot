import json
BLEEP="https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/"
SSA="https://cert-portal.siemens.com/productcert/html/ssa-252411.html"
FOX="https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html"
OHEY="https://ohey.ca/research/ios-27-exploits-coming-for-2027/"
IVER="https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit"
FI="https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html"
FB="https://frenchbreaches.com/alertes/bourges-cyberattaque-site-mairie-laurent-nunez-myc4h9nmkr9ijcdclch"
PD="https://projectdiscovery.io/blog/post-mortem-1-january-2027-incident"
INS="https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities"
CREW="https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain"
R=[
("0dceffb303",BLEEP,"the Keycloak vulnerability is suspected to have provided initial access"),
("2af392ff1d",SSA,"Re-enable the IdP only after updating to an IEM Pro release that contains the fix and the fix is confirmed."),
("f38cd8f7c6",SSA,"All versions if an external identity provider (IdP) is configured for login affected by CVE-2026-127227 | Currently no fix is available"),
("eab539f459",FOX,"Foxit has identified unauthorized access to certain sign-in tokens and is working to invalidate affected tokens."),
("4a894fa2b9",FOX,"delete all client secrets used for Foxit directory sync, including older and replacement secrets"),
("c39bbe75e1",FOX,"an estimated 4,500 to 5,000 organizations may have had identity provider credentials exposed."),
("794054e4c6",FOX,"Organizations using the Foxit eSign API should revoke and replace existing API keys and associated access tokens [...] Contact Foxit before reconnecting affected integrations"),
("955ec9baad",FOX,"The investigation remains active, and the incident has not yet been fully contained."),
("dcea99a97d",OHEY,"a Chinese-language Server #2 reusing up to 100% of the same runtime over `CVE-2026-112615`"),
("e4e93ef7b4",OHEY,"an iOS 18.5 profile received a legacy [DarkSword] worker, while an iOS 27.0 profile loaded the iOS 27 harness"),
("5aad7ba9be",OHEY,"| 13.0 to 17.2.x | Top-level redirect (max 8 tries in 10 min) | Coruna exploit frame |"),
("1c107a2822",OHEY,"implementation bugs inside its custom collection wrapper keep automated Keychain, photo and app-container theft inert"),
("a4f0715362",IVER,"Update every iPhone and iPad on version 27 to 27.3.1 or later now. That release includes fixes for CVE-2026-132519"),
("777c56cc63",OHEY,"Target iOS window | iOS 27.0, 27.0.1 and 27.2.x (13 build tables plus 27.2.0 bundles), alongside iOS 13 to 18.7.2"),
("25f5224963",FI,"Une compromission de données a été caractérisée en fin de matinée"),
("50fbfe57b2",FI,"\"Tous les sites internet ouverts au public du ministère de l'Intérieur\" vont fermer durant les trois prochains jours"),
("a63baa4271",FB,"avoir regroupé les investigations concernant ces quatre cyberattaques, soupçonnant l'intervention d'un même acteur malveillant."),
("c80da4265c",FI,"Il contient des dizaines de copies de cartes d'identité et de passeports. Franceinfo a pu confirmer l'identité de plusieurs personnes."),
("6dd5759a76",PD,"The agent went further than we intended and made changes in our public repositories."),
("bf7356bee6",PD,"All of them have been replaced, and Nuclei `v3.12.0` no longer trusts the old key."),
("5ea2dfad73",PD,"One of the probes reports to an interactsh server we run."),
("08cedbb275",PD,"This was our own test. At 02:50 UTC we started the very first run of an unreleased new build of our experimental AI agent"),
("635f9e7cd8",INS,"Three routes appear, all of them API access with credentials rather than exploits."),
("ea53e20a22",INS,"Finding them in an attacker's script means they leaked: from a configuration file, a code repository, a build log, or a document."),
("4469e39328",INS,"Everything the agent did went through legitimate APIs with valid tokens."),
("d7f5807dbf",INS,"On 2 December 2026 at 17:25:41 UTC, an AI agent wrote a report in French about a Belgian insurer."),
("356b8776f0",INS,"The first round, at 13:39 UTC on 2 December, already shows 42,085 list entries and a 40 MB index."),
("01322e78ee",INS,"Bulk retrieval by an application user, and reads of annotation file bodies, are the patterns here."),
("47ec2fbe43",INS,"An rsync or SSH session from any of your hosts to the server, or a token request from the egress address, is worth an incident."),
("77663131b9",INS,"An app that has always signed in from your own cloud and suddenly signs in from a hosting provider is the signal."),
("1ae61a628f",INS,"Conditional Access for workload identities can block service principal sign-ins from outside named locations outright."),
("4510334c2b",CREW,"We obtained the working files of a crew that owned the Windows domain of a US car dealership group in December 2026."),
("7b016fcf8d",CREW,"Recovery removed: hypervisor VMs forced off, 20 named backup sets and then the whole backup folder deleted"),
("cde0b1b0b9",CREW,"The hard-coded total is the crew's own sum of what it meant to send: 807,462,109,925 bytes, about 807 GB."),
("bcfe33597e",CREW,"The reports are stamped 17:24 to 17:31 on 20 December in the hosts' local time, which is 22:24 to 22:31 UTC"),
("24a3c41b42",CREW,"With tamper protection on, most of this bounces: Defender ignores preference changes and policy values it did not get from management"),
("ac72714700",CREW,"All of them run the same binary, `w.exe` (copied under many names), with the same three options: `-d <path>` for the target, `-sr` and `-nobg`."),
]
assert len(R)==37 and len({r[0] for r in R})==37
with open("verification.iter6.claims.yaml","w") as f:
    f.write("claims:\n")
    for cid,url,p in R:
        p=p if len(p)<=200 else p[:200]
        f.write("- {claim_id: %s, verdict: ok, source_url: %s, passage: %s}\n"%(json.dumps(cid),json.dumps(url),json.dumps(p,ensure_ascii=False)))
