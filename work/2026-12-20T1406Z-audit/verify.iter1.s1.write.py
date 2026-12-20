import yaml, sys
SANSEC="https://sansec.io/research/stylesmuggler-0day"
THN="https://thehackernews.com/2026/09/unpatched-magento-and-adobe-commerce.html"
ADOBE="https://helpx.adobe.com/security/products/magento/apsb26-146.html"
NCSC="https://security-hub.ncsc.admin.ch/#/posts/12915"
ASEC="https://asec.ahnlab.com/en/97175/"
HUNT="https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet"
ETH="https://status.etherscan.io/incidents/q6ybsk24b2rw"
SIE="https://cert-portal.siemens.com/productcert/html/ssa-774070.html"
TREND="https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html"
RESSL="https://ressl.ch/blog/cve-2026-87902-wordpress/"
WF="https://www.wordfence.com/blog/2026/09/psa-critical-unauthenticated-path-traversal-vulnerability-patched-in-wordpress-core/"
SYN="https://www.synology.com/en-global/support/security/Synology_SA_26_20"
CERTEU="https://cert.europa.eu/publications/security-advisories/2026-022/"
RH="https://access.redhat.com/security/cve/CVE-2026-114461"
RH2="https://access.redhat.com/security/cve/CVE-2026-127227"
rows=[
("e1952e91d3","ok",SANSEC,"Attacks started September 4th. Adobe published an emergency hotfix on September 7th for CVE-2026-75650, rated CVSS 10.0. Every version from 2.4.4 up to and including 2.4.9 is affected."),
("c1c4bfa491","ok",SANSEC,"Rotating the encryption key on its own does not invalidate anything an attacker already read."),
("cd252b5487","ok",SANSEC,"The fix ships as a hotfix, not as a full release. Download VULN-39341-composer-patches.zip from repo.magento.com and apply it as a composer patch"),
("7d97665378","ok",SANSEC,"2026-09-04 22:20 | First confirmed StyleSmuggler exploitation | 2026-09-05 | Sansec reproduces the chain on clean 2.4.7, 2.4.8 and 2.4.9"),
("0919aa5402","ok",SANSEC,"Nobody needs to open the email because the malicious code runs while Magento renders it."),
("ba1c258ecf","ok",THN,"Disrex said both of its infections were poisoned through var/log/system.log instead and would have been missed by that check, so both directories need searching."),
("7f9f854369","ok",SANSEC,"Later attempts aimed styles[first] at ../var/log/system.log and ../var/log/exception.log, so any file the web user can append to is a target."),
("9003ef7a1f","ok",SANSEC,"on September 7 at 20:20 UTC, with priority rating 1, its highest. StyleSmuggler is now CVE-2026-75650, scored CVSS 10.0."),
("56c5f7ecc0","ok",SANSEC,"The fix ships as a hotfix, not as a full release."),
("22413ed448","ok",THN,"Both stores were breached inside the roughly eight-hour window between the first exploitation Sansec observed and the moment any defence for it existed, Disrex said."),
("9f908e3c17","ok",THN,"the store emailed its own owner a failed-transaction notice in which the template variables were never resolved"),
("cf2d0771bc","ok",SANSEC,"The first victim ran 2.4.6-p15 with the July and August 2026 patches applied and security:patch-status clean."),
("060fbeb0f2","ok",SANSEC,"One merchant reported an attempt that failed against session storage and, eight seconds later, a second attempt that succeeded by using a file uploaded through Magento's custom options"),
("d4cf71afa4","ok",THN,"Disrex described the binary as a stripped, statically linked Rust program of roughly 1.9 MB built for x86-64 and arm64"),
("c9c85ab2e0","ok",SANSEC,"The implant reads TracerPid from /proc/self/status. Traced, it still installs itself but never beacons"),
("85804e7a47","ok",SANSEC,"Every 60 seconds it resolves a name and sends 48-byte UDP packets to port 123 that look like NTP server replies."),
("744f571d37","ok",SANSEC,"It emits nine 48-byte datagrams about 10 milliseconds apart every 60 seconds, where a real client sends one."),
("b39e8fce08","ok",SANSEC,"gs-netcat, from the Global Socket Toolkit, dropped as pub/defunct and removed 26 seconds later. Second is the WraithC2 open source RAT."),
("1a9dff91bd","ok",SANSEC,"the w_pm flag decides whether the web shell path would work at all."),
("abba4a0625","ok",ADOBE,"Adobe Commerce B2B 1.5.3-2026-aug and earlier 1.5.2-2026-aug and earlier 1.4.2-2026-aug and earlier 1.3.4-2026-aug and earlier 1.3.3-2026-aug and earlier"),
("dd6857d585","ok",SANSEC,"Older versions in those branches are affected too, but the patch is unverified there."),
("a3743fc42a","ok",NCSC,"[Advisory] Magento / Adobe Commerce: Unauthenticated RCE Zero-Day actively exploited (CVE-2026-75650 - StyleSmuggler)"),
("f08020df00","ok",THN,"Disrex reported a clean result on Store A."),
("4170160ab7","ok",THN,"eComscan ran there at 10:00 UTC on September 5, roughly eleven hours after the implant first ran and while 1,728 cron lines were present, and reported the store clean."),
("32f91b1549","ok",THN,"A TypeError from array_merge() with an integer argument in system.log, immediately after the include, is evidence that the exploit succeeded, Disrex said."),
("ad7ba6aaa6","ok",SANSEC,"It reads the kernel and OS string, the PHP user, the working directory, and whether pub/media is writable."),
("c2ca415f75","ok",ADOBE,"Adobe has released a security update for Adobe Commerce and Magento Open Source."),
("b57b22e46e","ok",SANSEC,"Unexpected bursts of these messages are a reason to investigate, although legitimate declined payments can generate the same notification."),
("ff083fd0d8","ok",SANSEC,"And every datagram is marked NTPv4 server mode, which a client has no reason to send at all."),
("73f1d5c05b","ok",SANSEC,"Patching closes the hole but does not clean a store that was already hit. Stores were being exploited for three days before the hotfix existed"),
("86c4b63c3a","ok",SANSEC,"Adobe tested the hotfix against the 2026-aug releases of Adobe Commerce 2.4.4 to 2.4.9, Magento Open Source 2.4.4 to 2.4.9, and Adobe Commerce B2B 1.3.3 to 1.5.3."),
("dd06a1a20c","F3",SANSEC,"So far, we have no indication that the backdoor has been weaponized."),
("1f06f7ab60","F3",SANSEC,"While we have no indication that the backdoor was actually used, we recommend to rotate Magento credentials if a suspicious process has surfaced on your system."),
("7808913be2","ok",TREND,"title: 【重要】法人向けパートナーポータル登録者情報の漏洩に関するお知らせ"),
("302487edb0","F3",ASEC,"the system falls back to a simplified check for long paths instead of the standard check that compares the normalized results."),
("b4423c8394","ok",HUNT,"the only process activity that alerted was vbc.exe, the Visual Basic .NET compiler, running under the Exchange Web Services (EWS) application pool."),
("d0194cae36","F3",ETH,"As of 14 December, we have found no further sign of ongoing activity, and the affected servers have been secured."),
("bdba0ccc92","ok",SIE,"Siveillance Video All versions affected by all CVEs CVE-2026-142748 CVE-2026-145705"),
("53bd834ef7","ok",ASEC,"CVE-2026-142748 exploits three vulnerabilities in the way IIS/ASP.NET processes HTTP requests."),
("83f0f36f14","ok",ASEC,"Legacy path handling is enabled when the httpRuntime targetFramework in web.config is less than or equal to 4.6.2 or is not specified."),
("c7e4910ce6","ok",HUNT,"as of December 15, at 19:21 UTC, we have seen at least 3,722 servers in about 3,354 organizations under 1,712 partners impacted"),
("bf38ce31a5","ok",HUNT,"at least 3,722 servers in about 3,354 organizations under 1,712 partners impacted since the first exploitation we observed on December 8."),
("e3e7031436","F3",WF,"CVSS Rating 8.1 (High)"),
("8f6a0aeaeb","ok",RESSL,"WordPress accepts pagename and pageid from an anonymous form POST. No authenticated administrative action is involved."),
("4956289ab4","ok",RESSL,"Under specific theme and server conditions, that inclusion can be turned into remote code execution."),
("356151b12c","ok",RESSL,"CVE-2026-87902 allows an unauthenticated attacker to make page-template resolution include a readable local PHP file outside the active theme directories."),
("b7584363ee","F3",WF,"and has a CVSS v4.0 score of 9.2 (Critical). | CVSS Rating | 8.1 (High)"),
("eb0c4f77be","ok",WF,"An attacker does not need to authenticate, convince an administrator to click a link, or find a separate privilege-escalation vulnerability"),
("25b0bb1dab","ok",CERTEU,"While researchers managed to successfully demonstrate the use of CVE-2026-123007 [1], no exploitation in the wild has been reported yet."),
("9298d44e78","ok",SYN,"DSM 7.4 | Critical | Upgrade to 7.4.1-90080-2 or above. | DSM 7.3 | Critical | Upgrade to 7.3.2-86009-6 or above."),
("148d87a838","ok",SYN,"DSM Enterprise 1.0 | Critical | Upgrade to 1.0.1-101205-1 or 1.0.1-101795-1 or above."),
("d7f5da9dad","ok",SYN,"2026-12-11: Last Updated: 2026-12-11 10:49:01 UTC+8"),
("7c30a4e59d","ok",SYN,"Mitigation Disable HTTP/2 under Control Panel > Network > Connectivity. DSM 6.2 | Critical | Upgrade to 6.2.4-25556-9 or above."),
("6bef880803","ok",RH,"Public date: 2026-12-15T14:30:00Z Red Hat severity: Important · CVSS 3 8.1 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N) · CWE-287"),
("57c6f1a021","ok",RH,"Red Hat severity: Important · CVSS 3 8.1 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N)"),
("2cb919d214","ok",RH2,"Red Hat severity: Critical · CVSS 3 9.6 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:N) · CWE-841"),
]
assert len(rows)==56 and len({r[0] for r in rows})==56, (len(rows))
with open('work/2026-12-20T1406Z-audit/verification.iter1.s1.claims.yaml','w') as f:
    f.write('claims:\n')
    for cid,v,u,p in rows:
        if len(p)>200: print('LONG',cid,len(p))
        f.write('  - '+yaml.safe_dump({'claim_id':cid,'verdict':v,'source_url':u,'passage':p},default_flow_style=True,width=10**6).strip().replace('\n',' ')+'\n')
