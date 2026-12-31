import json
W = "work/2026-12-31T0355Z-intel/"
RI = "https://ransom-isac.org/blog/hyflock-behind-the-mask/"
KEV = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
BSI = "https://www.bsi.bund.de/DE/Service-Navi/Presse/Alle-Meldungen-News/Meldungen/2026/KI-Modelle_Kryptografie_261215.html"
MSR = "https://raw.githubusercontent.com/TrustedRootProgram/Program-Requirements/main/Announcements.md"
CHR = "https://blog.google/security/keeping-https-connections-safe-in-chrome/"
EDGE = "https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/"
NSA = "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/"
CASH = "https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538"
SRF = "https://www.srf.ch/news/wirtschaft/nach-cyberangriff-mobiliar-ruft-ihre-kunden-zur-vorsicht-auf"
NW = "https://www.netzwoche.ch/news/2026-12-11/mobiliar-sperrt-kundenportal-und-app-nach-cyberangriff"
IV = "https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos"
HUB = "https://security-hub.ncsc.admin.ch/#/posts/13426"
rows = [
 ("63d6acea0e","ok",RI,"It went from a VPN login to stolen data, deleted storage and an encryptor on a domain controller in six days."),
 ("040280482f","ok",RI,"This operator moved from VPN access to encryption in six days. Alert on new VPN sessions from Tor exit nodes."),
 ("50aba0965f","ok",RI,"Files recovered from the open server, static analysis of the binaries, the public leak site and panel pages, public forum posts and public scan data."),
 ("96bd3790f5","ok",RI,"The operator deleted about 420 TB of storage the day before the encryptor ran for backup deletion purposes"),
 ("7f7a3a8a5d","ok",RI,"two FortiOS SSL-VPN flaws that need no login: CVE-2024-21762, an out-of-bounds write in `sslvpnd` (Fortinet advisory FG-IR-24-015, February 2024)"),
 ("313f7baad5","ok",RI,"CVE-2023-27997, a heap buffer overflow before login (FG-IR-23-097, June 2023). Both are critical."),
 ("c162cb5e8a","ok",RI,"Deletion of three storage-array volumes, about 420 TB. One volume held live file shares, not only backups."),
 ("4919bfc06b","ok",RI,"The kit was run against one company firewall. Nothing shows that it worked."),
 ("31399867f0","ok",KEV,"CVE-2023-27997 · added 2023-06-13 · Fortinet FortiOS and FortiProxy SSL-VPN Heap-Based Buffer Overflow Vulnerability (CVE-2024-21762 added 2024-02-09)"),
 ("cbb3058144","ok",RI,"FortiGate SSL-VPN sessions from Tor exit nodes, and test or service accounts with weak passwords on the VPN."),
 ("1538729b79","ok",RI,"The server was the working folder of an AI attack platform, [CyberStrikeAI](https://cyberstrike.io/). It held an encryptor for the threat group **Hyflock**"),
 ("d1b5a088a4","ok",RI,"It does not prove that Hyflock wrote it, and it does not by itself confirm a breach of MFG-1."),
 ("b600c48001","F3",CHR,"As of March 15, 2027, Chrome intends to stop trusting Certification Authority (CA) keys using ECDSA P-256"),
 ("4d5027caf2","ok",CHR,"Website operators can check if any certificate in their chain has an ECDSA P-256 CA key. If so, they should work with their CA or hosting provider"),
 ("c4ab37d044","ok",MSR,"Microsoft will remove trust in ECDSA P-256 root certificates in the Microsoft Trusted Root Program."),
 ("de873401ab","ok",BSI,"Windows IT- und Anwendungsverantwortliche sollten schnellstmöglich prüfen, ob Anwendungen für die Zertifikatsprüfung auf Windows vertrauen"),
 ("2182812f67","ok",BSI,"Eine akute Gefährdung ergibt sich aus den Veröffentlichungen nach derzeitiger Einschätzung nicht."),
 ("8f2b2b733b","ok",MSR,"- **Windows:** February 23, 2027"),
 ("5ecb288764","ok",CHR,"Chrome will not block P-256 root or intermediate CAs in locally trusted private PKIs as a part of this change."),
 ("c179cdfe9a","ok",EDGE,"By March 15, 2027, Edge plans to stop trusting ECDSA P-256 (secp256r1) keys in certification authority (CA) certificates."),
 ("82c21e7b72","ok",BSI,"und einen Pfad zu einer öffentlichen P-256-Root-CA benötigen. Microsoft plant für den 23. Februar 2027 den Entzug des Vertrauens unter Windows."),
 ("cd4939222f","ok",BSI,"Die Zertifizierungsstelle plant, ihre P-256-Zwischenzertifikate innerhalb von 90 Tagen nach der Ankündigung vom 3. Dezember 2026 zu widerrufen."),
 ("1ae102d79e","ok",NSA,"DSA, the deprecated Diffie-Hellman groups, and pairing-based cryptography are the most vulnerable and should be mitigated immediately"),
 ("b2eba768ec","ok",CASH,"Damit sind deutlich mehr Kunden betroffen als ursprünglich angenommen, wie das Unternehmen am Mittwoch mitteilte."),
 ("01ac49c323","ok",CASH,"haben sich Unbekannte Zugang zu Daten von knapp 700'000 Kunden verschafft."),
 ("e63fa47f17","ok",SRF,"«Die Täter konnten Namen, Kundennummern und E-Mail-Adressen einsehen», sagt Mediensprecher Jürg Thalmann."),
 ("89328af601","ok",CASH,"Am 11. Dezember hatte die Mobiliar noch von mehr als 10'000 Betroffenen gesprochen."),
 ("f64e5053fd","ok",CASH,"Der Versicherer hatte Anfang Dezember ungewöhnliche Zugriffe auf eine technische Schnittstelle zur Kundenidentifikation festgestellt."),
 ("ffdd14fe23","ok",CASH,"Die Angreifer konnten nach aktuellem Kenntnisstand Namen, Kundennummern und E-Mail-Adressen einsehen, in einigen Fällen auch Vertrags- und Schadensdokumente"),
 ("9e4abe5de5","ok",NW,"Die Einschränkung gelte, bis die Sicherheitslücke vollständig geschlossen sei."),
 ("4b0287428f","ok",IV,"downloads a logo from public cloud storage and reads the current list of C2 servers from data hidden in its pixels."),
 ("d8f67ed10d","ok",IV,"The other covers iOS 18.0 to 18.7 and also names files for iOS 26."),
 ("969a5d3cd2","ok",IV,"The new version downloads a logo from public cloud storage and reads the current list of C2 servers from data hidden in its pixels."),
 ("d867f533aa","ok",IV,"In late December, we identified thousands of infected iPhones across more than 90 countries and territories sending data to these servers"),
 ("ef635dfbb6","ok",IV,"Search DNS and proxy logs from June 19, 2026 onward for the 25 hostnames."),
 ("ab49352278","ok",HUB,"At the time of publication, no IOCs have been published."),
 ("f4eb8587d5","ok",HUB,"Review gateway logs and changes since early December 2026. Check the zope-owned, root-executed systemd script for unauthorized modifications."),
 ("1dd8290366","ok",HUB,"Orange rates it CVSS3.1 9.8, and the CVE record lists CVSS4.0 10.0."),
 ("5e2aa0b294","ok",HUB,"**Temporary:** Review gateway logs and changes since early December 2026."),
]
with open(W+"verification.iter3.s8.claims.yaml","w") as f:
    f.write("claims:\n")
    for cid,v,u,p in rows:
        assert len(p) <= 200, (cid,len(p))
        f.write("- "+json.dumps({"claim_id":cid,"verdict":v,"source_url":u,"passage":p},ensure_ascii=False)+"\n")

findings = [
 {"code":"F3","category":"claim-not-supported","class":"modality",
  "entry":"2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first","claim_id":"b600c48001",
  "url_or_quote":"title: \"US agencies list algorithms for accelerated migration; Windows, Chrome and Edge drop P-256 CA trust in 2027\"",
  "summary":"The title states the distrust as fact. The pages announce plans: Chrome 'intends to stop trusting' ("+CHR+"), Microsoft gives a 'planned removal implementation timeline' and Windows removes trust in P-256 root certificates ("+MSR+"), Edge 'plans to stop trusting' ("+EDGE+"). The iteration 2 fix (item 40) reworded the summary, headline and Exposure line but left the title. Fix: '...; Windows, Chrome and Edge plan to end P-256 trust in 2027'."},
 {"code":"F3","category":"claim-not-supported","class":"modality",
  "entry":"2026-12-29/ansible-galaxy-compromised-through-a-zero-day",
  "url_or_quote":"\"Before the restart, StepSecurity advised not to re-download until Red Hat says which versions were affected\" (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)",
  "summary":"The page says 'Do not re-download from Galaxy when it returns until Red Hat publishes which versions, if any, were affected.' The iteration 2 fix (item 37) dropped 'if any', so the sentence now presumes versions were affected, beside the Community's finding of no tampering. Fix: '... until Red Hat says which versions, if any, were affected'."},
 {"code":"F8","category":"needs-more-research","class":"scope",
  "entry":"2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits",
  "url_or_quote":"section 2026-12-31T04:47:44Z: \"One loader covers iOS 18.0 to 18.7.\" ("+IV+")",
  "summary":"Who is exposed is cut short. The page says the loader 'covers iOS 18.0 to 18.7 and also names files for iOS 26' and 'The flaws that the iOS 18 stealer relies on were fixed by iOS 26.3 and iOS 18.7.7'. The unchanged Exposure line still reads '18.4 to 18.7', so a team with iOS 26.0 to 26.2 phones reads them as not exposed. Replace the sentence with: 'One loader covers iOS 18.0 to 18.7 and also names files for iOS 26; the flaws the stealer relies on were fixed by iOS 26.3 and 18.7.7.'"},
 {"code":"F11","category":"editorial-advisory",
  "entry":"2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first",
  "url_or_quote":"**Defender takeaway:** replace certificates from Google Trust Services P-256 intermediates now ... replace other affected certificates before 23 February 2027",
  "summary":"The takeaway repeats actions[0] (Google Trust Services intermediates now, move the rest before 23 February 2027). A takeaway beside actions[] is optional: keep only what the action does not carry (DSA and IKE groups 22 to 24 immediately, start moving off P-256 and Ed25519) with the Google revocation reason."},
 {"code":"F11","category":"editorial-advisory",
  "entry":"2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers",
  "url_or_quote":"\"When it blocked its customer portal and app, Mobiliar said its digital customer services would stay restricted until the security gap is closed\" ("+NW+")",
  "summary":"An 11 December forward-looking statement stands where the primary of 30 December gives the current state: 'Der Zugang zu den digitalen Kundendiensten bleibt aus Sicherheitsgründen weiterhin eingeschränkt' ("+CASH+"). Replace with 'Its digital customer services were still restricted on 30 December', cited to cash.ch, or cut."},
]
with open(W+"verification.iter3.s8.findings.yaml","w") as f:
    for x in findings:
        f.write("- "+json.dumps(x,ensure_ascii=False)+"\n")

notes = {
 "model":"Sonnet 5.6 (`claude-sonnet-5-6`)",
 "deltas":[
  "23 papercut Detection order: confirmed fixed (Requests bullet sits below Application logs, which carries the PaperCut citation).",
  "25 papercut record summary: confirmed fixed ('version 24 sites that cannot move to 26 use 25.0.15').",
  "27 papercut verification: confirmed applied (multi-source, sourcing_note rewritten, both fields declared in the record).",
  "30 deadtag record summary and section: confirmed fixed.",
  "34 mobiliar: confirmed fixed ('digital customer services' matches Netzwoche).",
  "37 ansible: advice now dated before the restart, but the edit dropped 'if any' from StepSecurity's wording (F3).",
  "39 us-agencies Google Trust Services: confirmed (takeaway and action, supported by BSI).",
  "40 us-agencies plans wording: fixed in summary, headline and Exposure; the title still states the distrust as fact (F3).",
  "41 us-agencies 'No attack is reported': confirmed deleted.",
  "47 ubiquiti: confirmed fixed (all three cves[] records carry the affected string).",
  "61 hyflock second intrusion: confirmed fixed (probable, with the Ransom-ISAC limit).",
  "64 hyflock sentence: confirmed fixed."],
 "coverage":"no missed angle found (whole-run checks belong to shard s1)",
 "retro":[
  "Brief s8 (written 06:01) and scope s8 (06:03) come from different shard splits: the brief lists redcap, ubiquiti, hyflock, papercut and ansible, the scope holds hyflock, us-agencies, mobiliar, deadtag and systancia.",
  "I answered the scope's claims and checked the brief's deltas; redcap and the other claims of the brief-only entries sit in the s2 to s4 scopes and were not re-read here.",
  "Write the briefs after the scope split so each shard's entry list and deltas follow the entries it verifies."],
 "telemetry":"webfetch_calls=0 websearch_calls=1 bridge_fetches=2 urls_checked=18",
}
with open(W+"verification.iter3.s8.notes.yaml","w") as f:
    for k,v in notes.items():
        f.write(k+": "+json.dumps(v,ensure_ascii=False)+"\n")
