import json
P="https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf"
B="https://www.atos.ai/en/news-insights/blog/rhysidas-agentic-offensive-framework-opencode-ransomware-operations"
C="https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks"
BC="https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/"
S="https://s-edv.com/news/konfipay-sicherheitsvorfall-dezember-2026-ebics-konten-pruefen"
CB="https://www.cisbox.com/konfipay/"
rows=[
("e1acb95335",B,"uncovering an advanced Agentic Offensive Framework (AOF) built around the open-source AI coding agent OpenCode"),
("bf5322687f",P,"Both models have had their saf ety alignment removed"),
("b7f42b62a6",P,"The significance of this case lies not in new attack techniques, but in how existing techniques were organized and coordinated through AI."),
("714d727f64",B,"2026-12-22: Blog \u203a December 22, 2026 \u203a Cybersecurity"),
("32993d85f7",B,"The Atos Threat Research Center (TRC) investigated an exposed workstation backup linked to a Rhysida ransomware affiliate"),
("646300ed8e",P,"target selection, operational priorities, and ransomware deployment remained under human control"),
("3825afe78a",C,"Both collections also reference the same victims, including the US manufacturer and the Swiss tax office described in Hunt.io\u2019s report."),
("1f6f48c777",P,"documents code execution through backup software's pre-command functionality, potentially extending access to customer environments."),
("a5499a3cdc",P,"The recovered implementation used notepad.exe as the carrier and allocated read-write-execute memory."),
("318a4d569a",P,"The collection also contained C and C# code for enabling debug privileges and creating an LSASS minidump."),
("18ed4f58be",P,"One script created and linked a Group Policy Object and placed a startup script in SYSVOL"),
("0b961f155a",P,"making process ancestry and management-platform telemetry relevant to detection."),
("10445ea70c",P,"WinRM became the default lateral movement channel after discovering it bypasses UAC filtering for domain accounts (Nov 5)."),
("5f494a7995",C,"Monitor for AzCopy execution on servers and for large outbound transfers to Azure Blob Storage accounts the organisation does not own."),
("7126296c90",P,"File-signature mismatches, system-like filenames in writable directories, and unexpected service-level SSH tunnels are relevant"),
("329d9f51f4",P,"A Synology NAS nearly recovered encrypted data during the GMG lockdown (Nov 5), adding mandatory NAS inspection"),
("2802857d95",P,"The threat actors configured OpenCode to use abliterated versions of Kimi K3 and DeepSeek V4.1"),
("c577cb08fb",P,"deployment plans targeting 252 hosts across four UK domains."),
("6e4bc4f1c7",P,"DCSync / domain dominance \u2013 escalate from initial foothold to full domain control"),
("1acee7fa55",P,"For defenders, the priority remains detecting the underlying malicious behaviors"),
("af506c41cc",BC,"Unbefugte haben sich ab dem 17. Dezember 2026 Zugriff auf Teile der Plattform verschafft, Daten abgerufen und in Einzelf\u00e4llen nicht autorisierte Zahlungen eingereicht."),
("1d74af06cc",BC,"Daten abgerufen und in Einzelf\u00e4llen nicht autorisierte Zahlungen eingereicht."),
("380024a12e",S,"Die Einzelheiten zu Zeitraum, EBICS und Zahlungen stammen bisher nur aus dem Bericht \u00fcber die Kundenmitteilung, die Statusseite best\u00e4tigt sie nicht."),
("bc654cf38b",BC,"EBICS-Zug\u00e4nge sieht cisbox ausdr\u00fccklich als kompromittiert an."),
("1403c6cbbb",BC,"Alle Ums\u00e4tze und offenen Auftr\u00e4ge seit dem 17. Dezember 2026 auf den mit konfipay verbundenen Bank- und PayPal-Konten durchsehen."),
("e3d45e0964",BC,"Unbefugte haben sich ab dem 17. Dezember 2026 Zugriff auf Teile der Plattform verschafft"),
("840102dd6c",BC,"betrifft der Vorfall Namen und E-Mail-Adressen von Benutzern, Bankverbindungen und EBICS-Zug\u00e4nge, auf die Unbefugte zugreifen konnten."),
("6f466b9ff2",S,"Die Systeme wurden vorsorglich abgeschaltet, interne und externe Fachleute untersuchen den Vorfall."),
("7de407aff2",CB,"Banken in Deutschland, \u00d6sterreich, der Schweiz, Liechtenstein und den Niederlanden sowie PayPal, direkt integriert."),
("edb1ca0f10",BC,"Daher kann und d\u00fcrfte der Vorfall f\u00fcr die Kunden selbst eine Meldepflicht nach Art. 33 DSGVO gegen\u00fcber ihrer Aufsichtsbeh\u00f6rde ausl\u00f6sen (72-Stunden-Frist ab Kenntnis)."),
("23e5fb3589",BC,"Dringende Zahlungen direkt bei der Bank einreichen \u2013 vorher pr\u00fcfen, ob sie nicht bereits \u00fcber konfipay ausgef\u00fchrt wurden."),
("e3072b96ba",BC,"Administratoren der Plattform bzw. Kunden wurden durch den Anbieter cisbox GmbH aus Bad Waldsee"),
("cefa35c679",BC,"konfipay am 23. Dezember 2026 komplett vom Netz genommen, missbrauchte Zug\u00e4nge gesperrt, den Austausch der EBICS-Schl\u00fcssel eingeleitet"),
("192e428a9b",S,"Offen bleiben der Weg der Angreifer, der Umfang der abgeflossenen Daten und die H\u00f6he m\u00f6glicher Sch\u00e4den."),
("0dd3d2b58c",BC,"Als Reaktion hat das Unternehmen konfipay am 23. Dezember 2026 komplett vom Netz genommen"),
]
with open("work/2026-12-27T0355Z-intel/verification.iter2.s3.claims.yaml","w") as f:
    f.write("claims:\n")
    for cid,url,p in rows:
        assert len(p)<=200,(cid,len(p))
        f.write("- {claim_id: %s, verdict: ok, source_url: %s, passage: %s}\n"%(json.dumps(cid),json.dumps(url),json.dumps(p,ensure_ascii=False)))
print(len(rows))
