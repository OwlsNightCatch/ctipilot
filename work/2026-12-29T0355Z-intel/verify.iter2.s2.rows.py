import json, re, html
NOTICE="https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/"
THN="https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html"
CTX="https://support.citrix.com/external/article/CTX697472"
KEV="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
HIT="https://security.hitachivantara.com/api/v1/security-advisories/29294"
R=[
("de11b46079","ok",CTX,"Exploits of [CVE-2026-90436](https://nvd.nist.gov/vuln/detail/cve-2026-90436) on unmitigated Citrix Endpoint Management - XenMobile Server instances have been observed."),
("52b77f05af","ok",THN,"copied customer data last Thursday, Citrix said on Monday."),
("38885184cf","ok",THN,"One caution for Apple fleets: renew the APNs certificate with the same organization name and Apple ID"),
("968e5ad799","ok",THN,"The theft affected some customers, but the advice is for all of them: rotate every credential configured through the service"),
("2e059e59b9","ok",THN,"| XenMobile Server 10.15 | Versions before 10.15 Rolling Patch 15 | 10.15 Rolling Patch 15 Hotfix, or a later 10.15 release |"),
("daa32b0c03","ok",NOTICE,"Rotate the API keys and access tokens configured in CEM, including Apple VPP and DEP tokens."),
("9a54a3e26e","ok",NOTICE,"Review the devices enrolled through CEM and the accounts provisioned through it for activity you do not recognize since 24 December 2026."),
("d6cea88f3e","ok",CTX,"- Citrix Endpoint Management - XenMobile Server 10.15 Rolling Patch 15 Hotfix and later releases of 10.15"),
("fd42128b88","ok",CTX,"Deserialisation of an inbound SOAP fault in Apache Axis allows unauthenticated remote class instantiation"),
("e55687c283","ok",NOTICE,"On 24 December 2026, an attacker gained unauthorized access to the production environment of the Citrix Endpoint Management (CEM) cloud service and copied customer data."),
("4fac1bc1e7","ok",NOTICE,"From that server, the attacker reached other parts of the CEM cloud production environment, including service credentials, customer databases and backup data."),
("7efe90042b","ok",THN,"The bug makes Axis load a class named in an incoming request before a service's authentication checks run"),
("70528a1d00","ok",CTX,"on unmitigated Citrix Endpoint Management - XenMobile Server instances have been observed."),
("f653fdbc41","ok",KEV,"\"dateAdded\": \"2026-11-18\","),
("a29d5f39ff","ok",NOTICE,"rotated Citrix-managed secrets and notified affected customers directly."),
("1ead88cdd7","ok",THN,"The company has not said how many organizations are affected"),
("fff958a80a","ok",CTX,"- Citrix Endpoint Management - XenMobile Server BEFORE 10.15 Rolling Patch 15"),
("62901c6d27","ok",NOTICE,"If you run XenMobile Server on your own infrastructure, this data incident did not involve your deployment."),
("c18f50d199","ok",THN,"list no security fixes, so administrators already on Rolling Patch 15 or Rolling Patch 10 builds should confirm that their installations include the fix."),
("af1aa71da0","ok",THN,"Review devices enrolled through the service, and accounts set up through it, for unrecognized activity since December 24, 2026."),
("08b16ad7fd","ok",CTX,"Cloud Software Group strongly urges affected customers of Citrix Endpoint Management XenMobile Server to install the relevant updated versions as soon as possible."),
("2a93d18dcb","ok",KEV,"via a crafted SOAP fault message that causes Axis to load and instantiate an attacker-specified class"),
("aff238d1da","ok",CTX,"NetScaler has released a new version of its integrated Web App Firewall signatures to help customers mitigate CVE-2026-90436"),
("f49656cf8e","ok",THN,"because a renewal under a different Apple ID means re-enrolling user devices"),
("caf67ae47e","ok",THN,"Depending on the customer, the data can include user names, email addresses, and mobile numbers; device details, including location history; directory and gateway settings"),
("b96ac31b9f","ok",THN,"The company is treating \"every credential and key stored in the service for an affected customer\" as exposed, encrypted values included."),
("00727b1aa2","ok",THN,"The data theft itself did not involve these customer-run servers, according to the incident notice."),
("1e09fcc040","ok",KEV,"could allow an unauthenticated remote attacker to execute arbitrary code via a crafted SOAP fault message"),
("eaf992a512","ok",CTX,"Exploits of [CVE-2026-90436](https://nvd.nist.gov/vuln/detail/cve-2026-90436) on unmitigated Citrix Endpoint Management - XenMobile Server"),
("3f6ba9ab86","ok",NOTICE,"and copied customer data. We have revoked the attacker’s access"),
("69547ed94d","ok",HIT,"could allow an unauthenticated remote attacker with network access to an affected HCP system to execute arbitrary code on the underlying node."),
("07bf94b291","ok",HIT,"Until a fixed version can be applied, disable the HCP metadata query API (MQE Search) using one of the following options."),
("856d64cf8d","ok",HIT,"A successful exploit could allow an attacker to run operating system commands, gather system and network information, and maintain persistent access to the affected node."),
("0ed6e4ac6b","F3",HIT,"unexpected JSP files in the gateway web root, along with the Java and class files generated from them."),
("55cc73adb1","ok",HIT,"CVE-2026-160357: Affected (versions <=10.1.1.14)"),
("6319ff18ef","ok",HIT,"which may allow an unauthorized party to place and execute malicious files on the affected system without presenting valid credentials."),
("f8f8a57122","ok",HIT,"If your environment cannot disable the metadata query API, contact GSC before applying any changes."),
("faf29b4ded","ok",HIT,"Systems that have the metadata query API (MQE Search) enabled and are reachable over the network should be considered at risk"),
("e112a71728","ok",HIT,"Review the HCP gateway access logs for suspicious requests to the query endpoint (/query), Apache Solr administrative activity"),
("d92b711dd1","ok",HIT,"The vulnerability results from the combined exploitation of an authentication bypass and the Apache Solr CoreAdmin functionality"),
("fc0048b6b3","ok",HIT,"Disabling the metadata query API affects applications that rely on the HCP Search API."),
("43267ece69","ok",HIT,"They do not remove files an attacker may already have placed on the system, and those files can still run."),
]
def load(p): return open(p,encoding='utf-8',errors='replace').read()
h=load('quote-bodies/d62116f3ff1437dd.extract.txt'); i=h.find('{'); a=json.loads(h[i:])['advisory']
def allstr(o):
    if isinstance(o,str): yield o
    elif isinstance(o,dict):
        for v in o.values(): yield from allstr(v)
    elif isinstance(o,list):
        for v in o: yield from allstr(v)
pages={NOTICE:load('verify.iter2.s2.citrix-notice.txt'),THN:load('quote-bodies/94b0dd7a8d64aabe.extract.txt'),
CTX:load('quote-bodies/f521461550f93da8.extract.txt'),KEV:load('quote-bodies/33ec5703b8636869.extract.txt'),HIT:"\n".join(allstr(a))}
bad=0
for c,v,u,p in R:
    if p not in pages[u]: print("NOT VERBATIM",c,p); bad+=1
    if len(p)>200: print("LONG",c,len(p)); bad+=1
print(len(R),len(set(r[0] for r in R)),"bad",bad)
with open('verification.iter2.s2.claims.yaml','w') as f:
    f.write("claims:\n")
    for c,v,u,p in R:
        f.write("  - {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n"%(json.dumps(c),v,json.dumps(u),json.dumps(p,ensure_ascii=False)))
