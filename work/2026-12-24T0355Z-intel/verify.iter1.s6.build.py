import yaml
NS="https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops"
DR="https://www.darkreading.com/application-security/syncpress-campaign-wordpress-attackapalooza"
CF="https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/"
CCB="https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch"
EU="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033"
EV="https://customercare.evidian.com/page/q009697"
ACN="https://www.acn.gov.it/portale/w/samba-disponibile-poc-per-lo-sfruttamento-della-cve-2026-125632"
S6="https://www.samba.org/samba/security/CVE-2026-125632.html"
S1="https://www.samba.org/samba/security/CVE-2026-135113.html"
R=[]
def r(c,v,u,p):
    assert len(p)<=200,(c,len(p))
    R.append({"claim_id":c,"verdict":v,"source_url":u,"passage":p})
r("6fc7cd78d9","F3",NS,"The evidence points to automated use of valid admin credentials.")
r("050e6f3f77","F3",NS,"Shared infrastructure connects the WordPress compromise network to site admin phishing and seems connected to skimmers on separate e-commerce sites.")
r("8ecd1c12c2","ok",NS,"Since September 2026, we have observed about **1,000 WordPress sites** running its plugins.")
r("53b02c540c","F3",NS,"SyncPress operators seem to pursue every business their infrastructure can support, including payment skimming.")
r("1daa5ea5a7","ok",NS,"check `wp-content/plugins` on disk (the fake plugins hide from the admin list). Rotate administrator credentials frequently to disrupt long-running compromises.")
r("8261462619","ok",NS,"SyncPress began in September 2026 with a fake plugin, `wordpress-api-sync`, that reported to `ssn-api[.]com`.")
r("dec0d25847","F3",NS,"New versions reached sites in scripted runs on December 14 and 21.")
r("060b5d3d69","ok",NS,"Silent installation drops a legitimate signed Node.js binary and an obfuscated implant. A hidden VBS launcher starts it, and a scheduled task runs at logon and every 15 minutes.")
r("5ecfab144b","ok",DR,"a decoy PDF advisory opens while curl downloads a malicious MSI file in the background. The observed payload appears to be a MetaStealer-class loader malware")
r("393718682d","ok",NS,"The variants target PayPlug in France, Redsys in Spain, and Telr in the United Arab Emirates.")
r("cc885feb15","ok",NS,"Detect MSI installs from user-writable paths after a Run-dialog launch, and investigate `Advanced_install`.")
r("4ef79da6b0","ok",NS,"**Site admins:** Use official update channels and check `wp-content/plugins` on disk (the fake plugins hide from the admin list).")
r("9f52470869","ok",NS,"The plugin cannot update itself, and the sites we sampled do not share a vulnerable component.")
r("bfe2089f10","ok",NS,"The site admin phishing campaign dates from late 2025, about a year before the plugin campaign. The delay is common in the stolen credentials market")
r("51897ca961","ok",NS,"Then the implant registers with its C2 and polls for commands. At this stage, the implant has established persistent access on the visitor")
r("8d1f235b4c","ok",NS,"**Users:** Never paste a command supplied by a CAPTCHA or verification page into the Windows Run dialog.")
r("922483d652","F3",NS,"and seems connected to skimmers on separate e-commerce sites.")
r("1fa8a600bc","ok",CCB,"CVE-2026-146670 allows a remote attacker to register a FIDO2 authenticator under their control on any existing account and then log in as that user")
r("1033553a22","ok",CF,"| Exploitation | 5 décembre 2026 | Le CERT-FR à connaissance d'exploitation | Validé |")
r("88e9cffba2","ok",EV,"<title>Q009697 - WAM: WebAuthn credential management API accessible without authentication.</title>")
r("11a4160c9e","ok",CCB,"Evidian Web Access Manager (WAM) 9.0.7.5 up to and including 9.0.9.10 - Evidian Web Access Manager (SaaS) up to and including 14/12/2026")
r("b935e906f3","F18",CF,"Le site du MITRE (cve.org) propose des mesures de contournements provisoires permettant de réduire la surface d'exposition si l'installation du correctif n'est pas envisageable")
r("d362583c26","ok",EU,"CVSS 4.0 base score 9.3, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N.")
r("856aae6bc0","ok",CCB,"The attacker needs no credentials, privileges or user interaction, and the vulnerability can be exploited over the network.")
r("79cbe40037","ok",CF,"2026-12-05: Exploitation › 5 décembre 2026 › Le CERT-FR à connaissance d'exploitation")
r("129d034895","F3",CF,"## Solutions Se référer au bulletin de sécurité de l'éditeur pour l'obtention des correctifs (cf. section Documentation).")
r("98a7e48aef","ok",CCB,"While patching appliances or software to the newest version may protect against future exploitation, it does not remediate historic compromise.")
r("3b64f405ce","ok",CF,"| Type | Date | Référence | Confiance | ... | Exploitation | 5 décembre 2026 | Le CERT-FR à connaissance d'exploitation | Validé |")
r("a066db46b2","ok",CCB,"strongly recommends installing updates for vulnerable devices with the highest priority after thorough testing. Evidian also recommends auditing the WebAuthn credential store")
r("04fda838c6","F3",CCB,"Evidian also recommends auditing the WebAuthn credential store and revoking any illegitimate FIDO2 credentials.")
r("e28038395a","F3",ACN,"Disponibile un Proof of Concept (PoC) per lo sfruttamento della [CVE-2026-125632]")
r("8d2eb246a6","ok",ACN,"di tipo *\"Heap-based Buffer Over-read\"* e con score CVSS v3.1 pari a 7.5")
r("a3b7e7a80f","ok",S6,"Reporters used this to steal password hashes, the domain controller's machine password and other users' SMB session keys.")
r("568da0f6f7","ok",S6,"Versions:    All versions of Samba since 3.4.0")
r("9ec6034a84","ok",ACN,"|  [CVE-2026-125632 : apre una nuova finestra](https://www.cve.org/CVERecord?id=CVE-2026-125632)  | Presente | - |")
r("34adb29bd8","ok",ACN,"2026-12-23: Pubblicato il 23-12-2026 › 23/12/2026 › Impatto sistemico")
assert len(R)==36 and len({x["claim_id"] for x in R})==36
open("verification.iter1.s6.claims.yaml","w",encoding="utf-8").write(yaml.safe_dump({"claims":R},allow_unicode=True,sort_keys=False,width=1000))

SY="2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials"
EVI="2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated"
SA="2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure"
F=[]
def f(code,cat,entry,summary,quote,cls=None,claim=None):
    d={"code":code,"category":cat}
    if cls: d["class"]=cls
    d["entry"]=entry
    if claim: d["claim_id"]=claim
    d["url_or_quote"]=quote
    d["summary"]=summary
    F.append(d)
f("F3","claim-not-supported",SY,"Headline says SyncPress hides fake plugins on about 1,000 WordPress sites 'to serve ClickFix lures and card skimmers'. Netskope puts the skimmers on separate e-commerce sites that only 'seem connected' by shared infrastructure ('These e-commerce victims aren't necessarily the same individuals as those affected by the WordPress sites'), and the entry's own body says 'other shops' and 'seems to connect them'. Dark Reading's looser 'plug-ins ... for ... payment skimming' is a relay of Netskope. Fix: end at ClickFix lures, or say the operators also appear linked to skimmers on separate shops.","SyncPress hides fake plugins on about 1,000 WordPress sites to serve ClickFix lures and card skimmers",cls="modality",claim="050e6f3f77")
f("F3","claim-not-supported",SY,"Summary drops the hedge: Netskope says the infrastructure 'seems connected to skimmers on separate e-commerce sites' and that the operators 'seem to pursue' skimming. Fix: 'and skimmers on separate shops that appear linked target shoppers'.","linked skimmers target shoppers",cls="modality",claim="53b02c540c")
f("F3","claim-not-supported",SY,"The campaign:syncpress registry summary (shown on the entity page) repeats the unhedged 'linked skimmers'; Netskope says only 'seems connected'. Fix the hedge in the registry record too.","a phishing advisory for site admins and linked skimmers",cls="modality",claim="922483d652")
f("F3","claim-not-supported",SY,"Title states flatly that the sites were compromised with admin credentials. Netskope only assesses it: 'The evidence points to automated use of valid admin credentials' (the summary and body keep 'it assesses'). Fix: hedge ('apparently with admin credentials') or drop the mechanism from the title.","SyncPress: WordPress sites compromised with admin credentials serve ClickFix lures",cls="modality",claim="6fc7cd78d9")
f("F3","claim-not-supported",SY,"Netskope says 'New versions reached sites in scripted runs on December 14 and 21'. The entry says 'the plugins ... reached sites in scripted runs on 14 and 21 December', which turns version pushes into the install dates and clashes with 'since September'. Fix: 'new versions reached sites in scripted runs on 14 and 21 December'.","the plugins arrive as ordinary uploads, hide from the admin plugin list and reached sites in scripted runs on 14 and 21 December",cls="version",claim="dec0d25847")
f("F3","claim-not-supported",EVI,"The Detection sentence ends on a CERT-FR citation but opens with 'A key enrolled this way survives a patch'. The CERT-FR advisory gives only the exploitation date, a workaround pointer and 'see the vendor bulletin'; it says nothing about enrolled keys surviving a patch. CCB carries the idea ('it does not remediate historic compromise'). Fix: place the CERT-FR citation after the date clause only and cite CCB for the first clause.","A key enrolled this way survives a patch, so review registrations made since at least 2026-12-05, the exploitation date CERT-FR gives (CERT-FR, 2026-12-23)",cls="fix",claim="129d034895")
f("F3","claim-not-supported",EVI,"The record summary has CCB itself urging revocation. CCB urges updating with highest priority; the audit-and-revoke advice is Evidian's, which CCB relays ('Evidian also recommends ...'), as this fire's section correctly says. Fix: 'and relays Evidian's advice to revoke illegitimate FIDO2 credentials'.","the Centre for Cybersecurity Belgium urges updating with highest priority and revoking illegitimate FIDO2 credentials",cls="attribution",claim="04fda838c6")
f("F3","claim-not-supported",SA,"Headline says the public PoC is 'for anonymous credential theft'. CSIRT Italia says only that a PoC exists for exploiting CVE-2026-125632 (a heap over-read) and that the flaw 'could' expose hashes and credentials; the credential theft was demonstrated by the reporters, not shown to be what the PoC does. Fix: 'Samba: PoC reported for the anonymous SMB memory leak that can expose password hashes; ...'.","Samba: public PoC for anonymous credential theft over SMB; also fixes a pre-auth AD DC LDAP heap overflow",cls="exploitation",claim="e28038395a")
f("F4","hallucinated-fact",SA,"Translated evidence quote shifts the meaning: in the Italian original 'presente in Samba' qualifies the CVE (the flaw is in Samba), not where the PoC is. The English says the PoC 'is available in Samba'. Fix: 'A proof of concept is available for exploiting CVE-2026-125632, present in Samba and already fixed by the vendor. (translated from Italian)'.","A proof of concept for exploiting CVE-2026-125632, already fixed by the vendor, is available in Samba. (translated from Italian) | original: Disponibile un Proof of Concept (PoC) per lo sfruttamento della CVE-2026-125632 – già sanata dal vendor – presente in Samba.")
f("F8","needs-more-research",EVI,"CERT-FR ('Mesure de contournement provisoire') says interim workarounds are published and links the CVE record JSON. That record (cve-record lookup, not citable itself) gives a workaround (on each WAM Authentication Server a RewriteRule that returns Forbidden for ^.*xpadmin/webauthn/api/.*$, and lock the 'WebAuthn registration' service; WebAuthn is unavailable meanwhile) and fixed builds (9.0.10.8 Evolution 10 HotFix 2, 9.0.10.9 PL1 HF4, 9.0.10.12 PL2 HF8, 9.0.10.14 PL3 HF6, 9.0.10.15 PL4 HF2). The entry mentions no vendor workaround and says build numbers need a login. Fix: at least say CERT-FR points to a published workaround (and name the API path for detection), and correct cves[].fixed.","fixed: \"vendor fix available, build numbers per Evidian advisory q009697 (login required)\" | https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/",cls="fix")
f("F18","action-item-discipline",EVI,"The interim step 'restrict the WebAuthn/FIDO2 API to trusted networks' is on no cited page. CERT-FR instead points to a published workaround, which blocks the whole webauthn API path and locks the registration service rather than allow-listing networks. Fix: 'until then, apply the interim workaround CERT-FR links', or drop the trusted-networks clause.","Install the fix from Evidian advisory q009697 (customer login) or, until then, restrict the WebAuthn/FIDO2 API to trusted networks, then revoke FIDO2 authenticators no user enrolled",cls="actions",claim="b935e906f3")
f("F8","needs-more-research",SY,"Netskope says 'The site admin phishing campaign dates from late 2025, about a year before the plugin campaign' and that a compromise 'can involve a credential stolen months or years earlier'. The entry presents the admin phishing undated beside a September 2026 operation, so a responder would hunt the LNK lure from the wrong start. Fix: add 'since late 2025' to the admin-phishing sentence.","Site administrators are separately mailed a fake WordPress Team advisory",cls="date")
f("F11","editorial-advisory",SA,"The rewritten summary sentence is garbled: it reads as if low-privileged domain accounts hit domain controllers before authentication. Fix: 'Further flaws let low-privileged domain accounts take over the domain; others hit domain controllers before authentication.'","Further flaws let low-privileged domain accounts take over the domain and hit domain controllers before authentication.")
f("F11","editorial-advisory",SA,"The note calls Samba's advisories 'the sole assessor of the flaws' and then reports CSIRT Italia's own, different score. Fix: 'Samba's advisories are the source for the flaws and the reporters' demonstrations'.","Samba's advisories are the sole assessor of the flaws and of the attacks the reporters demonstrated")
f("F11","editorial-advisory",EVI,"'(translated from French)' is quote-labelling left in running prose; nothing is quoted there. Fix: drop the parenthesis.","marked as validated (translated from French)")
f("F14","quantifier-without-source",SA,"(low confidence) 'No exploitation is reported as of 2026-12-24' is broader than the cited pages: they (Samba, CSIRT Italia) report none, but an aggregator read in this pass, linuxcompatible.org dated 2026-12-17, asserts without a source that the svcctl flaw is 'actively being exploited' (not in KEV). Fix: 'Neither Samba's advisories nor CSIRT Italia report exploitation as of 2026-12-24'.","No exploitation is reported as of 2026-12-24.",cls="exploitation")
open("verification.iter1.s6.findings.yaml","w",encoding="utf-8").write(yaml.safe_dump(F,allow_unicode=True,sort_keys=False,width=1000))

N={"model":"Sonnet 5.6 (`claude-sonnet-5-6`)",
"deltas":[],
"coverage":"no missed angle found in this shard; run-wide checks 19 and 20 belong to shard s1",
"retro":["Scope passages were good; the only extra cost was that CERT-FR's workaround pointer led to the CVE record, which cve-record does not print (workarounds and solutions fields); printing them would save a raw JSON fetch.",
"--grep piped into head ends in a BrokenPipeError line; suppressing it would reduce noise."],
"telemetry":"webfetch_calls=0 websearch_calls=1 bridge_fetches=8 urls_checked=14"}
open("verification.iter1.s6.notes.yaml","w",encoding="utf-8").write(yaml.safe_dump(N,allow_unicode=True,sort_keys=False,width=1000))
