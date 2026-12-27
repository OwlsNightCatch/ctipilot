import yaml
CISA="https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog"
E1="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864"
ACN="https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb"
MS="https://msrc.microsoft.com/update-guide/vulnerability/ADV260003"
ZT="https://status.zerotier.com/api/posts/PEAUZTB"
PB="https://www.papercut.com/kb/Main/security-bulletin-dec-2026/"
PN="https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/"
PV="https://previdian.com/CVE-2026-94182"
CS="https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks"
AT="https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf"
BC="https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/"
SE="https://s-edv.com/news/konfipay-sicherheitsvorfall-dezember-2026-ebics-konten-pruefen"
CB="https://www.cisbox.com/konfipay/"
FW="https://support.freshdesk.com/support/solutions/articles/50000014592-freshdesk-security-notification-faq"
rows=[
("f9e95129b3","ok",CISA,"Updated December 17, 2026 ... insufficient evidence to support the continued inclusion of CVE-2026-80325 and CVE-2026-80326 ... CISA has removed these vulnerabilities from the Catalog."),
("289ec923ab","ok",E1,"allows an authenticated user to use policy object validation to execute arbitrary scripts on the IDM server (80326 record: 'allows a lower privileged user to bypass field-level access controls')"),
("e164432b0f","ok",ACN,"Rilevato sfruttamento attivo in rete della CVE-2026-126983 presente nel protocollo SMB"),
("c51860098b","ok",MS,"could forge validly signed SMB requests and responses for that session ... Microsoft is developing a security update."),
("3ee3467f12","ok",MS,"1. Enforce SMB encryption ... Immediately; reboot recommended ... Clients without SMB 3.0 or later cannot connect ... This is the only mitigation supported on systems that use SMB over RDMA."),
("e14109f849","ok",ACN,"In attesa del rilascio delle correzioni per Microsoft Windows, il vendor raccomanda l'applicazione delle seguenti misure di mitigazione"),
("a0f12735d8","ok",ZT,"the threat actor could have accessed ZeroTier-hosted controller keys ... If you run your own controller, your controller keys were never held by ZeroTier"),
("956c7ebce3","ok",ZT,"Initial root cause analysis points to a previously unknown zero day vulnerability in the Legacy Central codebase. This is now patched."),
("8aa474f164","F3",ZT,"FAQ update carries reported_at 1798340400000 (2026-12-27 03:00 UTC), first post 1798160400000 (2026-12-25 01:00 UTC); the claim names a 'second update' with no date"),
("97c1cd54ca","ok",ZT,"Self-hosted controllers: If you run your own controller, your controller keys were never held by ZeroTier, and your networks are unaffected."),
("fccee214de","ok",PB,"can obtain a valid token for the Release Station XML-RPC interface ... Vulnerability Type: CWE-1390 Weak Authentication ... 9.3 (CRITICAL) [CVSS:4.0/AV:N/AC:L"),
("224a38da6a","ok",PV,"Exploitation attempts observed by Previdian sensors. They do not show that the target was vulnerable or that the attempt succeeded."),
("87231c116f","ok",PN,"Last updated December 24, 2026 ... We are aware of targeted exploitation of servers that can be reached from the internet."),
("8a58b54e96","ok",PV,"Previdian sensors have observed 341 exploitation attempts, 13 unique attacker IPs, and 11 countries targeting CVE-2026-94182. First observed Dec 18, 2026"),
("b4c1942d7d","ok",PB,"step 2.b stops existing Release Station connections until they are upgraded and configured with the new authentication settings. Plan these together."),
("a90d7d08c2","ok",PB,"they could enumerate users and read user details, reset card PINs, create internal users, control print jobs, and attempt credential-guessing attacks against connected directory services."),
("3825afe78a","ok",CS,"Both collections also reference the same victims, including the US manufacturer and the Swiss tax office described in Hunt.io's report. ... the operator used OpenCode as part of the operational"),
("5f494a7995","ok",CS,"Monitor for AzCopy execution on servers and for large outbound transfers to Azure Blob Storage accounts the organisation does not own."),
("329d9f51f4","ok",AT,"A Synology NAS nearly recovered encrypted data during the GMG lockdown (Nov 5), adding mandatory NAS inspection \"in the first minutes"),
("af506c41cc","ok",BC,"EBICS-Zugänge als kompromittiert behandeln und neu aufsetzen."),
("1d74af06cc","ok",BC,"Unbefugte haben sich ab dem 17. Dezember 2026 Zugriff auf Teile der Plattform verschafft, Daten abgerufen und in Einzelfällen nicht autorisierte Zahlungen eingereicht."),
("bc654cf38b","ok",BC,"Administratoren der Plattform bzw. Kunden wurden durch den Anbieter cisbox GmbH aus Bad Waldsee (Betreiberin der Zahlungsplattform konfipay ... per EBICS) per Mail über folgendes in Kenntnis gesetzt."),
("840102dd6c","ok",BC,"Namen und E-Mail-Adressen von Benutzern, Bankverbindungen und EBICS-Zugänge ... EBICS-Zugänge sieht cisbox ausdrücklich als kompromittiert an. Auch Zahlungsdaten können vom Datenabfluss betroffen"),
("6f466b9ff2","ok",SE,"Die Einzelheiten zu Zeitraum, EBICS und Zahlungen stammen bisher nur aus dem Bericht über die Kundenmitteilung, die Statusseite bestätigt sie nicht."),
("7de407aff2","ok",CB,"Banken in Deutschland, Österreich, der Schweiz, Liechtenstein und den Niederlanden sowie PayPal, direkt integriert."),
("1bc0f6d7e6","ok",BC,"konfipay agiert als Auftragsdatenverarbeiter ... Meldepflicht nach Art. 33 DSGVO gegenüber ihrer Aufsichtsbehörde auslösen (72-Stunden-Frist ab Kenntnis)."),
("23e5fb3589","ok",BC,"Dringende Zahlungen direkt bei der Bank einreichen – vorher prüfen, ob sie nicht bereits über konfipay ausgeführt wurden. ... sich als konfipay, cisbox oder die eigene Bank auszugeben."),
("f41dd13e6b","ok",SE,"Automatische Läufe anhalten: geplante Übertragungen aus ERP und Buchhaltung stoppen, damit sich nach der Rückkehr des Dienstes keine alten Aufträge stauen."),
("3812f16e80","ok",FW,"a threat actor gained unauthorized access to production databases in our Freshdesk environment. Upon discovery, we took immediate steps to address the identified vulnerability"),
("89bff172ea","ok",FW,"Based on the observed activity, we suggest that you treat the information accessed as potentially exfiltrated."),
("0688f2ebf0","ok",FW,"two categories of information associated with your account may have been accessed and copied"),
("d0f9c66bbe","ok",FW,"threat actors could attempt targeted phishing using details from real support interactions."),
("18dbd53338","ok",FW,"we cannot independently determine the exact records or volume of information the attacker may have obtained (no account count anywhere in the FAQ)"),
("bd20a4ae8b","ok",FW,"Customer data and authentication-related information ... Primarily support ticket subjects, bodies, and, in some cases, associated conversations."),
("8dd59ffb35","ok",FW,"We do not have evidence of that at this time. Our investigation has confirmed that an unauthorized party accessed Freshworks production systems and ran queries"),
("5b3b88a08d","ok",FW,"Our available logs do not capture the full contents of the data returned from such queries"),
]
with open("work/2026-12-27T0355Z-intel/verification.iter3.claims.yaml","w",encoding="utf-8") as f:
    f.write(yaml.safe_dump({"claims":[{"claim_id":a,"verdict":b,"source_url":c,"passage":d[:200]} for a,b,c,d in rows]},allow_unicode=True,sort_keys=False,width=1000))
print(len(rows))
