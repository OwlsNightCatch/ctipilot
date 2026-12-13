**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T04:41:07Z · ended_at=2026-12-13T04:47:40Z · duration_seconds=393

## Verification report: 2026-12-13T0356Z-intel (iter2.s2, role post-fix)

### Deltas

- 4 (Booba ICI attribution): confirmed fixed; the section now says 'ICI reports that data from the sites no longer reached the water manager' and attributes the no-takeover statement to Eau 17's director general (ICI page re-read).
- 5 (Booba ordinal): confirmed fixed; 'a further public-sector victim ... the first of the named victims whose own statement names the ransomware' holds against Proven Data ('None of them has been named Booba Project') and The Record (UIC and Merrimack statements do not name the brand).
- 6 (Booba water-service wording): partly fixed; 'no interruption of water supply is reported' is right, but the RESE clause 'while water production and treatment are unaffected' is still stated flat against ICI's telemetry-loss report (low-confidence F9 raised).
- 7 (separate RESE entry): declined; rebuttal is defensible (living actor record, Swiss school precedent, RESE names Booba itself), no new finding.
- 8 (IIS authorization condition): partly fixed; summary, immediate_action, main paragraph and Defender takeaway are right against the MSRC page (revision 2.1), but the Exposure line still cites Tenable's pre-revision page for the wider condition (F3) and the section's revision sentence cites the CVE page for the blog's prioritisation list (F3).
- 9 (IIS .NET Framework separation): fixed; the section cites the MSRC guidance, which says 'separate from - and does not include'; the clause does not date the 2026-12-12 clarification (low-confidence F3).
- 10 (0patch 'main condition'): confirmed fixed; wording matches 0patch.
- 11 (0patch chain): confirmed fixed; read-protected-files to web.config machineKey to ViewState chain is attributed to 0patch and matches the page.
- 12 (Czech record summary subject): confirmed fixed; 'The update also reports that the drug-control institute and the central bank took their own precautions' matches the section and the SUKL and CNB pages.

### F3 Citation does not support the claim

#1 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim aa17f9ae99 · "**Exposure:** an IIS server that hosts an application using ASP.NET Forms authentication or URL-based authorization; not every deployment uses these settings ([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched))"
  Tenable (published and last modified 2026-12-10, before Microsoft's revision 2.1) carries the earlier condition: 'IIS applications that use ASP.NET Forms authentication and configuration-based access restrictions on a protected endpoint, according to Microsoft. Microsoft notes that not every deployment uses these settings.' It does not carry 'URL-based authorization'. The wider condition is on the MSRC CVE page (FAQ, 'Forms authentication or URL based authorization', revision 2.1 of 2026-12-12). Cite the MSRC page for the condition and keep Tenable only for 'not every deployment uses these settings', saying that Tenable relayed the earlier wording.
  class: revision

#2 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim a35501c9f0 · "and its customer guidance lists IIS servers that rely on URL-based authorization, such as deny rules that protect sensitive paths, among the systems to prioritize ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519))"
  The clause ends on the MSRC CVE page, which carries the revision log and the FAQ but no prioritisation list. The list ('IIS servers that rely on URL-based authorization, such as deny rules that protect sensitive paths') is on the MSRC customer-guidance blog (https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519), cited only in the next sentence. End the revision clause on the CVE page and move the guidance half into its own clause cited to the blog.
  class: revision

#3 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 73e70ca5da · "The same guidance says the 2026-12-10 update is separate from, and does not include, the 2026-12-08 .NET Framework update, so a server patched only for NemesIIS still needs it ([Microsoft MSRC, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519))"
  (low confidence) The guidance page's own change log dates this statement to a revision: 'December 12, 2026: Clarified that the December 10 Windows update doesn't include the December 8 .NET Framework security update'. Tenable on 2026-12-10 wrote 'Microsoft does not say whether the out-of-band update includes the December 8 .NET Framework updates'. The clause is about the page's current state, so under the revised-page rule it should name the 2026-12-12 clarification ('Microsoft's guidance, clarified on 2026-12-12, says ...') rather than read as if it said so on 2026-12-10.
  class: revision

#4 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim b849d99f63 · "on the Digital and Information Agency announcement as BleepingComputer quotes it"
  (low confidence) BleepingComputer's text never names the agency: it reads 'the announcement said' with the link text pointing at https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu, which now returns HTTP 404. The cached body has no 'Agency' mention, so 'Digital and Information Agency' (also in the body's first paragraph, 'quoting the Digital and Information Agency's announcement') rests only on the link host. Word it as 'an announcement BleepingComputer links on the agency's site' or drop the agency name.
  class: attribution

### F9 Surface contradiction

#5 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim 4b3c9e0c70 · "RESE, the public water utility of Charente-Maritime, France, names Booba as the ransomware that stopped its whole information system from 2026-12-03 with data extracted, while water production and treatment are unaffected."
  (low confidence) The 'unaffected' clause is RESE's own claim ('Ce qui n'est pas affecté : les installations de production d'eau potable et de traitement des eaux usées'), but ICI, cited in the same update, reports 'La cyberattaque a en revanche impacté la transmission d'information entre les différents sites de la RESE. Les données ne remontaient plus au gestionnaire de l'eau potable' and 'On a redéployé des agents sur le terrain'. The summary and the record summary state the unaffected clause flat and the section sets the two accounts side by side without reconciling them. Attribute it ('RESE says production and treatment installations are unaffected, while ICI reports ...').
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 3)

Coverage: no missed angle found (shard s2 carries no whole-run check)
Claims: 29 in scope, 29 with a verdict row (F3 4, ok 25)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: aa17f9ae99
  url_or_quote: "**Exposure:** an IIS server that hosts an application using ASP.NET Forms authentication or URL-based authorization; not every deployment uses these settings ([Tenable, 2026-12-10](https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched))"
  summary: "Tenable (published and last modified 2026-12-10, before Microsoft's revision 2.1) carries the earlier condition: 'IIS applications that use ASP.NET Forms authentication and configuration-based access restrictions on a protected endpoint, according to Microsoft. Microsoft notes that not every deployment uses these settings.' It does not carry 'URL-based authorization'. The wider condition is on the MSRC CVE page (FAQ, 'Forms authentication or URL based authorization', revision 2.1 of 2026-12-12). Cite the MSRC page for the condition and keep Tenable only for 'not every deployment uses these settings', saying that Tenable relayed the earlier wording."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: a35501c9f0
  url_or_quote: "and its customer guidance lists IIS servers that rely on URL-based authorization, such as deny rules that protect sensitive paths, among the systems to prioritize ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519))"
  summary: "The clause ends on the MSRC CVE page, which carries the revision log and the FAQ but no prioritisation list. The list ('IIS servers that rely on URL-based authorization, such as deny rules that protect sensitive paths') is on the MSRC customer-guidance blog (https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519), cited only in the next sentence. End the revision clause on the CVE page and move the guidance half into its own clause cited to the blog."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 73e70ca5da
  url_or_quote: "The same guidance says the 2026-12-10 update is separate from, and does not include, the 2026-12-08 .NET Framework update, so a server patched only for NemesIIS still needs it ([Microsoft MSRC, 2026-12-10](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519))"
  summary: "(low confidence) The guidance page's own change log dates this statement to a revision: 'December 12, 2026: Clarified that the December 10 Windows update doesn't include the December 8 .NET Framework security update'. Tenable on 2026-12-10 wrote 'Microsoft does not say whether the out-of-band update includes the December 8 .NET Framework updates'. The clause is about the page's current state, so under the revised-page rule it should name the 2026-12-12 clarification ('Microsoft's guidance, clarified on 2026-12-12, says ...') rather than read as if it said so on 2026-12-10."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: b849d99f63
  url_or_quote: "on the Digital and Information Agency announcement as BleepingComputer quotes it"
  summary: "(low confidence) BleepingComputer's text never names the agency: it reads 'the announcement said' with the link text pointing at https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu, which now returns HTTP 404. The cached body has no 'Agency' mention, so 'Digital and Information Agency' (also in the body's first paragraph, 'quoting the Digital and Information Agency's announcement') rests only on the link host. Word it as 'an announcement BleepingComputer links on the agency's site' or drop the agency name."
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  claim_id: 4b3c9e0c70
  url_or_quote: "RESE, the public water utility of Charente-Maritime, France, names Booba as the ransomware that stopped its whole information system from 2026-12-03 with data extracted, while water production and treatment are unaffected."
  summary: "(low confidence) The 'unaffected' clause is RESE's own claim ('Ce qui n'est pas affecté : les installations de production d'eau potable et de traitement des eaux usées'), but ICI, cited in the same update, reports 'La cyberattaque a en revanche impacté la transmission d'information entre les différents sites de la RESE. Les données ne remontaient plus au gestionnaire de l'eau potable' and 'On a redéployé des agents sur le terrain'. The summary and the record summary state the unaffected clause flat and the section sets the two accounts side by side without reconciling them. Attribute it ('RESE says production and treatment installations are unaffected, while ICI reports ...')."
```

## Retro

The scope listed no cached body for the two Microsoft Support hotpatch pages, so the build numbers in immediate_action needed a fresh fetch each; a cached copy of every URL cited in immediate_action would save two calls.
The absence-claim mentions block (Agency x0) exposed that BleepingComputer never names the DIA; keep that feature.
