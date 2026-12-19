import yaml
R="2026-12-19T0355Z-intel"
rows=[
("362149c616","ok","https://advisories.ncsc.nl/advisory?id=NCSC-2026-0593","Een kwaadwillende kan inloggen als elke lokale gebruiker van de realm, inclusief realm-beheerders ... het wachtwoord, de multifactor-authenticatie ... niet vereist; CVSS-score van 9.6"),
("dd96a07913","ok","https://censys.com/advisory/cve-2026-127227/","Fixed in Keycloak 26.8.3 (December 15, 2026) ... A Python proof-of-concept was published on GitHub on December 16, 2026"),
("a2eb413bf2","ok","https://censys.com/advisory/cve-2026-127227/","Date of Disclosure | December 15, 2026; Exploitation Status | As of December 18, 2026, no vendor or government source reports exploitation in the wild."),
("9859cfac5a","ok","https://access.redhat.com/security/cve/CVE-2026-127227","A remote attacker with a valid brokered account can manipulate the active user in the session to bypass authentication, allowing them to log in as any local user"),
("da0509ae72","ok","https://censys.com/advisory/cve-2026-127227/","Upstream Keycloak before 26.8.3 ...; Red Hat build of Keycloak 26.4 before 26.4.19; Red Hat build of Keycloak 26.6 before 26.6.10; Red Hat Single Sign-On 7.6 before 7.6.15"),
("9e5987f039","ok","https://censys.com/advisory/cve-2026-127227/","CVE-2026-127227, CVSS v3.1 9.6, Critical, assigned by Red Hat ... Fixed in Keycloak 26.8.3 (December 15, 2026), Red Hat build of Keycloak 26.4.19 and 26.6.10, and Red Hat Single Sign-On 7.6.15"),
("7f7d1cdb7f","ok","https://www.keycloak.org/2026/12/keycloak-2683-released","[CVE-2026-114461] Authentication Bypass to 0-click Account Takeover in Keycloak WebAuthn Passwordless Authenticator (no range or attacker precondition stated; title read as pre-auth)"),
("68a314d19a","ok","https://access.redhat.com/security/cve/CVE-2026-127227","Base Score | 9.6 | N/A | 9.6; Red Hat: CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:N; release notes datePublished 2026-12-15"),
("97bcca6a12","ok","https://www.keycloak.org/2026/12/keycloak-2683-released","[CVE-2026-127227] Account takeover in 26.8.2: post-broker login flag is not bound to the user who completed it"),
("c4feba5c48","ok","https://access.redhat.com/security/cve/CVE-2026-127227","log in as any local user—including realm administrators—without requiring the victim's password or multi-factor authentication (MFA)"),
("b3180d14ea","ok","https://advisories.ncsc.nl/advisory?id=NCSC-2026-0593","er is publieke proof-of-concept beschikbaar"),
("22577091c6","ok","https://censys.com/advisory/cve-2026-127227/","its author reports reproducing the takeover on 26.8.2 but not 26.8.3, which has not been independently confirmed. A manual exploitation write-up appeared on December 15, 2026."),
("2327b3661a","ok","https://censys.com/advisory/cve-2026-127227/","The Keycloak project names 26.8.2 as affected, but Red Hat also fixed the flaw in products built on Keycloak 18 and 26.4, so earlier upstream releases are not safe to assume unaffected."),
("e777535d9e","ok","https://www.keycloak.org/2026/12/keycloak-2683-released","[CVE-2026-114461] Authentication Bypass to 0-click Account Takeover in Keycloak WebAuthn Passwordless Authenticator"),
("0adb77e926","ok","https://censys.com/advisory/cve-2026-127227/","The upstream fix for this CVE also closes CVE-2026-114461, a WebAuthn passwordless authentication bypass."),
("f58ef5faa8","ok","https://access.redhat.com/security/cve/CVE-2026-127227","an attacker possessing only a valid brokered account and the target's username can hijack high-privilege accounts"),
("301443de86","ok","https://censys.com/advisory/cve-2026-127227/","warrants a review of administrator logins, new users, client and identity provider changes, and credentials issued during that window"),
("120d649746","ok","https://censys.com/advisory/cve-2026-127227/","Patching closes the flaw but does not undo changes made through a hijacked administrator session"),
("ae4cb12732","ok","https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks","preserves the attacker's injected VB.NET code and compile time, even when IIS logs miss the activity ... Each DLL records one successful exploit request, not one victim"),
("45397693ad","ok","https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks","found 614 more DLLs from December 9 to 17. Almost all of those exploits targeted other dormant WinSxS pages, mostly logon.aspx and console.aspx pages and RD Web Access components"),
("d76678109d","F14","https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks","Security teams should inspect their Temporary ASP.NET Files directories for suspicious App_Web assemblies compiled since December 8 (page gives no 'hosts exposed before patching' scope)"),
("2560f79bc1","ok","https://www.sophos.com/en-us/blog/the-nemesiis-case-that-wasnt","the hands-on intruder's 360 NemesIIS attempts on Day 1 all failed before any code ran; Dumped the SAM and SECURITY registry hives from a domain controller; rotate the KRBTGT account (twice)"),
("5e7d12fc2c","ok","https://www.sophos.com/en-us/blog/the-nemesiis-case-that-wasnt","we matched the timestamps of each exploit compile and command in the process journal against the IIS requests in flight; On Day 6, however, the attacker switched to GET requests"),
("c32d243628","ok","https://cryptobriefing.com/cambridgeshire-councils-nemesiis-service-disruption/","They disconnected those systems from the internet after receiving a critical security alert from Microsoft about a vulnerability known as NemesIIS."),
("e5a09e302c","ok","https://www.scambs.gov.uk/update-on-cyber-security-incident-affecting-council-services","Update Thursday - 17 December - Systems restored ... global Microsoft cyber-security incident. We can reassure you that no personal data was breached because of the incident."),
("d1d62cb717","ok","https://www.cambridge.gov.uk/updates/2026/12/10/technical-issues-affecting-systems","Update Friday 18 December, 9am - Some council services remain unavailable due to ongoing technical issues however some system access has been restored."),
("f85069be56","ok","https://www.3newsnow.com/news/local-news/officials-identify-security-flaw-behind-cyberattack-that-disrupted-omaha-douglas-county-services","DOTComm, the technology agency serving the city of Omaha and Douglas County, identified the vulnerability as \"NemesIIS,\""),
("42cf40aa6e","ok","https://wowt.com/2026/12/16/omaha-douglas-county-work-restore-services-after-cyberattack","officials confirmed the widespread outage was the result of a cyberattack ... and that a criminal investigation was underway"),
("46ce4790f7","ok","https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks","ReversingLabs collected 24,657 compiled NemesIIS (CVE-2026-142748) DLLs between December 9 and December 17, 2026. Each DLL sits in the Temporary ASP.NET Files folder"),
("2e9f589700","ok","https://www.reversinglabs.com/blog/threat-researchers-notebook-what-24000-compiled-exploitation-dlls-reveal-about-nemesiis-attacks","While 24% of the DLLs are vulnerability probes ... command execution (35%), stealing environment secrets and configuration files (23%), reading back command output (12%) ... (5%)"),
("48021c6274","ok","https://cryptobriefing.com/cambridgeshire-councils-nemesiis-service-disruption/","Three Cambridgeshire councils hit by week-long online disruption amid suspected NemesIIS fallout (Omaha/Douglas County: KMTV, DOTComm identified the vulnerability as NemesIIS)"),
("c64543648f","ok","https://www.scambs.gov.uk/update-on-cyber-security-incident-affecting-council-services","Microsoft told organisations around the world to update their systems because of a vulnerability that had been found (no NemesIIS, CVE or IIS named on either council page)"),
("2802b6a510","ok","https://www.sophos.com/en-us/blog/the-nemesiis-case-that-wasnt","title: The NemesIIS case that wasn't: how a hands-on intruder hid among the exploiters"),
]
import json
with open(f"work/{R}/verification.iter2.s4.claims.yaml","w") as f:
    f.write("claims:\n")
    for cid,v,u,p in rows:
        f.write("  - {claim_id: %s, verdict: %s, source_url: %s, passage: %s}\n"%(json.dumps(cid),v,json.dumps(u),json.dumps(p[:200])))
print(len(rows))
