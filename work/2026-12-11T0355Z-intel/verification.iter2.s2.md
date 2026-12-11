**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:32:16Z · ended_at=2026-12-11T05:38:28Z · duration_seconds=372

## Verification report: 2026-12-11T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- 8 IIS body lists the Canadian Centre rows incl. 26H1, 26H2, 2016, 2019 and the 10187 rows: confirmed fixed against the AL26-031 table.
- 9 IIS cves[] affected and fixed completed: confirmed fixed (CCCS table, Censys 'Vulnerable Software Versions', Tenable KB numbers).
- 10 IIS sourcing_note reworded: confirmed fixed (CISA alert names no evidence, CCCS and Tenable restate Microsoft).
- 11 IIS verification single-source: confirmed fixed.
- 12 IIS priority critical with immediate_action: confirmed fixed, calibration holds (exploited, unauthenticated, network, KEV 2026-12-10 per cisa-kev recipe, Microsoft says patch internet-facing first).
- 13 IIS Detection adds CCCS encoded-characters pointer and Censys pre-patch log review: confirmed fixed, both verbatim on the pages.
- 16 Contracon 'the account it describes is designed to survive': confirmed fixed against the SOCRadar sentence.
- 20 nfs2root generic-kernel scoping: only partly fixed, the body 'Distribution status' sentence still says 'only' (new F4 25df4b0d6c).
- 21 nfs2root section sentence scoped and cited: scoped, but the fix names the wrong Ubuntu packages (new F3 b02a858776).
- 22 nfs2root headline: confirmed fixed.
- 23 nfs2root summary: confirmed fixed (generic kernels, 24.04 and 22.04 vulnerable, work in progress, per the linux package rows).
- 24 nfs2root actions[0]: confirmed fixed.

### F3 Citation does not support the claim

#2 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · claim b02a858776 · "the same page lists fixed 7.0 cloud kernels for 24.04 LTS in the linux-aws, linux-azure-fde, linux-gcp and linux-oracle packages"
  The page's rows for those exact package names on 24.04 LTS noble read 'linux-aws | 24.04 LTS noble | Vulnerable', 'linux-azure-fde | 24.04 LTS noble | Vulnerable', 'linux-oracle | 24.04 LTS noble | Vulnerable' and 'linux-gcp | 24.04 LTS noble | Vulnerable work in progress in 6.8.0-1081.88'. The fixed noble rows sit under the packages linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0 and linux-oracle-7.0. A reader who checks the named packages finds them vulnerable. Fix: name the four packages with the '-7.0' suffix (this fire's scoping fix introduced the wrong names).
  class: fix

#3 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 62a81b4ada · "The 2026-12-08 .NET Framework update for NemesIIS does not carry this fix, so servers patched only for NemesIIS stay exposed."
  Tenable (the only page that treats this, https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) says 'Microsoft's advisory does not list the December 8 .NET Framework updates for NemesIIS as a fix for it' and 'Microsoft does not say whether the out-of-band update includes the December 8 .NET Framework updates for NemesIIS'; Microsoft's blog even says to 'Install the latest Windows and .NET Framework security updates applicable to your configuration'. 'Does not list as a fix' became 'does not carry this fix' and 'stay exposed', asserted as fact with no citation. The body sentence ('Tenable notes that Microsoft's advisory lists only the out-of-band Windows updates, not the 2026-12-08 .NET Framework updates') is right. Fix: state it as the advisory not listing the NemesIIS update, then 'install the Windows update even where NemesIIS is patched'. The same wording recurs in the headline's 'separate from NemesIIS' (supported as a separate flaw, fine), immediate_action and actions[0] (separate findings).
  class: modality

#4 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 78fbf29ed5 · "and the 2026-12-08 NemesIIS .NET Framework update does not carry this fix"
  immediate_action restates the same escalation as the summary finding: Tenable says Microsoft's advisory 'lists only its out-of-band Windows updates, not the December 8 .NET Framework updates for NemesIIS', not that the NemesIIS update lacks the fix. Rephrase as 'Microsoft's advisory lists only the out-of-band Windows updates, not the NemesIIS .NET Framework update'.
  class: modality

#5 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 52dfe17eeb · "including servers already patched for NemesIIS on 2026-12-08, because that .NET Framework update does not carry this fix."
  actions[0] gives as its reason a fact Tenable does not state ('Microsoft does not list its update as a fix for CVE-2026-105519'; 'Microsoft does not say whether the out-of-band update includes the December 8 .NET Framework updates'). Reword the reason to 'because Microsoft's advisory lists only the out-of-band Windows updates'.
  class: modality

#6 · 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin · claim bc03cfa6e8 · "SOCRadar names no vulnerability or fixed version, and the persistence lives in the device configuration rather than in the firmware."
  The absence claim is wrong as written. SOCRadar (https://socradar.io/blog/contracon-ransomware-the-gentlemen-krybit/) names CVE-2024-55591 and CVE-2025-24472, the FortiOS flaws Forescout's cited report covers: 'Matching account naming conventions and daily persistence cycles were documented in March 2025 reporting on the Mora_001 threat actor and its SuperBlack ransomware, which exploited CVE-2024-55591 and CVE-2025-24472', and it says the operator pivoted through 'vulnerable FortiGate firewalls'. It names no vulnerability as the access path into the 238 devices. Fix: 'SOCRadar names no vulnerability as the access path into these devices; it cites CVE-2024-55591 and CVE-2025-24472 only for the 2025 Mora_001 campaign'. Also useful to the reader: those two flaws are the ones Forescout ties to the same stitch.
  class: scope

#7 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · "ENISA's record, last updated on 2026-11-28, adds 5.10.275, 5.15.226, 6.1.193 and 6.6.163"
  (low confidence) (pre-existing) The cached EUVD record read this fire (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130020) shows 'dateUpdated: Dec 8, 2026, 12:59:40 PM', not 2026-11-28; text this fire did not change, and I cannot see what the 8 December update altered. Consider 'last updated 2026-11-28 when first read' or 'as read on <date>, updated 2026-12-08'.
  class: date

### F4 Unsupported / hallucinated facts

#1 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · claim 25df4b0d6c · "Ubuntu, as of 2026-12-10, lists fixed kernels for 26.04 LTS and 26.10 only"
  Body paragraph 'Distribution status' (line 183): the sentence was rewritten this fire but still says 'only'. Ubuntu's page (https://ubuntu.com/security/CVE-2026-99362, Last updated 10 December 2026) lists fixed 24.04 LTS noble kernels too: linux-aws-7.0 'Fixed in 7.0.0-1021.22~24.04.1', linux-azure-fde-7.0 'Fixed in 7.0.0-1023.23~24.04.1', linux-gcp-7.0 'Fixed in 7.0.0-1021.23~24.04.1', linux-oracle-7.0 'Fixed in 7.0.0-1020.24~24.04.1'; it also lists fixed 26.04 kernels for many other packages. The newest section of the same entry says so. The headline, summary and actions[0] were scoped to the generic kernel, this sentence was not. Fix: 'lists fixed generic linux kernels for 26.04 LTS and 26.10 only, with the generic 24.04 LTS and 22.04 LTS kernels marked vulnerable, work in progress'.
  class: scope

### Verdict

NEEDS_FIXES (truth: 6, editorial: 0, advisory: 1)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 57 in scope, 57 with a verdict row (F3 5, F4 1, ok 51)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: 25df4b0d6c
  url_or_quote: "Ubuntu, as of 2026-12-10, lists fixed kernels for 26.04 LTS and 26.10 only"
  summary: "Body paragraph 'Distribution status' (line 183): the sentence was rewritten this fire but still says 'only'. Ubuntu's page (https://ubuntu.com/security/CVE-2026-99362, Last updated 10 December 2026) lists fixed 24.04 LTS noble kernels too: linux-aws-7.0 'Fixed in 7.0.0-1021.22~24.04.1', linux-azure-fde-7.0 'Fixed in 7.0.0-1023.23~24.04.1', linux-gcp-7.0 'Fixed in 7.0.0-1021.23~24.04.1', linux-oracle-7.0 'Fixed in 7.0.0-1020.24~24.04.1'; it also lists fixed 26.04 kernels for many other packages. The newest section of the same entry says so. The headline, summary and actions[0] were scoped to the generic kernel, this sentence was not. Fix: 'lists fixed generic linux kernels for 26.04 LTS and 26.10 only, with the generic 24.04 LTS and 22.04 LTS kernels marked vulnerable, work in progress'."
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: b02a858776
  url_or_quote: "the same page lists fixed 7.0 cloud kernels for 24.04 LTS in the linux-aws, linux-azure-fde, linux-gcp and linux-oracle packages"
  summary: "The page's rows for those exact package names on 24.04 LTS noble read 'linux-aws | 24.04 LTS noble | Vulnerable', 'linux-azure-fde | 24.04 LTS noble | Vulnerable', 'linux-oracle | 24.04 LTS noble | Vulnerable' and 'linux-gcp | 24.04 LTS noble | Vulnerable work in progress in 6.8.0-1081.88'. The fixed noble rows sit under the packages linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0 and linux-oracle-7.0. A reader who checks the named packages finds them vulnerable. Fix: name the four packages with the '-7.0' suffix (this fire's scoping fix introduced the wrong names)."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 62a81b4ada
  url_or_quote: "The 2026-12-08 .NET Framework update for NemesIIS does not carry this fix, so servers patched only for NemesIIS stay exposed."
  summary: "Tenable (the only page that treats this, https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) says 'Microsoft's advisory does not list the December 8 .NET Framework updates for NemesIIS as a fix for it' and 'Microsoft does not say whether the out-of-band update includes the December 8 .NET Framework updates for NemesIIS'; Microsoft's blog even says to 'Install the latest Windows and .NET Framework security updates applicable to your configuration'. 'Does not list as a fix' became 'does not carry this fix' and 'stay exposed', asserted as fact with no citation. The body sentence ('Tenable notes that Microsoft's advisory lists only the out-of-band Windows updates, not the 2026-12-08 .NET Framework updates') is right. Fix: state it as the advisory not listing the NemesIIS update, then 'install the Windows update even where NemesIIS is patched'. The same wording recurs in the headline's 'separate from NemesIIS' (supported as a separate flaw, fine), immediate_action and actions[0] (separate findings)."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 78fbf29ed5
  url_or_quote: "and the 2026-12-08 NemesIIS .NET Framework update does not carry this fix"
  summary: "immediate_action restates the same escalation as the summary finding: Tenable says Microsoft's advisory 'lists only its out-of-band Windows updates, not the December 8 .NET Framework updates for NemesIIS', not that the NemesIIS update lacks the fix. Rephrase as 'Microsoft's advisory lists only the out-of-band Windows updates, not the NemesIIS .NET Framework update'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 52dfe17eeb
  url_or_quote: "including servers already patched for NemesIIS on 2026-12-08, because that .NET Framework update does not carry this fix."
  summary: "actions[0] gives as its reason a fact Tenable does not state ('Microsoft does not list its update as a fix for CVE-2026-105519'; 'Microsoft does not say whether the out-of-band update includes the December 8 .NET Framework updates'). Reword the reason to 'because Microsoft's advisory lists only the out-of-band Windows updates'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin
  claim_id: bc03cfa6e8
  url_or_quote: "SOCRadar names no vulnerability or fixed version, and the persistence lives in the device configuration rather than in the firmware."
  summary: "The absence claim is wrong as written. SOCRadar (https://socradar.io/blog/contracon-ransomware-the-gentlemen-krybit/) names CVE-2024-55591 and CVE-2025-24472, the FortiOS flaws Forescout's cited report covers: 'Matching account naming conventions and daily persistence cycles were documented in March 2025 reporting on the Mora_001 threat actor and its SuperBlack ransomware, which exploited CVE-2024-55591 and CVE-2025-24472', and it says the operator pivoted through 'vulnerable FortiGate firewalls'. It names no vulnerability as the access path into the 238 devices. Fix: 'SOCRadar names no vulnerability as the access path into these devices; it cites CVE-2024-55591 and CVE-2025-24472 only for the 2025 Mora_001 campaign'. Also useful to the reader: those two flaws are the ones Forescout ties to the same stitch."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  url_or_quote: "ENISA's record, last updated on 2026-11-28, adds 5.10.275, 5.15.226, 6.1.193 and 6.6.163"
  summary: "(low confidence) (pre-existing) The cached EUVD record read this fire (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130020) shows 'dateUpdated: Dec 8, 2026, 12:59:40 PM', not 2026-11-28; text this fire did not change, and I cannot see what the 8 December update altered. Consider 'last updated 2026-11-28 when first read' or 'as read on <date>, updated 2026-12-08'."
```

## Retro

The scope's passages for the nfs2root section claim pointed at the CVE description, so the real check (Ubuntu status table, 1100 lines) needed a manual grep of the cached body.
Claims on an absence or a count in a derived sentence (Contracon Exposure) carry no passages; a mentions block for 'names no vulnerability' would have saved a grep.
