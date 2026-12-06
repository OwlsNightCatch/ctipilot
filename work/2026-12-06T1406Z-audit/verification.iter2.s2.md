**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-06T16:01:08Z · ended_at=2026-12-06T16:14:56Z · duration_seconds=828

## Verification report: 2026-12-06T1406Z-audit (iter2.s2, role post-fix)

### Deltas

- 1 (Mitel sourcing_note, NCSC-NL CSAF): the NCSC-NL 'actief misbruik ... CVE-2026-133323' attribution and CERT-FR's untied indicator list are confirmed, but the same rewrite dropped the 'first read' qualifier on the APEX Last-Modified date and the sentence is now false (new finding F4 on claim 56de4dba2e).
- 2 (DeadTag record summary, WhatsApp spokesperson): confirmed fixed against THN's 'DarkSword and Coruna are the major strains it's concerned about in communicating the update to users'.
- 5 (Zimbra, count): confirmed fixed: Huntback gives no Zimbra-specific compromised-server count (its 4,027-address roster spans all products) and 'we opened no victim data'.
- 7 (Mitel section, inference clause): confirmed fixed, the AWV-patched inference is gone and the range MiCollab 10.3.0.18 and earlier is carried by CERT-FR.
- 8 (Mitel record summary, range): confirmed fixed, range MiCollab 10.3.0.18 and earlier and MiVoice Business SVI R2.1.0.9-2 and earlier matches the section.
- 9 (Java4Shell, Tenable attribution): still wrong, the fix attached 'as of 2026-11-18 Red Hat and Ubuntu had released no fix and Debian only unstable' to the FAQ, which says the opposite for Ubuntu (fixed 2026-11-18) and Red Hat (fixed as of 2026-11-19) and has no 'unstable' text (finding F3 on claim 5a2be2dabb); the Keycloak half is carried.
- 11 (Danfoss internal record summary): confirmed fixed, it now states the sourcing note's cut to two sentences and the Midnight Blue page prints only November, 2026.
- 13 (SD-WAN correction section): confirmed fixed, the section states the guide cited for modes and shield releases returns not found without narrating the removal.
- 15 (nginx record summary): confirmed fixed, it discloses the Unit 42 connection-pressure remark, the 1.31.10/1.30.8 release date and the CERT.at translation note.
- 3 and 4 (Shibboleth, Azure APIM) are shard s1's.

### F3 Citation does not support the claim

#1 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · claim 5a2be2dabb · "Tenable's FAQ added that as of 2026-11-18 Red Hat and Ubuntu had released no fix and Debian had fixed only its unstable branch, so hosts on those distributions had no stable vendor build yet"
  The iteration-1 fix attached the distribution clause to Tenable's FAQ with 'as of 2026-11-18', but the page (fresh read 2026-12-06, https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability) carries no such status and says the opposite: 'As of November 19, Red Hat has released fixed OpenJDK packages for Red Hat Enterprise Linux ... Ubuntu released fixes for its openjdk-17, openjdk-21, openjdk-25 and openjdk-27 packages on November 18. Debian has fixed openjdk-21 and openjdk-25 in its stable release, Debian 13, while openjdk-17 in Debian 12 is still listed as vulnerable.' The page's only 'As of November 18' sentence is GreyNoise's exploitation-attempt report, and the word 'unstable' appears nowhere. The 2026-11-19 page state cannot be read (no archive copy reachable), so the clause cannot be reproduced. Drop the clause (keep the Keycloak interim-option half, which the page carries under the 2026-11-18 update), or restate the page as it reads now and name its revision, for example 'Tenable's FAQ, updated 2026-12-02, lists Ubuntu fixes from 2026-11-18, Red Hat fixes as of 2026-11-19 and Debian 13 fixed for openjdk-21 and openjdk-25'. Narrow the record summary the same way.
  class: date

### F4 Unsupported / hallucinated facts

#2 · 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection · claim 56de4dba2e · "the APEX page prints only "Published November 2026", so its 2026-11-24 date is the page's Last-Modified value."
  This fire's rewrite of the sourcing_note dropped the 'first read' qualifier the earlier text carried ('the HTTP Last-Modified value first read, which the host sets at deploy time and so may not be the publication date'). A live header read on 2026-12-06 of https://accenture.github.io/cyber-intelligence/micollab-exploitation/ gives 'last-modified: Tue, 01 Dec 2026 21:17:29 GMT', and the page's own date is 'November, 2026' (the extract's date_printed is 2026-11): the page's Last-Modified value is 2026-12-01 now, so the sentence is false as written and still presents a deploy-time header as a publication date. Reword to say the page prints only November 2026 and that 2026-11-24 is the Last-Modified value seen when first read (the header now reads 2026-12-01), or cite the date as November 2026. Note also that the shortened note no longer states what the exploitation claim rests on from CISA's catalogue and BSI (see the advisory finding on this entry).
  class: date

#3 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim f7d7e7c2f3 · "Intersight and about 20 other products with fixes dated November 2026 to March 2027 or still to be determined"
  Cisco's advisory at v1.9 (https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s) lists about 28 affected products besides Intersight (Secure Network Analytics, Business Process Automation, Crosswork Hierarchical Controller, Crosswork Network Controller, Smart Software Manager On-Prem, Optical Network Controller, Secure Endpoint Private Cloud, ThousandEyes, ENFV, Private 5G, Intersight Virtual Appliance, UCS Fabric Interconnect, Developer Sandbox, Multicloud Defense, Vulnerability Management, three Webex products, CX GC AIOps, CX SmartLog, IQ, Finesse, UCCE Cloud Connect, UCCX, Unified Intelligence Center and others), not 'about 20', and its Business Process Automation row reads 'Afffected 5.0.000.012 (Dec 2027)', outside the stated 'November 2026 to March 2027'. Say 'about 30 products' (or give no count) and 'fixes dated November 2026 to December 2027 or still to be determined'.
  class: count

#4 · 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs · "Unit 42 and Siemens call it exposure, not a product flaw, and no Swiss victim is named"
  This fire's correction hedged Siemens' position in the body and the new section ('potential misconfigurations or insecure operations'; Siemens 'has not identified increased attack levels or unknown vulnerabilities'), but the title, the summary and the Defender takeaway ('because Unit 42 and Siemens describe exposure, not a product flaw') still give Siemens the unhedged position. Unit 42 (https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/) says 'This does not imply that the legitimate product is flawed'; the Siemens statement it quotes says only 'exploit potential misconfigurations or insecure operations that Siemens identified recently in SSB-104599 ... we have not identified increased attack levels or unknown vulnerabilities in Siemens ICS products' and never calls it exposure or denies a product flaw. The unhedged restatements contradict the corrected section (check 10h). Attribute the no-product-flaw line to Unit 42 alone in title, summary and takeaway (for example 'Unit 42 says it is not a product flaw, and Siemens has identified no unknown vulnerabilities') and keep the takeaway's no-patch conclusion cited to Unit 42.
  class: modality

### F11 Editorial / less-is-more flags

#5 · 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection · claim be9cb16f1c · "Of the exploitation sources, APEX gives no flaw ids, NCSC-NL names CVE-2026-133323 and CERT-FR ties its indicators to no single flaw."
  (low confidence) The record summary carries sourcing_note content the section does not state (the APEX, NCSC-NL and CERT-FR comparison) and omits the other reader-facing edit of this fire, the removal of the named Windows dump and hive files from actions[0] and the 2026-12-02 section (replaced by 'an LSASS memory dump and a saved registry hive'). The rewritten sourcing_note also dropped what CISA's catalogue and BSI contribute to the exploitation basis (the entry still carries cisa-kev) and the old caveat that the APEX date may not be the publication date. State the section's delta in the record summary and list the actions and sourcing_note changes in one neutral clause.

#6 · 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request · claim 10019905c3 · "so the entry no longer says that no source states exploitation."
  (low confidence) The record summary narrates the edit ('the entry no longer says') instead of stating the delta. Reword to the fact: VulnCheck's advisory page lists CVE-2026-137330 in VulnCheck KEV without naming an exploitation report, and CISA's catalogue of 2026-12-04 does not list it, so exploitation is signalled but unconfirmed.

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 2)

Coverage: no missed angle found (shard s2 does not own the whole-run checks; they belong to s1)
Claims: 62 in scope, 62 with a verdict row (F3 1, F4 2, ok 57, unreadable 2)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  claim_id: 5a2be2dabb
  url_or_quote: "Tenable's FAQ added that as of 2026-11-18 Red Hat and Ubuntu had released no fix and Debian had fixed only its unstable branch, so hosts on those distributions had no stable vendor build yet"
  summary: "The iteration-1 fix attached the distribution clause to Tenable's FAQ with 'as of 2026-11-18', but the page (fresh read 2026-12-06, https://www.tenable.com/blog/java4shell-cve-2026-114938-frequently-asked-questions-about-openjdk-rce-vulnerability) carries no such status and says the opposite: 'As of November 19, Red Hat has released fixed OpenJDK packages for Red Hat Enterprise Linux ... Ubuntu released fixes for its openjdk-17, openjdk-21, openjdk-25 and openjdk-27 packages on November 18. Debian has fixed openjdk-21 and openjdk-25 in its stable release, Debian 13, while openjdk-17 in Debian 12 is still listed as vulnerable.' The page's only 'As of November 18' sentence is GreyNoise's exploitation-attempt report, and the word 'unstable' appears nowhere. The 2026-11-19 page state cannot be read (no archive copy reachable), so the clause cannot be reproduced. Drop the clause (keep the Keycloak interim-option half, which the page carries under the 2026-11-18 update), or restate the page as it reads now and name its revision, for example 'Tenable's FAQ, updated 2026-12-02, lists Ubuntu fixes from 2026-11-18, Red Hat fixes as of 2026-11-19 and Debian 13 fixed for openjdk-21 and openjdk-25'. Narrow the record summary the same way."
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 56de4dba2e
  url_or_quote: "the APEX page prints only \"Published November 2026\", so its 2026-11-24 date is the page's Last-Modified value."
  summary: "This fire's rewrite of the sourcing_note dropped the 'first read' qualifier the earlier text carried ('the HTTP Last-Modified value first read, which the host sets at deploy time and so may not be the publication date'). A live header read on 2026-12-06 of https://accenture.github.io/cyber-intelligence/micollab-exploitation/ gives 'last-modified: Tue, 01 Dec 2026 21:17:29 GMT', and the page's own date is 'November, 2026' (the extract's date_printed is 2026-11): the page's Last-Modified value is 2026-12-01 now, so the sentence is false as written and still presents a deploy-time header as a publication date. Reword to say the page prints only November 2026 and that 2026-11-24 is the Last-Modified value seen when first read (the header now reads 2026-12-01), or cite the date as November 2026. Note also that the shortened note no longer states what the exploitation claim rests on from CISA's catalogue and BSI (see the advisory finding on this entry)."
- code: F4
  category: hallucinated-fact
  class: count
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: f7d7e7c2f3
  url_or_quote: "Intersight and about 20 other products with fixes dated November 2026 to March 2027 or still to be determined"
  summary: "Cisco's advisory at v1.9 (https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s) lists about 28 affected products besides Intersight (Secure Network Analytics, Business Process Automation, Crosswork Hierarchical Controller, Crosswork Network Controller, Smart Software Manager On-Prem, Optical Network Controller, Secure Endpoint Private Cloud, ThousandEyes, ENFV, Private 5G, Intersight Virtual Appliance, UCS Fabric Interconnect, Developer Sandbox, Multicloud Defense, Vulnerability Management, three Webex products, CX GC AIOps, CX SmartLog, IQ, Finesse, UCCE Cloud Connect, UCCX, Unified Intelligence Center and others), not 'about 20', and its Business Process Automation row reads 'Afffected 5.0.000.012 (Dec 2027)', outside the stated 'November 2026 to March 2027'. Say 'about 30 products' (or give no count) and 'fixes dated November 2026 to December 2027 or still to be determined'."
- code: F4
  category: hallucinated-fact
  class: modality
  entry: 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs
  url_or_quote: "Unit 42 and Siemens call it exposure, not a product flaw, and no Swiss victim is named"
  summary: "This fire's correction hedged Siemens' position in the body and the new section ('potential misconfigurations or insecure operations'; Siemens 'has not identified increased attack levels or unknown vulnerabilities'), but the title, the summary and the Defender takeaway ('because Unit 42 and Siemens describe exposure, not a product flaw') still give Siemens the unhedged position. Unit 42 (https://unit42.paloaltonetworks.com/cyberav3ngers-ics-attacks/) says 'This does not imply that the legitimate product is flawed'; the Siemens statement it quotes says only 'exploit potential misconfigurations or insecure operations that Siemens identified recently in SSB-104599 ... we have not identified increased attack levels or unknown vulnerabilities in Siemens ICS products' and never calls it exposure or denies a product flaw. The unhedged restatements contradict the corrected section (check 10h). Attribute the no-product-flaw line to Unit 42 alone in title, summary and takeaway (for example 'Unit 42 says it is not a product flaw, and Siemens has identified no unknown vulnerabilities') and keep the takeaway's no-patch conclusion cited to Unit 42."
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: be9cb16f1c
  url_or_quote: "Of the exploitation sources, APEX gives no flaw ids, NCSC-NL names CVE-2026-133323 and CERT-FR ties its indicators to no single flaw."
  summary: "(low confidence) The record summary carries sourcing_note content the section does not state (the APEX, NCSC-NL and CERT-FR comparison) and omits the other reader-facing edit of this fire, the removal of the named Windows dump and hive files from actions[0] and the 2026-12-02 section (replaced by 'an LSASS memory dump and a saved registry hive'). The rewritten sourcing_note also dropped what CISA's catalogue and BSI contribute to the exploitation basis (the entry still carries cisa-kev) and the old caveat that the APEX date may not be the publication date. State the section's delta in the record summary and list the actions and sourcing_note changes in one neutral clause."
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  claim_id: 10019905c3
  url_or_quote: "so the entry no longer says that no source states exploitation."
  summary: "(low confidence) The record summary narrates the edit ('the entry no longer says') instead of stating the delta. Reword to the fact: VulnCheck's advisory page lists CVE-2026-137330 in VulnCheck KEV without naming an exploitation report, and CISA's catalogue of 2026-12-04 does not list it, so exploitation is signalled but unconfirmed."
```

## Retro

The ledger's passages are pointers only; four claims had none (uncited or record-summary rows) and cost an extra grep each.
Three living pages (APEX header, vBulletin forum, Tenable FAQ) need fresh reads that the cached body cannot replace; a one-line 'last-modified header' field on the scope's pages block would save the curl.
none further
