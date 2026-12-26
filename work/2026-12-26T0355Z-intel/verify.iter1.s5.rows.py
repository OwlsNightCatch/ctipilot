import json
G55="https://github.com/goauthentik/authentik/security/advisories/GHSA-55mc-jpww-xm3p"
G6V="https://github.com/goauthentik/authentik/security/advisories/GHSA-6v2c-352p-ghmw"
E330="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330"
E329="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167329"
RT="https://www.redteam-pentesting.de/advisories/rt-sa-2026-002"
E270="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167270"
DS="https://www.docusnap.com/de/on-premises/docs/release-notes/2026-10-27/"
WEF="https://www.weforum.org/meetings/world-economic-forum-annual-meeting-2027/"
rows=[
("3400c1aec7","ok",E330,"CVSS 4.0 base score 9.3, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N."),
("9f8ee0f28c","ok",G55,"Resources behind the integration can be read and modified. Access is anonymous; no user is impersonated."),
("3674b0f90f","F3",G6V,"Anyone who can get such a source to issue a JWT with a username of their choice can act as any existing user wherever that provider's tokens are accepted."),
("9dd402e311","ok",G6V,"authentik 2026.5.9 and 2026.8.7 fix this issue."),
("54cc060c21","ok",G6V,"We recommend making sure that users of the identity providers configured as federated OIDC sources cannot set their own username or nickname until upgrading."),
("384f871d57","ok",E330,"Affected products: goauthentik authentik 2026.8.0 <2026.8.7; goauthentik authentik <2026.5.9."),
("d80b4c8e81","ok",E329,"CVSS 4.0 base score 9.4, vector CVSS:4.0/AV:N/AC:H/AT:P/PR:N/UI:N/VC:H/VI:H/VA:N/SC:H/SI:H/SA:N."),
("3bcc31484f","F12",E329,"Assigner: VulnCheck. Published Dec 26, 2026, 2:04:44 AM, updated Dec 26, 2026, 2:04:44 AM."),
("4dd655c6f3","ok",G55,"In nginx forward-auth mode, the outpost exempts its own internal endpoints from authentication. The gateway and the outpost resolve the request path differently"),
("f9d1ab0dde","ok",E330,"Assigner: VulnCheck. Published Dec 26, 2026, 2:04:45 AM, updated Dec 26, 2026, 2:04:45 AM."),
("325cf4013e","F3",G6V,"can act as any existing user wherever that provider's tokens are accepted. Doing so also turns that user's account into a service account."),
("9b09b12dca","ok",E329,"contains an authentication bypass vulnerability in OAuth2 federated JWT handling that matches users only by username."),
("edcc04c06d","F3",E330,"authentik before 2026.5.9 and 2026.8.0 before 2026.8.7 contains an authentication bypass vulnerability"),
("37dcb542d3","ok",G6V,"Only deployments where an OAuth2 provider accepts JWTs from federated OIDC sources are affected."),
("2f9b3b1c39","ok",E330,"Unauthenticated attackers can send crafted paths beginning with /outpost.goauthentik.io containing encoded traversal sequences"),
("62f9f698a3","ok",G55,"GHSA-55mc-jpww-xm3p Nov 25, 2026"),
("69ab0f6bb6","ok",G6V,"Doing so also turns that user's account into a service account."),
("e3dc97e216","ok",E270,"CVSS 3.1 base score 9.6, vector CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:N."),
("f88993ab69","ok",RT,"The whole attack chain was implemented in a Python script, which obtains the discovery ID using the computed credentials, and then uploads the snapshot"),
("76612b30ef","ok",RT,"Fixed Versions: 14.0.2895.26300, 15.0.517.26300"),
("f95107ca0b","ok",RT,"unauthenticated attackers with network access to the Docusnap HTTPS API can send malicious snapshots to run arbitrary system commands."),
("fa634458cf","ok",E270,"Affected products: Docusnap Docusnap <14.0.2895.26300; Docusnap Docusnap 15 <15.0.528.26302."),
("87ff29a23c","ok",RT,"Restrict access to port 9001 via the firewall, permitting only authorized users and servers."),
("54222bdc2f","F3",RT,"Affected Versions: \\<14.0.2895.26300, \\<15.0.517.26300"),
("c1432611fd","ok",RT,"2026-12-08 Advisory released"),
("8b528d7d63","ok",RT,"Consequently, unauthenticated attackers with network access to the Docusnap HTTPS API can send malicious snapshots to run arbitrary system commands."),
("a05baaa0cb","ok",E270,"Consequently, unauthenticated attackers with network access to the Docusnap HTTPS API could send malicious snapshots to run arbitrary system commands."),
("00b6d17a79","ok",DS,"Betroffen sind alle Versionen von Docusnap 15 vor 15.0.528.26302, einschließlich SP1."),
("51adf91dd6","F3",RT,"Affected Versions: \\<14.0.2895.26300, \\<15.0.517.26300"),
("8245480f35","ok",RT,"With `TypeNameHandling.Objects`, .NET types can be included in the serialized JSON."),
("ec0063d630","ok",RT,"Usually, only [Discover-Clients](https://docs.docusnap.com/de/user-manual/discovery-service/) are authorized to access this endpoint."),
("bd4ff866d5","ok",RT,"Because attackers only need network access to port 9001 of the Docusnap server, this finding is rated as a high risk."),
("9420787a63","ok",WEF,"# World Economic Forum Annual Meeting 2027"),
("f3604a1c61","ok",WEF,"The World Economic Forum Annual Meeting returns to Davos-Klosters, Switzerland, from 18 to 22 January 2027."),
("b2cf98545e","ok",WEF,"leaders from over 100 governments, 1,000 leading global companies, major international organizations, civil society, academia and media will come together"),
("48937bfdd4","ok",WEF,"to support ambitious thinking and decisive action on the priorities that will shape our future."),
("4167ac9dab","ok",WEF,"Registration is required by 5 January 2027."),
("8123ac2521","ok",WEF,"returns to Davos-Klosters, Switzerland, from 18 to 22 January 2027. Explore the meeting theme and latest news."),
]
with open("verification.iter1.s5.claims.yaml","w",encoding="utf-8") as f:
    f.write("claims:\n")
    for c,v,u,p in rows:
        assert len(p)<=200,(c,len(p))
        f.write("- "+json.dumps({"claim_id":c,"verdict":v,"source_url":u,"passage":p},ensure_ascii=False)+"\n")
print(len(rows))
# literal check of passages against cached bodies
import glob,os,re
bodies={G55:"76a3e0163f07c974",G6V:"d9b399467a3d76fa",E330:"d2cc7f340de3ae0c",E329:"d20d81622e224105",RT:"8564a30ae7f5df6a",E270:"a488e8e413a2c384",DS:"e110ea4ced6c79a7",WEF:"3b18b84edc6cacd8"}
def norm(s): return re.sub(r"\s+"," ",s)
for c,v,u,p in rows:
    txt=""
    for fn in glob.glob("quote-bodies/"+bodies[u]+"*"):
        txt+=" "+open(fn,encoding="utf-8",errors="replace").read()
    if norm(p) not in norm(txt): print("NOT LITERAL",c,u,p)
