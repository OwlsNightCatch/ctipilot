**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T04:56:02Z · ended_at=2026-12-17T05:01:54Z · duration_seconds=352

## Verification report: 2026-12-17T0355Z-intel (iter1.s7, role first)

### F3 Citation does not support the claim

#1 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · claim 49166d9cac · "and on-disk integrity checks see nothing ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap))"
  The cited agus.red page says "Memory only: nothing touches disk, and a reboot or `drop_caches` restores `su`" and never mentions integrity checking (the word does not occur on the page). The sentence about disk-based integrity checks is carried by the co-cited The Hacker News page ("That also means disk-based integrity checks will not see the change on their own."). Cite that clause to The Hacker News, or drop it.
  class: scope

#4 · 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves · claim 8eb25ad34e · "CVE-2026-58072 (9.0) gives arbitrary file write leading to code execution"
  Veeam KB4893 hedges the impact: "A vulnerability in Veeam Service Provider Console allowing arbitrary file write on the management server, which can lead to remote code execution." The summary states it flat ("gives ... leading to code execution"), dropping "can". Write "arbitrary file write that can lead to code execution" (the body's sentence "permits arbitrary file write on the management server leading to remote code execution" has the same flattening).
  class: modality

#5 · 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves · claim 3b8068aeb9 · "Veeam's two KB articles carry the CVSS v4.0 scores and the affected and fixed builds, and CERT-FR and NCSC-NL restate them without independent assessment."
  (low confidence) Neither page restates what the KB articles carry. NCSC-NL (NCSC-2026-0276) gives CVE descriptions, "Kans: medium / Schade: high" and "Zie bijgevoegde referenties", with no CVSS v4.0 score and no build number. CERT-FR (CERTFR-2026-AVI-0968) gives only the affected boundary ("Service Provider Console versions antérieures à 9.3.0.35057", "Veeam ONE versions antérieures à 13.1.0.7034") and no score. Narrow to "restate the affected versions" for CERT-FR and drop the scores and builds from NCSC-NL's part.
  class: scope

#7 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim a4257a1009 · "This supersedes Previdian's note of 2026-12-12 that the flaw was not in CISA's catalogue."
  (low confidence) Previdian's page (previdian.com/CVE-2026-145705) is dated 2026-12-08 by its metadata and the earlier section cites it as "[Previdian, 2026-12-08]"; 2026-12-12 is the day the entry read it ("as of 2026-12-12"). "Previdian's note of 2026-12-12" dates the note to the read day. Write "Previdian's page as read on 2026-12-12". The page text still says "the vulnerability is not in CISA KEV" beside a header chip "In CISA KEV".
  class: date

### F8 Needs more research

#3 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · "sourcing_note: The Hacker News relays it and adds the stable kernel table and distribution status"
  The body carries no distribution fix status although The Hacker News supplies it and the sourcing note says it was added: "The Debian tracker shows the fix in the unstable branch and in a trixie security update, while its bookworm packages are still marked vulnerable as of publication ... Red Hat ... had not listed fixed packages when this article was published, and Ubuntu had not yet published a page for the CVE." The summary's "distribution packages lag" and the cves[].fixed "distribution packages lag" rest on that and are uncited in the body. Add one cited sentence with the as-of date so a SOC can tell which distributions have a kernel to move to.

#8 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "**Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today"
  (low confidence) The new section makes IIS2Bleed (CVE-2026-145705, HTTP.sys) an exploited, KEV-listed flaw whose fix is the December Windows security update (MSRC lists KB5134640, KB5134642, KB5133464, KB5134635 and others), but the headline, summary, Defender takeaway and both actions still tell the reader to install only the .NET Framework update. Only cves[] carries the new status. A one-sentence mention in the Defender takeaway of the separate Windows update would close it, if the editor wants the entry to carry that flaw's remediation.

### F9 Surface contradiction

#6 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 7118c38ccc · "status: [exploited, cisa-kev, patch-available, poc-public] ... Microsoft revised its record ... to say "As of 12/16/2026, Microsoft has reliable evidence of exploitation of this vulnerability""
  The same MSRC record (read fresh, both the page extract and the msrc API) still prints "Publicly disclosed: No. Exploited: No. Latest software release: Exploitation Less Likely." and a temporal vector E:U, next to revision 1.1 "As of 12/16/2026, Microsoft has reliable evidence of exploitation". The entry quotes only the revision and sets status exploited (CISA's KEV listing backs that), without saying the record's structured flags had not been updated when read on 2026-12-17. Add one clause so a reader opening the MSRC page is not surprised.

### F14 Quantifier without source

#2 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · claim 2aab8203d0 · "treat this as a post-foothold amplifier on every Linux host"
  (low confidence) "every Linux host" is a scope word the cited page does not use for hosts, and the entry's own body and cves[] say RHEL 7.9 is not affected; agus.red's table also lists SLES 12 SP5 (4.12.14) as "not affected". Say "on every Linux host with an affected kernel" or name the exempt builds.
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 2, advisory: 4)

Coverage: no missed angle found
Claims: 40 in scope, 40 with a verdict row (F14 1, F3 4, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  claim_id: "49166d9cac"
  url_or_quote: "and on-disk integrity checks see nothing ([Niccolini, 2026-12-16](https://agus.red/DirtyWrap))"
  summary: >-
    The cited agus.red page says "Memory only: nothing touches disk, and a reboot or `drop_caches` restores `su`" and never mentions integrity checking (the word does not occur on the page). The sentence about disk-based integrity checks is carried by the co-cited The Hacker News page ("That also means disk-based integrity checks will not see the change on their own."). Cite that clause to The Hacker News, or drop it.
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  claim_id: "2aab8203d0"
  url_or_quote: "treat this as a post-foothold amplifier on every Linux host"
  summary: >-
    (low confidence) "every Linux host" is a scope word the cited page does not use for hosts, and the entry's own body and cves[] say RHEL 7.9 is not affected; agus.red's table also lists SLES 12 SP5 (4.12.14) as "not affected". Say "on every Linux host with an affected kernel" or name the exempt builds.
- code: F8
  category: needs-more-research
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  url_or_quote: "sourcing_note: The Hacker News relays it and adds the stable kernel table and distribution status"
  summary: >-
    The body carries no distribution fix status although The Hacker News supplies it and the sourcing note says it was added: "The Debian tracker shows the fix in the unstable branch and in a trixie security update, while its bookworm packages are still marked vulnerable as of publication ... Red Hat ... had not listed fixed packages when this article was published, and Ubuntu had not yet published a page for the CVE." The summary's "distribution packages lag" and the cves[].fixed "distribution packages lag" rest on that and are uncited in the body. Add one cited sentence with the as-of date so a SOC can tell which distributions have a kernel to move to.
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: "8eb25ad34e"
  url_or_quote: "CVE-2026-58072 (9.0) gives arbitrary file write leading to code execution"
  summary: >-
    Veeam KB4893 hedges the impact: "A vulnerability in Veeam Service Provider Console allowing arbitrary file write on the management server, which can lead to remote code execution." The summary states it flat ("gives ... leading to code execution"), dropping "can". Write "arbitrary file write that can lead to code execution" (the body's sentence "permits arbitrary file write on the management server leading to remote code execution" has the same flattening).
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: "3b8068aeb9"
  url_or_quote: "Veeam's two KB articles carry the CVSS v4.0 scores and the affected and fixed builds, and CERT-FR and NCSC-NL restate them without independent assessment."
  summary: >-
    (low confidence) Neither page restates what the KB articles carry. NCSC-NL (NCSC-2026-0276) gives CVE descriptions, "Kans: medium / Schade: high" and "Zie bijgevoegde referenties", with no CVSS v4.0 score and no build number. CERT-FR (CERTFR-2026-AVI-0968) gives only the affected boundary ("Service Provider Console versions antérieures à 9.3.0.35057", "Veeam ONE versions antérieures à 13.1.0.7034") and no score. Narrow to "restate the affected versions" for CERT-FR and drop the scores and builds from NCSC-NL's part.
- code: F9
  category: surface-contradiction
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "7118c38ccc"
  url_or_quote: "status: [exploited, cisa-kev, patch-available, poc-public] ... Microsoft revised its record ... to say \"As of 12/16/2026, Microsoft has reliable evidence of exploitation of this vulnerability\""
  summary: >-
    The same MSRC record (read fresh, both the page extract and the msrc API) still prints "Publicly disclosed: No. Exploited: No. Latest software release: Exploitation Less Likely." and a temporal vector E:U, next to revision 1.1 "As of 12/16/2026, Microsoft has reliable evidence of exploitation". The entry quotes only the revision and sets status exploited (CISA's KEV listing backs that), without saying the record's structured flags had not been updated when read on 2026-12-17. Add one clause so a reader opening the MSRC page is not surprised.
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "a4257a1009"
  url_or_quote: "This supersedes Previdian's note of 2026-12-12 that the flaw was not in CISA's catalogue."
  summary: >-
    (low confidence) Previdian's page (previdian.com/CVE-2026-145705) is dated 2026-12-08 by its metadata and the earlier section cites it as "[Previdian, 2026-12-08]"; 2026-12-12 is the day the entry read it ("as of 2026-12-12"). "Previdian's note of 2026-12-12" dates the note to the read day. Write "Previdian's page as read on 2026-12-12". The page text still says "the vulnerability is not in CISA KEV" beside a header chip "In CISA KEV".
- code: F8
  category: needs-more-research
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: "**Defender takeaway:** patch and restart every IIS host with ASP.NET on .NET Framework today"
  summary: >-
    (low confidence) The new section makes IIS2Bleed (CVE-2026-145705, HTTP.sys) an exploited, KEV-listed flaw whose fix is the December Windows security update (MSRC lists KB5134640, KB5134642, KB5133464, KB5134635 and others), but the headline, summary, Defender takeaway and both actions still tell the reader to install only the .NET Framework update. Only cves[] carries the new status. A one-sentence mention in the Defender takeaway of the separate Windows update would close it, if the editor wants the entry to carry that flaw's remediation.
```

## Retro

Scope passages for Veeam rows were mostly the same CCCS sentence; the KB4892 fix-build table is only in the raw html.txt (extract drops it), so grepping 'other' first would save a call.
The MSRC cached body prints 'Exploited: No' beside the 1.1 revision note; a one-line scope hint when a page holds contradictory flags would speed this check.
none
