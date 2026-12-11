**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:12:29Z · ended_at=2026-12-11T05:18:40Z · duration_seconds=371

## Verification report: 2026-12-11T0355Z-intel (iter1.s4, role first)

### F2 Generic URLs

#9 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  (low confidence) The cited URL is the whole KEV catalogue feed (1,825 records), not a page about this CVE; the reader has to search a 29,000-line file for the record whose knownRansomwareCampaignUse is "Known". The claim itself is right (record CVE-2026-142748, added 2026-12-09, knownRansomwareCampaignUse Known). No per-CVE replacement was fetched.

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim ec608e6482 · "Truesec writes that Bitdefender is the only one reporting attempts to execute ransomware on IIS servers and does not report completed encryption"
  Truesec's sentence is bounded: "Among the organizations listed here, it is the only one reporting attempts to execute ransomware on IIS servers, including ransomware identified as Mallox. It does not report completed encryption." (the list is NCSC-UK, CrowdStrike, Bitdefender, Huntress). The section drops "Among the organizations listed here" and reads as a field-wide absence; the new evidence[] quote (verbatim) begins "it is the only one" with the same bound missing, and the record summary's "with no completed encryption reported" generalises it. Fix: say "among the organizations Truesec lists" and that Bitdefender does not report completed encryption.
  class: scope

#2 · 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries · claim a18616a91b · "reports that the agents wrote roughly 5,900 Python scripts while common tools such as sqlmap and nuclei were nearly absent"
  CrowdStrike (new-details page): "In a subset of recovered transcripts, worker agents wrote roughly 5,900 Python scripts, and common tools like sqlmap and nuclei were nearly absent." The entry drops the subset bound and states it of the agents generally. Fix: add "in a subset of recovered transcripts".
  class: scope

#3 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 4246cf3b0f · "its osquery and YARA hunt over them matched 8 of 8 exploit artifacts against 0 of 8 benign controls"
  Elastic: "In our lab, the hunt matched 8 of 8 exploit artifacts and 0 of 8 benign controls. This is a small controlled test, not a production false-positive estimate. Results depend on the artifacts remaining in the cache." The entry gives the figures as the hunt's result with no lab, small-test or not-a-false-positive-estimate bound, which a detection engineer would read as field precision. Fix: state it as a small lab test and carry the caveat.
  class: modality

#4 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim b3ecb4b4b3 · "Elastic's lab shows a forged cookie from a stolen machine key still works after patching until the key is rotated"
  (low confidence) Elastic's lab sentence is "A cookie generated off-host changed a protected request from 302 to 200, remained accepted after the vulnerable HTTP/2 entry path was disabled, and failed only after key rotation", with the key exposed through IIS2Bleed (CVE-2026-145705), not through NemesIIS and not after the .NET patch; the patch statement is Elastic's inference ("The December .NET update does not change a key that was already read"). "Still works after patching" in the record summary reads the lab as a patched-server test. The same summary's "with no completed encryption reported" has the Truesec bound problem of finding on ec608e6482.
  class: modality

### F9 Surface contradiction

#6 · 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · "Fortinet is the only source for the exploitation statement, which it makes about its own product, and CISA's catalogue did not list the flaw at the 2026-12-09 release."
  This fire set cves[].status to include cisa-kev (cisa-kev recipe: CVE-2026-147577 added 2026-12-10, release 2026.12.10), but the sourcing_note still says Fortinet is the only source for exploitation and that the catalogue did not list the flaw; the entry now carries a KEV status with no sentence or source that says so, and tags lacks cisa-kev although the NemesIIS entry's tags carry it. Update sourcing_note (and the tag) in the same record, or declare the change, so the status and the note agree.
  class: exploitation

#7 · 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 · "The exploitation attempts rest on watchTowr's own honeypot observation, and JetBrains' statement that it was not aware of exploitation dates from publication on 2026-12-02."
  (low confidence) cves[].status now includes cisa-kev (cisa-kev recipe: CVE-2026-136858 added 2026-12-10; ENISA's record says "Exploited since Dec 10, 2026"), while sourcing_note, headline ("exploitation attempts seen") and summary ("exploitation attempts") still present watchTowr's honeypot as the exploitation basis, and tags lacks cisa-kev. Confirm whether the KEV listing should reach sourcing_note and the headline or tags; the internal record declares only cves.
  class: exploitation

#8 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · "while the second wave of 2026-11-02 and the German, Swiss and blood-service cases rest on victim statements and press, with no authority naming a vector."
  The BACS report this fire cites is an authority source for the Swiss second-wave impact ("Von der zweiten Welle waren auch Geschäfte in der Schweiz betroffen. Ein Unternehmen musste kurze Zeit seinen Betrieb schliessen") and says "In most cases the approach was described as unsophisticated, since the attackers gained access via default credentials or basic precautions were missing"; sourcing_note still says the Swiss cases rest on victim statements and press with no authority naming a vector. The record declares fields body and sources only. Fix: update sourcing_note to say BACS now reports the Swiss cases and names default credentials as the usual way in.
  class: scope

### F11 Editorial / less-is-more flags

#10 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "and the section carries new hunt material, scale figures, Siemens and Xerox supplier impact and the canton of Neuchâtel's finding of no compromise."
  The record summary ends by narrating the section's contents instead of the new facts, and the section's last line "has its own entry" (CVE-2026-105519) is a cross-reference to the brief's structure; entry references[] is empty. State the facts or drop the clause, and say which flaw instead of pointing at an entry.

#11 · 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries · "Two further implants are named: a Linux implant compiled with Zig ... and a Windows backdoor"
  The section says implants "are named" but gives neither name (Pressgang, Graphode in the CrowdStrike table), so a hunter cannot search them; entities[] carries no malware key for them either.

### F14 Quantifier without source

#5 · 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries · claim 871fee3e16 · "Two further implants are named: a Linux implant compiled with Zig ... and a Windows backdoor that uses OneDrive and the Graph API"
  (low confidence) The page's Table 1 lists four malware families: BLOODALCHEMY (reported in the original post), Cobalt Strike ("Newly reported in this post", staged with a legitimate JetBrains executable that loads libcef.dll, no deployment observed), Pressgang and Graphode ("Newly discovered"). "Two further" counts only the two new implants and omits the third newly reported family; the record summary (0d08b47ec2) repeats "two further implants". Fix: name the families and say which are newly discovered and which newly reported.
  class: count

### Verdict

NEEDS_FIXES (truth: 3, editorial: 2, advisory: 6)

Coverage: no missed angle found within shard s4 (whole-run checks 19 and 20 belong to shard s1)
Claims: 51 in scope, 51 with a verdict row (F14 1, F3 4, ok 46)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: ec608e6482
  url_or_quote: Truesec writes that Bitdefender is the only one reporting attempts to execute ransomware on IIS servers and does not report completed encryption
  summary: 'Truesec''s sentence is bounded: "Among the organizations listed here, it is the only one reporting attempts to execute ransomware on IIS servers, including ransomware identified as Mallox. It does not report completed encryption." (the list is NCSC-UK, CrowdStrike, Bitdefender, Huntress). The section drops "Among the organizations listed here" and reads as a field-wide absence; the new evidence[] quote (verbatim) begins "it is the only one" with the same bound missing, and the record summary''s "with no completed encryption reported" generalises it. Fix: say "among the organizations Truesec lists" and that Bitdefender does not report completed encryption.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
  claim_id: a18616a91b
  url_or_quote: reports that the agents wrote roughly 5,900 Python scripts while common tools such as sqlmap and nuclei were nearly absent
  summary: 'CrowdStrike (new-details page): "In a subset of recovered transcripts, worker agents wrote roughly 5,900 Python scripts, and common tools like sqlmap and nuclei were nearly absent." The entry drops the subset bound and states it of the agents generally. Fix: add "in a subset of recovered transcripts".'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 4246cf3b0f
  url_or_quote: its osquery and YARA hunt over them matched 8 of 8 exploit artifacts against 0 of 8 benign controls
  summary: 'Elastic: "In our lab, the hunt matched 8 of 8 exploit artifacts and 0 of 8 benign controls. This is a small controlled test, not a production false-positive estimate. Results depend on the artifacts remaining in the cache." The entry gives the figures as the hunt''s result with no lab, small-test or not-a-false-positive-estimate bound, which a detection engineer would read as field precision. Fix: state it as a small lab test and carry the caveat.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: b3ecb4b4b3
  url_or_quote: Elastic's lab shows a forged cookie from a stolen machine key still works after patching until the key is rotated
  summary: (low confidence) Elastic's lab sentence is "A cookie generated off-host changed a protected request from 302 to 200, remained accepted after the vulnerable HTTP/2 entry path was disabled, and failed only after key rotation", with the key exposed through IIS2Bleed (CVE-2026-145705), not through NemesIIS and not after the .NET patch; the patch statement is Elastic's inference ("The December .NET update does not change a key that was already read"). "Still works after patching" in the record summary reads the lab as a patched-server test. The same summary's "with no completed encryption reported" has the Truesec bound problem of finding on ec608e6482.
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
  claim_id: 871fee3e16
  url_or_quote: 'Two further implants are named: a Linux implant compiled with Zig ... and a Windows backdoor that uses OneDrive and the Graph API'
  summary: '(low confidence) The page''s Table 1 lists four malware families: BLOODALCHEMY (reported in the original post), Cobalt Strike ("Newly reported in this post", staged with a legitimate JetBrains executable that loads libcef.dll, no deployment observed), Pressgang and Graphode ("Newly discovered"). "Two further" counts only the two new implants and omits the third newly reported family; the record summary (0d08b47ec2) repeats "two further implants". Fix: name the families and say which are newly discovered and which newly reported.'
- code: F9
  category: surface-contradiction
  class: exploitation
  entry: 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer
  url_or_quote: Fortinet is the only source for the exploitation statement, which it makes about its own product, and CISA's catalogue did not list the flaw at the 2026-12-09 release.
  summary: 'This fire set cves[].status to include cisa-kev (cisa-kev recipe: CVE-2026-147577 added 2026-12-10, release 2026.12.10), but the sourcing_note still says Fortinet is the only source for exploitation and that the catalogue did not list the flaw; the entry now carries a KEV status with no sentence or source that says so, and tags lacks cisa-kev although the NemesIIS entry''s tags carry it. Update sourcing_note (and the tag) in the same record, or declare the change, so the status and the note agree.'
- code: F9
  category: surface-contradiction
  class: exploitation
  entry: 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
  url_or_quote: The exploitation attempts rest on watchTowr's own honeypot observation, and JetBrains' statement that it was not aware of exploitation dates from publication on 2026-12-02.
  summary: '(low confidence) cves[].status now includes cisa-kev (cisa-kev recipe: CVE-2026-136858 added 2026-12-10; ENISA''s record says "Exploited since Dec 10, 2026"), while sourcing_note, headline ("exploitation attempts seen") and summary ("exploitation attempts") still present watchTowr''s honeypot as the exploitation basis, and tags lacks cisa-kev. Confirm whether the KEV listing should reach sourcing_note and the headline or tags; the internal record declares only cves.'
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  url_or_quote: while the second wave of 2026-11-02 and the German, Swiss and blood-service cases rest on victim statements and press, with no authority naming a vector.
  summary: 'The BACS report this fire cites is an authority source for the Swiss second-wave impact ("Von der zweiten Welle waren auch Geschäfte in der Schweiz betroffen. Ein Unternehmen musste kurze Zeit seinen Betrieb schliessen") and says "In most cases the approach was described as unsophisticated, since the attackers gained access via default credentials or basic precautions were missing"; sourcing_note still says the Swiss cases rest on victim statements and press with no authority naming a vector. The record declares fields body and sources only. Fix: update sourcing_note to say BACS now reports the Swiss cases and names default credentials as the usual way in.'
- code: F2
  category: generic-url
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  summary: (low confidence) The cited URL is the whole KEV catalogue feed (1,825 records), not a page about this CVE; the reader has to search a 29,000-line file for the record whose knownRansomwareCampaignUse is "Known". The claim itself is right (record CVE-2026-142748, added 2026-12-09, knownRansomwareCampaignUse Known). No per-CVE replacement was fetched.
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: and the section carries new hunt material, scale figures, Siemens and Xerox supplier impact and the canton of Neuchâtel's finding of no compromise.
  summary: The record summary ends by narrating the section's contents instead of the new facts, and the section's last line "has its own entry" (CVE-2026-105519) is a cross-reference to the brief's structure; entry references[] is empty. State the facts or drop the clause, and say which flaw instead of pointing at an entry.
- code: F11
  category: editorial-advisory
  entry: 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries
  url_or_quote: 'Two further implants are named: a Linux implant compiled with Zig ... and a Windows backdoor'
  summary: The section says implants "are named" but gives neither name (Pressgang, Graphode in the CrowdStrike table), so a hunter cannot search them; entities[] carries no malware key for them either.
```

## Retro

The BACS report PDF is cached as JSON, so --grep returns one-word-per-line fragments; reading the passages took the pdf recipe into a scratch file. Scope passages for PDFs built from the joined text would save two calls.
KEV additions on already-exploited entries (TeamCity, Fortinet) are internal cves-only records and leave sourcing_note and tags stale; a claim row for sourcing_note on updated entries would let the pass catch this faster.
none beyond the above
