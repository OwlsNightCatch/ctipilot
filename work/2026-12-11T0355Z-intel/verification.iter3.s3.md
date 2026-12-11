**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:46:55Z · ended_at=2026-12-11T05:53:06Z · duration_seconds=371

## Verification report: 2026-12-11T0355Z-intel (iter3.s3, role post-fix)

### Deltas

- 3 Mitel record summary: confirmed fixed (now 'where CERT-FR's relay of revision 1.0 gave R2.1.0.9-2 and earlier'; CERT-FR page lists R2.1.0.9-2, Mitel revision history lists only the hardening-script change)
- 9 IIS summary: confirmed fixed (now Tenable's wording: 'Microsoft's advisory for CVE-2026-105519 lists only its out-of-band Windows updates, not the December 8 .NET Framework updates for NemesIIS')
- 10 IIS immediate_action: confirmed fixed, same wording
- 11 IIS actions[0]: confirmed fixed, the reason is now the Tenable statement
- 18 Vapor Panda body: confirmed fixed (SAML harvest and golden ticket scoped to 'one targeted telecommunications provider', matching 'At one targeted telecom provider')
- 19 Vapor Panda summary: confirmed fixed (victims separated)
- 20 Vapor Panda record summary: NOT fixed. The updates[] record summary still reads '... a forged golden ticket and a device-code phishing page against a government entity in North America' (entry lines 69-71) although remediation.iter2 records it as applied; see finding 1.

### F3 Citation does not support the claim

#1 · 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries · claim b2e24d4fb5 · "adds identity-layer tradecraft: signed SAML responses harvested from SSO debug logs, a forged golden ticket and a device-code phishing page against a government entity in North America."
  Iteration 2 finding 20 (the same quote) is recorded as applied, but the updates[] record summary in the entry file is unchanged (lines 69-71). The series still ends in 'against a government entity in North America', so it reads as the target of all three items. CrowdStrike (https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/): 'At one targeted telecom provider, VAPOR PANDA targeted the identity layer. They harvested signed SAML responses ... forged a golden ticket', and separately 'crafted two phishing pages designed to target a North America-based government entity'. The section and the frontmatter summary already separate the victims, so the record summary no longer states what the section states (check 10d). Fix: 'signed SAML responses harvested from SSO debug logs and a forged golden ticket at one telecommunications provider, and a device-code phishing page against a government entity in North America'.
  class: scope

#2 · 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries · claim 758cf408fb · "CrowdStrike also newly reports Cobalt Strike staged in an open directory, with no deployment observed"
  The page's hedge is 'directly': 'Staged in an open directory with a legitimate JetBrains executable ... no deployment was directly observed' (https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/). 'No deployment observed' drops it and says more than the page. Fix: 'with no deployment directly observed'.
  class: modality

#3 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 8eb8cf7ac8 · "On a server where threat actor activity is suspected, Microsoft says to investigate whether ASP.NET machine keys or other sensitive information were exposed, because attackers may use stolen machine keys to keep access after the update"
  Microsoft's blog (https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519) bounds the advice: 'If you suspect or detect threat actor activity on a server running classic ASP.NET on .NET Framework, investigate whether ASP.NET machine keys or other sensitive information may have been exposed.' The clause drops 'running classic ASP.NET on .NET Framework' and states the advice for any server with suspected activity. Fix: restore the bound.
  class: scope

#4 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim ec46702291 · "an improper resolution of path equivalence (CWE-41) in Internet Information Services that it rates Critical"
  (low confidence) The clause cites only https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519, whose msrc-api extract (cached and fresh) says 'Improper resolution of path equivalence in Microsoft Internet Information Services allows an unauthorized attacker to execute code over a network' and carries no CWE id. 'CWE-41' is on the Censys page ('improper resolution of path equivalence flaw (CWE-41)') and the Canadian Centre page, neither cited at this clause. The raw MSRC page may print a weakness field the extract drops. Fix: cite Censys or the Canadian Centre for the CWE id, or drop it.

#5 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim e699faec10 · "shipped out-of-band Windows updates on 2026-12-10, which need a restart"
  (low confidence) Tenable, cited in the entry (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched), says: 'Its update table marks the Windows Server 2025 and Windows 11 hotpatch packages as not requiring a restart'. MSRC itself says 'restart your device'. The blanket 'need a restart' (and 'complete the restart today' in immediate_action) drops that exception; consider 'need a restart (the hotpatch packages are marked as not requiring one, per Tenable)'.
  class: modality

### F9 Surface contradiction

#7 · 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries · "A single vendor report built on CrowdStrike's own telemetry and on transcripts recovered from an exposed ARTEX controller"
  (low confidence) The sourcing_note was not touched by this update, but the entry now cites two CrowdStrike reports (2026-10-29 and 2026-12-10, sources[] and the update section). 'A single vendor report' is stale against the newest section; 'two reports from a single vendor' would be current (the 'no second source' limb still holds).

### F14 Quantifier without source

#6 · 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · claim 25a18ec91d · "Fortinet is the only source for the exploitation statement, which it makes about its own product"
  (low confidence) The ENISA EUVD record the entry cites (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152089) also states 'Exploited since Dec 9, 2026, 12:00:00 AM'. The record is probably derived from Fortinet's advisory, which is why this is low confidence, but 'only source' is literally contradicted by a cited page. Fix: say the exploitation statement originates with Fortinet and that ENISA's record and CISA's catalogue only restate it.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 3, editorial: 0, advisory: 4)

Coverage: no missed angle found (shard s3 scope only; whole-run checks 19 and 20 belong to s1)
Claims: 56 in scope, 56 with a verdict row (F14 1, F3 5, ok 50)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
  claim_id: b2e24d4fb5
  url_or_quote: "adds identity-layer tradecraft: signed SAML responses harvested from SSO debug logs, a forged golden ticket and a device-code phishing page against a government entity in North America."
  summary: "Iteration 2 finding 20 (the same quote) is recorded as applied, but the updates[] record summary in the entry file is unchanged (lines 69-71). The series still ends in 'against a government entity in North America', so it reads as the target of all three items. CrowdStrike (https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/): 'At one targeted telecom provider, VAPOR PANDA targeted the identity layer. They harvested signed SAML responses ... forged a golden ticket', and separately 'crafted two phishing pages designed to target a North America-based government entity'. The section and the frontmatter summary already separate the victims, so the record summary no longer states what the section states (check 10d). Fix: 'signed SAML responses harvested from SSO debug logs and a forged golden ticket at one telecommunications provider, and a device-code phishing page against a government entity in North America'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
  claim_id: 758cf408fb
  url_or_quote: "CrowdStrike also newly reports Cobalt Strike staged in an open directory, with no deployment observed"
  summary: "The page's hedge is 'directly': 'Staged in an open directory with a legitimate JetBrains executable ... no deployment was directly observed' (https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/). 'No deployment observed' drops it and says more than the page. Fix: 'with no deployment directly observed'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 8eb8cf7ac8
  url_or_quote: "On a server where threat actor activity is suspected, Microsoft says to investigate whether ASP.NET machine keys or other sensitive information were exposed, because attackers may use stolen machine keys to keep access after the update"
  summary: "Microsoft's blog (https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519) bounds the advice: 'If you suspect or detect threat actor activity on a server running classic ASP.NET on .NET Framework, investigate whether ASP.NET machine keys or other sensitive information may have been exposed.' The clause drops 'running classic ASP.NET on .NET Framework' and states the advice for any server with suspected activity. Fix: restore the bound."
- code: F3
  category: claim-not-supported
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: ec46702291
  url_or_quote: "an improper resolution of path equivalence (CWE-41) in Internet Information Services that it rates Critical"
  summary: "(low confidence) The clause cites only https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519, whose msrc-api extract (cached and fresh) says 'Improper resolution of path equivalence in Microsoft Internet Information Services allows an unauthorized attacker to execute code over a network' and carries no CWE id. 'CWE-41' is on the Censys page ('improper resolution of path equivalence flaw (CWE-41)') and the Canadian Centre page, neither cited at this clause. The raw MSRC page may print a weakness field the extract drops. Fix: cite Censys or the Canadian Centre for the CWE id, or drop it."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: e699faec10
  url_or_quote: "shipped out-of-band Windows updates on 2026-12-10, which need a restart"
  summary: "(low confidence) Tenable, cited in the entry (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched), says: 'Its update table marks the Windows Server 2025 and Windows 11 hotpatch packages as not requiring a restart'. MSRC itself says 'restart your device'. The blanket 'need a restart' (and 'complete the restart today' in immediate_action) drops that exception; consider 'need a restart (the hotpatch packages are marked as not requiring one, per Tenable)'."
- code: F14
  category: quantifier-without-source
  class: attribution
  entry: 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer
  claim_id: 25a18ec91d
  url_or_quote: "Fortinet is the only source for the exploitation statement, which it makes about its own product"
  summary: "(low confidence) The ENISA EUVD record the entry cites (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152089) also states 'Exploited since Dec 9, 2026, 12:00:00 AM'. The record is probably derived from Fortinet's advisory, which is why this is low confidence, but 'only source' is literally contradicted by a cited page. Fix: say the exploitation statement originates with Fortinet and that ENISA's record and CISA's catalogue only restate it."
- code: F9
  category: surface-contradiction
  entry: 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
  url_or_quote: "A single vendor report built on CrowdStrike's own telemetry and on transcripts recovered from an exposed ARTEX controller"
  summary: "(low confidence) The sourcing_note was not touched by this update, but the entry now cites two CrowdStrike reports (2026-10-29 and 2026-12-10, sources[] and the update section). 'A single vendor report' is stale against the newest section; 'two reports from a single vendor' would be current (the 'no second source' limb still holds)."
```

## Retro

The MSRC update-guide extract (msrc-api) carries no CWE or weakness field, so a CWE id cited to it cannot be settled either way without the raw page; a note on the pages: row when the extract is an API rendition would save a fresh fetch.
A recorded 'applied' remediation was not on disk for one record summary; the post-fix brief's deltas could quote the post-fix text of each changed field next to the decision so a verifier sees at once whether it landed.
