import yaml
MS="https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems"
ES="https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments"
ST="https://status.foxit.com/history/inci_EjaXR3OZucx42A"
WS="https://webmin.com/security/"
VC="https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection"
CM="https://github.com/webmin/webmin/commit/c65f8296"
PL="https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md"
S045="https://cert-portal.siemens.com/productcert/html/ssa-045512.html"
HCL="https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0136181"
KEV="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
HVC="https://www.vulncheck.com/advisories/halopsa-2.250.115-and-beta-2.264.9-unauthenticated-authentication-bypass-via-slack-import-in-api-tickets"
rows=[
("e562ba7083","ok",ST,"Foxit identified unauthorized access to certain customer integration settings and credentials in Foxit Admin Console, including SAML SSO credentials and some Microsoft Entra ID client secrets"),
("9828139e94","ok",MS,"The Foxit Admin Console hotfix does not revoke existing credentials. Customers of Foxit Admin Console should take the following steps."),
("3e4222895a","ok",MS,"attackers exploited a cross-tenant authorization vulnerability to access certain customer integration settings and credentials. Foxit also observed unauthorized sign-ins"),
("9560a60fab","ok",MS,"Delete any replacement or older Foxit secrets too. Do not create a new secret or resume synchronization until Foxit confirms it is safe."),
("fcd8586591","ok",MS,"If it holds an Azure role, mail permissions or any write permission, treat this as a priority investigation."),
("464251d431","ok",ES,"If an affected application or account accessed Key Vault or Storage, rotate the secrets and keys it could read and review their later use"),
("053d1c3006","ok",MS,"On December 29 at 14:52 PT, Foxit detected unusual activity in Foxit Admin Console that was determined to be a result of threat actors."),
("512361e7e8","ok",MS,"At 16:00 PT on December 30, Foxit released an emergency hotfix fixing the vulnerability."),
("586ca3e99c","ok",ES,"Microsoft Graph logs were available for only some of the affected organizations. In those, eSentire identified no Graph requests by the applications after these sign-ins"),
("0b2afd37e4","ok",ST,"Revoke all Foxit directory synchronization client secrets, including older and replacement secrets, even if you have seen no suspicious activity."),
("588939c1fc","ok",ES,"Application names vary, but usually contain \"Foxit\", such as \"Foxit PDF Editor\", \"Foxit SSO\" or \"Foxit Admin Console\"."),
("9eefb92518","ok",ES,"Check Entra audit logs for changes including new secrets, certificates, owners, or roles and remove any that are not authorized"),
("f3ce83d802","ok",MS,"activity in the Entra audit log and Microsoft Graph activity logs, and in the Azure Activity Log if it holds an Azure role. Look for data access, new credentials or permission changes."),
("8cfa4b9926","ok",ES,"between 07:18 and 07:35 UTC, a single IP address belonging to the Windscribe VPN service attempted sign-ins to Foxit-related applications"),
("7361454f76","ok",MS,"If you suspect a credential was exposed, revoke it in the connected service, pause the integration, and contact Foxit Support before reconnecting."),
("d9feaa3c8b","ok",ES,"Deleting a secret stops new tokens from being issued with it; tokens already issued keep working until they expire (approximately one hour)"),
("d609165e97","ok",MS,"credentials associated with SAML single sign-on (SSO), and some Microsoft Entra ID client secrets used for directory synchronization."),
("b3faeef422","ok",ST,"Foxit also observed unauthorized sign-ins to Microsoft Entra ID applications."),
("3513d98fcb","ok",ES,"Roughly eight minutes later, in each of those environments, it also issued tokens for Azure Resource Manager, Key Vault, Storage, Cognitive Services, Machine Learning, and Exchange Online"),
("4acc586ecf","ok",ES,"Review user and service principal sign-ins to the application, including sign-ins from the indicators below"),
("c959c061f9","ok",MS,"the unauthorized activity was linked to a separate reconnaissance incident on November 24th."),
("b0b3cad6c6","ok",MS,"Deleting the directory synchronization secret does not, by itself, disable SAML sign-in."),
("55f3df2ab4","F3",MS,"attackers exploited a cross-tenant authorization vulnerability to access certain customer integration settings and credentials."),
("640c996c0f","ok",MS,"If you manage multiple customers, review the Admin Console integrations for all of them, even if you have not received an alert."),
("bab5fc93b9","ok",VC,"This advisory is in the VulnCheck KEV database"),
("a563592ba8","ok",CM,"This could happen only when PAM conversation logins and PAM-only users were both enabled."),
("f99dea4fb2","ok",PL,"Limit access to the Webmin port (10000 by default) to a VPN or trusted addresses."),
("edb4238f41","ok",VC,"Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation login that allows unauthenticated attackers to forge successful logins"),
("ea91a3d012","ok",WS,"Any Usermin user with access to the File Manager module can run commands as root using their own GnuPG configuration."),
("4cfc8ec291","ok",WS,"Webmin prior to 2.691 and Usermin prior to 2.591"),
("04d64a50d7","ok",WS,"A malicious HTML email opened in the Read User Mail module can trigger actions with the permissions of the logged-in user, which means running commands as root for a Webmin administrator."),
("3c51ee2190","ok",S045,"Gridscale X DSA All versions >= V5.3 < V5.4 affected by CVE-2026-111497"),
("47ef3be511","ok",HCL,"In HCL BigFix Server Automation, site version 104"),
("0fc4c326c3","ok",HCL,"HCL BigFix Server Automation version 9.5.77 and below"),
("b267bf70c1","ok",HCL,"Workarounds and Mitigations None"),
("b5bba054c1","ok",HVC,"HaloPSA prior to 2.250.115, and beta builds prior to 2.264.9, contains an authentication bypass vulnerability in the /api/Tickets endpoint"),
("c0fca340f7","ok",KEV,"\"dateAdded\": \"2026-12-31\" on the row \"cveID\": \"CVE-2026-160777\""),
]
assert all(len(r[3])<=200 for r in rows), [r[0] for r in rows if len(r[3])>200]
yaml.safe_dump({"claims":[{"claim_id":a,"verdict":b,"source_url":c,"passage":d} for a,b,c,d in rows]},open("verification.iter2.s2.claims.yaml","w"),sort_keys=False,allow_unicode=True,width=1000)

W="2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root"
F="2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets"
B="2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo"
findings=[
{"code":"F9","category":"surface-contradiction","class":"scope","entry":W,
 "url_or_quote":"With full PAM conversations (off by default) and PAM-only users enabled (summary; same condition in the analysis, the Exposure line and cves[CVE-2026-156569].affected)",
 "summary":"The cited security page (https://webmin.com/security/, 2.690 list, credited to Prismiq Security) gives a wider precondition for this bypass: 'If the option to use full PAM conversations is active (which it is not by default), and Webmin also allows sudo logins or logins by Unix users without a Webmin account, an attacker can get a root session without a valid login.' The entry carries only the fix commit's 'PAM conversation logins and PAM-only users', so a server with sudo login and full PAM conversations reads as unexposed and skips the log check ('if the vulnerable settings were on'). Fix: state both in the summary, analysis, Exposure line and affected field ('PAM-only users, or, per Webmin's security page, sudo logins'), naming that the commit mentions only PAM-only users. Not raised by iteration 1."},
{"code":"F8","category":"needs-more-research","class":"actions","entry":F,
 "url_or_quote":"actions[0]: 'delete every client secret of the Foxit directory synchronisation applications' (summary: 'Delete every Foxit sync secret')",
 "summary":"The cited eSentire advisory asks for more than the directory-sync secret: 'Delete the client secret for any Foxit application registration in Microsoft Entra ID', having seen secrets used for applications named 'such as \"Foxit PDF Editor\", \"Foxit SSO\" or \"Foxit Admin Console\"', and says deleting 'may also stop Foxit user and license synchronization'. Foxit's release names only directory synchronisation. A customer whose Foxit application registration serves something else keeps a live secret. Fix: in actions[0], 'delete every client secret of any Foxit application registration (eSentire; Foxit names the directory synchronisation ones)', and align the summary's 'every Foxit sync secret'."},
{"code":"F3","category":"claim-not-supported","class":"scope","entry":F,"claim_id":"55f3df2ab4",
 "url_or_quote":"registry incident:foxit-entra-app-secret-abuse-2026-12: 'to access customer integration credentials, some Entra ID client secrets among them'",
 "summary":"(low confidence) Foxit writes 'to access certain customer integration settings and credentials'. The registry summary drops 'certain', the same bound the entry body restored after iteration 1. Fix: 'to access certain customer integration credentials'."},
{"code":"F11","category":"editorial-advisory","class":"scope","entry":B,
 "url_or_quote":"Update HCL BigFix to site version 104",
 "summary":"KB0136181 scopes the fix to the Server Automation component: 'In HCL BigFix Server Automation, site version 104'. The takeaway names the whole BigFix family. Fix: 'Update HCL BigFix Server Automation to site version 104'."},
{"code":"F11","category":"editorial-advisory","entry":F,
 "url_or_quote":"Issued tokens keep working for about an hour",
 "summary":"The sentence lost its antecedent: it follows 'review every customer you manage', while eSentire ties it to deletion ('Deleting a secret stops new tokens from being issued with it; tokens already issued keep working until they expire'). Fix: 'Tokens issued before you delete a secret keep working for about an hour'."},
]
yaml.safe_dump(findings,open("verification.iter2.s2.findings.yaml","w"),sort_keys=False,allow_unicode=True,width=1000)

notes={
"model":"Sonnet 5.6 (`claude-sonnet-5-6`)",
"deltas":[
"6 (F3 Webmin restricted users): confirmed fixed, 'restricted users holding certain rights' matches the 2.691 list.",
"8 (F8 Webmin Usermin path): confirmed fixed, the GnuPG File Manager path is in the section's second sentence.",
"12 (F11 Webmin AI-agent text): declined, accepted; the page still addresses agents and was read as data.",
"13 (F11 Webmin page date): declined, accepted; the BSI citation of 2026-12-30 dates the 2.691 list.",
"16 (F4 Foxit Graph claim): confirmed removed.",
"17 (F3 Foxit 'after those sign-ins'): confirmed fixed.",
"18 (F3 Foxit Graph and Azure logs): confirmed fixed, Foxit release carries the bullet with the Azure role condition.",
"19 (F3 Foxit 'certain'): confirmed fixed in the body; the registry summary still omits it (#3).",
"20 (F8 Foxit Triage sign): confirmed fixed, eSentire carries the VPN exit and 07:18 to 07:35 UTC window; no IP or user agent copied.",
"21 (F8 Foxit other integrations): confirmed fixed, takeaway matches the release.",
"24 (F8 Brotli HCL BigFix): confirmed fixed in Exposure and takeaway; the compressed Exposure wording loses nothing it enumerated (see #4 on the product name).",
],
"coverage":"whole-run coverage checks belong to shard s1",
"retro":[
"The eSentire and Foxit pages are short, so full reads beat grepping; the Brotli cves[] row remains the costly claim (a dozen vendor pages for one class-sweep row).",
"A class-sweep that re-reads an unchanged multi-vendor cves[] record could be limited to the parts this fire changed.",
],
"telemetry":"webfetch_calls=0 websearch_calls=0 bridge_fetches=6 urls_checked=31",
}
yaml.safe_dump(notes,open("verification.iter2.s2.notes.yaml","w"),sort_keys=False,allow_unicode=True,width=1000)
