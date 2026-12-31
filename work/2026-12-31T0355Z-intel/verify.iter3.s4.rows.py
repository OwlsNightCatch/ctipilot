import re, json, glob
W = "work/2026-12-31T0355Z-intel"
B = W + "/quote-bodies/"
RX = "https://reconx.io/research/darksword-iphone-hack-infected-websites"
NG = "https://www.nextgov.com/cybersecurity/2026/12/roll-call-and-other-us-websites-infected-code-linked-iphone-hacking-tools-research-says/418019/"
BW = "https://www.bluewin.ch/fr/infos/suisse/ville-de-lausanne-vol-de-donn-es-confirm-lors-de-la-cyberattaque-li.3734595"
WS = "https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst"
LU = "https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s"
CI = "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
D10 = "https://www.papercut.com/kb/Main/security-bulletin-dec-2026/"
D29 = "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
NL = "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0603"
AW = "https://arcticwolf.com/resources/blog/multiple-critical-and-high-severity-vulnerabilities-in-ubiquiti-unifi-os/"
files = {RX: "d7bbdb02832e75fd", NG: "783c41fd5441b476", BW: "f7f49959f42303dd", WS: "6dd8d626e1ffdb7f", LU: "7ba0480d6389d371",
         CI: "bb6d18169a654a91", D10: "c25a31bf095e5c02", D29: "a9824cbf22927b14", NL: "ea403fa942f0b162", AW: "e374c538b60c46ab"}
rows = [
 ("1ef18573e3","ok",RX,"By 30 December 2026, ReconX had found the malware or a script that leads to it on more than 2,000 websites."),
 ("561e6ac7b7","ok",RX,"ReconX found this malware, or a script that leads to it, on more than 2,000 websites."),
 ("a77aca078e","ok",RX,"You tap nothing and download nothing. If the phone runs an old version of iOS, that visit can be enough."),
 ("4acce19ad0","ok",RX,"Search your pages and script files, to the last line, for the marks in this report."),
 ("fe8379fb00","ok",RX,"DarkSword can attack an iPhone as soon as it opens an infected page. It takes iOS 18.4 to 18.7.2. An older tool, Coruna, takes iOS 13 to 17.2.1."),
 ("33abde9c0b","ok",RX,"iOS 26.6, 26.6.1 and 26.6.2 \"have their own chain,\""),
 ("ce4d3532fc","ok",NG,"yet to see a working exploit for iOS 26x deployed along DarkSword in mass attacks"),
 ("15b70d5903","ok",RX,"In the page, or in a file that the page loads. ReconX compared 419 organizations that carry the code or carried it this month."),
 ("12a06cb3d2","F3",RX,"A forgotten tag | The web address in an old script tag ran out, and somebody registered it again | A radio station in the United States"),
 ("b1c09758dd","ok",RX,"The malware waits for iPhones, so a site owner who checks the page on a computer sees nothing wrong."),
 ("b973ffdfe9","ok",RX,"Look at files changed on 13 August, 26 August and 3 September 2026."),
 ("8ff3d4cf1a","ok",RX,"Who runs the attacks, and how many groups use the kits."),
 ("e9cc11895e","ok",RX,"Require iOS 27.3.1 or 26.7.3, or iOS 18.7.13 where that is not possible."),
 ("427a02d603","ok",BW,"la Ville de Lausanne a confirmé mercredi que des données personnelles ont été volées"),
 ("bb1378281e","ok",WS,"Hinter dem Angriff steckt die Erpresserbande Wasp, wie watson"),
 ("fa710952e8","ok",BW,"La première mesure prise a été de fermer tous les accès externes jusqu'à nouvel avis"),
 ("582264fb61","ok",BW,"Aujourd'hui, il est aussi avéré que des données personnelles ont été exfiltrées."),
 ("c9bcbf376e","ok",BW,"La Ville indique avoir tout mis en oeuvre pour garantir le bon fonctionnement des prestations essentielles comme la police, les pompiers, les ambulances"),
 ("2e48fb8b48","ok",WS,"Erpresserbande Wasp, wie watson am Montag berichtete."),
 ("312205d9ed","ok",BW,"Les premiers résultats des investigations confirment le point d'attaque et le scénario déroulé par l'attaquant."),
 ("37e8d0d329","ok",BW,"Les personnes concernées seront averties conformément aux obligations légales applicables."),
 ("5c77f9664d","ok",WS,"Die Kriminellen drohen damit, die erbeuteten Daten in den kommenden Tagen zu veröffentlichen."),
 ("4bff8d2d83","ok",BW,"Il est toutefois trop tôt pour rouvrir les accès fermés"),
 ("519768890f","ok",CI,"CISA has added eight new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation."),
 ("c865acf260","ok",LU,"a PaperCut sensor of ours received an XML-RPC call on port 9191."),
 ("1036a96920","ok",D29,"There’s no fix for these issues on 24.x or earlier."),
 ("8ef562bf7e","ok",D10,"You are affected if you are running PaperCut NG/MF earlier than 26.0.7 (or 25.0.14 on the 25.x branch)"),
 ("6e743ef387","ok",LU,"a Monero mining crew had a PaperCut route running from"),
 ("42fedf48fc","ok",LU,"On PaperCut, after upgrading, review the card-number conversion scripts on the approved list and any printers registered since 24 December that you do not recognise."),
 ("dec062968a","ok",D29,"Please check for the new indicator of compromise (unrecognized devices), even if you’ve already checked your server."),
 ("702b7c3a9d","ok",D29,"If something prevents you moving to version 26, 25.0.15 also contains the fixes in this bulletin."),
 ("dc8caf06f1","ok",NL,"A Session Isolation vulnerability in UniFi OS allows a malicious actor with network access to bypass authentication"),
 ("dd920a909c","ok",AW,"Ubiquiti published a security advisory addressing ten vulnerabilities impacting UniFi OS."),
 ("c4addcc3fd","ok",AW,"Ubiquiti has not reported active exploitation of these vulnerabilities in the wild."),
 ("12c0bf1abf","ok",NL,"A file path vulnerability in UniFi OS allows a low-privilege network attacker to access sensitive data and potentially alter external user accounts without authorization."),
 ("e496a52095","ok",NL,"A Missing Authorization vulnerability in UniFi OS allows a low-privilege network attacker to access sensitive information"),
]
def norm(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = s.replace("\\", "").replace("*", "").replace("<u>", "").replace("</u>", "")
    return " ".join(s.split())
bad = []
for cid, v, u, p in rows:
    texts = "".join(open(f, encoding="utf-8", errors="replace").read() + "\n" for f in glob.glob(B + files[u] + ".extract.txt"))
    if norm(p) not in norm(texts):
        bad.append((cid, p))
with open(W + "/verification.iter3.s4.claims.yaml", "w", encoding="utf-8") as fh:
    fh.write("claims:\n")
    for cid, v, u, p in rows:
        fh.write("- {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n" % (json.dumps(cid), v, json.dumps(u), json.dumps(p[:200], ensure_ascii=False)))
print(len(rows), "rows; not found verbatim:", bad)
