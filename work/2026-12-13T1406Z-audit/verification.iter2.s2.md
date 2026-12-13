**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T16:59:46Z · ended_at=2026-12-13T17:15:32Z · duration_seconds=946

## Verification report: 2026-12-13T1406Z-audit (iter2.s2, role post-fix)

### Deltas

- #5 NemesIIS event_date: confirmed fixed (2026-12-08, Microsoft fix and Huntress first exploitation)
- #9 Publica 'may include': confirmed in body and section
- #10 Publica BPK clause naming the 14 October letter: confirmed against the BPK page (29. September 2026, ransomware)
- #13 Zimbra Detection keeps the trailing-# comment signature and Elastic's retroactive-hunt advice: confirmed on both pages; main analysis counts 547 words
- #18 Publica PKZH 'says its inquiries indicate': wording matches the entry's original quote; the PKZH page is unreadable on every transport (unreadable verdict, no finding)
- #20 Publica reliability B: confirmed in frontmatter
- #21 Zimbra headline: matches the body and the Microsoft/ENISA dates
- #24 Publica actions[0] naming Pensionskasse Post: declined, accepted (the body names the fund)
- #29-#32 Jira JSM builds, Exposure and action: confirmed against the Atlassian bulletin row (10.3.0 to 10.3.26, 11.3.0 to 11.3.12 affected; 10.3.27, 11.3.13 fixed)
- #42 Balbooa 2.4.1 CVE sentence: confirmed against the changelog
- #43 Rapid7 THN-reported CVSS 8.8 and June 2025 patch: confirmed on THN
- #46 Balbooa third-flaw sentence removed: confirmed, nothing cited carried it
- #47 Balbooa 2.4.3.4 minimum: confirmed on mySites.guru (update of 29 September)
- #48 Brotli affected names SAP: SAP is in cves affected and fixed, but the labelled Exposure and Defender takeaway lines still omit it (new F8)

### F5 Claims missing inline citation

#1 · 2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce · claim 0666a2670c · ""status": ["exploited", "poc-public", "patch-available", "cisa-kev"]"
  This fire added cisa-kev to cves[CVE-2026-87902].status (record: 'CISA lists CVE-2026-87902 in its Known Exploited Vulnerabilities catalog'), but none of the four cited pages (GHSA-7hp8-65ch-5whp, ressl.ch, Patchstack, Wordfence) mentions KEV or CISA (grep KEV|Known Exploited|CISA returns no line on any of them). The membership is true (fetch_source.py cisa-kev: added 2026-09-25) but rests on no cited page. Add the CISA KEV JSON feed (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) as a corroborating source, as the Balbooa, macOS and Linux BPF entries of this fire do, or drop the status.
  class: uncited

#2 · 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart · claim 3268d8acff · ""status": ["exploited", "patch-available", "cisa-kev"]"
  This fire added cisa-kev to cves[CVE-2026-56164].status (record: 'CISA lists CVE-2026-56164 in its Known Exploited Vulnerabilities catalog'), but the only two cited pages (Google GTI post, MSRC CVE-2026-56164: 'Exploited: Yes. Latest software release: Exploitation Detected') carry no KEV or CISA text (grep returns no line on either). The membership is true (cisa-kev tool: added 2026-07-14) but rests on no cited page. Add the CISA KEV JSON feed as a corroborating source or drop the status.
  class: uncited

### F8 Needs more research

#3 · 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · claim a19d284da3 · "**Exposure:** a Siemens WinCC, UMC, TIA Administrator, PCS neo, SINEC INS, SITOP Manager, Teamcenter, Opcenter, Desigo CC ... or an iPhone, iPad, Mac, Apple Watch, Vision Pro or Apple TV below its November release."
  This fire added SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21, SAP note 3854530) to cves[].affected, cves[].fixed, affected_products, entities and a dated section (SAP's December Patch Day table: '[3854530] [CVE-2026-111497] Multiple Node.js Vulnerabilities in SAP Commerce Cloud JavaScript Storefront ... COM_CLOUD 2211-JDK21 | High | 8.1'), but the labelled **Exposure:** line and the **Defender takeaway:** (Apple, Siemens, Mitel and Cisco fixes only) still never name SAP Commerce Cloud, so a reader who stops at the labelled lines misses an affected product with a published fix. Add SAP Commerce Cloud COM_CLOUD 2211-JDK21 / note 3854530 to both lines.
  class: scope

### Verdict

NEEDS_FIXES (truth: 0, editorial: 3, advisory: 0)

Coverage: no missed angle found (shard s2 does not own checks 19 and 20)
Claims: 97 in scope, 97 with a verdict row (F5 2, ok 94, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce
  claim_id: 0666a2670c
  url_or_quote: "\"status\": [\"exploited\", \"poc-public\", \"patch-available\", \"cisa-kev\"]"
  summary: "This fire added cisa-kev to cves[CVE-2026-87902].status (record: 'CISA lists CVE-2026-87902 in its Known Exploited Vulnerabilities catalog'), but none of the four cited pages (GHSA-7hp8-65ch-5whp, ressl.ch, Patchstack, Wordfence) mentions KEV or CISA (grep KEV|Known Exploited|CISA returns no line on any of them). The membership is true (fetch_source.py cisa-kev: added 2026-09-25) but rests on no cited page. Add the CISA KEV JSON feed (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) as a corroborating source, as the Balbooa, macOS and Linux BPF entries of this fire do, or drop the status."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart
  claim_id: 3268d8acff
  url_or_quote: "\"status\": [\"exploited\", \"patch-available\", \"cisa-kev\"]"
  summary: "This fire added cisa-kev to cves[CVE-2026-56164].status (record: 'CISA lists CVE-2026-56164 in its Known Exploited Vulnerabilities catalog'), but the only two cited pages (Google GTI post, MSRC CVE-2026-56164: 'Exploited: Yes. Latest software release: Exploitation Detected') carry no KEV or CISA text (grep returns no line on either). The membership is true (cisa-kev tool: added 2026-07-14) but rests on no cited page. Add the CISA KEV JSON feed as a corroborating source or drop the status."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo
  claim_id: a19d284da3
  url_or_quote: "**Exposure:** a Siemens WinCC, UMC, TIA Administrator, PCS neo, SINEC INS, SITOP Manager, Teamcenter, Opcenter, Desigo CC ... or an iPhone, iPad, Mac, Apple Watch, Vision Pro or Apple TV below its November release."
  summary: "This fire added SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21, SAP note 3854530) to cves[].affected, cves[].fixed, affected_products, entities and a dated section (SAP's December Patch Day table: '[3854530] [CVE-2026-111497] Multiple Node.js Vulnerabilities in SAP Commerce Cloud JavaScript Storefront ... COM_CLOUD 2211-JDK21 | High | 8.1'), but the labelled **Exposure:** line and the **Defender takeaway:** (Apple, Siemens, Mitel and Cisco fixes only) still never name SAP Commerce Cloud, so a reader who stops at the labelled lines misses an affected product with a published fix. Add SAP Commerce Cloud COM_CLOUD 2211-JDK21 / note 3854530 to both lines."
```

## Retro

The cached JFrog advisory (docs.jfrog.com) and PKZH pages are JS shells or unreachable; the PKZH claim could only be settled as unreadable.
cves[] claim text is cut at 1500 characters in the scope dump; the long Brotli row needed a second read of the scope file.
A scope row for a status-only change (cisa-kev) would be cheaper to settle if the scope listed which cited pages mention KEV.
