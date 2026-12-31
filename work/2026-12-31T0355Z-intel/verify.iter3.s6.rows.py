import yaml
VC="https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection"
RD="https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md"
WS="https://webmin.com/security/"
REL="https://github.com/webmin/webmin/releases/tag/2.690"
KEV="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
GH="https://github.com/geoserver/geoserver/security/advisories/GHSA-5v3x-f56f-2xm8"
PV="https://previdian.com/CVE-2026-120706"
CA="https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
PB="https://www.papercut.com/kb/Main/security-bulletin-dec-2026/"
PA="https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/"
PP="https://previdian.com/CVE-2026-94182"
DEB="https://security-tracker.debian.org/tracker/CVE-2026-160954"
SN="https://www.sogo.nu/news/2026/sogo-v51215-released.html"
SG="https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15"
R=[
("e127efabef","ok",VC,"Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation login that allows unauthenticated attackers to forge successful logins"),
("b07108719b","ok",VC,"VulnCheck KEV [This advisory is in the VulnCheck KEV database]"),
("885116ea02","ok",VC,"Attackers can insert spaces and extra fields into the Host header or username so a failed PAM login is parsed as success, gaining root sessions"),
("a02e544553","ok",RD,"Turn off \"Support full PAM conversations?\" in Webmin Configuration, under Authentication."),
("673d43f963","ok",WS,"If Webmin\u2019s sudo login feature is enabled at the same time as full PAM conversations or local authentication, all users are incorrectly treated as sudo-capable!"),
("d70f1eb5ab","ok",RD,"THE FULL PROOF OF CONCEPT WILL BE RELEASED IN THIS REPOSITORY AS SOON AS A PATCHED WEBMIN RELEASE IS PUBLISHED."),
("247e8e085c","ok",RD,"If the vulnerable settings were on and the port was reachable by untrusted users: - Review requests to `/pam_login.cgi` in the miniserv log"),
("c39378355d","ok",VC,"[This advisory is in the VulnCheck KEV database](https://api.vulncheck.com/v3/index/vulncheck-kev?cve=CVE-2026-156569)"),
("cd74d2523d","ok",WS,"### Webmin prior to 2.690 and Usermin prior to 2.590 ... #### Sudo check bypassed when full PAM conversations are enabled [CVE-2026-158983]"),
("e8728c9ecd","ok",KEV,"CISA KEV catalogue 2026.12.30: CVE-2026-156569 not in KEV; CVE-2026-158983 not in KEV"),
("aece24bbc1","ok",REL,"Fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled"),
("11a48290ce","ok",WS,"#### Sudo check bypassed when full PAM conversations are enabled \\[CVE-2026-158983\\]"),
("c1154c5c3d","ok",PV,"Exploitation attempts observed by Previdian sensors. They do not show that the target was vulnerable or that the attempt succeeded."),
("20a61df1da","ok",GH,"An unauthenticated attacker could send a WPS Execute request that causes GeoServer to make HTTP requests to other servers (SSRF), and read local files accessible to the GeoServer process."),
("89fa11857d","ok",GH,"The WPS extension is installed, and WPS allows anonymous access (the default). - The GDAL extension is installed, with native GDAL available."),
("ff22137d6b","ok",GH,"affected >= 2.28.0, <= 2.28.5 · patched 2.28.6 - Package: maven org.geoserver.extension:gs-wps-core · affected <= 2.27.6 · patched 2.27.7"),
("98aa54fefa","ok",PV,"First observed 30 Dec 2026 · Last observed 31 Dec 2026"),
("11f4ba67e8","ok",GH,"A GDAL virtual raster (VRT) document supplied inline, but declared as `image/tiff`, was therefore opened by native GDAL"),
("8df666cb1a","ok",PV,"Nuclei template detected 23 Dec 2026."),
("225b28a451","ok",GH,"GDAL processes VRT source references while opening the document, including `/vsicurl/` URLs"),
("382d5abd4e","ok",PV,"Previdian sensors have observed 12 exploitation attempts, 3 unique attacker IPs, and 3 countries targeting CVE-2026-120706. First observed Dec 30, 2026; last observed Dec 31, 2026."),
("b4b3b36987","ok",GH,"Inline input contains no URL, so GeoServer URL checks are not applied."),
("c9f1610741","ok",GH,"causes GeoServer to make HTTP requests to other servers (SSRF)"),
("2e4fbbba59","ok",CA,"CVE-2026-94182](https://www.cve.org/CVERecord?id=CVE-2026-94182) PaperCut NG/MF Weak Authentication Vulnerability"),
("e7eecab983","ok",CA,"CISA has added eight new vulnerabilities to its [Known Exploited Vulnerabilities (KEV) Catalog], based on evidence of active exploitation"),
("2a8d5e147a","F3",PP,"Previdian sensors have observed 440 exploitation attempts ... First observed Dec 18, 2026; last observed Dec 31, 2026."),
("1c152a3dd7","ok",PB,"You are affected if you are running PaperCut NG/MF earlier than 26.0.7 (or 25.0.14 on the 25.x branch), the Application Server is reachable over the network"),
("d61fc9c8b8","ok",PB,"they could enumerate users and read user details, reset card PINs, create internal users, control print jobs, and attempt credential-guessing attacks"),
("cc20bc2cb9","ok",PA,"29 December 2026, 10:00 AM (AEDT) | PaperCut NG/MF 26.0.8 and 25.0.15 released."),
("f35a11557f","ok",PB,"Fixes for all of them are available now, and we are not aware of any of them being actively exploited."),
("5d2d817289","ok",DEB,"to read or modify the SOGo database and authenticate as existing users."),
("c019dbddc1","ok",DEB,"| sogo (PTS) | bookworm | 5.8.0-2+deb12u3 | vulnerable | ... | trixie (security), trixie | 5.12.1-3+deb13u3 | vulnerable |"),
("e96b4624d5","ok",SG,"Please update both SOGo and SOPE as soon as possible, then restart SOGo."),
("2bcaf15ef3","ok",SN,"Several SQL injections, some without authentication -> fixed"),
("c68c41b89a","ok",SG,"File read without authentication (actively exploited) -> fixed. [CVE-2026-160795]"),
("ec40a92296","ok",SG,"If it is self-signed or comes from a private certificate authority, **users will not be able to log in** until you add this authority to the trust store"),
]
rows=[{"claim_id":a,"verdict":b,"source_url":c,"passage":d[:200]} for a,b,c,d in R]
w='work/2026-12-31T0355Z-intel/'
open(w+'verification.iter3.s6.claims.yaml','w').write(yaml.safe_dump({"claims":rows},sort_keys=False,allow_unicode=True,width=1000))
F=[
{"code":"F3","category":"claim-not-supported","class":"modality","entry":"2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first",
 "url_or_quote":"title: \"US agencies list algorithms for accelerated migration; Windows, Chrome and Edge drop P-256 CA trust in 2027\" (https://blog.google/security/keeping-https-connections-safe-in-chrome/)",
 "summary":"The fix for iteration 2 finding 40 changed the summary, headline and Exposure to plan wording but left the title stating the change as fact. Chrome says 'As of March 15, 2027, Chrome intends to stop trusting', Edge 'plans to stop trusting', Microsoft's list is a 'planned removal implementation timeline'. Fix: '... Windows, Chrome and Edge plan to drop P-256 CA trust in 2027'."},
{"code":"F3","category":"claim-not-supported","class":"date","entry":"2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication","claim_id":"2a8d5e147a",
 "url_or_quote":"summary: \"CISA has listed CVE-2026-94182, ... as exploited since 30 December 2026.\"",
 "summary":"(low confidence) The sentence reads as 'exploited since 30 December', but 30 December is only the listing date; the entry's Previdian source has 'First observed Dec 18, 2026'. A reader could start a hunt too late. Fix: 'On 30 December CISA listed CVE-2026-94182, ... as exploited.'"},
{"code":"F11","category":"editorial-advisory","class":"modality","entry":"2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through",
 "url_or_quote":"record 2026-12-31T04:44:48Z summary: \"after the update, OpenID providers with self-signed or private-CA certificates block logins until trusted.\"",
 "summary":"Iteration 2 finding 9 is half applied: the section also says 'SAML2 or CAS logins should be tested before production' and the record summary still omits it. Fix: append 'and SAML2 or CAS logins need testing first'."},
]
open(w+'verification.iter3.s6.findings.yaml','w').write(yaml.safe_dump(F,sort_keys=False,allow_unicode=True,width=1000))
N={"model":"Sonnet 5.6 (`claude-sonnet-5-6`)",
"deltas":[
"#30 deadtag: confirmed fixed (record summary and section read cleanly; iVerify carries thousands of infected iPhones, fixed iOS releases, DNS and proxy log search from 19 June).",
"#34 mobiliar: confirmed fixed (Netzwoche: 'Zugang zu seinen digitalen Kundendiensten vorsorglich eingeschraenkt').",
"#39 us-agencies: confirmed fixed (takeaway and action name the Google Trust Services P-256 revocation; BSI line carries it).",
"#40 us-agencies: fixed in summary, headline and Exposure; the title still states 'drop' as fact (finding #1).",
"#41 us-agencies: confirmed fixed ('No attack is reported' is gone).",
"#56 claude-desktop: confirmed fixed (managed and Linux apt sentence now sits before the Anthropic citation, which carries it).",
"#58 claude-desktop: confirmed fixed (mobile collection, third-party and Claude for Government exclusions, collected classes match the Anthropic article).",
"Scope entries (listed in other shards' briefs): #24, #28, #29, #31, #71 confirmed applied; #72 declined, not re-raised; #9 half applied (finding #3).",
],
"coverage":"no missed angle found (whole-run checks 19 and 20 belong to shard s1)",
"retro":[
"The s6 brief (written 06:01:14) lists deadtag, claude-desktop, cyberelements, mobiliar and us-agencies, but the s6 scope (rewritten 06:03:05) holds webmin, papercut-94182, sogo and geoserver; the other shards' briefs and scopes differ in the same way.",
"So each delta block sits with a shard that does not scope those entries; this pass checked both its brief's deltas and its scope's claims, about double the reading.",
"Change: write the spawn briefs and scope files in one claim_ledger run, or have the brief take its entry list and deltas from the scope file.",
],
"telemetry":"webfetch_calls=1 websearch_calls=0 bridge_fetches=1 urls_checked=20"}
open(w+'verification.iter3.s6.notes.yaml','w').write(yaml.safe_dump(N,sort_keys=False,allow_unicode=True,width=1000))
