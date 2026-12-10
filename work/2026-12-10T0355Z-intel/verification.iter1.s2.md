**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T05:10:42Z · ended_at=2026-12-10T05:18:38Z · duration_seconds=476

## Verification report: 2026-12-10T0355Z-intel (iter1.s2, role first)

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 579d52564c · "Exchange OWA, SharePoint, RD Web Access and WSUS included ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024))"
  CERT-EU says only 'Applications built on ASP.NET for .NET Framework, including Microsoft Exchange Server and SharePoint Server, run on the affected platform'; it names neither Outlook on the web, RD Web Access nor WSUS. Huntress carries those: 'Reports name Exchange (Outlook on the web), RD Web Access, WSUS and Citrix portals among the exposed products'. Cite Huntress for RD Web Access, WSUS and OWA (or drop them from the CERT-EU clause); the same list sits in summary, immediate_action and actions[0].
  class: scope

#2 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim fb06a74e6d · "check each host that was unpatched and reachable after exploitation began on 2026-12-09 ... ([CERT-EU, 2026-12-09])"
  CERT-EU gives no date for the start of exploitation ('Searchlight Cyber ... has since reported that ... GreyNoise recorded in-the-wild exploitation') and asks for checks on servers 'reachable from untrusted networks ... before the updates were applied'. The 2026-12-09 start is Huntress's ('The Huntress SOC observed exploitation starting on December 9') and VulnCheck's; cite them. The exposure window is also inconsistent inside the entry: summary says 'any host exposed since 2026-12-08', immediate_action and actions[1] say 'unpatched and reachable after 2026-12-09', which read literally excludes 12-09, the day exploitation was first seen; align all three (for example 'since 2026-12-08').
  class: date

#5 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · claim c35e056755 · "Limes also reports that on 5 December a source opened a CODESYS channel on a honeypot ... and that it knows of no confirmed exploitation in the wild"
  The changelog dates the 'no confirmed exploitation in the wild known' statement to its 4 December 2026 'Threat intel page published' item ('Two public proofs of concept for CVE-2026-127148 are on GitHub; no confirmed exploitation in the wild known.'), one day before the 5 December honeypot item. The sentence puts it after the honeypot observation, undated, as if Limes's position as of the 9 December revision. State it 'as of 4 December' (status that can change reads 'as of <date>').
  class: exploitation

#6 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · claim c0d374163e · "Schneider Electric lists Modicon M241, M251, M262, M660 and PacDrive 3 LMC as affected ... Limes reports that a source passed the CODESYS protocol handshake on a honeypot on 5 December and knows of no confirmed exploitation."
  Two gaps against the section it summarises. (1) Same undated 'no confirmed exploitation' as the section: the changelog dates it 4 December, before the 5 December honeypot item. (2) 'Schneider Electric lists ...' drops the relay that the section states ('Limes's changelog reports that Schneider Electric published advisory SEVD-2026-341-01'); the Schneider advisory itself was not read, so the record should say Limes reports Schneider's list.
  class: exploitation

#8 · 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · claim 16fa5bad93 · "spouses and partners in particular; ... for pensioners, bank details (IBAN), civil status and details of spouses, partners and children where reported to Publica"
  The answer says 'insbesondere Ehepartnerinnen und Ehepartner' (spouses), not partners. It also writes 'bei rentenbeziehenden Personen' twice in the data list ('bei rentenbeziehenden Personen Bankverbindungen (IBAN), der Zivilstand sowie Angaben zu Ehepartnern, Lebenspartnern und bei rentenbeziehenden Personen zu deren Kindern'), so the pensioner qualifier reads as scoping the IBAN and, the second time, the children, not civil status and spouse or partner details, which Publica's own page of 2026-10-08 also lists without a pensioner limit; the entry's 'for pensioners' covers all four. Narrow the scope word to what the German carries. (The scoping part is a reading of an ambiguous sentence; the 'partners in particular' part is plain.)
  class: scope

#9 · 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · claim 16afe8e205 · "Publica's analyses showed it was only pseudonymised and not fully anonymised"
  (low confidence) The answer says 'Die Analysen zeigten jedoch, dass die Daten lediglich pseudonymisiert und nicht vollständig anonymisiert wurden' without saying whose analyses, and the next sentence says Publica 'hatte den von der Softwarelieferantin bestätigten Anonymisierungsvorgang der Daten technisch nicht überprüft'. Attributing the analyses to Publica is the entry's reading; say 'analyses showed' or name the source the answer names.
  class: attribution

#10 · 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · claim 0569a328b1 · "says Publica's analyses found the test data only pseudonymised, not anonymised as the supplier had stated"
  (low confidence) The record summary repeats 'Publica's analyses' for 'Die Analysen zeigten jedoch ...', which the answer does not attribute to Publica; change with the section.
  class: attribution

#15 · 2026-11-25/greynoise-gt13-check-point-management-servers · claim f89651e236 · "it does not say which of them reached a victim"
  (low confidence) The post's timeline puts CVE-2024-21893 among the exploit scripts the actor ran against Victim A: 'The actor uses exploit scripts against multiple target servers in the Victim A environment.' followed by CVE-2020-1472, CVE-2023-4966, CVE-2024-21893, CVE-2021-26855/34473 and CVE-2021-21972. No success is stated, but the post does tie that CVE to target servers of a victim, so 'does not say which of them reached a victim' is wrong for it; 'without saying which succeeded' would hold.
  class: exploitation

#16 · 2026-11-25/greynoise-gt13-check-point-management-servers · claim 7b1b6df628 · "without saying which reached a victim"
  (low confidence) Same wording as the section: the post's Victim A timeline lists CVE-2024-21893 among exploit scripts run against target servers; change with the section.
  class: exploitation

### F8 Needs more research

#3 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "**Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope whatever application sits on top"
  Both Huntress and watchTowr state an exploitation prerequisite the Exposure line drops: Huntress 'Reports also say the exploit needs legacy path handling, which is on for a default web.config and for applications that target a framework older than 4.6.2'; watchTowr 'Legacy path handling is currently believed to be a requirement for exploitation to be possible'. Huntress also lists interim mitigations for hosts that cannot patch today ('Disable legacy path handling ... or configure the app to target .NET Framework 4.6.2 or later'; WAF rules; CERT-EU: removing ASP.NET from IIS where not needed). A source supported the field and it dropped out; add the prerequisite and one line on interim measures.
  class: scope

#13 · 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · "fixed: "15.84.7 (Windows, Linux, macOS desktop clients, Windows ARM); 15.84.325 (Quick Support Android); 15.84.419 (Quick Support iOS); 15.84.326 (Host Android); 15.64.12 (v15.64 for Windows 7 and 8); 14.7.48883 (v14.7)""
  The bulletin's fixed-version table also lists TeamViewer Assist AR (Pilot) 15.84.322 Android and 15.84.425 iOS, Assist AR Smartglasses 15.84.317, Android TeamViewerSDK 15.84.316 and the v13.2 clients (Windows 13.2.36233, Linux 13.2.154025, macOS 13.2.154024). The cves[].affected text names Assist AR and the Android SDK but fixed gives no build for them, v13.2 appears in neither field, and 15.84.326 is in fixed but not in the body prose. A responder with Assist AR or a 13.2 client finds no fixed build; add them to fixed and the body.
  class: version

### F11 Editorial / less-is-more flags

#4 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "techniques: [T1190, T1059.003, T1552.001, T1552.005, T1505.003]"
  Huntress states cryptominer deployment ('the deployment of cryptominers and other malware', XMRig, a Rust Stratum relay) and a PowerShell reverse shell on a domain controller, but techniques[] carries no T1496.001 (Compute Hijacking) and no T1059.001; a clearly described behavior with no id.

#17 · 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · "entities: []"
  The registry holds product:teamviewer-full-client, product:teamviewer-host, product:teamviewer-portable and product:teamviewer-quick-support, the four products affected_products names; with no entity keys a later TeamViewer update or dedup lookup cannot find this entry.

### F12 Single-source item without its flag

#12 · 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · claim a3e5105476 · "verification: multi-source (sourcing_note: "TeamViewer's bulletin is the only source for the flaw ... BleepingComputer relays the vendor's statements")"
  BleepingComputer quotes the bulletin ('"A critical vulnerability chain in TeamViewer clients, reported through our bug bounty program, has been fixed.') and adds only a characterisation; the entry's own sourcing_note says the bulletin is the only source. Independent lookers: one. Set verification to single-source (keep classification 2) or add a second independent primary.

### F14 Quantifier without source

#7 · 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · claim 4610107aa7 · "gives the first official account of what left the supplier"
  The Parliament record carries no 'first' ('Nach aktuellem Kenntnisstand geht Publica davon aus, dass Personendaten aus der Testumgebung ihrer Softwarelieferantin abgeflossen sind. Der Umfang ist noch in Abklärung.'), and the entry's own history contradicts it: Publica's page of 2026-10-08 already listed the data that could be affected and said personal data 'presumably left', and the Confederation's release of the same day headlined 'data outflow confirmed'. Drop 'first official account' (for example 'gives the Federal Council's account').
  class: scope

#11 · 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · claim 0aff908302 · "every installed TeamViewer client below the fixed build is affected, whatever its configuration; ... so an unpatched endpoint in regular remote-support use is the exposed case"
  Neither the bulletin ('A vulnerability chain in TeamViewer clients could allow an attacker to execute code over a network') nor BleepingComputer ('this maximum-severity vulnerability affects TeamViewer Remote, TeamViewer Tensor, and TeamViewer ONE') says anything about configuration, so 'whatever its configuration' is the entry's inference from silence; 'is the exposed case' is likewise the entry's reading of the server-side measure, not a statement of either page. Drop 'whatever its configuration' and mark the last clause as the entry's inference or remove it.
  class: scope

### F16 Org-triage or priority miscalibration

#14 · 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw · claim 01c0e2abfc · "priority: high (exploit attempts reported by the vendor, unauthenticated, network, PAN-OS firewalls and Panorama)"
  The advisory carries 'ATTACKED', AV:N/PR:N, 'Severity: HIGH, Suggested Urgency: HIGHEST' and 'Palo Alto Networks has become aware of exploit attempts on unpatched PAN-OS devices without mitigations applied', first published 2026-12-09, on widely deployed edge and management infrastructure with no default mitigation on supported builds (only Prisma Access gets one). That is the exploited, unauthenticated, network, edge pattern the bar sets at `critical`; `high` on it is F16. Counterweights the author may weigh: reachable only with an active SAML profile and the stated impact is DoS plus internal requests, not code execution.

### Verdict

NEEDS_FIXES (truth: 7, editorial: 4, advisory: 6)

Coverage: no missed angle found (shard s2; whole-run checks 19 and 20 belong to s1)
Claims: 71 in scope, 71 with a verdict row (F12 1, F14 2, F16 1, F3 9, ok 58)

### Findings summary (machine-readable)

```yaml
[
 {
  "code": "F3",
  "category": "claim-not-supported",
  "class": "scope",
  "entry": "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net",
  "claim_id": "579d52564c",
  "url_or_quote": "Exchange OWA, SharePoint, RD Web Access and WSUS included ([CERT-EU, 2026-12-09](https://cert.europa.eu/publications/security-advisories/2026-024))",
  "summary": "CERT-EU says only 'Applications built on ASP.NET for .NET Framework, including Microsoft Exchange Server and SharePoint Server, run on the affected platform'; it names neither Outlook on the web, RD Web Access nor WSUS. Huntress carries those: 'Reports name Exchange (Outlook on the web), RD Web Access, WSUS and Citrix portals among the exposed products'. Cite Huntress for RD Web Access, WSUS and OWA (or drop them from the CERT-EU clause); the same list sits in summary, immediate_action and actions[0]."
 },
 {
  "code": "F3",
  "category": "claim-not-supported",
  "class": "date",
  "entry": "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net",
  "claim_id": "fb06a74e6d",
  "url_or_quote": "check each host that was unpatched and reachable after exploitation began on 2026-12-09 ... ([CERT-EU, 2026-12-09])",
  "summary": "CERT-EU gives no date for the start of exploitation ('Searchlight Cyber ... has since reported that ... GreyNoise recorded in-the-wild exploitation') and asks for checks on servers 'reachable from untrusted networks ... before the updates were applied'. The 2026-12-09 start is Huntress's ('The Huntress SOC observed exploitation starting on December 9') and VulnCheck's; cite them. The exposure window is also inconsistent inside the entry: summary says 'any host exposed since 2026-12-08', immediate_action and actions[1] say 'unpatched and reachable after 2026-12-09', which read literally excludes 12-09, the day exploitation was first seen; align all three (for example 'since 2026-12-08')."
 },
 {
  "code": "F8",
  "category": "needs-more-research",
  "class": "scope",
  "entry": "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net",
  "url_or_quote": "**Exposure:** every IIS host serving classic ASP.NET on .NET Framework 3.5 or 4.6.2 to 4.8.1 is in scope whatever application sits on top",
  "summary": "Both Huntress and watchTowr state an exploitation prerequisite the Exposure line drops: Huntress 'Reports also say the exploit needs legacy path handling, which is on for a default web.config and for applications that target a framework older than 4.6.2'; watchTowr 'Legacy path handling is currently believed to be a requirement for exploitation to be possible'. Huntress also lists interim mitigations for hosts that cannot patch today ('Disable legacy path handling ... or configure the app to target .NET Framework 4.6.2 or later'; WAF rules; CERT-EU: removing ASP.NET from IIS where not needed). A source supported the field and it dropped out; add the prerequisite and one line on interim measures."
 },
 {
  "code": "F11",
  "category": "editorial-advisory",
  "entry": "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net",
  "url_or_quote": "techniques: [T1190, T1059.003, T1552.001, T1552.005, T1505.003]",
  "summary": "Huntress states cryptominer deployment ('the deployment of cryptominers and other malware', XMRig, a Rust Stratum relay) and a PowerShell reverse shell on a domain controller, but techniques[] carries no T1496.001 (Compute Hijacking) and no T1059.001; a clearly described behavior with no id."
 },
 {
  "code": "F3",
  "category": "claim-not-supported",
  "class": "exploitation",
  "entry": "2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol",
  "claim_id": "c35e056755",
  "url_or_quote": "Limes also reports that on 5 December a source opened a CODESYS channel on a honeypot ... and that it knows of no confirmed exploitation in the wild",
  "summary": "The changelog dates the 'no confirmed exploitation in the wild known' statement to its 4 December 2026 'Threat intel page published' item ('Two public proofs of concept for CVE-2026-127148 are on GitHub; no confirmed exploitation in the wild known.'), one day before the 5 December honeypot item. The sentence puts it after the honeypot observation, undated, as if Limes's position as of the 9 December revision. State it 'as of 4 December' (status that can change reads 'as of <date>')."
 },
 {
  "code": "F3",
  "category": "claim-not-supported",
  "class": "exploitation",
  "entry": "2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol",
  "claim_id": "c0d374163e",
  "url_or_quote": "Schneider Electric lists Modicon M241, M251, M262, M660 and PacDrive 3 LMC as affected ... Limes reports that a source passed the CODESYS protocol handshake on a honeypot on 5 December and knows of no confirmed exploitation.",
  "summary": "Two gaps against the section it summarises. (1) Same undated 'no confirmed exploitation' as the section: the changelog dates it 4 December, before the 5 December honeypot item. (2) 'Schneider Electric lists ...' drops the relay that the section states ('Limes's changelog reports that Schneider Electric published advisory SEVD-2026-341-01'); the Schneider advisory itself was not read, so the record should say Limes reports Schneider's list."
 },
 {
  "code": "F14",
  "category": "quantifier-without-source",
  "class": "scope",
  "entry": "2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow",
  "claim_id": "4610107aa7",
  "url_or_quote": "gives the first official account of what left the supplier",
  "summary": "The Parliament record carries no 'first' ('Nach aktuellem Kenntnisstand geht Publica davon aus, dass Personendaten aus der Testumgebung ihrer Softwarelieferantin abgeflossen sind. Der Umfang ist noch in Abklärung.'), and the entry's own history contradicts it: Publica's page of 2026-10-08 already listed the data that could be affected and said personal data 'presumably left', and the Confederation's release of the same day headlined 'data outflow confirmed'. Drop 'first official account' (for example 'gives the Federal Council's account')."
 },
 {
  "code": "F3",
  "category": "claim-not-supported",
  "class": "scope",
  "entry": "2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow",
  "claim_id": "16fa5bad93",
  "url_or_quote": "spouses and partners in particular; ... for pensioners, bank details (IBAN), civil status and details of spouses, partners and children where reported to Publica",
  "summary": "The answer says 'insbesondere Ehepartnerinnen und Ehepartner' (spouses), not partners. It also writes 'bei rentenbeziehenden Personen' twice in the data list ('bei rentenbeziehenden Personen Bankverbindungen (IBAN), der Zivilstand sowie Angaben zu Ehepartnern, Lebenspartnern und bei rentenbeziehenden Personen zu deren Kindern'), so the pensioner qualifier reads as scoping the IBAN and, the second time, the children, not civil status and spouse or partner details, which Publica's own page of 2026-10-08 also lists without a pensioner limit; the entry's 'for pensioners' covers all four. Narrow the scope word to what the German carries. (The scoping part is a reading of an ambiguous sentence; the 'partners in particular' part is plain.)"
 },
 {
  "code": "F3",
  "category": "claim-not-supported",
  "class": "attribution",
  "entry": "2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow",
  "claim_id": "16afe8e205",
  "url_or_quote": "Publica's analyses showed it was only pseudonymised and not fully anonymised",
  "summary": "(low confidence) The answer says 'Die Analysen zeigten jedoch, dass die Daten lediglich pseudonymisiert und nicht vollständig anonymisiert wurden' without saying whose analyses, and the next sentence says Publica 'hatte den von der Softwarelieferantin bestätigten Anonymisierungsvorgang der Daten technisch nicht überprüft'. Attributing the analyses to Publica is the entry's reading; say 'analyses showed' or name the source the answer names."
 },
 {
  "code": "F3",
  "category": "claim-not-supported",
  "class": "attribution",
  "entry": "2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow",
  "claim_id": "0569a328b1",
  "url_or_quote": "says Publica's analyses found the test data only pseudonymised, not anonymised as the supplier had stated",
  "summary": "(low confidence) The record summary repeats 'Publica's analyses' for 'Die Analysen zeigten jedoch ...', which the answer does not attribute to Publica; change with the section."
 },
 {
  "code": "F14",
  "category": "quantifier-without-source",
  "class": "scope",
  "entry": "2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution",
  "claim_id": "0aff908302",
  "url_or_quote": "every installed TeamViewer client below the fixed build is affected, whatever its configuration; ... so an unpatched endpoint in regular remote-support use is the exposed case",
  "summary": "Neither the bulletin ('A vulnerability chain in TeamViewer clients could allow an attacker to execute code over a network') nor BleepingComputer ('this maximum-severity vulnerability affects TeamViewer Remote, TeamViewer Tensor, and TeamViewer ONE') says anything about configuration, so 'whatever its configuration' is the entry's inference from silence; 'is the exposed case' is likewise the entry's reading of the server-side measure, not a statement of either page. Drop 'whatever its configuration' and mark the last clause as the entry's inference or remove it."
 },
 {
  "code": "F12",
  "category": "single-source-flag-missing",
  "entry": "2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution",
  "claim_id": "a3e5105476",
  "url_or_quote": "verification: multi-source (sourcing_note: \"TeamViewer's bulletin is the only source for the flaw ... BleepingComputer relays the vendor's statements\")",
  "summary": "BleepingComputer quotes the bulletin ('\"A critical vulnerability chain in TeamViewer clients, reported through our bug bounty program, has been fixed.') and adds only a characterisation; the entry's own sourcing_note says the bulletin is the only source. Independent lookers: one. Set verification to single-source (keep classification 2) or add a second independent primary."
 },
 {
  "code": "F8",
  "category": "needs-more-research",
  "class": "version",
  "entry": "2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution",
  "url_or_quote": "fixed: \"15.84.7 (Windows, Linux, macOS desktop clients, Windows ARM); 15.84.325 (Quick Support Android); 15.84.419 (Quick Support iOS); 15.84.326 (Host Android); 15.64.12 (v15.64 for Windows 7 and 8); 14.7.48883 (v14.7)\"",
  "summary": "The bulletin's fixed-version table also lists TeamViewer Assist AR (Pilot) 15.84.322 Android and 15.84.425 iOS, Assist AR Smartglasses 15.84.317, Android TeamViewerSDK 15.84.316 and the v13.2 clients (Windows 13.2.36233, Linux 13.2.154025, macOS 13.2.154024). The cves[].affected text names Assist AR and the Android SDK but fixed gives no build for them, v13.2 appears in neither field, and 15.84.326 is in fixed but not in the body prose. A responder with Assist AR or a 13.2 client finds no fixed build; add them to fixed and the body."
 },
 {
  "code": "F16",
  "category": "org-triage",
  "entry": "2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw",
  "claim_id": "01c0e2abfc",
  "url_or_quote": "priority: high (exploit attempts reported by the vendor, unauthenticated, network, PAN-OS firewalls and Panorama)",
  "summary": "The advisory carries 'ATTACKED', AV:N/PR:N, 'Severity: HIGH, Suggested Urgency: HIGHEST' and 'Palo Alto Networks has become aware of exploit attempts on unpatched PAN-OS devices without mitigations applied', first published 2026-12-09, on widely deployed edge and management infrastructure with no default mitigation on supported builds (only Prisma Access gets one). That is the exploited, unauthenticated, network, edge pattern the bar sets at `critical`; `high` on it is F16. Counterweights the author may weigh: reachable only with an active SAML profile and the stated impact is DoS plus internal requests, not code execution."
 },
 {
  "code": "F3",
  "category": "claim-not-supported",
  "class": "exploitation",
  "entry": "2026-11-25/greynoise-gt13-check-point-management-servers",
  "claim_id": "f89651e236",
  "url_or_quote": "it does not say which of them reached a victim",
  "summary": "(low confidence) The post's timeline puts CVE-2024-21893 among the exploit scripts the actor ran against Victim A: 'The actor uses exploit scripts against multiple target servers in the Victim A environment.' followed by CVE-2020-1472, CVE-2023-4966, CVE-2024-21893, CVE-2021-26855/34473 and CVE-2021-21972. No success is stated, but the post does tie that CVE to target servers of a victim, so 'does not say which of them reached a victim' is wrong for it; 'without saying which succeeded' would hold."
 },
 {
  "code": "F3",
  "category": "claim-not-supported",
  "class": "exploitation",
  "entry": "2026-11-25/greynoise-gt13-check-point-management-servers",
  "claim_id": "7b1b6df628",
  "url_or_quote": "without saying which reached a victim",
  "summary": "(low confidence) Same wording as the section: the post's Victim A timeline lists CVE-2024-21893 among exploit scripts run against target servers; change with the section."
 },
 {
  "code": "F11",
  "category": "editorial-advisory",
  "entry": "2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution",
  "url_or_quote": "entities: []",
  "summary": "The registry holds product:teamviewer-full-client, product:teamviewer-host, product:teamviewer-portable and product:teamviewer-quick-support, the four products affected_products names; with no entity keys a later TeamViewer update or dedup lookup cannot find this entry."
 }
]
```

## Retro

Scope rows for the CODESYS and Limes changelog claims point to the page extract, which drops the per-item dates; the item dates (4, 5 and 9 December) were only in the raw html, so a date-labelled passage per changelog item would save a read.
OData JSON extract of the Parliament record carries unicode escapes, which makes verbatim passages for German text awkward; a decoded copy in the body would help.
none beyond the above
