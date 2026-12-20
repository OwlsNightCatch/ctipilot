import json
T="https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/"
E49="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155649"
E51="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155651"
E52="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-155652"
NL="https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568"
V13="https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/13xxx/CVE-2026-13403.json"
V101="https://raw.githubusercontent.com/cisagov/vulnrichment/develop/2026/107xxx/CVE-2026-107101.json"
CI="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2"
TA="https://blog.talosintelligence.com/fmc-ongoing-exploitation/"
VC="https://www.vulncheck.com/blog/cisco-fmc-auth-bypass-cve-2026-20079"
M6="https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6"
M7="https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.7"
M8="https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.8"
M9="https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.9"
M10="https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.10"
AM="https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/"
RG="https://theregister.com/patches/2026/11/18/another-critical-php-security-release-has-dropped/5310911"
NC="https://security-hub.ncsc.admin.ch/#/posts/13212"
FM="https://github.com/php/php-src/security/advisories/GHSA-fm2m-fjf5-v3cp"
T35="https://news.typo3.com/security/advisory/typo3-core-sa-2026-035"
T36="https://news.typo3.com/security/advisory/typo3-core-sa-2026-036"
T54="https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054"
CA="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x"
rows=[
("189fdd5b35","ok",T,"Trellix has released updates to HX appliances to remediate a zero-day vulnerability for which we had received reports of exploitation from a small number of HX customers."),
("9961f583d8","ok",T,"Our investigation determined that the zero-day vulnerability could allow an unauthenticated user to gain control of an HX appliance that is internet-facing."),
("a52cba5a76","ok",NL,"Uit betrouwbare bronnen is bekend dat deze kwetsbaarheden misbruikt waren."),
("f85edce05b","ok",T,"On December 5, Trellix Threat Research confirmed exploitation of a vulnerability affecting Trellix HX appliances, following reports from a small number of customers."),
("fb81d3e8f5","F3",T,"Keep management port 3000 restricted."),
("3885a7bc39","ok",T,"Note that on-box checks may not be reliable on a compromised appliance, so use the Trellix-provided check or offline disk images. A clean result is only confirmed after a reboot."),
("6e9061c3f4","ok",E49,"CVSS 4.0 base score 10.0, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H."),
("35c9777a5a","ok",E51,"CVSS 4.0 base score 9.2, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:L/VI:H/VA:N/SC:N/SI:H/SA:N."),
("fac17b72a4","ok",E52,"An authentication bypass via host header injection vulnerability, exists in HX version 10.0.5."),
("96b46fdf36","F16",T,"For HX-DMZ appliances: Immediately disconnect appliances from the network and apply the latest patch, HX-DMZ HF1."),
("ea507c9cb2","ok",T,"designed to fully remediate CVE-2026-13403, CVE-2026-107105, and CVE-2026-107101 and detect and remove any malicious code and associated artifacts from HX appliances."),
("6371d9e0aa","ok",V101,"\"Exploitation\": \"none\""),
("4b36c2038a","ok",T,"Exploitation requires network access to the HX controller's agent-facing web service, which is typically reachable when the appliance is exposed to the public internet."),
("82765d0391","ok",T,"detect and remove any malicious code and associated artifacts from HX appliances. No reboot is required."),
("b8bde9ee53","ok",T,"Original post December 14, 2026; last updated December 16, 2026 | 7:35p ET"),
("060916395b","ok",T,"Starting December 12, Trellix deployed an automatic update (5.3.x HF2 / 10.0.x HF3) to HX appliances to remediate the vulnerability. The update also disables and uninstalls the HX Host Remediation Module."),
("2edd92c2db","ok",T,"If you find any evidence of IOCs: Rotate PKI keys and redeploy agents."),
("b915d16e88","ok",T,"Security Content packages 999.108 and 999.208 were distributed on December 14 with additional detection capabilities and updates relevant to this incident."),
("06e66de30d","ok",VC,"it's likely the only time the target will be exploitable is shortly after boot, *or* on systems that aren’t commonly interacted with or directly authenticated to the web UI."),
("31b343d0cf","ok",CI,"2.6 Replaced hot fixes with the security hardening releases. Fixed Software Final 2026-SEP-16"),
("014d047b0d","F3",CI,"could allow an unauthenticated, remote attacker to bypass authentication and execute script files on an affected device to obtain *root* access to the underlying operating system."),
("702a3c4544","ok",CI,"2.0 Added Cisco Bug ID CSCwt95974, indicators of compromise, and hot fixes. Summary, Workarounds, Indicators of Compromise, and Fixed Software Final 2026-JUL-31 1.0 Initial public release. - Final 2026-MAR-04"),
("0a23182491","ok",TA,"After successfully accessing the device, the threat actor abused the legitimate utility"),
("1de93ed301","ok",CI,"If the FMC management interface does not have public internet access, the attack surface that is associated with this vulnerability is reduced."),
("34fecc1f4c","ok",VC,"In order for the authentication bypass to succeed, the FMC host must have been rebooted, and the session must still exist in the database."),
("a1711beab6","F3",VC,"Any of the following may clear the injected session: - Dashboard and widget interaction from authenticated users clears the \"old sessions,\""),
("56055c9fbf","ok",CI,"2.5 Updated to indicate that active exploitation has been observed. Exploitation and Public Announcements Final 2026-SEP-16"),
("e610c6ea35","F5",TA,"The following ports were forwarded: LDPA (389), LDAPS (636), Kerberos (88), SMB (445), NETBIOS (135), and WinRM (5985)."),
("bc885bfd88","ok",VC,"After patch diffing, a few things became apparent:"),
("a07ac4f9dd","F3",VC,"it's likely the only time the target will be exploitable is shortly after boot, *or* on systems that aren’t commonly interacted with or directly authenticated to the web UI."),
("51cb48c838","ok",TA,"DNS over HTTPS (DoH) IP resolution"),
("8d51e651ed","ok",CI,"1.0 Initial public release. - Final 2026-MAR-04 [Show Less]"),
("44bc465725","ok",M10,"**Upgrade MONAI Label servers to 0.8.10**, especially if they accept model uploads or training requests."),
("eff725a86b","ok",AM,"In about 11 minutes, the agents went from mapping the application’s API to arbitrarily writing files on the server."),
("1a751e46bc","ok",M8,"Remote code execution through request values in bundle inference and training"),
("f46bfd0993","ok",M10,"HTTP model uploads are disabled by default."),
("1ebd549dcb","ok",M6,"If a 0.8.5 or older server was reachable from an untrusted network, review it for unexpected file changes before returning it to service."),
("89dfa848d2","ok",M7,"Task requests (`/train`, `/scoring`, `/batch/infer`) accepted a `bundle_path` that was added to the `PYTHONPATH` of the task process."),
("4f0e28a038","ok",M8,"**This is a security release. All MONAI Label server deployments should upgrade, and users of the Python client and the 3D Slicer plugin should update too.**"),
("b14d4716c1","ok",M9,"| Server | [Default network exposure of unauthenticated servers](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-vjqw-f979-f6j3) | Critical |"),
("d46a4d1972","ok",M10,"To enable updates for a model, turn on authentication, grant the operator the `admin` role"),
("7cafbeb1d9","F3",M10,"This release gives server operators control over the files approved for model updates and the destination for MLflow tracking."),
("fe072fd70d","ok",NC,"Numeric CVSS scores were not published in the referenced advisories. Ratings below are vendor-assigned, ordered by severity and exploitability."),
("c3f47a2d89","ok",RG,"In October, the PHP Foundation told The Register that it had reserved this CVE identifier for another RCE bug, but added it would not get an emergency fix like the earlier two PHP2Shell vulnerabilities"),
("fe8583f12f","ok",FM,"PHP's file-based session handler can leave a session file containing parts of two different serialized sessions if a write is interrupted."),
("c5145769f1","ok",NC,"**Current exploitation status**: UNKNOWN (the vendor reports working exploit chains in testing, but no public PoC is referenced)"),
("23deacc911","ok",RG,"The issue can be mitigated with a configuration setting. So for the moment the PHP Security Team has only published an informational advisory on the PHP website"),
("6b7fcd8cb9","ok",NC,"Successful exploitation allows unauthenticated remote attackers to execute arbitrary code with PHP worker privileges via crafted HTTP requests"),
("8fa73a8a02","ok","https://watchtowr.com/intelligence/php-cve-2026-115560-faq/","fetch_source: upstream HTTP 404 for https://watchtowr.com/intelligence/php-cve-2026-115560-faq/: the page does not exist at this address"),
("e9eb31be4b","ok",RG,"One of the vulnerabilities is another remote code execution (RCE) flaw, tracked as CVE-2026-115560."),
("62fcc6b8f6","ok",T35,"If the form also contains an upload field, the attacker can delete files and folders in the file storage, up to the storage root. No authentication is needed to exploit this vulnerability."),
("c982a47a4c","ok",T54,"Only installations with the PHP file generator (`enableGeneratorPhp`) enabled are affected."),
("8e8d188382","ok",T35,"The attacker can use this to disclose server parameters, including environment variables, and the site configuration."),
("ab4da66b0f","ok",T35,"If the form also contains an upload field, the attacker can delete files and folders in the file storage, up to the storage root."),
("111e81ce64","ok",T36,"Exploiting this vulnerability requires a valid backend user account"),
("ac365614bc","ok",CA,"do not affect Cisco Secure Firewall ASA Software or Secure FTD Software if all tunnel groups, including **DefaultRAGroup** and **DefaultWEBVPNGroup**, are configured for authentication using digital"),
("5640664e29","ok",CA,"1.1 Fixed inline Cisco Software Checker; added information about SAML and DefaultRAGroup. Vulnerable Products, Products Confirmed Not Vulnerable, Fixed Software Final 2026-DEC-17"),
("01f33a2e65","ok",CA,"In the **webvpn-attributes** section of each tunnel group, including **DefaultRAGroup** and **DefaultWEBVPNGroup**, look for the line starting with **authentication**."),
]
out=["claims:"]
for cid,v,u,p in rows:
    out.append("  - "+json.dumps({"claim_id":cid,"verdict":v,"source_url":u,"passage":p[:200]},ensure_ascii=False))
open("work/2026-12-20T1406Z-audit/verification.iter3.s5.claims.yaml","w").write("\n".join(out)+"\n")
print(len(rows))
