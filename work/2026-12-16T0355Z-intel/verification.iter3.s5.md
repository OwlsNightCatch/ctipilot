**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:37:52Z · ended_at=2026-12-16T05:44:50Z · duration_seconds=418

## Verification report: 2026-12-16T0355Z-intel (iter3.s5, role post-fix)

### Deltas

- 8 wastewater body: confirmed fixed; body says attacks began months before the warning and the damage is the manager's estimate, staff effort included (page: 'Die ersten Angriffe hatten bereits Monate zuvor begonnen', 'Zusammen mit dem Personalaufwand ... schätzt er den finanziellen Schaden auf 60’000 bis 80’000 Franken'). One new dropped hedge on the entry route found (finding 2).
- 9 wastewater summary: confirmed fixed, same wording, 'said in a 20 Minuten article of 2026-12-03'.
- 10 wastewater title: confirmed fixed; supported by the article.
- 11 wastewater headline: confirmed fixed; supported by the article.
- 12 wastewater sourcing_note: confirmed cut to provenance; one overclaim remains ('no second source exists', advisory F11).
- 13 wastewater evidence quote: confirmed fixed; the English is the translated sentence only and the original is verbatim on the page.
- 18 NemesIIS ReversingLabs first-seen date: confirmed fixed; page says 'First seen in the RL file repository on December 9, 2026'.
- 20 NemesIIS Trend Micro leak link: confirmed fixed; the notice opens 'NemesIISを悪用した攻撃が...この攻撃の影響を受け、お客さまの情報の一部が漏洩した'.
- 24 FMC CVE-2026-20316 KEV date: clause text now 2026-07-29 (cisa-kev confirms) but the citation label still reads 2026-09-09; still wrong (finding 3).
- 25 FMC Sophos hedge: confirmed fixed; 'difficult to establish from the available logs' matches the page.
- 26 FMC v2.3 and v2.4 dates: confirmed fixed to 2026-08-05 per the revision table; summary no longer carries the revision sentence. The primary source label 2026-08-03 elsewhere remains (pre-existing, finding 7).
- 29 FMC 'the address it was downloaded from': confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 9aa903441b · "ESET Research describes a worm it names NemesIIS Autohunt that discovers, exploits and reports internet-facing IIS and ASP.NET servers on its own."
  The Hacker News (https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html) quotes ESET: 'Named NemesIIS Autohunt by its authors, the worm is designed to discover, exploit, and report internet-facing Microsoft IIS / ASP.NET web servers', the same sentence the entry carries as evidence. The name is the worm authors' own, not ESET's; 'a worm it names' credits ESET with the naming. Reword, for example, 'a worm its authors named NemesIIS Autohunt'.
  class: attribution

#2 · 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long · claim 5946ad4d8a · "How the attackers got in is unclear: the operator says it was not through a browser and is checking its interfaces to communes, suppliers and other operators"
  20 Minuten (https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542) writes 'Nach aktuellem Kenntnisstand des Betriebs erfolgte der Angriff nicht über einen Browser.' The hedge 'to the operator's current knowledge' is dropped, so a provisional statement reads as a settled operator claim. Say 'the operator's current understanding is that it was not through a browser'.
  class: modality

#3 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 7b0ae09959 · "The separate static low-privilege credential flaw CVE-2026-20316 on the same web interface is also KEV-listed, added on 2026-07-29 ([CISA, 2026-09-09](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json))"
  The iteration-2 fix changed the clause text to 2026-07-29 (cisa-kev: 'CVE-2026-20316 · added 2026-07-29') but left the citation label 2026-09-09 beside it. The label matches neither the clause's own date nor the feed's date (cisa-kev header: 'catalogue 2026.12.15, released 2026-12-15'; 2026-09-09 is only CVE-2026-20079's dateAdded), so the clause contradicts its own label. Label this citation 2026-07-29 (the date the clause states) or drop the date from the label, as the iteration-2 finding offered.
  class: date

#4 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 1775559c55 · "a hit naming /var/tmp/license.tmp means the chain reached the package-install step"
  Cisco's advisory (https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2) says of the same check: 'If the log message in the output includes /var/tmp/license.tmp ... this vulnerability may have been exploited on the Cisco Secure FMC device', and that Cisco TAC should be contacted 'if exploitation is suspected'. Neither Cisco nor VulnCheck (which describes license.tmp being processed as an upgrade script) says a package_info.pl log hit marks a package-install step, and the entry's own body says legitimate upgrades also run package_info.pl. Use Cisco's hedge ('may indicate the chain was exploited') in place of 'means the chain reached the package-install step'.
  class: modality

#5 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 971ced5310 · "CVE-2026-20079 is a CVSS 10.0 authentication bypass in the web interface of Cisco Secure Firewall Management Center that lets an unauthenticated remote attacker execute script files and obtain root on the firewall management plane."
  (low confidence) Cisco's advisory says 'could allow an unauthenticated, remote attacker to bypass authentication and execute script files on an affected device to obtain root access'; the summary's flat 'lets' drops the advisory's verb (check 8, impact statements). VulnCheck's cited write-up does run its script as root in a lab chain, which may carry a flat statement, so this is advisory: 'could let' is the faithful form, and the title and the body's first sentence ('gives an unauthenticated caller root') share the wording.
  class: modality

#7 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · "[Cisco PSIRT, 2026-08-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2) (body, first paragraph; also the primary sources[] record date and the evidence publisher 'Cisco PSIRT (advisory revision 2.5, 2026-09-09)')"
  (pre-existing) text this fire did not touch. The advisory prints 'First Published: 2026 March 4' and its revision table dates 1.0 2026-MAR-04, 2.0 to 2.2 2026-JUL-31, 2.3 and 2.4 2026-AUG-05, 2.5 and 2.6 2026-SEP-16; no row or printed date is 2026-08-03, so the 2026-08-03 label (and the same date on the primary sources[] record) matches nothing on the page (publication date is 2026-03-04). The evidence record labelled 'advisory revision 2.5, 2026-09-09' carries a quote from revision 2.5, which the table dates 2026-SEP-16. Next audit: relabel to 2026-03-04 and 2026-09-16.
  class: date

### F11 Editorial / less-is-more flags

#6 · 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long · claim 906d897401 · "so no second source exists"
  The 20 Minuten article says only that the cantonal police, fedpol and the national cybersecurity office can give no further information on request; it does not say no other report exists. 'No second source exists' states more than the run established. Say 'no second source was found'.

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 3)

Coverage: no missed angle found (shard s5; whole-run checks 19 and 20 belong to s1)
Claims: 41 in scope, 41 with a verdict row (F3 5, ok 36)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "9aa903441b"
  url_or_quote: "ESET Research describes a worm it names NemesIIS Autohunt that discovers, exploits and reports internet-facing IIS and ASP.NET servers on its own."
  summary: "The Hacker News (https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html) quotes ESET: 'Named NemesIIS Autohunt by its authors, the worm is designed to discover, exploit, and report internet-facing Microsoft IIS / ASP.NET web servers', the same sentence the entry carries as evidence. The name is the worm authors' own, not ESET's; 'a worm it names' credits ESET with the naming. Reword, for example, 'a worm its authors named NemesIIS Autohunt'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long
  claim_id: "5946ad4d8a"
  url_or_quote: "How the attackers got in is unclear: the operator says it was not through a browser and is checking its interfaces to communes, suppliers and other operators"
  summary: "20 Minuten (https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542) writes 'Nach aktuellem Kenntnisstand des Betriebs erfolgte der Angriff nicht über einen Browser.' The hedge 'to the operator's current knowledge' is dropped, so a provisional statement reads as a settled operator claim. Say 'the operator's current understanding is that it was not through a browser'."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "7b0ae09959"
  url_or_quote: "The separate static low-privilege credential flaw CVE-2026-20316 on the same web interface is also KEV-listed, added on 2026-07-29 ([CISA, 2026-09-09](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json))"
  summary: "The iteration-2 fix changed the clause text to 2026-07-29 (cisa-kev: 'CVE-2026-20316 · added 2026-07-29') but left the citation label 2026-09-09 beside it. The label matches neither the clause's own date nor the feed's date (cisa-kev header: 'catalogue 2026.12.15, released 2026-12-15'; 2026-09-09 is only CVE-2026-20079's dateAdded), so the clause contradicts its own label. Label this citation 2026-07-29 (the date the clause states) or drop the date from the label, as the iteration-2 finding offered."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "1775559c55"
  url_or_quote: "a hit naming /var/tmp/license.tmp means the chain reached the package-install step"
  summary: "Cisco's advisory (https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2) says of the same check: 'If the log message in the output includes /var/tmp/license.tmp ... this vulnerability may have been exploited on the Cisco Secure FMC device', and that Cisco TAC should be contacted 'if exploitation is suspected'. Neither Cisco nor VulnCheck (which describes license.tmp being processed as an upgrade script) says a package_info.pl log hit marks a package-install step, and the entry's own body says legitimate upgrades also run package_info.pl. Use Cisco's hedge ('may indicate the chain was exploited') in place of 'means the chain reached the package-install step'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "971ced5310"
  url_or_quote: "CVE-2026-20079 is a CVSS 10.0 authentication bypass in the web interface of Cisco Secure Firewall Management Center that lets an unauthenticated remote attacker execute script files and obtain root on the firewall management plane."
  summary: "(low confidence) Cisco's advisory says 'could allow an unauthenticated, remote attacker to bypass authentication and execute script files on an affected device to obtain root access'; the summary's flat 'lets' drops the advisory's verb (check 8, impact statements). VulnCheck's cited write-up does run its script as root in a lab chain, which may carry a flat statement, so this is advisory: 'could let' is the faithful form, and the title and the body's first sentence ('gives an unauthenticated caller root') share the wording."
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long
  claim_id: "906d897401"
  url_or_quote: "so no second source exists"
  summary: "The 20 Minuten article says only that the cantonal police, fedpol and the national cybersecurity office can give no further information on request; it does not say no other report exists. 'No second source exists' states more than the run established. Say 'no second source was found'."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  url_or_quote: "[Cisco PSIRT, 2026-08-03](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2) (body, first paragraph; also the primary sources[] record date and the evidence publisher 'Cisco PSIRT (advisory revision 2.5, 2026-09-09)')"
  summary: "(pre-existing) text this fire did not touch. The advisory prints 'First Published: 2026 March 4' and its revision table dates 1.0 2026-MAR-04, 2.0 to 2.2 2026-JUL-31, 2.3 and 2.4 2026-AUG-05, 2.5 and 2.6 2026-SEP-16; no row or printed date is 2026-08-03, so the 2026-08-03 label (and the same date on the primary sources[] record) matches nothing on the page (publication date is 2026-03-04). The evidence record labelled 'advisory revision 2.5, 2026-09-09' carries a quote from revision 2.5, which the table dates 2026-SEP-16. Next audit: relabel to 2026-03-04 and 2026-09-16."
```

## Retro

The Trend Micro notice's update-history table and the KEV feed's release date sit only in the raw page or the recipe output; the scope's pages: block gave no dates for either, so each cost an extra call.
Reading each cited page once in full (Sophos, 20 Minuten, THN) settled most clauses of its entry in one call; the passages column was only a pointer.
none
