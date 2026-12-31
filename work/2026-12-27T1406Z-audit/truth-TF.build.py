import yaml
def E(entry,verdict,defect=None,gt=None,url=None,passage=None,leads=None,note=None):
    d={'entry':entry,'verdict':verdict,'defect':defect,'ground_truth':gt,'ground_truth_url':url,'passage':passage}
    if note: d['note']=note
    if leads: d['leads_6a']=leads
    return d
def L(f,o,p): return {'finding':f,'outcome':o,'passage':p}
CENSYS='https://censys.com/blog/frostbitten-in-france-a-danfoss-storeview-internet-exposure-report/'
KEV='https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json'
rows=[]
rows.append(E('2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack','imprecision',
 defect="Three dropped hedges. (1) f9bb347c80, section 2026-10-15: 'let authenticated users run commands and disrupt' where Censys says 'could allow authenticated users to run commands and disrupt the controller's management interface'. (2) de9e1daa63, section 2026-11-26: 'an authentication bypass that generates a web report exposing internal IP addresses, usernames and store names' where the KEV row says 'could allow an attacker to generate a web report exposing sensitive information' (restore 'could'). (3) 40eedc28df, body Detection (minor): 'with instruments independent of the supervision platform' drops ACN's 'ove disponibili' (where available). Low confidence, not counted as truth: actions[0] 'an end-of-life unit that gets no fixes needs replacing, because a factory reset leaves it vulnerable and probably compromised again' drops CERT-FR's condition that this holds while the unit stays exposed to the Internet. Unreadable: 193fd64c46 (SentinelLABS 429), 1d422e570a (BSI v1.0 replaced by v1.1), f04158583f (licence page now carries the 5.5.2 readme).",
 gt="Censys and the KEV row both hedge the impact with 'could allow'; ACN asks for independent instruments where available.",
 url=CENSYS,
 passage="disclosed in August 2025, could allow authenticated users to run commands and disrupt the controller\u2019s management interface",
 note="Open question (CCB persistence hedge on the takeaway, declined earlier without a re-check): CCB does print the statement ('The researchers further warn that attackers could potentially establish persistence that survives a factory reset or firmware update, or render controllers inoperable.', https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action). The takeaway and actions[1] do not carry it (only the 11-14 section does); that is an optional omission, not a truth defect. KEV: CVE-2025-41450, CVE-2023-25914 and CVE-2023-25915 added 2026-11-25; CVE-2026-129713 and CVE-2026-127057 not in KEV. Step 5b citation-cve lead: not a defect. The sentence is an absence statement about the two Danfoss advisories it cites; Midnight Blue is named as the reporter and says the flaw is registered under that id.",
 leads=[L("unread claim f808f1cc94 (section 2026-11-29T14:50:05Z: no Danfoss advisory confirms a firmware that closes the flaws)",'held',
   "This vulnerability will be addressed in an upcoming Danfoss AK-SM 800A Series software release (version 5.5.x).")]))
rows.append(E('2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce','imprecision',
 defect="cves[CVE-2026-114938].fixed omits Atlassian Confluence Data Center 11.1.0, the fix for the affected 11.0.0 to 11.0.1 line (Atlassian's advisory lists '11.1.0 (coming December 1) 10.2.22 (LTS) 9.2.30 (LTS)' and its community post of 1 December says all fixed versions are now released). The 12-02 section carries it; the record field does not. Notes, not defects: the 11-21 section cites SSA-810379 v1.1 / SSA-272816 v1.2 saying IEM has fixes while its record summary says no fix (each true at its bound); Mitel MISA-2026-0014 rev 3.0 of 12-17 adds fixed releases the entry does not carry. Unreadable: c88685cdef, 9a68ba076c, 234fcd27ba (Upwind 429); b1a02bbbb3, 56fefa7b84, eb1950b954, 31bb678490 (earlier states of living pages).",
 gt="Confluence Data Center fixed in 11.1.0, 10.2.22 (LTS) and 9.2.30 (LTS); released 1 December.",
 url="https://confluence.atlassian.com/security/cve-2026-114938-memory-corruption-in-openjdk-leading-to-possible-remote-code-execution-in-multiple-products-1899528215.html",
 passage="| Confluence Data Center | 11.1.0 (coming December 1) 10.2.22 (LTS) 9.2.30 (LTS) |",
 note="Not in KEV; CVSS 8.1; priority high holds."))
rows.append(E('2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws','factual-error',
 defect="Version boundaries in cves[].affected are wrong. (1) ec5df3ec64, CVE-2026-113425: affected says NGINX Plus '37.1.0 to 37.2.0, 37.0.0 to 37.0.7', which excludes 37.2.0.1 and 37.0.7.1. F5's CNA record gives 37.1.0 to before 37.3.0.1 and 37.0.0 to before 37.0.8.1 (plus R33 and later), and the NGINX Plus release notes list the 113425 fix only in 37.3.0.1 and 37.0.8.1 (37.2.0.1 and 37.0.7.1 fix only CVE-2026-123633). A team on 37.2.0.1 or 37.0.7.1 would read itself as fixed. Fix: '37.1.0 to before 37.3.0.1, 37.0.0 to before 37.0.8.1, R33 to R36'. (2) d5fe972037, b6811d9a39, 0ccd2da0b6 (CVE-2026-123007, -123633, -121810): affected says 'R34 to R36' while F5's CNA records say 'R33 < *' and the cited Wiz table prints R33 as the lower bound. Fix: 'R33 to R36'. (3) d3e69d1628 (low confidence): section 2026-11-26 'with only DSM Enterprise 1.0 still listed as ongoing', but Synology revision 6 'Update fix status for DSM 6.2.' of 2026-12-09 shows DSM 6.2 was not yet fixed then; the earlier state cannot be seen.",
 gt="F5 CNA record for CVE-2026-113425: NGINX Plus 37.1.0 < 37.3.0.1, 37.0.0 < 37.0.8.1, R33 < * affected.",
 url="https://www.cve.org/CVERecord?id=CVE-2026-113425",
 passage="affected: F5 NGINX Plus: 37.1.0 < 37.3.0.1 affected; 37.0.0 < 37.0.8.1 affected; R33 < * affected (default unknown)",
 note="Other notes, not defects: CVE-2026-132779 affected says '(R33 to R36 not stated)' although the CNA lists R33 < *; the CNA now scores CVE-2026-132779 CVSS 4.0 6.9 (entry null); nginx.org no longer prints severity labels, so the 11-23 section's labels and a1c6bda9be cannot be checked; Cisco revision 1.9 (12-03) 'Added Intersight' sits uneasily with the 11-28 section listing Intersight at v1.6 (low confidence, v1.6 not reconstructable); Ubuntu USN-9159-1 now also lists 14.04 LTS; actions[1] 'install the Veeam Updater package' where the page says to install the updates through Veeam Updater. Not in KEV; priority high, A1, multi-source hold. Unreadable: 846c1ab4f3, 577f4a3a14, 8c158ee9ee, 4ec2f316c3, 983c15e069, 8456bf9061, 937a6cf58f, 64bd395e22, a1c6bda9be (earlier states of living pages).",
 leads=[
  L("F4 fix: 2026-12-13 section restored to 'while DSM Enterprise 1.0 is still listed as ongoing'",'held',"| 7 | 2026-12-11 | Update fix status for DSM Enterprise 1.0. |"),
  L("F4 fix: record summary of the 2026-12-20 correction holds once the 12-13 section is restored",'held',"| DSM Enterprise 1.0 | Critical | Upgrade to 1.0.1-101205-1 or 1.0.1-101795-1 or above. |"),
  L("unread claim 204d398438 (section 2026-12-20T15:44:06Z: DSM Enterprise 1.0 fixed since the 2026-12-11 revision)",'held',"| 7 | 2026-12-11 | Update fix status for DSM Enterprise 1.0. |")]))
rows.append(E('2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws','imprecision',
 defect="(1) 1ca80b7949, cves[CVE-2026-115560].affected 'with session upload progress enabled and an object gadget chain in the application' drops the serializer-mismatch condition the advisory states (session.serialize_handler changed, or separate apps or pools sharing session storage); the body carries it. (2) 5cec88a310, section 2026-11-22 'hosts still on the October builds remain on the incomplete fix for an exploited flaw' drops the 8.3+ scope: GHSA-g3vh says it affects PHP 8.3 and later, not 8.2. Note (low confidence, outside checks 1 to 11): the Detection line says malformed multipart bodies show in web and proxy access logs, which do not record bodies.",
 gt="The serializer mismatch arises when the application sets session.serialize_handler to php before session_start() (or across apps sharing storage); the October-fix gap affects 8.3 and later only.",
 url="https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx",
 passage="The mismatch can arise when an application changes `session.serialize_handler` to `php` before calling `session_start()`.",
 note="CVSS and affected ranges match the PHP CNA records; no CVE of the release is in KEV (the October CVE-2026-109619 is, added 2026-10-26); priority notable and A2 hold.",
 leads=[L("unread claim 8fa73a8a02 (section 2026-12-20T16:02:22Z: watchTowr FAQ no longer served)",'held',
   "In October, the PHP Foundation told The Register that it had reserved this CVE identifier for another RCE bug")]))
rows.append(E('2026-11-26/1password-employee-github-account-backend-compromise','imprecision',
 defect="(1) 4ad6bd92b1, Detection: 'the attacker's path shows in audit logs as ruleset reads and secret-name listings across many repositories by one token'. The cited technical analysis lists API calls and says nothing about audit logs; GitHub records REST calls (api.request) only when API Request Events is enabled and only through audit-log streaming, so the hunt finds nothing in a default organisation audit log. Fix: name the prerequisite (audit-log streaming with API request events) or drop 'in audit logs'. (2) d7d857a30f, Exposure: 'names, sign-in addresses and identifiers were copied'; the sources list names and email addresses, and in 1Password a 'sign-in address' is the organisation's account URL (https://support.1password.com/sign-in-troubleshooting/). Fix: 'email addresses'. (3) 0f96d6823c, section 2026-12-19: 'returned 404 on every repository' where the analysis says the token was tried 'against several repositories', all of which returned 404. Fix: 'on every repository it was tried against'.",
 gt="api.request events need API Request Events enabled and exist only in audit log streaming; 1Password lists names and email addresses, and several (not every) repositories.",
 url="https://docs.github.com/en/enterprise-cloud@latest/admin/monitoring-activity-in-your-enterprise/reviewing-audit-logs-for-your-enterprise/audit-log-events-for-your-enterprise",
 passage="This event is only included if API Request Events is enabled in the enterprise's audit log settings. This event is only available via audit log streaming.",
 note="Second ground truth for (3): 'The threat actor tried a bot account's personal access token against several repositories. All repositories returned `404`' (technical analysis). Priority notable, B2, single-source-victim and the 12 techniques hold.",
 leads=[L("unread-fix claim f1a73b899f (Detection line after the 2026-12-19 rewrite, which dropped 'which publishes no indicator')",'held',
   "### Indicators of compromise")]))
rows.append(E('2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania','imprecision',
 defect="8697218f88, sourcing_note: 'the suspect's age, nationality and role come from BleepingComputer relaying Europol and Romanian prosecutors'. Nationality is also stated by the Swiss OAG release (primary) and the role by Europol's own release (primary); only the age and the August 2025 joining date rest on BleepingComputer. Fix the sentence accordingly.",
 gt="The OAG release calls the arrested person a Ukrainian national; Europol's release calls him a bulletproof hosting provider for Akira and other cybercrime groups.",
 url="https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ",
 passage="the individual targeted by the OAG\u2019s expanded criminal proceedings\u2014a Ukrainian national\u2014was arrested in Romania",
 note="Open question (12 versus 13): Eurojust prints 12 countries and lists 12 (no Singapore). Europol's release prose names the same 12, while its 'Countries' list and authorities list name 13, adding Singapore. The entry's 'Europol's own list' wording is therefore correct.",
 leads=[L("F11 (declined): the improvement section and record consist only of the 12-versus-13 participant count",'held',
   "Countries: Finland, France, Germany, Italy, Japan, Netherlands, Poland, Romania, Singapore, Sweden, Switzerland, United Kingdom, United States")]))
rows.append(E('2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure','clean',
 gt="All four advisories match the entry's ids, versions, conditions and fixed releases; no CVE in KEV.",
 url="https://news.typo3.com/security/advisory/typo3-core-sa-2026-035",
 passage="If the form also contains an upload field, the attacker can delete files and folders in the file storage, up to the storage root. No authentication is needed",
 note="cvss null is consistent with the cited advisories (vector only); TYPO3's CNA records do carry 9.2 / 8.7 / 7.5 / 9.2, which the record page cannot be cited for.",
 leads=[
  L("F11 fix: storage check added to the 2026-12-20 correction section with the SA-2026-035 citation",'held',"If the form also contains an upload field, the attacker can delete files and folders in the file storage"),
  L("unread claim f6aa61d9c2 (section 2026-12-20T15:50:14Z: check the file storage against a backup)",'held',"If the form also contains an upload field, the attacker can delete files and folders in the file storage, up to the storage root.")]))
rows.append(E('2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine','clean',
 gt="ENISA: affected below 26.0.3, CVSS 3.1 9.1, exploited since Dec 16; KEV added 2026-12-16.",
 url="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431",
 passage="EPSS: 10.49. Exploited since Dec 16, 2026, 12:00:00 AM.",
 note="The 9.1 is CISA-ADP's in the CVE record (Apple gave no score); the summary's '(CVSS 3.1 9.1)' after 'The CNA text says' is not flagged. The superseded 'exploited since Nov 23, 2026' value is not visible on today's page; this repository's 2026-12-18 run records show it was read then.",
 leads=[
  L("F11 fix: section names the superseded exploited-since date of 2026-11-23",'held',"EPSS: 10.49. Exploited since Dec 16, 2026, 12:00:00 AM."),
  L("F8 (low confidence, declined): CSIRT Italia bulletin BL01/261123 as the origin of the 11-23 date",'held',"| CVE-2026-86934 : apre una nuova finestra | - | - |"),
  L("unread claim 16f55695bc (section 2026-12-20T15:50:14Z: no stable first date of exploitation)",'held',"EPSS: 10.49. Exploited since Dec 16, 2026, 12:00:00 AM.")]))
rows.append(E('2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable','clean',
 gt="CAREL advisory 26073 v1.1: exploitation observed November 2026; fixed SP 1.15.0 and boss mini hotfix 20260501; 2.x not affected; CVSS 9.3.",
 url="https://cmslr.carel.com/documents/d/global/202673_security_advisory",
 passage="Exploitation of this vulnerability was observed in November 2026.",
 note="Open question (high on one national-CERT alert): high holds. The vendor advisory itself reports exploitation and CERT-FR AVI-1750 prints 'Exploitation: since November 2026'. The CVE record still returns 404 and EUVD had no CAREL record today; not in KEV."))
rows.append(E('2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated','imprecision',
 defect="cves[].fixed says 'build numbers per Evidian advisory q009697 (login required)', but the public CVE record (CNA OCD, published 12-22, updated 12-23) prints the fixed builds and a workaround the entry does not carry, including that the workaround disables WebAuthn sign-in. Detection could name requests to /xpadmin/webauthn/api/.",
 gt="Fixed builds 9.0.10.8 Evolution 10 HotFix 2 to 9.0.10.15 Evolution 10 PL4 HotFix 2 per branch; interim workaround blocks ^.*xpadmin/webauthn/api/.* and locks the WebAuthn registration service, so WebAuthn is unavailable until patched; audit and revoke illegitimate FIDO2 credentials.",
 url="https://www.cve.org/CVERecord?id=CVE-2026-146670",
 passage="9.0.10.8 Evolution 10 HotFix 2 / 9.0.10.9 Evolution 10 PL1 HotFix 4 / 9.0.10.12 Evolution 10 PL2 HotFix 8 / 9.0.10.14 Evolution 10 PL3 HotFix 6 / 9.0.10.15 Evolution 10 PL4 HotFix 2",
 note="Open question (source date): CERT-FR AVI-1751 prints 'Bulletin de s\u00e9curit\u00e9 de l'\u00e9diteur du 22 d\u00e9cembre 2026', so 2026-12-22 is confirmed. Not in KEV; high acceptable.",
 leads=[L("unread claim bea36909f9 (Detection: unsolicited FIDO2 authenticator registrations)",'held',
   "The API allows FIDO2 credentials to be registered without verifying who makes the request.")]))
rows.append(E('2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw','clean',
 gt="PSA-2026-00140-1 and the other Proxmox advisories match the entry; none reports exploitation.",
 url="https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878881",
 passage="The issue with passwordless accounts was reported as public bug report. The second issue for Proxmox Backup Server and Proxmox Datacenter Manager was found internally.",
 note="Open question (priority high, nothing exploited, no prerequisite for the PAM ticket flaw): high holds, an unauthenticated authentication-ticket flaw on a widely deployed virtualisation management plane needs a decision within 7 days.",
 leads=[
  L("unread claim 3cc9475221 (body: PAM expiry and passwordless accounts across products)",'held',"Additionally, Proxmox Backup Server and Proxmox Datacenter Manager did not verify expiry settings at the PAM level, allowing logins for configured PAM accounts that had expired"),
  L("unread claim 2be5167910 (body: none of the advisories of 21 and 22 December reports exploitation)",'held',"The issue with passwordless accounts was reported as public bug report.")]))
rows.append(E('2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated','clean',
 gt="IBM bulletins 7301976 and 7301977 and NCSC-NL 2026-0597 match ids, fixed releases and impact; no bulletin states active exploitation.",
 url="https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597",
 passage="IBM maakt in het beveiligingsadvies geen melding van waargenomen misbruik of pogingen daartoe.",
 note="Open question (priority raised to high on 12-26): high holds. Unauthenticated remote code execution and authentication bypass on an identity product that brokers sign-in; NCSC-NL expects exploitation attempts. KEV: only CVE-2026-111497 of the set, added 2026-10-27."))
rows.append(E('2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs','clean',
 gt="EUVD-2026-166430: before 15.0.15 and 16.x before 17.0.5, CVSS 9.9, exploited in December 2026.",
 url="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-166430",
 passage="Forgejo before 15.0.15 and 16.x before 17.0.5 allows execution of an attacker-supplied workflow",
 note="Unreadable: b94780318c, b90bc55c7a (Codeberg release notes behind a bot check) and 4a81e104c3, 4873eb9d22 (floss.social truncated). Not in KEV. An archive or mirror fetch of walled pages was denied by the auto mode check and was not done another way.",
 leads=[L("unread claim d268adfe08 (Defender takeaway: upgrade to the fixed release now)",'held',"Forgejo before 15.0.15 and 16.x before 17.0.5 allows execution")]))
rows.append(E('2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing','clean',
 gt="PaperCut advance notice, CERT-FR ALE-025 and eSentire match the entry.",
 url="https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/",
 passage="We are aware of targeted exploitation of servers that can be reached from the internet.",
 note="Critical is justified (vendor reports targeted exploitation of internet-facing servers, no fix until 29 December)."))
rows.append(E('2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina','clean',
 gt="Vendor page (Stand 25.12.2026), statuspal (closed 26.12.2026) and release notes match: fixed in 15.1.2.2, affected below it, CVE pending.",
 url="https://seppmail.statuspal.eu/incidents/260837",
 passage="**Update 26 December 2026**: Incident closed. The security vulnerability in GINA has been fixed with version 15.1.2.2.",
 note="Open question (critical on the vendor's account alone): holds. The vendor is the disclosing party for its own product, says the flaw was exploited, the self-registration is on by default for new GINA domains and the product is Swiss; the fresh read shows the hotfix 15.1.2.2 of 25 December and the incident closed on 26 December, so the entry's advice is current."))
rows.append(E('2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication','clean',
 gt="PaperCut December bulletin, the advance notice and Previdian match; CNA CVSS 4.0 9.3; not in KEV.",
 url="https://previdian.com/CVE-2026-94182",
 passage="Exploitation attempts observed by Previdian sensors. They do not show that the target was vulnerable or that the attempt succeeded.",
 note="Open question (priority high, attempts honeypot-only): high holds (unauthenticated, default configuration, attempts but no confirmed compromise, a print server and not edge or identity infrastructure). The Previdian page was read fresh (modified 2026-12-26; the entry states no counts)."))
yaml.safe_dump({'entries':rows},open('truth-TF.yaml','w'),sort_keys=False,allow_unicode=True,width=100)
print(len(rows))
