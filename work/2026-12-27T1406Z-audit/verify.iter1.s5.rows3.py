import importlib.util
sp=importlib.util.spec_from_file_location("a","/home/user/ctipilot/work/2026-12-27T1406Z-audit/verify.iter1.s5.add.py"); a=importlib.util.module_from_spec(sp); sp.loader.exec_module(a)
VC="https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection"
RM="https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md"
CL="https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/"
SEC="https://webmin.com/security/"
a.add([
("f942fcead9","ok",VC,"Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation login that allows unauthenticated attackers to forge successful logins"),
("238a50e823","ok",RM,"THE FULL PROOF OF CONCEPT WILL BE RELEASED IN THIS REPOSITORY AS SOON AS A PATCHED WEBMIN RELEASE IS PUBLISHED."),
("79b0207662","F4",RM,"This vulnerability was discovered by Prismiq Security, not by Planck Defense and Aerospace."),
("01575d2c6c","ok",RM,"1. Turn off \"Support full PAM conversations?\" in Webmin Configuration, under Authentication."),
("bc854e0165","ok",VC,"CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"),
("0b85094d47","ok",CL,"Fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled"),
("937ffc3937","ok",RM,"Planck has built a working proof of concept but is not releasing it while no fixed Webmin release exists"),
("733691bed6","F3",CL,"Release notes list fixes only; nothing on the page about a proof of concept or keeping Webmin off untrusted networks"),
("28f7542473","ok",CL,"- Fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled - Fix the LDAP Client saving the LDAP root password"),
("94172ff2c2","ok",RM,"We are not releasing the exploit publicly while there is no fixed Webmin release to upgrade to."),
("1e3bc6c6c2","ok",SEC,"Webmin users who open a malicious link or web page while logged in can have attacker-controlled commands run as root. Usermin is also affected."),
("8915c21487","ok",CL,"Release note bullet reads 'Fix failed PAM logins being accepted as another user' with no CVE id anywhere on the release page"),
("6f72dd70b8","F4",RM,"Found by | Prismiq Security ... This vulnerability was discovered by Prismiq Security, not by Planck Defense and Aerospace."),
])
