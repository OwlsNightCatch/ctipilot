**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-27T16:08:39Z · ended_at=2026-12-27T16:26:51Z · duration_seconds=1092

## Verification report: 2026-12-27T1406Z-audit (iter1.s5, role first)

### F3 Citation does not support the claim

#3 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · claim 733691bed6 · ""**Defender takeaway:** install 2.690 now, before the announced proof of concept appears, and keep Webmin off untrusted networks ([Webmin, 2026-12-25](.../webmin-2.690-and-usermin-2.590-released/))""
  The 2.690 release notes are a list of fixes; they say nothing about a proof of concept or about keeping Webmin off untrusted networks. Both are on Planck's README ("Limit access to the Webmin port (10000 by default) to a VPN or trusted addresses."; the proof-of-concept banner). Fix: cite the README on this line (beside or instead of the release notes).
  class: exploitation

#5 · 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory · claim edd278cdd8 · "sourcing_note: "CERT Polska, the UK and the EU attribute it to FSB Centre 16""
  CERT Polska's report never names FSB, Centre 16 or Russia; it says the infrastructure "shows a high degree of overlap with the infrastructure used by the activity cluster publicly known as 'Static Tundra' (Cisco), 'Berserk Bear' (CrowdStrike)...". BleepingComputer's 'CERT-PL linked it to the Berserk Bear FSB hacking group' is a link, not an attribution, and the entry's own new section says "found a high overlap". Fix: "CERT Polska found infrastructure overlap with the Static Tundra/Berserk Bear cluster; the UK and the EU attribute it to FSB Centre 16".
  class: attribution

#6 · 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory · claim 393bb7c908 · ""The advisory gives two example OIDs to watch: `1.3.6.1.4.1.9.9.96.1.1` ... and `1.3.6.1.4.1.9.9.96.1.1.1.1.5`""
  The next citation after this sentence is Cisco Talos, so it carries the sentence; the Talos page has no 1.3.6.1.4.1.9.9.96 OID at all. Only the joint advisory PDF has them ("Example OIDs include: 1.3.6.1.4.1.9.9.96.1.1 (Cisco Config Copy)"). Fix: cite the joint advisory at the end of this sentence.
  class: uncited

#7 · 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory · claim ccff9001f9 · ""ANSSI documents French Turla victims including Ministry of Armed Forces webmail accounts compromised since 2017, ... and an advanced-technology company in 2025 ... ([CERT-FR, 2026-07-13](https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/))""
  The cited HTML page (read raw) has only the sector list "ministries, entities in the diplomatic, defence, justice, and technology sectors"; no 2017, Moscow Embassy, 2019 or 2025 case. Those are in the report it links, https://www.cert.ssi.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf, which for 2025 speaks of activity potentially linked to Turla against an "entity working on advanced technologies" (not a confirmed victim company). Fix: cite the PDF and say activity against an entity, not a victim company.
  class: scope

#8 · 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory · claim b74690f1ac · ""France links the 2025 technology-sector case to Turla only potentially ([CERT-FR, 2026-07-13](https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/))""
  The new correction cites the HTML page, which mentions neither 2025 nor 'potentially'. The statement is on page 4 of the linked PDF (/uploads/CERTFR-2026-CTI-005.pdf). Fix: cite the PDF.
  class: scope

#10 · 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10 · claim 7e071ac8ba · ""NCSC Switzerland's Cyber Security Hub relays Ubiquiti's Security Advisory Bulletin 067 ([Ubiquiti, 2026-08-27](https://community.ui.com/releases/Security-Advisory-Bulletin-067/...))""
  This citation, added by the fire, is to a vendor page that serves a 'Loading Ubiquiti Community' script shell (the sourcing_note says the bulletin could not be read), and a vendor bulletin cannot carry that NCSC relays it. Fix: cite https://security-hub.ncsc.admin.ch/#/posts/12880, which names the bulletin URL as its source advisory.
  class: uncited

#15 · 2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat · claim 46e46f83ee · ""Microsoft calls the renewed activity consistent with reporting by Black Lotus Labs that several managed service providers for the hospitality sector are implicated""
  The page keeps a hedge the entry drops: "consistent with reporting from Black Lotus Labs suggesting that multiple hospitality managed service providers are implicated". Fix: "... Black Lotus Labs reporting suggesting that several ... are implicated".
  class: modality

#23 · 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil · claim 270e8fcfa8 · ""All details come from ReliaQuest, and other coverage relays them ([ReliaQuest, 2026-07-08](https://reliaquest.com/blog/threat-spotlight-helix-new-name-in-data-extortion-ecosystem))""
  ReliaQuest's post carries no statement that other coverage relays its details; the relay is BleepingComputer's, not cited here. The sourcing_note already says it. Fix: delete the sentence (it is provenance narration) or cite BleepingComputer.
  class: attribution

#24 · 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil · ""In one confirmed case the operator impersonated the target's actual manager by name on a spoofed caller-ID and talked them through entering a device code into Chrome""
  (low confidence) The confirmed case reads "the caller impersonated the target user's manager and walked them through entering a device code into Chrome"; caller-ID spoofing by name is a separate general remark ("we've even seen the group spoof a target's direct manager by name on caller ID"), and BleepingComputer says "In some cases". The entry binds both to one call. Fix: say the group has been seen spoofing the manager on caller ID, separately from the confirmed case.

### F4 Unsupported / hallucinated facts

#1 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · claim 79b0207662 · "summary: "the finder has announced its proof of concept for when a fixed release is out""
  Planck announced the PoC but is not the finder. Its README (raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md): "This vulnerability was discovered by Prismiq Security, not by Planck Defense and Aerospace." VulnCheck credits "Prismiq Security, Ilia Ross, Jamie Cameron". Fix: "Planck, which built its own proof of concept, said it would publish it once a fixed release is out". The brief's note calling it the finder's repository is wrong too.
  class: attribution

#2 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · claim 6f72dd70b8 · "change line: "Install it now: the finder announced its proof of concept for when a fix exists.""
  Same error on the most-read sentence: the announcing party is Planck, which states "This vulnerability was discovered by Prismiq Security, not by Planck Defense and Aerospace." Fix: replace "the finder" with "Planck".
  class: attribution

### F8 Needs more research

#11 · 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10 · "cves[CVE-2026-77550].affected "Cloud Keys, NVRs, Dream Machines, Dream Routers, Cloud Gateways, Enterprise Fortress Gateway, Dream Wall and Express 7 before 5.1.31"; section: "Cloud Keys, network video recorders, Dream Machines, gateways, Dream Wall and Express 7""
  Heise lists "Enterprise Network Video Recorders, Enterprise Network Attached Storage, Dream Machines, Enterprise Firewall Core, Dream Routers, ..." before 5.1.31. Enterprise Network Attached Storage (5.1.31, separate from Network Attached Storage 5.1.32) and Enterprise Firewall Core are missing from the record and section, and the section drops Dream Routers, while saying the first version left console versions out. Decides who is exposed and which build to check. Fix: name them.

#12 · 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10 · "actions[0] "Patch every UniFi OS Server, Protect, Talk, Access, Network and Connect deployment to the fixed releases now: ..."; body "Vendor patches are available for the full set""
  Connect gets no version, and no surface gives the fix for UniFi Enterprise Audio/Video Bridge although the entry names it affected. Heise: "Audio/Video Bridge vor Version 1.0.11 (CVE-2026-77552, CVSS 9.8)" (unauthenticated command injection), "Protect AI Key vor Version 2.2.6", "UID Enterprise Agent vor Version 1.62.1", "Connect Display Cast Pro vor Version 1.0.111", "Connect Application vor Version 3.24.22". A reader cannot tell the patched build for these. Fix: add them to the fixed-version sentence and Connect 3.24.22 to the action.

### F9 Surface contradiction

#13 · 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10 · ""A further ten CVEs score 9.9–9.8 (CVSS 3.1)""
  (pre-existing) NCSC-CH scores CVE-2026-77539 9.1; Heise scores it 9.9, which would make eleven. The entry resolves the difference silently in favour of NCSC.

#22 · 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil · "summary "Operators phone a target impersonating their named manager (spoofed caller-ID), walk them through an Entra ID device-code sign-in"; title "pairs manager-impersonation vishing with device-code phishing"; Triage "an unfamiliar manager-impersonation call, then a device-code sign-in""
  The new section says "The impersonation of the target's own manager is documented for one confirmed call, not for every case." The summary, title and Triage still give it as the method and as the first step of the detection sequence, so a hunt that requires that call misses other cases (ReliaQuest: "Where vishing wasn't confirmed, social engineering remains the working hypothesis"). Fix: word them as 'in one confirmed case' and drop the call from the required sequence.

### F11 Editorial / less-is-more flags

#4 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · ""The release also fixes a flaw where a logged-in user who opens a malicious link can have commands run as root ([Webmin, 2026-11-16](https://webmin.com/security/))""
  A clause about the 2.690 release is labelled with a date a month before that release. The label is the page's publication date and may stay, but the prose should name the day the page was read ("Webmin's security page, read 2026-12-27, lists ...").

#9 · 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory · "record summary 2026-12-27T15:22:48Z vs section"
  The record summary states only the SNMP, Cisco flaw and Smart Install points; the section also states the Poland attribution dispute and the French 'potentially' wording.

#14 · 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10 · "record summary "The hardware consoles have their own fixed versions, which the first version left out.""
  The record declares classification, verification, sourcing_note and summary changes and the section also corrects the attribution of the earlier-attack remark to Heise; the summary states neither.

#16 · 2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat · ""No cited page names government or diplomatic travellers as targets of this campaign, as first published.""
  Record-keeping narration that reads garbled ('as first published' attaches to the wrong verb). Say it once in the past tense, naming the statement replaced ("An earlier version said government and diplomatic staff were named targets; no source says so."). The record summary also omits this removal.

#18 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · ""and the action now asks for that review instead of removing every self-created account""
  The section narrates the edit of the action (check 10d) and repeats the action. Fix: delete the clause.

#19 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · "summary "(1.9.4 has no fixed build, so Acronis says to downgrade)""
  The fire removed "as of 2026-12-15" from this status, which can change. Restore a date ("as of <date>").

#20 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · "section 2026-12-27T15:05:03Z "Talos attributes the Qilin deployment to the actor it tracks as UAT-11988, whose later actions matched those of Qilin affiliates""
  Restates the 2026-09-13 section inside a correction about CVE-2026-20324 and the record summary does not state it. Cut it, or say what it corrects.

#21 · 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain · "section 2026-12-27T15:05:03Z "not to CVE-2026-86218, for which the urgent action first gave it ... before Hotfix 4""
  "for which the urgent action first gave it" reads as broken wording, and the chain that justifies the audit (CVE-2026-86206/86207) was closed by Hotfix 3, not Hotfix 4. Suggest: "... not to CVE-2026-86218, as the immediate-action text first said. Keep the account audit, since that chain was open until Hotfix 3."

### F18 Action-item discipline

#17 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · claim adbef3ab6c · "actions[0] "... review the accounts created since 2026-10-13 and every Okta Verify enrollment on them, and disable those that no known user can confirm.""
  (low confidence) Expel asks only to review ("review accounts created since October 13, 2026, and any Okta Verify enrollments on them") and names the sign as "New self-registered accounts that quickly enroll Okta Verify and start SSO sign-ins match what we saw". On a public self-registration org, 'no known user can confirm' would disable legitimate members, against the section's own "not suspect in themselves". Fix: disable those matching Expel's pattern.
  class: actions

### Verdict

NEEDS_FIXES (truth: 10, editorial: 3, advisory: 11)

Coverage: No missed angle found in shard s5 (whole-run checks 19 and 20 belong to s1).
Claims: 106 in scope, 106 with a verdict row (F18 1, F3 8, F4 2, ok 95)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  claim_id: 79b0207662
  url_or_quote: 'summary: "the finder has announced its proof of concept for when a fixed release is out"'
  summary: 'Planck announced the PoC but is not the finder. Its README (raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md): "This vulnerability was discovered by Prismiq Security, not by Planck Defense and Aerospace." VulnCheck credits "Prismiq Security, Ilia Ross, Jamie Cameron". Fix: "Planck, which built its own proof of concept, said it would publish it once a fixed release is out". The brief''s note calling it the finder''s repository is wrong too.'
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  claim_id: 6f72dd70b8
  url_or_quote: 'change line: "Install it now: the finder announced its proof of concept for when a fix exists."'
  summary: 'Same error on the most-read sentence: the announcing party is Planck, which states "This vulnerability was discovered by Prismiq Security, not by Planck Defense and Aerospace." Fix: replace "the finder" with "Planck".'
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  claim_id: 733691bed6
  url_or_quote: '"**Defender takeaway:** install 2.690 now, before the announced proof of concept appears, and keep Webmin off untrusted networks ([Webmin, 2026-12-25](.../webmin-2.690-and-usermin-2.590-released/))"'
  summary: 'The 2.690 release notes are a list of fixes; they say nothing about a proof of concept or about keeping Webmin off untrusted networks. Both are on Planck''s README ("Limit access to the Webmin port (10000 by default) to a VPN or trusted addresses."; the proof-of-concept banner). Fix: cite the README on this line (beside or instead of the release notes).'
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: '"The release also fixes a flaw where a logged-in user who opens a malicious link can have commands run as root ([Webmin, 2026-11-16](https://webmin.com/security/))"'
  summary: A clause about the 2.690 release is labelled with a date a month before that release. The label is the page's publication date and may stay, but the prose should name the day the page was read ("Webmin's security page, read 2026-12-27, lists ...").
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory
  claim_id: edd278cdd8
  url_or_quote: 'sourcing_note: "CERT Polska, the UK and the EU attribute it to FSB Centre 16"'
  summary: 'CERT Polska''s report never names FSB, Centre 16 or Russia; it says the infrastructure "shows a high degree of overlap with the infrastructure used by the activity cluster publicly known as ''Static Tundra'' (Cisco), ''Berserk Bear'' (CrowdStrike)...". BleepingComputer''s ''CERT-PL linked it to the Berserk Bear FSB hacking group'' is a link, not an attribution, and the entry''s own new section says "found a high overlap". Fix: "CERT Polska found infrastructure overlap with the Static Tundra/Berserk Bear cluster; the UK and the EU attribute it to FSB Centre 16".'
- code: F3
  category: claim-not-supported
  class: uncited
  entry: 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory
  claim_id: 393bb7c908
  url_or_quote: '"The advisory gives two example OIDs to watch: `1.3.6.1.4.1.9.9.96.1.1` ... and `1.3.6.1.4.1.9.9.96.1.1.1.1.5`"'
  summary: 'The next citation after this sentence is Cisco Talos, so it carries the sentence; the Talos page has no 1.3.6.1.4.1.9.9.96 OID at all. Only the joint advisory PDF has them ("Example OIDs include: 1.3.6.1.4.1.9.9.96.1.1 (Cisco Config Copy)"). Fix: cite the joint advisory at the end of this sentence.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory
  claim_id: ccff9001f9
  url_or_quote: '"ANSSI documents French Turla victims including Ministry of Armed Forces webmail accounts compromised since 2017, ... and an advanced-technology company in 2025 ... ([CERT-FR, 2026-07-13](https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/))"'
  summary: 'The cited HTML page (read raw) has only the sector list "ministries, entities in the diplomatic, defence, justice, and technology sectors"; no 2017, Moscow Embassy, 2019 or 2025 case. Those are in the report it links, https://www.cert.ssi.gouv.fr/uploads/CERTFR-2026-CTI-005.pdf, which for 2025 speaks of activity potentially linked to Turla against an "entity working on advanced technologies" (not a confirmed victim company). Fix: cite the PDF and say activity against an entity, not a victim company.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory
  claim_id: b74690f1ac
  url_or_quote: '"France links the 2025 technology-sector case to Turla only potentially ([CERT-FR, 2026-07-13](https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/))"'
  summary: 'The new correction cites the HTML page, which mentions neither 2025 nor ''potentially''. The statement is on page 4 of the linked PDF (/uploads/CERTFR-2026-CTI-005.pdf). Fix: cite the PDF.'
- code: F11
  category: editorial-advisory
  entry: 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory
  url_or_quote: record summary 2026-12-27T15:22:48Z vs section
  summary: The record summary states only the SNMP, Cisco flaw and Smart Install points; the section also states the Poland attribution dispute and the French 'potentially' wording.
- code: F3
  category: claim-not-supported
  class: uncited
  entry: 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10
  claim_id: 7e071ac8ba
  url_or_quote: '"NCSC Switzerland''s Cyber Security Hub relays Ubiquiti''s Security Advisory Bulletin 067 ([Ubiquiti, 2026-08-27](https://community.ui.com/releases/Security-Advisory-Bulletin-067/...))"'
  summary: 'This citation, added by the fire, is to a vendor page that serves a ''Loading Ubiquiti Community'' script shell (the sourcing_note says the bulletin could not be read), and a vendor bulletin cannot carry that NCSC relays it. Fix: cite https://security-hub.ncsc.admin.ch/#/posts/12880, which names the bulletin URL as its source advisory.'
- code: F8
  category: needs-more-research
  entry: 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10
  url_or_quote: 'cves[CVE-2026-77550].affected "Cloud Keys, NVRs, Dream Machines, Dream Routers, Cloud Gateways, Enterprise Fortress Gateway, Dream Wall and Express 7 before 5.1.31"; section: "Cloud Keys, network video recorders, Dream Machines, gateways, Dream Wall and Express 7"'
  summary: 'Heise lists "Enterprise Network Video Recorders, Enterprise Network Attached Storage, Dream Machines, Enterprise Firewall Core, Dream Routers, ..." before 5.1.31. Enterprise Network Attached Storage (5.1.31, separate from Network Attached Storage 5.1.32) and Enterprise Firewall Core are missing from the record and section, and the section drops Dream Routers, while saying the first version left console versions out. Decides who is exposed and which build to check. Fix: name them.'
- code: F8
  category: needs-more-research
  entry: 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10
  url_or_quote: 'actions[0] "Patch every UniFi OS Server, Protect, Talk, Access, Network and Connect deployment to the fixed releases now: ..."; body "Vendor patches are available for the full set"'
  summary: 'Connect gets no version, and no surface gives the fix for UniFi Enterprise Audio/Video Bridge although the entry names it affected. Heise: "Audio/Video Bridge vor Version 1.0.11 (CVE-2026-77552, CVSS 9.8)" (unauthenticated command injection), "Protect AI Key vor Version 2.2.6", "UID Enterprise Agent vor Version 1.62.1", "Connect Display Cast Pro vor Version 1.0.111", "Connect Application vor Version 3.24.22". A reader cannot tell the patched build for these. Fix: add them to the fixed-version sentence and Connect 3.24.22 to the action.'
- code: F9
  category: surface-contradiction
  entry: 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10
  url_or_quote: '"A further ten CVEs score 9.9–9.8 (CVSS 3.1)"'
  summary: (pre-existing) NCSC-CH scores CVE-2026-77539 9.1; Heise scores it 9.9, which would make eleven. The entry resolves the difference silently in favour of NCSC.
- code: F11
  category: editorial-advisory
  entry: 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10
  url_or_quote: record summary "The hardware consoles have their own fixed versions, which the first version left out."
  summary: The record declares classification, verification, sourcing_note and summary changes and the section also corrects the attribution of the earlier-attack remark to Heise; the summary states neither.
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat
  claim_id: 46e46f83ee
  url_or_quote: '"Microsoft calls the renewed activity consistent with reporting by Black Lotus Labs that several managed service providers for the hospitality sector are implicated"'
  summary: 'The page keeps a hedge the entry drops: "consistent with reporting from Black Lotus Labs suggesting that multiple hospitality managed service providers are implicated". Fix: "... Black Lotus Labs reporting suggesting that several ... are implicated".'
- code: F11
  category: editorial-advisory
  entry: 2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat
  url_or_quote: '"No cited page names government or diplomatic travellers as targets of this campaign, as first published."'
  summary: Record-keeping narration that reads garbled ('as first published' attaches to the wrong verb). Say it once in the past tense, naming the statement replaced ("An earlier version said government and diplomatic staff were named targets; no source says so."). The record summary also omits this removal.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  claim_id: adbef3ab6c
  url_or_quote: actions[0] "... review the accounts created since 2026-10-13 and every Okta Verify enrollment on them, and disable those that no known user can confirm."
  summary: '(low confidence) Expel asks only to review ("review accounts created since October 13, 2026, and any Okta Verify enrollments on them") and names the sign as "New self-registered accounts that quickly enroll Okta Verify and start SSO sign-ins match what we saw". On a public self-registration org, ''no known user can confirm'' would disable legitimate members, against the section''s own "not suspect in themselves". Fix: disable those matching Expel''s pattern.'
- code: F11
  category: editorial-advisory
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  url_or_quote: '"and the action now asks for that review instead of removing every self-created account"'
  summary: 'The section narrates the edit of the action (check 10d) and repeats the action. Fix: delete the clause.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  url_or_quote: summary "(1.9.4 has no fixed build, so Acronis says to downgrade)"
  summary: The fire removed "as of 2026-12-15" from this status, which can change. Restore a date ("as of <date>").
- code: F11
  category: editorial-advisory
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  url_or_quote: section 2026-12-27T15:05:03Z "Talos attributes the Qilin deployment to the actor it tracks as UAT-11988, whose later actions matched those of Qilin affiliates"
  summary: Restates the 2026-09-13 section inside a correction about CVE-2026-20324 and the record summary does not state it. Cut it, or say what it corrects.
- code: F11
  category: editorial-advisory
  entry: 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain
  url_or_quote: section 2026-12-27T15:05:03Z "not to CVE-2026-86218, for which the urgent action first gave it ... before Hotfix 4"
  summary: '"for which the urgent action first gave it" reads as broken wording, and the chain that justifies the audit (CVE-2026-86206/86207) was closed by Hotfix 3, not Hotfix 4. Suggest: "... not to CVE-2026-86218, as the immediate-action text first said. Keep the account audit, since that chain was open until Hotfix 3."'
- code: F9
  category: surface-contradiction
  entry: 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil
  url_or_quote: summary "Operators phone a target impersonating their named manager (spoofed caller-ID), walk them through an Entra ID device-code sign-in"; title "pairs manager-impersonation vishing with device-code phishing"; Triage "an unfamiliar manager-impersonation call, then a device-code sign-in"
  summary: 'The new section says "The impersonation of the target''s own manager is documented for one confirmed call, not for every case." The summary, title and Triage still give it as the method and as the first step of the detection sequence, so a hunt that requires that call misses other cases (ReliaQuest: "Where vishing wasn''t confirmed, social engineering remains the working hypothesis"). Fix: word them as ''in one confirmed case'' and drop the call from the required sequence.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil
  claim_id: 270e8fcfa8
  url_or_quote: '"All details come from ReliaQuest, and other coverage relays them ([ReliaQuest, 2026-07-08](https://reliaquest.com/blog/threat-spotlight-helix-new-name-in-data-extortion-ecosystem))"'
  summary: 'ReliaQuest''s post carries no statement that other coverage relays its details; the relay is BleepingComputer''s, not cited here. The sourcing_note already says it. Fix: delete the sentence (it is provenance narration) or cite BleepingComputer.'
- code: F3
  category: claim-not-supported
  entry: 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil
  url_or_quote: '"In one confirmed case the operator impersonated the target''s actual manager by name on a spoofed caller-ID and talked them through entering a device code into Chrome"'
  summary: '(low confidence) The confirmed case reads "the caller impersonated the target user''s manager and walked them through entering a device code into Chrome"; caller-ID spoofing by name is a separate general remark ("we''ve even seen the group spoof a target''s direct manager by name on caller ID"), and BleepingComputer says "In some cases". The entry binds both to one call. Fix: say the group has been seen spoofing the manager on caller ID, separately from the confirmed case.'
```

## Retro

The CERT-FR HTML page carries only a summary; finding that the details sit in the linked PDF cost several reads because the PDF cache decode was garbled.
cves[] rows marked cve_uncached (CVE-2026-20324) carried the id in the raw advisory page, so the flag cost a fresh fetch for nothing.
A scope row naming, per claim, the citation that covers it in the paragraph would settle 'covered' adjacency calls without opening the entry.
