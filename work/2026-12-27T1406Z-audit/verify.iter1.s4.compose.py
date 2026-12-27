import json
W='/home/user/ctipilot/work/2026-12-27T1406Z-audit/'
OW="https://www.openwall.com/lists/oss-security/2026/12/24/5"
VC="https://github.com/vercel/next.js/security/advisories/GHSA-p293-qw3h-jr36"
AC="https://www.acronis.com/en/tru/posts/cinnabar-starling-an-ai-augmented-intrusion-campaign-targeting-us-policy-organizations/"
R7="https://www.rapid7.com/blog/post/ra-check-point-smartconsole-authentication-bypass-technical-analysis-cve-2026-16232"
SK="https://support.checkpoint.com/results/sk/sk185152"
CP="https://blog.checkpoint.com/security/security-advisory-action-required-active-exploitation-of-check-point-smartconsole-authentication-bypass-cve-2026-16232/"
NL="https://advisories.ncsc.nl/2026/ncsc-2026-0264.html"
CR="https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_0808145027.html"
HN="https://www.helpnetsecurity.com/2026/09/09/google-chrome-cve-2026-87491-zero-day-flaw/"
TH="https://thehackernews.com/2026/09/chrome-v8-zero-day-exploited-in-wild.html"
CI="https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching"
MS="https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748"
MI="https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0016"
SC="https://www.scambs.gov.uk/news/councils-confirm-no-data-has-been-breached-following-national-microsoft-cyber-security-incident"
WO="https://wowt.com/2026/12/22/cyberattack-omaha-douglas-county-was-ransomware-attack-officials-say/"
TR="https://therecord.media/omaha-cyberattack-ransomware-nebraska"
ST="https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin"
API="https://api.adoptium.net/v3/info/available_releases"
THT="https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html"
RES="https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now"
BAN="https://github.com/adoptium/adoptium.net/pull/1606.diff"
G6="https://github.com/php/php-src/security/advisories/GHSA-6mvj-rw88-vq2q"
G6J="https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx"
G3="https://github.com/php/php-src/security/advisories/GHSA-g3vh-838c-65v7"
TX="https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/"
EU="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033"
CVE="https://www.cve.org/CVERecord?id=CVE-2026-146670"
EP="https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation"
AD="https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ"

rows = [
# LemonLDAP
("2fb6f90d3c","ok",OW,"Subject: Lemonldap-NG-Portal for Perl (14 CVEs)"),
("7092252be7","ok",OW,"An unauthenticated attacker can post a forged, unsigned response and log in as any user."),
("9167179ec5","ok",OW,"CVE-2026-129497 CPAN Security Group"),
("2ae931b7ff","ok",OW,"accept unsigned SAML responses from Identity Providers loaded from federation metadata without a matching template"),
("355bf00553","ok",OW,"from 2.0.16 before 2.16.11, from 2.17.0 before 2.21.7, from 2.22.0 before 2.24.0 for Perl accept unsigned SAML responses"),
("4d63856726","ok",OW,"With tokenUseGlobalStorage at its default of 0, a token identifier is a timestamp in seconds followed by a number between 0 and 65535."),
("a844187659","F3",OW,"Only deployments that require a second factor and enable second factor self-registration are affected."),
("3d68a696c9","ok",OW,"portalRequireOldPassword defaults to 1."),
("8410aae725","ok",OW,"A Slave module restricted to the addresses of the master with slaveMasterIP is not affected."),
("23473f87c9","ok",OW,"Date: Wed, 23 Dec 2026 16:17:05 -0400"),
("de61c0cbe0","ok",OW,"Lemonldap-NG-Portal for Perl (14 CVEs) CVE-2026-129497 Lemonldap::NG::Portal versions from 2.0.0 before 2.16.11"),
("5e0f0c7c86","F3",OW,"Only deployments that require a second factor and enable second factor self-registration are affected."),
("0cedcc4a86","ok",OW,"The received header value is used as a regular expression matched against the secret, so a value such as `.*` is accepted."),
("d7c643f335","ok",OW,"For deployments that cannot upgrade, declare a federation template with \"Check SSO message signature\" enabled."),
("7249a9e2bd","ok",OW,"An Identity Provider found in a federation metadata file takes its options from the template of that federation."),
("1aca9079e0","ok",OW,"When no template matches, the options are empty, and a missing samlIDPMetaDataOptionsCheckSSOMessageSignature is read as \"do not check the signature\"."),
("c51e34b0bb","ok",OW,"An unauthenticated attacker can post a forged, unsigned response and log in as any user."),
("c71a0be0bf","F4",OW,"A website that receives a service ticket for a logged-in user can obtain tickets that other CAS applications accept, and log in to them as that user."),
("76899cc590","ok",OW,"allow bypass of a mandatory second factor by replaying a second factor login token as a registration token"),
("8f6601d520","ok",OW,"generate predictable one-time tokens from a timestamp and 16 random bits"),
("6594a5d7e7","ok",OW,"With tokenUseGlobalStorage at its default of 0"),
("a07a5ddd24","ok",OW,"guessing the token of a user who is registering one lets the attacker register their own device for that user."),
("ef221128e4","ok",OW,"The same applies to an Identity Provider declared without this option in a configuration that was not written by the Manager."),
("617f3f8530","ok",OW,"The device stays registered, so later logins only need the password."),
# Next.js
("1bf4825468","ok",VC,"Severity Critical 9.0 CVSS overall score"),
("daebe53db8","ok",AC,"successful compromise remains unconfirmed"),
("157ea2f7b7","ok",AC,"attempted exploitation of a critical Next.js vulnerability"),
("ac8b143354","F3",VC,"A vulnerability in applications using Pages and App router without Cache Component can lead to remote code execution when the server is hosted on machines using a Windows filesystem."),
("3e2573f526","ok",VC,">= 16.0 < 16.3.3"),
("cd0bad620f","ok",AC,"against multiple targets, with callbacks to the operator's server."),
("9b4c8fc500","ok",VC,"There is no known workaround for affected windows-hosted applications."),
("8667332846","ok",AC,"targeting more than 160 unique domains, including U.S. trade policy organizations"),
("5a33bcc117","ok",VC,"hosted on machines using a Windows filesystem"),
("c96c3c79f4","ok",VC,"applications using Pages and App router without Cache Component can lead to remote code execution"),
("feaad56770","ok",VC,"does not properly neutralize special elements within"),
("a1452e887b","ok",AC,"ran it against multiple targets, with the callback set to the operator's own server."),
("87ddbef630","ok",AC,"lthough successful compromise remains unconfirmed."),
("d91830a64c","ok",VC,"You should upgrade immediately if your server is hosted on Windows."),
("17fae882d0","ok",VC,"The product uses external input to construct a pathname that is intended to identify a file or directory"),
("654b460d22","ok",VC,"can lead to remote code execution when the server is hosted on machines using a Windows filesystem."),
("27c65a8545","ok",VC,"can lead to remote code execution when the server is hosted"),
("44c3a5831f","ok",VC,"upgrade immediately if your server is hosted on Windows"),
("2010c8210e","ok",VC,"You should upgrade immediately"),
# Check Point
("e3a83f1c3f","ok",CP,"CVE-2026-16232 | Authentication bypass with SmartConsole login using application token – Management | 9.3"),
("8b879d5d52","ok",NL,"CVSS (v4) 10.0"),
("82b808e764","ok",CP,"This only affects a very specific configuration — when Management is exposed directly to the internet without IP restrictions."),
("838fd6fcd5","ok",R7,"for a Trusted Clients configuration that does not restrict GUI clients, which in our testing was a default setting."),
("ce1af9b60d","ok",SK,"Jumbo Hotfix Accumulator for R82.10 starting from Take 36"),
("25596e0293","ok",CP,"CVE-2026-62144 | Management authentication bypass and privilege escalation | 9.3"),
("b73a8a8875","F3",R7,"an unauthenticated attacker can obtain an application login token, use this token to log in through SmartConsole with full administrator privileges"),
("d74200ca6b","F3",SK,"\"severity\":\"HIGH\""),
("5f977305f7","ok",SK,"Product Versions: R77.30, R80, R80.10, R80.20, R80.30, R81 R81.10, R81.20, R82, R82.10"),
("a63e95e4ec","ok",CP,"only affects a very specific configuration — when Management is exposed directly to the internet without IP restrictions"),
("910199b8bb","ok",R7,"certificateDn is empty and the check at \\[5\\] rejects the login."),
("ae05ac0da9","ok",R7,"Exploitation requires network access to the Management Server"),
("f148ec8357","ok",R7,"which in our testing was a default setting"),
("2525735711","ok",R7,"Rejecting caller-supplied SIC name that does not match the client certificate DN for application"),
("2bd24c091c","ok",CP,"Security Management, Multi-Domain Management | R81.10, R81.20, R82, R82.10 (older versions impacted as well) | Yes, for a handful"),
("100f32da3e","ok",R7,"If the client presents no certificate, as in our PoC, certificateDn is empty"),
("c195faf33b","ok",R7,"Exploitation requires network access to the Management Server and for a Trusted Clients configuration that does not restrict GUI clients"),
# Chrome
("75c41b0160","ok",HN,"CVE-2026-87491 is the seventh actively exploited Chrome zero-day Google has patched in 2026."),
("aa396a2c4f","ok",HN,"Google gave no further detail about the flaw or its exploitation in the wild"),
("d25a4036f3","F13",TH,"has not disclosed any additional specific information related to how it's being weaponized in real-world attacks and who is behind them."),
("acaab65cdd","F3",TH,"Users of other Chromium-based browsers, such as Microsoft Edge, Brave, Opera, and Vivaldi, are also advised to apply the fixes as and when"),
("a86e97c614","ok",CR,"Chrome 153.0.8010.36 (Linux) 153.0.8010.36/.37 Windows/Mac contains a number of fixes"),
("ac13f824fa","ok",HN,"Google has fixed 230 vulnerabilities in Chrome, including a zero-day flaw, CVE-2026-87491, with an in-the-wild exploit."),
("30776c5476","ok",TH,"has not disclosed any additional specific information related to how it's being weaponized in real-world attacks"),
("210957a9d4","ok",HN,"seventh actively exploited Chrome zero-day Google has patched in 2026"),
("5f5ad52e7b","ok",TH,"Users of other Chromium-based browsers, such as Microsoft Edge, Brave, Opera, and Vivaldi"),
("3dde440aab","ok",TH,"are also advised to apply the fixes as and when they become available."),
("42e9d02c1e","ok",CR,"Chrome 153.0.8010.36 (Linux)"),
("0f3a46e59c","ok",HN,"Google has patched in 2026. Earlier ones this year include"),
("0e7d417a28","F3",HN,"CVE-2026-87491 is the seventh actively exploited Chrome zero-day Google has patched in 2026."),
# NemesIIS
("4a307c8c5f","ok",CI,"After applying patches on internet-facing or potentially exposed IIS servers, rotate ASP.NET machine keys and then restart IIS (or the host) to apply the change."),
("1fa4e17e3d","ok",MS,"were not being offered to Hyper-V systems. Microsoft has updated the update offering metadata to correct this issue."),
("93e4e98da0","ok",MI,"All Windows and Windows Server system hosting Mitel products are considered affected by CVE-2026-145705 and CVE-2026-105519."),
("e1f3c924ed","ok",SC,"Three councils have confirmed that no data has been breached following a national Microsoft cyber-security incident."),
("8377ed1532","ok",WO,"confirmed last week that attackers used a critical security vulnerability in Microsoft’s framework, called NemesIIS"),
("4f8281893c","ok",TR,"The INC ransomware gang took credit for the attack on Tuesday evening"),
("949aa8bdff","ok",MS,"Windows Server 2019 | KB5137290 Security Update | 2.0.50727.9077 AND 4.7.4152.0 | fixed"),
("f69f8a06fe","ok",WO,"We can confirm that data was stolen. A forensic analysis is being conducted."),
("a8437ddb5e","ok",MS,"2.0.50727.9077 AND 4.7.4152.0 | fixed Microsoft .NET Framework 3.5 AND 4.7.2"),
("d7039b1ffe","ok",MS,"KB5137290 Security Update | 2.0.50727.9077 AND 4.7.4152.0 | fixed Microsoft .NET Framework 3.5 AND 4.7.2 | Windows 10 version 1809"),
# Temurin
("57350bf5ff","unreadable",API,"\"available_lts_releases\": [ 8, 11, 17, 21, 25 ]"),
("e5fd65a8b3","F4",THT,"said it has rotated all affected secrets, and took its download API offline"),
("f159df0c4a","ok",API,"\"available_releases\": [ 8, 11, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 ]"),
("492984ab95","F4",THT,"confirmed the security incident yesterday evening, said it has rotated all affected secrets, and took its download API offline"),
("ae35b7b654","ok",API,"\"most_recent_feature_release\": 27"),
("43b989b8ef","F4",RES,"Our investigation and integrity checks to date have found no evidence of tampering with Eclipse Temurin release binaries."),
("07b8cda136","F4",BAN,"Following a short precautionary outage, the Adoptium API has been restored. We continue investigating the security incident"),
# PHP
("11d6382221","F3",G6J,"A runtime configuration change is not required, but workers using the same serializer do not create this mismatch."),
("03b7e08fef","ok",G3,"It affects PHP 8.3 and later. PHP 8.2 does not"),
("1d0718987d","ok",G6,"PHP-FPM and PHP-CGI do not use the affected in-process Apache request lifecycle."),
("03344b918b","ok",G6,"affected >= 8.4.0, < 8.4.29 · patched 8.4.29"),
("8e54f9c6bb","F3",G6,"CVE ID: CVE-2026-151113"),
("e8dcd531d8","F3",G6,"The underlying lifecycle problem is broader than malformed uploads or status 400. A PHP-backed `ErrorDocument 500` can reenter PHP"),
# Trellix
("5fb729987b","ok",TX,"Trellix has released updates to HX appliances to remediate a zero-day vulnerability for which we had received reports of exploitation"),
("a9c80b58f3","ok",TX,"Limit direct internet access to your controller."),
("baf45801bd","ok",TX,"take DMZ appliances and agent VIPs off the internet or filter traffic through a proxy that inspects requests"),
("c7b8bdf511","ok",TX,"Where agents must connect from the internet"),
("e9cc9df0e3","ok",None,"earlier takeaway (git history): shut the console off from networks that untrusted hosts reach"),
# Evidian
("1054b9d2b3","F5",EU,"A remote attacker could register an attacker-controlled FIDO2 authenticator on an arbitrary existing account"),
("9eda2087f9","F5",EU,"Evidian Web Access Manager 9.0.7.5 ≤9.0.9.10"),
("dfb99d3a7f","ok",CVE,"9.0.10.8 Evolution 10 HotFix 2 / 9.0.10.9 Evolution 10 PL1 HotFix 4"),
# Akira
("eddb150997","ok",EP,"Countries: Finland, France, Germany, Italy, Japan, Netherlands, Poland, Romania, Singapore, Sweden, Switzerland, United Kingdom, United States"),
("d79aa253c9","ok",AD,"a Ukrainian national—was arrested in Romania"),
]

with open(W+'verification.iter1.s4.claims.yaml','w') as f:
    f.write('claims:\n')
    for cid,v,u,p in rows:
        assert len(p)<=200,(cid,len(p))
        f.write('  - {claim_id: "%s", verdict: %s, source_url: %s, passage: %s}\n'%(cid,v,json.dumps(u) if u else 'null',json.dumps(p,ensure_ascii=False)))
print(len(rows),len({r[0] for r in rows}))

LE="2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check"
NX="2026-12-27/cve-2026-75604-next-js-on-windows-servers-path-traversal"
CPE="2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232"
CHE="2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day"
PHE="2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws"
NE="2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"
TRE="2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical"
EVE="2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated"
TE="2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed"

def F(code,cat,entry,quote,summary,cls=None,cid=None):
    d={"code":code,"category":cat}
    if cls: d["class"]=cls
    d["entry"]=entry
    if cid: d["claim_id"]=cid
    d["url_or_quote"]=quote
    d["summary"]=summary
    return d

findings=[
F("F4","hallucinated-fact",TE,"on 25 December Adoptium took `api.adoptium.net` offline / Adoptium took api.adoptium.net offline on 25 December / taken offline on 25 December",
  "Wrong date on body, summary and record summary. Adoptium's statement of 24 December 19:10 UTC already said it had taken the API offline (https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html, 25 Dec: 'confirmed the security incident yesterday evening ... and took its download API offline'; crypto.news and rescana.com agree), and Adoptium restored it on 25 December (adoptium.net PR #1606, merged 2026-12-25T10:19Z: 'the Adoptium API has been restored'). 25 December is the day the notice was read. Neither cited page (issue 4634, API URL now serving release JSON) carries it. Fix: 'taken offline on 24 December and restored on 25 December', cited to https://github.com/adoptium/adoptium.net/pull/1606 and a page quoting the 24 Dec statement; the sourcing_note's 'API notice of 25 December' should read as the notice read that day.",
  "date","492984ab95, e5fd65a8b3, 07b8cda136"),
F("F4","hallucinated-fact",TE,"Adoptium has not said what it found, so an API that works is no statement that the builds are clean. / Adoptium has published no findings yet.",
  "False. On 25 December Adoptium posted that the API is back and that 'Our investigation and integrity checks to date have found no evidence of tampering with Eclipse Temurin release binaries', while still investigating (quoted on https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now from x.com/adoptium/status/2136389083517567181); its banner (adoptium.net PR #1606) says secrets rotated, investigation continuing. Replace both sentences with that dated statement and its limit (checks to date, investigation open; it does not address packages.adoptium.net or the marketplace listing).",
  "exploitation","43b989b8ef, 07b8cda136"),
F("F4","hallucinated-fact",LE,"Five of the 14 flaws announced let an attacker take over a login or an account.",
  "Recount on the announcement gives at least seven: 135672 (own second factor, log in with it), 135680 ('log in to them as that user'), 156971, 156972 (set any user's password), 156975, 156976 ('log in as any user'), 156978 ('use it to log in as that user'); 156977 (PKCE code theft) arguably an eighth. Say 'Seven' or name the ones meant.",
  "count","c71a0be0bf"),
F("F3","claim-not-supported",LE,"only where a second factor is required and self-registration is enabled / An attacker who knows a password can also replay a login token as a registration token",
  "The page's condition is 'require a second factor and enable second factor self-registration'. 'Self-registration' alone reads as account self-registration, a separate feature the same page calls disabled by default (CVE-2026-156974), so a reader would wrongly conclude not exposed. The body sentence drops the condition altogether. Fix both: 'where a second factor is mandatory and second-factor self-registration is enabled' (and, if room, not when the victim's existing factor has a higher authentication level).",
  "scope","a844187659, 5e0f0c7c86"),
F("F8","needs-more-research",LE,"**Exposure:** the token flaw is open by default.",
  "The entry omits CVE-2026-135680 entirely: with the CAS issuer enabled, a website holding a service ticket can obtain tickets for other CAS applications 'and log in to them as that user'; no workaround is given. It changes who is exposed (CAS is common in education and public-sector SSO). Add one clause to the Exposure line (and the cves[] record).",
  "scope"),
F("F8","needs-more-research",LE,"second factors registered during a login by users who already had one",
  "(low confidence) The Detection line misses the CVE-2026-156975 case the page describes, where the attacker guesses the token of a user registering a first mandatory factor. Say 'second factors registered during a login that the user did not start', or drop 'who already had one'."),
F("F3","claim-not-supported",NX,"The flaw can lead to unauthenticated code execution where Next.js runs on a Windows file system.",
  "The advisory limits it to 'applications using Pages and App router without Cache Component'; the summary drops that condition and so claims every Next.js app on Windows. Add 'with the Pages Router or the App Router without Cache Components'.",
  "scope","ac8b143354"),
F("F8","needs-more-research",NX,"and in web logs for path traversal sequences in request paths, backslashes included",
  "(low confidence) The CVE record says the request supplies 'encoded Windows path separators', so a log search for literal backslashes misses it. Say 'URL-encoded backslashes (%5C) in request paths'."),
F("F3","claim-not-supported",CPE,"(CWE-287)",
  "The sentence is now cited to Rapid7, whose page (read fresh and cached) carries no CWE id; no other cited cached page does either. Drop the CWE id or cite a page that states it.",
  "attribution","b73a8a8875"),
F("F3","claim-not-supported",CPE,"CVE-2026-62144 (Check Point CVSS 9.3; NCSC-NL CVSS v4 10.0)",
  "The sentence cites only sk185152, which gives severity 'HIGH' and no CVSS number. Cite the Check Point blog table for 9.3 and https://advisories.ncsc.nl/2026/ncsc-2026-0264.html for 10.0.",
  "cvss","d74200ca6b"),
F("F9","surface-contradiction",CPE,"the Management Server must be exposed directly to the internet with no Trusted-Clients (GUI-client IP allow-list) restriction",
  "Contradicts Rapid7 ('requires network access to the Management Server and ... a Trusted Clients configuration that does not restrict GUI clients') and the corrected summary ('who can reach'). The correction calls them consistent but leaves the body saying internet exposure is required, so an internal attacker with network reach is read out. Reword the body sentence to 'reachable by the attacker' and attribute the internet case to Check Point.",
  "scope"),
F("F3","claim-not-supported",CHE,"Edge, Brave, Opera and Vivaldi carry their own version numbers, so check each against its vendor's notes. / because their version numbers differ from Chrome's",
  "No cited page says other Chromium browsers have different version numbers: Help Net Security names none of them, and The Hacker News only says users are 'advised to apply the fixes as and when they become available'. Cite a vendor release note, or cut the version-number reason ('check each vendor's update for CVE-2026-87491').",
  "version","0e7d417a28, acaab65cdd"),
F("F13","analytical-link-as-fact",CHE,"that Google confirms is already being exploited via a crafted HTML page",
  "(pre-existing) Google confirms exploitation but, per The Hacker News, 'has not disclosed any additional specific information related to how it's being weaponized'; the crafted HTML page is NVD's description of the mechanism. Split the sentence: exploited (Google); triggerable by a crafted page (NVD/NCSC-NL).",
  "attribution","d25a4036f3"),
F("F11","editorial-advisory",CHE,"The version 153.0.8010.36 applies to Chrome only.",
  "The record summary states only one of the section's three statements (the seventh-zero-day-not-seventh-in-V8 correction and the per-vendor version check are missing). The body also has a stray space 'catalog)) .' introduced by this fire."),
F("F3","claim-not-supported",PHE,"a serializer the application switches before session_start()",
  "GHSA-658j says the mismatch also arises between applications, pools, virtual hosts or CLI processes with different fixed INI settings: 'A runtime configuration change is not required'. The new cves[].affected narrows exposure to applications that switch at runtime. Write 'where session data is written and read with different serializers'.",
  "scope","11d6382221"),
F("F3","claim-not-supported",PHE,"but only where Apache runs PHP in-process (mod_php) and a local `ErrorDocument 400` points to a PHP script",
  "GHSA-6mvj: ErrorDocument 400 is the demonstrated path only: 'The underlying lifecycle problem is broader than malformed uploads or status 400' (PHP-backed ErrorDocument 500, virtual() rejection, mod_cache retry). Replace 'only ... 400' with 'demonstrated with a PHP-backed ErrorDocument 400'.",
  "scope","e8dcd531d8"),
F("F3","claim-not-supported",PHE,"They fix 15 more flaws.",
  "Cited to GHSA-6mvj, which covers one flaw (CVE-2026-151113). The count matches the 17 December ChangeLog; cite https://www.php.net/ChangeLog-8.php.",
  "count","8e54f9c6bb"),
F("F11","editorial-advisory",PHE,"CVE-2026-151113",
  "The update's headline flaw is named in the text but not listed in cves[] although the record names cves (coverage_lookup: 'names it in its text without listing it'); add it. The record summary also omits the serializer change."),
F("F11","editorial-advisory",NE,"a build missing from the urgent action until now.",
  "The section and change line ('which the list of fixed builds left out') narrate the entry's own edit; state the fact ('Windows Server 2016 and 2019 need 4.7.4152.0'). The correction is real: the earlier action listed no 4.7.x build."),
F("F11","editorial-advisory",NE,"Omaha and Douglas County ... ransomware ... data was stolen",
  "The record summary omits the section's 4.7.4152.0 build, which is what the change line is about."),
F("F11","editorial-advisory",TRE,"The takeaway had asked for more.",
  "Narrates the edit; cut it, the preceding sentence already states what Trellix asks."),
F("F5","missing-citation",EVE,"Install the fixed Evolution 10 hotfix ... or, until then, apply the workaround in the CVE record: block /xpadmin/webauthn/api/",
  "The hotfix and workaround facts come from the CVE record, which is neither in sources[] nor cited anywhere in the entry, and EUVD, CCB and CERT-FR carry neither 'hotfix' nor 'xpadmin'. Add https://www.cve.org/CVERecord?id=CVE-2026-146670 as a corroborating source for the fix data and cite it.",
  "uncited","1054b9d2b3"),
F("F5","missing-citation",EVE,"an Evolution 10 hotfix for each patch level, named in the CVE record and in Evidian advisory q009697",
  "cves[].fixed rests on the CVE record, which the entry does not cite; add https://www.cve.org/CVERecord?id=CVE-2026-146670 to sources[].",
  "uncited","9eda2087f9"),
F("F9","surface-contradiction",EVE,"on-premise in the listed range",
  "Affected range '9.0.7.5 to 9.0.9.10' (EUVD, CCB) sits beside a fix named only as Evolution 10 (9.0.10.x) hotfixes, so an Evolution 10 operator may read the range as not affected. Say that the CVE record names hotfixes for Evolution 10 releases although the listed range stops at 9.0.9.10, and to apply them there too.",
  "version"),
]
with open(W+'verification.iter1.s4.findings.yaml','w') as f:
    for d in findings:
        items=list(d.items())
        f.write('- %s: %s\n'%(items[0][0],json.dumps(items[0][1],ensure_ascii=False)))
        for k,v in items[1:]:
            f.write('  %s: %s\n'%(k,json.dumps(v,ensure_ascii=False)))
print(len(findings),'findings')

notes={
 "model":"Sonnet 5.6 (`claude-sonnet-5-6`)",
 "coverage":"no missed angle found beyond the Temurin follow-up statements named in the F4 findings (whole-run checks belong to shard s1)",
 "retro":["The Temurin 25 December notice had no archived copy and the living API URL now serves release JSON, so settling it cost several searches; record the notice text (or an archive link) when a claim rests on a transient error page.",
          "The scope's passages matched the Adoptium pages by word overlap but never pointed to Adoptium's own statements; a fire that adds 'has not said' or 'has published no findings' should search for them at composition time."],
 "telemetry":"webfetch_calls=1 websearch_calls=2 bridge_fetches=55 urls_checked=50",
}
with open(W+'verification.iter1.s4.notes.yaml','w') as f:
    for k,v in notes.items():
        if isinstance(v,list):
            f.write(k+':\n'+''.join('  - %s\n'%json.dumps(x) for x in v))
        else:
            f.write('%s: %s\n'%(k,json.dumps(v)))
