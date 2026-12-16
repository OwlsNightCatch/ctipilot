**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:00:52Z · ended_at=2026-12-16T05:06:49Z · duration_seconds=357

## Verification report: 2026-12-16T0355Z-intel (iter1.s6, role first)

### F3 Citation does not support the claim

#2 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim c0132f186f · "Active Directory queries sourced from its address, which Sophos found on compromised FMCs"
  Sophos (https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink) says the attackers 'conducted internal discovery by probing internal Active Directory accounts' and that 'Network telemetry did not indicate if Cyclops Blink or Chisel enabled the post-compromise activity'. It never says the AD queries were sourced from the FMC address. Also, a configured FMC realm queries AD as normal operation (see the F13 finding), so this check needs a discriminator or should be cut to the local-account and crontab artifacts Sophos did find on the appliances.
  class: actions

#3 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 7d792e4f28 · "since Sophos found actors moving from such appliances into Active Directory"
  Sophos says: 'Network telemetry did not indicate if Cyclops Blink or Chisel enabled the post-compromise activity, so it is possible the threat actors used alternative backdoor access channels.' The page does not show movement from the appliances into AD, and the entry's own new section says 'Sophos saw no telemetry showing whether the implant or the tunnel enabled that movement'. Reword to what Sophos found (a local account, cron persistence and beaconing on the FMCs, and domain compromise on the same estate with the path unknown).
  class: scope

#6 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 4d4231a3f4 · "The separate static low-privilege credential flaw CVE-2026-20316 on the same web interface is also KEV-listed, and Cisco says it can be used with other Cisco Secure FMC Software vulnerabilities to elevate privileges ([Cisco PSIRT, 2026-08-03]"
  The cited Cisco advisory (cisco-sa-fmc-static-cred-BET3Cjh) carries the 'used with other Cisco Secure FMC Software vulnerabilities to elevate privileges' clause but says nothing about CISA's KEV listing (it says 'In July 2026, the Cisco PSIRT became aware of active exploitation'). The KEV fact is true (cisa-kev: CVE-2026-20316 added 2026-07-29) but needs its own inline citation to the KEV catalogue or the earlier entry.
  class: exploitation

#7 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 4d4231a3f4 · "[Cisco PSIRT, 2026-08-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-static-cred-BET3Cjh)"
  The page prints 'First Published: 2026 July 29 16:00 GMT' (Last Updated 2026 September 16); 2026-08-03 is only the date of revision 1.2 in its revision table. A page revised in place keeps its publication date as the label (2026-07-29). The same 2026-08-03 label sits on the sources[] record.
  class: date

#9 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · claim 577853f63b · "([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639))"
  (low confidence) The advisory prints 'Issue Date: 2026-11-18' and 'Initial Publication Date 18 November 2026' (Updated on 2026-12-15), one day before the 2026-11-19 label. The label recurs on the sources[] record. One day may be an earlier-revision convention, so the main agent should re-read the page header before changing it.
  class: date

### F4 Unsupported / hallucinated facts

#1 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · "cves[CVE-2026-114938].fixed: "HPE has fixed builds for AirWave 8.3.0.8 and SD-WAN Orchestrator 9.7.2.41110 and 9.7.1.42066, a ClearPass 6.14.1-HF3 fix expected 2026-12-01, and no date for its other listed products""
  Superseded by this fire's own section (check 10g). The HPE bulletin (https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05193.txt, Revision 2, 2026-Dec-15) now lists COP 2.5.8.13 and 3.0.4.5, NetEdit 2.20.0, AirWave 8.3.0.8, a ClearPass 6.14.1 Hotfix Patch, Intune-Scep 1.8.0 and Orchestrator builds as fixed, and only ALE 5.2.1 carries (ETA: TBD). The cves fixed text still says HPE has no date for its other products and a ClearPass fix is expected 2026-12-01. The record's fields name only body. Update cves[].fixed to the bulletin's resolution list and declare cves in the record's fields.
  class: fix

### F5 Claims missing inline citation

#8 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 7c910f62c1 · "CISA's KEV addition on 2026-09-09 (see the update below) confirmed active exploitation of this CVE."
  The fact is true (cisa-kev: CVE-2026-20079 added 2026-09-09) but the sentence carries no inline citation, and the 2026-09-10 section it points to has none either. Cite the KEV catalogue (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json, already in sources[]) inline.
  class: uncited

### F11 Editorial / less-is-more flags

#10 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · "(the 2026-11-26 update gave 6.14.1-HF3, expected on 2026-12-01)"
  This fire deleted the sentence 'Fixed builds are AirWave 8.3.0.8 and above, ... ClearPass 6.14.1-HF3 (expected 2026-12-01); Central On-Premises 2.5.8 build 13, NetEdit 2.19.1, ... have no date yet' from the dated 2026-11-26 section, yet the new section points to that update for 6.14.1-HF3. The 2026-11-26 section no longer carries HF3 (only its record summary says a ClearPass fix was expected 2026-12-01). Either restore the sentence in the dated section, which records what that update said, or drop the parenthetical.

### F13 Analytical link as fact

#4 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 8876544c4d · "A cron entry on an FMC that no administrator wrote, and an FMC address that queries Active Directory, are therefore compromise indicators on their own."
  No cited page states this. Sophos lists specific crontab entries and AD probing by the attackers but gives no baseline. Cisco's own documentation (https://docs.manage.security.cisco.com/t_synchronize-users-and-groups_2.html) says 'the Firewall Management Center queries the realms and directories you configured for groups and users in those groups', so an FMC that queries AD is normal wherever a realm is configured and is not an indicator on its own. Drop the AD clause or give the discriminator (a query source or account no configured realm explains); soften the cron clause to the specific entries Sophos describes.
  class: scope

#5 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim d4ff09a2fe · "On the same estate they fetched an open-source tunnelling tool with wget, probed internal Active Directory accounts and moved laterally into critical domain infrastructure"
  The preceding sentence's actors (account creation, beaconing to the download address) are carried over as 'they'. Sophos says: 'Evidence indicated that other threat actors obtained access to the compromised FMC devices. However, a direct link to the Cyclops Blink activity was difficult to establish ... threat actors used Wget to download a copy of the open-source Chisel tunneling tool ... to one FMC device.' The page does not place the Chisel download on the same FMC or estate as the account-creation activity, nor tie the actors together. Write 'other threat actors, whom Sophos could not tie to the Cyclops Blink activity' and drop 'on the same estate' unless the page ties them.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 7, editorial: 1, advisory: 2)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 41 in scope, 41 with a verdict row (F13 2, F3 4, F5 1, ok 34)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  url_or_quote: "cves[CVE-2026-114938].fixed: \"HPE has fixed builds for AirWave 8.3.0.8 and SD-WAN Orchestrator 9.7.2.41110 and 9.7.1.42066, a ClearPass 6.14.1-HF3 fix expected 2026-12-01, and no date for its other listed products\""
  summary: "Superseded by this fire's own section (check 10g). The HPE bulletin (https://csaf.arubanetworking.hpe.com/2026/hpe_networking_-_hpesbnw05193.txt, Revision 2, 2026-Dec-15) now lists COP 2.5.8.13 and 3.0.4.5, NetEdit 2.20.0, AirWave 8.3.0.8, a ClearPass 6.14.1 Hotfix Patch, Intune-Scep 1.8.0 and Orchestrator builds as fixed, and only ALE 5.2.1 carries (ETA: TBD). The cves fixed text still says HPE has no date for its other products and a ClearPass fix is expected 2026-12-01. The record's fields name only body. Update cves[].fixed to the bulletin's resolution list and declare cves in the record's fields."
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "c0132f186f"
  url_or_quote: "Active Directory queries sourced from its address, which Sophos found on compromised FMCs"
  summary: "Sophos (https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink) says the attackers 'conducted internal discovery by probing internal Active Directory accounts' and that 'Network telemetry did not indicate if Cyclops Blink or Chisel enabled the post-compromise activity'. It never says the AD queries were sourced from the FMC address. Also, a configured FMC realm queries AD as normal operation (see the F13 finding), so this check needs a discriminator or should be cut to the local-account and crontab artifacts Sophos did find on the appliances."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "7d792e4f28"
  url_or_quote: "since Sophos found actors moving from such appliances into Active Directory"
  summary: "Sophos says: 'Network telemetry did not indicate if Cyclops Blink or Chisel enabled the post-compromise activity, so it is possible the threat actors used alternative backdoor access channels.' The page does not show movement from the appliances into AD, and the entry's own new section says 'Sophos saw no telemetry showing whether the implant or the tunnel enabled that movement'. Reword to what Sophos found (a local account, cron persistence and beaconing on the FMCs, and domain compromise on the same estate with the path unknown)."
- code: F13
  category: analytical-link-as-fact
  class: scope
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "8876544c4d"
  url_or_quote: "A cron entry on an FMC that no administrator wrote, and an FMC address that queries Active Directory, are therefore compromise indicators on their own."
  summary: "No cited page states this. Sophos lists specific crontab entries and AD probing by the attackers but gives no baseline. Cisco's own documentation (https://docs.manage.security.cisco.com/t_synchronize-users-and-groups_2.html) says 'the Firewall Management Center queries the realms and directories you configured for groups and users in those groups', so an FMC that queries AD is normal wherever a realm is configured and is not an indicator on its own. Drop the AD clause or give the discriminator (a query source or account no configured realm explains); soften the cron clause to the specific entries Sophos describes."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "d4ff09a2fe"
  url_or_quote: "On the same estate they fetched an open-source tunnelling tool with wget, probed internal Active Directory accounts and moved laterally into critical domain infrastructure"
  summary: "The preceding sentence's actors (account creation, beaconing to the download address) are carried over as 'they'. Sophos says: 'Evidence indicated that other threat actors obtained access to the compromised FMC devices. However, a direct link to the Cyclops Blink activity was difficult to establish ... threat actors used Wget to download a copy of the open-source Chisel tunneling tool ... to one FMC device.' The page does not place the Chisel download on the same FMC or estate as the account-creation activity, nor tie the actors together. Write 'other threat actors, whom Sophos could not tie to the Cyclops Blink activity' and drop 'on the same estate' unless the page ties them."
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "4d4231a3f4"
  url_or_quote: "The separate static low-privilege credential flaw CVE-2026-20316 on the same web interface is also KEV-listed, and Cisco says it can be used with other Cisco Secure FMC Software vulnerabilities to elevate privileges ([Cisco PSIRT, 2026-08-03]"
  summary: "The cited Cisco advisory (cisco-sa-fmc-static-cred-BET3Cjh) carries the 'used with other Cisco Secure FMC Software vulnerabilities to elevate privileges' clause but says nothing about CISA's KEV listing (it says 'In July 2026, the Cisco PSIRT became aware of active exploitation'). The KEV fact is true (cisa-kev: CVE-2026-20316 added 2026-07-29) but needs its own inline citation to the KEV catalogue or the earlier entry."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "4d4231a3f4"
  url_or_quote: "[Cisco PSIRT, 2026-08-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-static-cred-BET3Cjh)"
  summary: "The page prints 'First Published: 2026 July 29 16:00 GMT' (Last Updated 2026 September 16); 2026-08-03 is only the date of revision 1.2 in its revision table. A page revised in place keeps its publication date as the label (2026-07-29). The same 2026-08-03 label sits on the sources[] record."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "7c910f62c1"
  url_or_quote: "CISA's KEV addition on 2026-09-09 (see the update below) confirmed active exploitation of this CVE."
  summary: "The fact is true (cisa-kev: CVE-2026-20079 added 2026-09-09) but the sentence carries no inline citation, and the 2026-09-10 section it points to has none either. Cite the KEV catalogue (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json, already in sources[]) inline."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  claim_id: "577853f63b"
  url_or_quote: "([Broadcom, 2026-11-19](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639))"
  summary: "(low confidence) The advisory prints 'Issue Date: 2026-11-18' and 'Initial Publication Date 18 November 2026' (Updated on 2026-12-15), one day before the 2026-11-19 label. The label recurs on the sources[] record. One day may be an earlier-revision convention, so the main agent should re-read the page header before changing it."
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  url_or_quote: "(the 2026-11-26 update gave 6.14.1-HF3, expected on 2026-12-01)"
  summary: "This fire deleted the sentence 'Fixed builds are AirWave 8.3.0.8 and above, ... ClearPass 6.14.1-HF3 (expected 2026-12-01); Central On-Premises 2.5.8 build 13, NetEdit 2.19.1, ... have no date yet' from the dated 2026-11-26 section, yet the new section points to that update for 6.14.1-HF3. The 2026-11-26 section no longer carries HF3 (only its record summary says a ClearPass fix was expected 2026-12-01). Either restore the sentence in the dated section, which records what that update said, or drop the parenthetical."
```

## Retro

Scope rows for the Cisco entry matched Talos and Cisco notices on passages meant for Sophos claims, so each claim needed a fresh read of the Sophos body; passages keyed to the page of the cited URL would save calls.
None of the updated entries' unchanged frontmatter (cves[].fixed) is in the claim scope, so a supersession defect there is only visible by reading the review view whole.
