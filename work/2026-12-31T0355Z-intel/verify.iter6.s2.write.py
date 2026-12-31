import json
q = lambda s: json.dumps(s, ensure_ascii=False)
NSA="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/"
MSR="https://raw.githubusercontent.com/TrustedRootProgram/Program-Requirements/main/Announcements.md"
EDGE="https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/"
CHR="https://blog.google/security/keeping-https-connections-safe-in-chrome/"
BSI="https://www.bsi.bund.de/DE/Service-Navi/Presse/Alle-Meldungen-News/Meldungen/2026/KI-Modelle_Kryptografie_261215.html"
AGUS="https://agus.red/DirtyWrap"
THN="https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html"
RH="https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-145930.json"
UB="https://ubuntu.com/security/CVE-2026-145930"
EUVD="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-158386"
MY1="https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/"
MY2="https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/"
RX="https://reconx.io/research/darksword-iphone-hack-infected-websites"
CD="https://status.clickdimensions.com/incidents/ssjkfrq1f1h4"
IV="https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos"
FP="https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29"
LM="https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989"
SOGO="https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15"
CASH="https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538"
CB="https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5599"
rows=[
("044f016f6d","ok",MSR,"Microsoft will remove trust in ECDSA P-256 root certificates in the Microsoft Trusted Root Program."),
("4d5027caf2","ok",EDGE,"Site owners should check the key of CA certificates in your site’s chain, including the root."),
("c4ab37d044","ok",EDGE,"By March 15, 2027, Edge plans to stop trusting ECDSA P-256 (secp256r1) keys in certification authority (CA) certificates."),
("b9dff8ea8f","F3",CHR,"Update (12/11/2026): This post has been updated to clarify that the upcoming change affects only certificates that chain to a root included in the Chrome Root Store."),
("15cf777cb1","ok",NSA,"DSA, the deprecated Diffie-Hellman groups, and pairing-based cryptography are the most vulnerable and should be mitigated immediately"),
("a9ea5d23a6","ok",BSI,"Die Zertifizierungsstelle plant, ihre P-256-Zwischenzertifikate innerhalb von 90 Tagen nach der Ankündigung vom 3. Dezember 2026 zu widerrufen."),
("b3ff452d3c","ok",AGUS,"lets any local user change the cached contents of files it can only read. The exploit uses it to rewrite `su` in memory and become root on every kernel since 2018."),
("fdcf6e349b","ok",THN,"| 6.1.y | `6.1.195` | Dec 14, 2026 |"),
("16486efe0f","ok",RH,'"product_name" : "Red Hat OpenShift Container Platform 4", "fix_state" : "Affected", "package_name" : "openshift/ose-rhel-coreos-8"'),
("02d77aaade","ok",UB,"26.04 LTS resolute | Vulnerable work in progress in 7.0.0-60.60 ... Last updated 27 December 2026"),
("28810b28de","ok",EUVD,"EPSS: 0.63. Exploited since Dec 30, 2026, 12:00:00 AM."),
("54ae065260","ok",MY1,"YOOtheme Pro sites are being compromised. Update to 5.0.60 for CVE-2026-154967, then check for web shells and the hidden kit that restores itself."),
("bb8b9ccf5d","ok",MY1,"Since 24 December 2026 we have seen Joomla sites that ran an affected YOOtheme Pro version compromised."),
("0bae558807","ok",MY1,"If you found `baby.php`, ask the host to stop its process in `/tmp` before you delete anything."),
("0b9c250cd1","ok",MY2,"If a web shell is still on the site when you change the passwords, the attacker can read the new ones."),
("2825eea238","ok",MY2,"We found the first web shells, files that let an attacker run commands on a site, on 24 December 2026."),
("1ef18573e3","ok",RX,"By 30 December 2026, ReconX had found the malware or a script that leads to it on more than 2,000 websites."),
("561e6ac7b7","ok",RX,"ReconX found this malware, or a script that leads to it, on more than 2,000 websites."),
("a77aca078e","ok",RX,"If the phone runs an old version of iOS, that visit can be enough."),
("290a688640","ok",RX,"Once it is inside, it collects messages, saved passwords, location history and crypto wallets."),
("905a465c71","ok",RX,"The largest wave came on 13 August."),
("8bfc169455","ok",CD,"we recommend that your IT or security team make the following reviews beginning December 16, 2026 forward"),
("4ef8e86059","ok",CD,"the following IP address ranges and sign ins from these networks used the client identifiers have been associated with the unusual activity identified during our investigation"),
("ff7b65fd3b","ok",IV,"The flaws that the iOS 18 stealer relies on were fixed by iOS 26.3 and iOS 18.7.7"),
("755120ad76","ok",FP,"STARFACE hat eine FAQ und je ein Modul zur Bereinigung von Anlagen und Backups veröffentlicht."),
("6ef6566f16","ok",LM,"le groupe cybercriminel WASP a publié sur son site une fiche au nom de la Ville de Lausanne, assortie d’un compte à rebours"),
("595871bfb1","ok",SOGO,"Please update both SOGo and SOPE as soon as possible, then restart SOGo."),
("baffe99648","ok",CASH,"Die Angreifer konnten nach aktuellem Kenntnisstand Namen, Kundennummern und E-Mail-Adressen einsehen, in einigen Fällen auch Vertrags- und Schadensdokumente"),
("7e1589b3e4","F3",CB,"Zabbix Security Advisory ZBX-28543 vom 2026-12-29 <https://support.zabbix.com/browse/ZBX-28543>"),
]
with open("verification.iter6.s2.claims.yaml","w") as f:
    f.write("claims:\n")
    for c,v,u,p in rows:
        f.write("  - {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n" % (q(c),v,q(u),q(p[:200])))
findings = [
 {"code":"F3","category":"claim-not-supported","class":"date",
  "entry":"2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first","claim_id":"b9dff8ea8f",
  "url_or_quote":"a later update of the post says locally trusted private PKIs are not blocked",
  "summary":"An undated publisher revision. The page prints 'Update (12/11/2026): This post has been updated to clarify ...' (11 December 2026, dateModified 2026-12-11), so the sentence cited to the 2026-12-03 post must name it. Fix: 'an update of 11 December says locally trusted private PKIs are not blocked'."},
 {"code":"F3","category":"claim-not-supported","class":"date",
  "entry":"2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped","claim_id":"7e1589b3e4",
  "url_or_quote":"published with a reproducer, that Zabbix has not confirmed; the ticket was unresolved as of 31 December 2026, and CERT-Bund marks the flaw unpatched ([BSI CERT-Bund, 2026-12-29](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5599))",
  "summary":"Low severity: the ticket facts are cited only to CERT-Bund, whose 29 December record (version 1) carries no ticket status and no reproducer and only lists ZBX-28543 as a reference; the 'unpatched' half holds (portal flag noPatch: true). The ticket itself shows 'Resolution: Unresolved' and a 'Reproducer' section (https://support.zabbix.com/browse/ZBX-28543). Fix: cite ([Ada Logics, 2026-12-29](https://support.zabbix.com/browse/ZBX-28543)) after 'as of 31 December 2026', keeping the CERT-Bund citation on its own clause."},
]
with open("verification.iter6.s2.findings.yaml","w") as f:
    for d in findings:
        first=True
        for k,v in d.items():
            f.write(("- " if first else "  ")+k+": "+(v if k in ("code","category","class") else q(v))+"\n")
            first=False
deltas=[
 "F11 us-agencies takeaway: confirmed fixed; NSA's 'DSA, the deprecated Diffie-Hellman groups, and pairing-based cryptography' is kept as a set, IKE 22 to 24 as examples.",
 "F8 clickdimensions change line: declined, accepted and not re-raised; tools/entry_record.py refuses a change kind the diff does not show, and this diff only widens an existing action.",
 "F8 clickdimensions Detection baseline: confirmed fixed; the status page lists the source networks and two client identifiers for sign-ins from 16 December, and no value is printed.",
 "F8 darksword takeaway: confirmed fixed; ReconX's waves table runs 10 July to 12 December, largest 13 August, and its advice is to search every script file to the last line.",
 "F3 yootheme action: confirmed fixed; 'one can restore deleted files' matches the baby.php hedge and nothing new is introduced.",
]
with open("verification.iter6.s2.notes.yaml","w") as f:
    f.write("model: "+q("Sonnet 5.6 (`claude-sonnet-5-6`)")+"\n")
    f.write("deltas:\n"+"".join("  - "+q(d)+"\n" for d in deltas))
    f.write("coverage: "+q("no missed angle found (whole-run checks belong to shard s1)")+"\n")
    f.write("retro:\n  - "+q("CERT-Bund's 'unpatched' flag is in neither the cached extract nor the CSAF, only the portal API's noPatch field; it took four extra calls. Printing noPatch in the WID extract would remove that cost.")+"\n")
    f.write("telemetry: "+q("webfetch_calls=0 websearch_calls=0 bridge_fetches=4 urls_checked=29")+"\n")
