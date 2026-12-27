def rep(p, old, new, n=1):
    s = open(p).read()
    c = s.count(old)
    assert c == n, (p, old, c)
    open(p, 'w').write(s.replace(old, new))

Z='entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md'
rep(Z,"A later FAQ on the same page says initial root-cause","ZeroTier's FAQ update of 27 December says initial root-cause")
rep(Z,"Self-hosted controllers are unaffected, as ZeroTier never held their keys ([","The same FAQ update says self-hosted controllers are unaffected, as ZeroTier never held their keys ([")
rep(Z,"ZeroTier says networks on self-hosted controllers are unaffected, because it never held their keys. A later FAQ on the same page also points, in initial analysis, to","ZeroTier's FAQ update of 27 December says networks on self-hosted controllers are unaffected, because it never held their keys. It also points, in initial analysis, to",1)

F='entries/2026-12-27/freshworks-intruder-reached-freshdesk-production-databases.md'
rep(F,"Data that may have been accessed and copied is primarily support ticket subjects and bodies, in some cases with their conversations, plus customer data and authentication-related information.",
"Two kinds of data may have been accessed and copied: customer data and authentication-related information, and customer content, primarily ticket subjects and bodies, in some cases with conversations.")

R='runs/2026-12-27/2026-12-27T0355Z-intel.md'
rep(R,"the CNA records name authentication bypass only, with no mechanism, proof of concept, exploitation or vendor note, and no known use here",
"the CNA records name a weakness class for each (signature verification, missing authentication, hard-coded key) and versions before 2027.01.02 as affected, with no proof of concept, exploitation or vendor note, and no known use here")

S='entries/2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.md'
rep(S,"CSIRT Italia reports active exploitation of CVE-2026-126983, a nonce-reuse flaw in SMB 3.1.1 AES-GMAC signing.",
"CSIRT Italia reports active exploitation of CVE-2026-126983, an SMB 3.1.1 AES-GMAC signing flaw that can let an on-path attacker forge signed traffic.")
s=open(S).read()
a=s.index('"Windows: enforce SMB encryption'); b=s.index('\n',a)
s=s[:a]+'"Windows: enforce SMB encryption on servers (Set-SmbServerConfiguration -EncryptData $true) and clients (RequireEncryption), then reboot to cover open sessions; encryption is the only option for SMB over RDMA and shuts out clients without SMB 3.0. Elsewhere, removing AES-GMAC from the client and server signing orders also works, after a reboot."'+s[b:]
open(S,'w').write(s)
rep(S,"names no actor or victim (translated from Italian) ([","names no actor or victim ([",2)

K='entries/2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised.md'
rep(K,"the operator's status page confirms only the outage, as S-EDV reads it.",
"the operator's status page confirms a security incident, a precautionary shutdown and an investigation, not the period, EBICS or payment details, as S-EDV reads it.")
rep(K,"The operator's status notice of 25 December confirms the outage, but S-EDV says it does not confirm the period, EBICS or payment details (translated from German) ([",
"The operator's status notice of 25 December confirms a security incident, a precautionary shutdown and an investigation, but S-EDV says it does not confirm the period, EBICS or payment details ([")
rep(K,"payment data may also be affected (translated from German) ([","payment data may also be affected ([")
s=open(K).read()
a=s.index('**Exposure:**'); b=s.index('**Defender takeaway:**')
B='https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/'
s=s[:a]+("**Exposure:** konfipay customers. cisbox's product page, as of 27 December, lists Swiss and Liechtenstein banks among those integrated ([cisbox, 2025-03-11](https://www.cisbox.com/konfipay/)). BornCity notes that konfipay processes data on customers' behalf, so an affected customer may have its own notification duty (Art. 33 GDPR, 72 hours) ([BornCity, 2026-12-25]("+B+")).\n\n")+s[b:]
open(K,'w').write(s)
rep(K,"expect impersonation of konfipay, cisbox or your bank (translated from German) ([","expect impersonation of konfipay, cisbox or your bank ([")

P='entries/2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm.md'
rep(P,"Known Exploited Vulnerabilities catalog with this alert and, in an update","Known Exploited Vulnerabilities catalog with its alert of 4 December and, in an update")
rep(P,"ENISA's records still carry an exploited-since date","ENISA's records, updated 21 December, still carry an exploited-since date")
E1='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864'; E2='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867'
s=open(P).read()
a=s.index('**Exposure:**'); b=s.index('**Detection:**'); c=s.index('**Defender takeaway:**'); d=s.index('## Correction')
exp=("**Exposure:** both flaws list PingIDM 7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8.0.0 to 8.0.2 and 8.1.0 to 8.1.1; CVE-2026-80326 also lists 7.0.0 to 7.0.4, 7.1.0 to 7.1.6 and 7.2.0 to 7.2.2. An attacker needs a user identity, authenticated or lower-privileged. For CVE-2026-80325, upgrading to 8.1.2, 8.0.3 or 7.5.4 also requires a configuration update ([ENISA EUVD, 2026-12-02]("+E1+"); [ENISA EUVD, 2026-12-02]("+E2+")).\n\n")
s=s[:a]+exp+s[b:c]+s[d:]
open(P,'w').write(s)

C='entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md'
N='https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/'
rep(C,"priority: notable","priority: high")
rep(C,"Upgrade and apply PaperCut's two Release Station settings.","Upgrade, apply PaperCut's two Release Station settings, and block internet access until 26.0.8/25.0.15 against separately reported attacks.")
s=open(C).read()
a=s.index('  - "Upgrade PaperCut NG/MF'); b=s.index('\n',a)
s=s[:a]+'  - "Set auth.release-station.allowed-addresses to your Release Station IPs (127.0.0.1 if none) now and keep internet access blocked until 26.0.8 or 25.0.15 is installed; upgrade to 26.0.7 (25.0.14 on 25.x) or later and add security.release-station.legacy-authentication-enabled=N in server/security.properties, reconfiguring Release Stations in the same task."'+s[b:]
open(C,'w').write(s)
rep(C,'    role: corroborating\nclosed_sources','    role: corroborating\n  - url: "'+N+'"\n    publisher: "PaperCut"\n    date: "2026-12-24"\n    role: corroborating\nclosed_sources')
rep(C,"verification: single-source\n",'  - quote: "We are aware of targeted exploitation of servers that can be reached from the internet."\n    publisher: "PaperCut"\n    source_url: "'+N+'"\nverification: single-source\n')
rep(C,"the flaw, fix and settings rest on PaperCut's bulletin.","the flaw, fix and settings rest on PaperCut's bulletin, the wider-attack warning on its 24 December notice.")
rep(C,"said it was not aware of active exploitation ([PaperCut, 2026-12-10](https://www.papercut.com/kb/Main/security-bulletin-dec-2026/)).",
"said it was not aware of active exploitation ([PaperCut, 2026-12-10](https://www.papercut.com/kb/Main/security-bulletin-dec-2026/)). Its 24 December advance notice reports targeted exploitation of internet-reachable servers and names no CVE ([PaperCut, 2026-12-24]("+N+")).")
rep(C,"**Detection:** since 18 December, check PaperCut for internal users nobody created and card PIN resets nobody made, and","**Detection:** as far back as the logs go, check PaperCut for internal users nobody created and card PIN resets nobody made, and")
rep(C," PaperCut's bulletin lists no indicators.","")
s=open(C).read()
a=s.index('**Defender takeaway:**')
s=s[:a]+"**Defender takeaway:** 26.0.7 and 25.0.14 do not include everything in the release due 29 December: take internet-reachable servers off the internet until 26.0.8 or 25.0.15 is installed, and run PaperCut's compromise checks ([PaperCut, 2026-12-24]("+N+")).\n"
open(C,'w').write(s)

H='entries/2026-12-27/rhysida-affiliate-built-its-intrusion-framework.md'
CS='https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks'
AT='https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf'
rep(H,"uploads to cloud storage; service-level SSH reverse tunnels nobody set up ([Atos, 2026-12-22]("+AT+")).",
"service-level SSH reverse tunnels nobody set up ([Atos, 2026-12-22]("+AT+")); AzCopy running on servers and large transfers to Azure Blob Storage accounts the organisation does not own ([CloudSEK, 2026-11-30]("+CS+")).")
rep(H,"One skill documents code execution through backup software's pre-command feature,","One skill, named for Ahsay, documents code execution through backup software's pre-command feature,")
rep(H,"CloudSEK separately assessed with high confidence that a Rhysida affiliate used OpenCode ([","CloudSEK separately assessed with high confidence that a Rhysida affiliate used OpenCode, in a directory that references the same Swiss tax office as Hunt.io's report ([")
s=open(H).read()
a=s.index('**Triage:**'); b=s.index('**Defender takeaway:**')
s=s[:a]+s[b:]
open(H,'w').write(s)
rep(H,"after one nearly recovered encrypted data","after a Synology NAS nearly recovered encrypted data")
