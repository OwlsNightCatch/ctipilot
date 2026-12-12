**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T04:48:16Z · ended_at=2026-12-12T04:55:14Z · duration_seconds=418

## Verification report: 2026-12-12T0356Z-intel (iter1.s4, role first)

### F3 Citation does not support the claim

#1 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim e746a2b1c0 · "Keystone-SDA's data journalist notes that such a listing rests on the group's own claim on its leak site"
  Nau.ch says 'Laut Datenjournalist Simon Wolanin von der Nachrichtenagentur AWP (AWP Finanznachrichten) ist ransomware.live ...'; Wolanin is AWP's data journalist, not Keystone-SDA's (Keystone-SDA Regional is the article's author). Say 'AWP's data journalist Simon Wolanin'. The next paragraph's 'The same journalist' (first activity end of June 2026) inherits the tie; the 'mainly in the USA' remark is the article's own, not attributed to Wolanin.
  class: attribution

#2 · 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · claim a871e0dbfe · "Fortinet's advisory FG-IR-26-290, which prints 2026-12-09 as its initial publication and no later revision, now carries a Recovery section"
  The page prints only '2026-12-09: Initial publication' and dates its Recovery section nowhere, so 'now carries' asserts an addition the page does not show, and the clause names no read day (the same 'now carries' is in the record summary). Write 'as read on 2026-12-12, carries a Recovery section (the page does not date it)'.
  class: revision

#6 · 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · claim fc07fb3015 · "Striga published a crash reproducer and a chain from the race to command execution"
  (low confidence) Striga links only a crash reproducer (github striga-ai/CVE-2026-137827) and describes the chain in the article; NCSC-CH, cited in the next sentence, says 'for CVE-2026-137827 demonstrated by the finder; that exploit is not public'. 'published ... a chain' reads as released exploit code. Say Striga describes (not releases) the chain and carry NCSC-CH's 'that exploit is not public'.
  class: exploitation

#7 · 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · claim dcd2ae6a32 · "event_date: 2026-12-10"
  (low confidence) The primary (Apache's vulnerabilities_24 page) dates the 2.4.72 release and CVE-2026-137827 row 2026-12-09; 2026-12-10 is Striga's later write-up (datePublished 2026-12-10). event_date follows the primary's date unless the entry is framed on the write-up alone.
  class: date

#8 · 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · claim b90d317c04 · "devices re-added or a backup from before the first indicator restored) and change the credentials of every managed FortiGate"
  (low confidence) FG-IR-26-290 says 'restoring a backup taken before the IoC detection' (the section words it right: 'before the indicators were detected'; the Defender takeaway says 'before the indicators restored'), not before the first indicator, and asks that credentials of 'all managed devices' (FortiGates or other, 'including those of the Managed FortiGates and FortiManager') be changed, not only managed FortiGates.
  class: scope

### F4 Unsupported / hallucinated facts

#3 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim e683b04f2b · "the Primarschule Wilen in Thurgau, a communal primary school"
  Nau.ch calls it 'die Primarschule Wilen TG' and names its 'Schulpräsidium'; nothing on the page says the school is communal or municipal. Drop 'communal' or cite a page that states the school's public-law status.
  class: scope

#4 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim 7d092e527c · "A Thurgau communal primary school confirmed to Keystone-SDA, as reported on 2026-12-11, a cyberattack that Booba Project lists on its leak site."
  Same unsupported descriptor 'communal' (page: 'Primarschule Wilen TG'); also the page only says ransomware.live registers the school under Booba Project, whose entries rest on the groups' leak-site claims, so 'lists on its leak site' should read 'that ransomware.live attributes to Booba Project' as the record summary words it.
  class: scope

#5 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim 6f068b4414 · "A Thurgau communal primary school confirmed a cyberattack to Keystone-SDA"
  Same unsupported 'communal' in the record summary; the Nau.ch page does not state it.
  class: scope

### F8 Needs more research

#10 · 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · "until then, stop resolving names on HTTP/2 virtual hosts (`Require ip` instead of `Require host`), per Striga"
  NCSC-CH (cited in the entry) lists the temporary measures: 'Disabling HTTP/2 (`Protocols http/1.1`) closes the path to both flaws ...; avoiding host name lookups ... covers CVE-2026-137827 only', and 'Apache lists no workaround'. The takeaway leaves the mod_ssl use-after-free CVE-2026-130807 (pre-auth, possible code execution, no host-name precondition) open without saying so. Add that the interim host-name measure does not cover CVE-2026-130807 and that disabling HTTP/2 covers both.

#11 · 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race · "affected_products: ["Apache HTTP Server"]"
  Apache's page says of CVE-2026-137827 'All releases of mod_http2 from GitHub are affected by this issue', and NCSC-CH lists 'Standalone mod_http2 (mod_h2)' as affected with 'No fixed release of the standalone mod_http2 is named'. Operators of the standalone module are not told; add it to Exposure and the takeaway.

### F9 Surface contradiction

#12 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · "The same journalist dates the group's first activity to the end of June 2026"
  (low confidence) The Record (cited in the entry) says 'The group emerged at the end of July', Proven Data says it began posting 'in late June 2026'; the sourcing_note still says they 'differ on when it first posted victims' but this update removed both dates, and the new section's 'end of June 2026' agrees with Proven Data against The Record without saying so.

### F11 Editorial / less-is-more flags

#13 · 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer · claim e2f4b971bc · "The entry's summary, immediate action, action list, detection and takeaway now carry the rebuild and credential-rotation step."
  The reader-facing record summary narrates which of the entry's own fields changed (record-keeping, 10h); keep only what the advisory now says, and see the F3 on 'now carries'.

#14 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim 6f068b4414 · "and the entry's title now describes the original water-plant case within the length bound."
  'length bound' is pipeline vocabulary and an editorial trim narrated in a reader-facing record; the title change is declared through fields only, so cut the clause.

#15 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · "The index ransomware.live listed the school on the Thursday morning before the article, dates the attack to the Wednesday"
  Relative weekdays instead of absolute dates; the article is dated 2026-12-11 (a Friday), so write 2026-12-10 for the listing and 2026-12-09 for the attack date ransomware.live gives.

#16 · 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith · "techniques: [T1027, T1027.004, T1071.001, T1573, T1113, T1560, T1083]"
  Microsoft's system component also does 'Host reconnaissance: Collects and serializes information about the compromised system' and 'Command execution: Launches processes'; T1082 (and a process-execution id) are described but unmapped.

### F13 Analytical link as fact

#9 · 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith · claim e43af0806d · "because a hash or file-name search would miss FrostyMorph-protected builds"
  (low confidence) Microsoft's page lists SHA-256 indicators and Defender signatures for FrostyMorph samples and says only that FrostyMorph derives its key from the GUID metadata stream; no cited page says the obfuscation defeats hash or file-name search. State it as the entry's inference or drop the causal clause.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 5, editorial: 2, advisory: 9)

Coverage: no missed angle found in shard s4 (whole-run checks 19 and 20 belong to shard s1); the dropped 2026-12-10 Apache item is correctly reopened on the public reproducer
Claims: 57 in scope, 57 with a verdict row (F13 1, F3 5, F4 3, ok 48)

### Findings summary (machine-readable)

```yaml
- code: "F3"
  category: "claim-not-supported"
  class: "attribution"
  entry: "2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap"
  claim_id: "e746a2b1c0"
  url_or_quote: "Keystone-SDA's data journalist notes that such a listing rests on the group's own claim on its leak site"
  summary: "Nau.ch says 'Laut Datenjournalist Simon Wolanin von der Nachrichtenagentur AWP (AWP Finanznachrichten) ist ransomware.live ...'; Wolanin is AWP's data journalist, not Keystone-SDA's (Keystone-SDA Regional is the article's author). Say 'AWP's data journalist Simon Wolanin'. The next paragraph's 'The same journalist' (first activity end of June 2026) inherits the tie; the 'mainly in the USA' remark is the article's own, not attributed to Wolanin."
- code: "F3"
  category: "claim-not-supported"
  class: "revision"
  entry: "2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer"
  claim_id: "a871e0dbfe"
  url_or_quote: "Fortinet's advisory FG-IR-26-290, which prints 2026-12-09 as its initial publication and no later revision, now carries a Recovery section"
  summary: "The page prints only '2026-12-09: Initial publication' and dates its Recovery section nowhere, so 'now carries' asserts an addition the page does not show, and the clause names no read day (the same 'now carries' is in the record summary). Write 'as read on 2026-12-12, carries a Recovery section (the page does not date it)'."
- code: "F4"
  category: "hallucinated-fact"
  class: "scope"
  entry: "2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap"
  claim_id: "e683b04f2b"
  url_or_quote: "the Primarschule Wilen in Thurgau, a communal primary school"
  summary: "Nau.ch calls it 'die Primarschule Wilen TG' and names its 'Schulpräsidium'; nothing on the page says the school is communal or municipal. Drop 'communal' or cite a page that states the school's public-law status."
- code: "F4"
  category: "hallucinated-fact"
  class: "scope"
  entry: "2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap"
  claim_id: "7d092e527c"
  url_or_quote: "A Thurgau communal primary school confirmed to Keystone-SDA, as reported on 2026-12-11, a cyberattack that Booba Project lists on its leak site."
  summary: "Same unsupported descriptor 'communal' (page: 'Primarschule Wilen TG'); also the page only says ransomware.live registers the school under Booba Project, whose entries rest on the groups' leak-site claims, so 'lists on its leak site' should read 'that ransomware.live attributes to Booba Project' as the record summary words it."
- code: "F4"
  category: "hallucinated-fact"
  class: "scope"
  entry: "2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap"
  claim_id: "6f068b4414"
  url_or_quote: "A Thurgau communal primary school confirmed a cyberattack to Keystone-SDA"
  summary: "Same unsupported 'communal' in the record summary; the Nau.ch page does not state it."
- code: "F3"
  category: "claim-not-supported"
  class: "exploitation"
  entry: "2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race"
  claim_id: "fc07fb3015"
  url_or_quote: "Striga published a crash reproducer and a chain from the race to command execution"
  summary: "(low confidence) Striga links only a crash reproducer (github striga-ai/CVE-2026-137827) and describes the chain in the article; NCSC-CH, cited in the next sentence, says 'for CVE-2026-137827 demonstrated by the finder; that exploit is not public'. 'published ... a chain' reads as released exploit code. Say Striga describes (not releases) the chain and carry NCSC-CH's 'that exploit is not public'."
- code: "F3"
  category: "claim-not-supported"
  class: "date"
  entry: "2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race"
  claim_id: "dcd2ae6a32"
  url_or_quote: "event_date: 2026-12-10"
  summary: "(low confidence) The primary (Apache's vulnerabilities_24 page) dates the 2.4.72 release and CVE-2026-137827 row 2026-12-09; 2026-12-10 is Striga's later write-up (datePublished 2026-12-10). event_date follows the primary's date unless the entry is framed on the write-up alone."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer"
  claim_id: "b90d317c04"
  url_or_quote: "devices re-added or a backup from before the first indicator restored) and change the credentials of every managed FortiGate"
  summary: "(low confidence) FG-IR-26-290 says 'restoring a backup taken before the IoC detection' (the section words it right: 'before the indicators were detected'; the Defender takeaway says 'before the indicators restored'), not before the first indicator, and asks that credentials of 'all managed devices' (FortiGates or other, 'including those of the Managed FortiGates and FortiManager') be changed, not only managed FortiGates."
- code: "F13"
  category: "analytical-link-as-fact"
  class: "attribution"
  entry: "2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith"
  claim_id: "e43af0806d"
  url_or_quote: "because a hash or file-name search would miss FrostyMorph-protected builds"
  summary: "(low confidence) Microsoft's page lists SHA-256 indicators and Defender signatures for FrostyMorph samples and says only that FrostyMorph derives its key from the GUID metadata stream; no cited page says the obfuscation defeats hash or file-name search. State it as the entry's inference or drop the causal clause."
- code: "F8"
  category: "needs-more-research"
  entry: "2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race"
  url_or_quote: "until then, stop resolving names on HTTP/2 virtual hosts (`Require ip` instead of `Require host`), per Striga"
  summary: "NCSC-CH (cited in the entry) lists the temporary measures: 'Disabling HTTP/2 (`Protocols http/1.1`) closes the path to both flaws ...; avoiding host name lookups ... covers CVE-2026-137827 only', and 'Apache lists no workaround'. The takeaway leaves the mod_ssl use-after-free CVE-2026-130807 (pre-auth, possible code execution, no host-name precondition) open without saying so. Add that the interim host-name measure does not cover CVE-2026-130807 and that disabling HTTP/2 covers both."
- code: "F8"
  category: "needs-more-research"
  entry: "2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race"
  url_or_quote: "affected_products: [\"Apache HTTP Server\"]"
  summary: "Apache's page says of CVE-2026-137827 'All releases of mod_http2 from GitHub are affected by this issue', and NCSC-CH lists 'Standalone mod_http2 (mod_h2)' as affected with 'No fixed release of the standalone mod_http2 is named'. Operators of the standalone module are not told; add it to Exposure and the takeaway."
- code: "F9"
  category: "surface-contradiction"
  entry: "2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap"
  url_or_quote: "The same journalist dates the group's first activity to the end of June 2026"
  summary: "(low confidence) The Record (cited in the entry) says 'The group emerged at the end of July', Proven Data says it began posting 'in late June 2026'; the sourcing_note still says they 'differ on when it first posted victims' but this update removed both dates, and the new section's 'end of June 2026' agrees with Proven Data against The Record without saying so."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer"
  claim_id: "e2f4b971bc"
  url_or_quote: "The entry's summary, immediate action, action list, detection and takeaway now carry the rebuild and credential-rotation step."
  summary: "The reader-facing record summary narrates which of the entry's own fields changed (record-keeping, 10h); keep only what the advisory now says, and see the F3 on 'now carries'."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap"
  claim_id: "6f068b4414"
  url_or_quote: "and the entry's title now describes the original water-plant case within the length bound."
  summary: "'length bound' is pipeline vocabulary and an editorial trim narrated in a reader-facing record; the title change is declared through fields only, so cut the clause."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap"
  url_or_quote: "The index ransomware.live listed the school on the Thursday morning before the article, dates the attack to the Wednesday"
  summary: "Relative weekdays instead of absolute dates; the article is dated 2026-12-11 (a Friday), so write 2026-12-10 for the listing and 2026-12-09 for the attack date ransomware.live gives."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith"
  url_or_quote: "techniques: [T1027, T1027.004, T1071.001, T1573, T1113, T1560, T1083]"
  summary: "Microsoft's system component also does 'Host reconnaissance: Collects and serializes information about the compromised system' and 'Command execution: Launches processes'; T1082 (and a process-execution id) are described but unmapped."
```

## Retro

The scope's pages block omitted the older cited pages the summary and sourcing_note of the Booba entry rest on (ThreatDown, Proven Data, The Record), so those had to be fetched fresh to verify unchanged summary sentences.
NCSC-CH hub posts are only readable through ncsc-csh post; listing that recipe in the pages block rows would save the failed cached lookup.
none otherwise
