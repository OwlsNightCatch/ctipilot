**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:00:52Z · ended_at=2026-12-16T05:08:04Z · duration_seconds=432

## Verification report: 2026-12-16T0355Z-intel (iter1.s7, role first)

### F3 Citation does not support the claim

#1 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 3ef0603b9d · "TYPO3 states that, combined with TYPO3-CORE-SA-2026-036 (CVE-2026-149821, High), unauthenticated attackers could also delete files and folders in the file storage; alone, 036 needs a backend user who can configure finisher options (… typo3-core-sa-2026-036)"
  The cited SA-2026-036 page has no combination statement (a grep of its cached body for 'combin|unauthenticated|SA-2026-035' finds nothing) and says only 'Exploiting this vulnerability requires a valid backend user account with access to the form editor or to the form content element.' The sentence that unauthenticated attackers could also delete files in combination with 036 is on SA-2026-035: 'In combination with the vulnerability described in TYPO3-CORE-SA-2026-036, unauthenticated attackers could also delete files and folders in the file storage.' Cite 035 for the first half and 036 for the 'alone, 036 needs a backend user' half.
  class: modality

#2 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 70f38af0f4 · "**Exposure:** … and sites running StaticFileCache with its PHP file generator ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035))"
  The Exposure clause ends on the SA-2026-035 citation, but that page never mentions StaticFileCache; the PHP-file-generator condition is on TYPO3-EXT-SA-2026-054: 'Only installations with the PHP file generator (`enableGeneratorPhp`) enabled are affected.' Add the 054 citation to the StaticFileCache half of the clause.

#3 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 677024d444 · "The StaticFileCache extension flaw CVE-2026-149917 (Critical) lets an unauthenticated attacker inject PHP; it is fixed in 15.2.4 and 16.3.2."
  The summary drops the bound the advisory puts on the StaticFileCache flaw. TYPO3-EXT-SA-2026-054 says 'Only installations with the PHP file generator (`enableGeneratorPhp`) enabled are affected' and that the pre-auth path needs `sendCacheControlHeaderRedirectAfterCacheTimeout` (default since 15.2.0). The summary states the flat 'lets an unauthenticated attacker inject PHP' with no condition, so a reader takes every StaticFileCache site below 15.2.4 for exposed. Add 'on installations with the PHP file generator enabled'.
  class: scope

### F4 Unsupported / hallucinated facts

#4 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 817549323f · "The other core advisories of the same release (SA-2026-037 to 044) were not read."
  The sourcing note says 'The other core advisories of the same release (SA-2026-037 to 044) were not read', but SA-2026-040 is in that range and is cited and read in this entry (sources[] and the Development-context paragraph). The release's core advisories run 035 to 044 (all dated 2026-12-15). Say 037 to 039 and 041 to 044.
  class: scope

#5 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 5a7b3eeb2f · "treat environment variables and site configuration (database, SMTP and encryption-key values) of an exposed Form Framework site as disclosed"
  No cited page names database, SMTP or encryption-key values. SA-2026-035 says only 'server parameters (including environment variables) and the site configuration'; SA-2026-036, -040 and EXT-054 add nothing to it (grep for database, SMTP, encrypt and credential on all four finds no match). The parenthetical is the entry's inference stated as what the leak contains. Drop it, or say 'secrets held in environment variables or site settings'.

### F8 Needs more research

#10 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · "**Defender takeaway:** update the core and the extension; until then, treat environment variables …"
  A post-update step the 054 advisory states is missing from the Defender takeaway and the Detection line: 'Cache files generated before the update are not changed by the update and may still contain injected code. After updating, remove all generated static files, for example by flushing the StaticFileCache in the backend module or by deleting the directory typo3temp/assets/tx_staticfilecache/.' The takeaway stops at 'update the core and the extension'. Add the flush and name the directory in Detection (the 'PHP files … that no normal page build produced' phrase is loose: per the advisory the injected code sits inside cache files the extension writes from the crafted URI).

#11 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · "fixed in 4.4.6.4"
  The fix claim (title, headline, cves[].fixed) rests on the repository and a VulDB relay only, and the entry never read DrayTek's own artifact although NCSC Ireland links the firmware directory. DrayTek's 4.4.6.4 release note for Vigor2962 (https://fw.draytek.com.tw/Vigor2962/Firmware/v4.4.6.4/DrayTek_Vigor2962_V4.4.6.4_release-note.pdf, read this pass) is typed 'Release Type: Critical – Upgrade immediately to address urgent security issues or major system risks' but lists no DNS, CNAME or DrayOS resolver fix (its security items name SQLite, the Web UI login page, TR-069 STUN CVE-2024-51138 and config restore); the directory listings of Vigor2962, 3910 and 3912 4.4.6.4 show the files modified 2026-11-24, six days before the PoC repository went public (2026-11-30). Either say the vendor note does not name the flaw and the fixed version rests on the researcher and VulDB, or state the 2026-11-24 availability; the entry says neither.

### F11 Editorial / less-is-more flags

#12 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · claim fbf0150784 · "the five listed models running DrayOS 4.4.6.3 or lower with a WAN interface that an untrusted network can reach"
  The Exposure line says all five models are exposed 'running DrayOS 4.4.6.3 or lower', but the repository it relies on bounds Vigor2962 and Vigor2962P at 3.9.3 and Vigor3912 and Vigor3912S at 4.3.5.1, as the entry's own cves[].affected states. Use the per-model ranges.

#13 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · "entities: ["product:typo3-cms"]"
  entities lists only product:typo3-cms; the registry also holds product:typo3-staticfilecache (coverage_lookup entity 'staticfilecache'), and the entry covers CVE-2026-149917 on that extension and names it in affected_products.

### F13 Analytical link as fact

#6 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · claim 56773fac3b · "the discoverer's repository places it in the handler for CNAME records on DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S"
  No cited page says yikesoftware discovered the flaw, and the repository page carries no CVE id. The repo page (cached body and rendered page) has no credit, author or disclosure statement (grep for discover, credit, reported, disclos finds nothing); NCSC Ireland's PDF only lists the repo URL among its VulDB references, and its text 'A security flaw has been discovered in DrayTek …' is VulDB boilerplate that names no discoverer. The entry calls it 'the discoverer's repository' (body, twice), 'discoverer's PoC repository' (sources publisher). Use 'the PoC repository' or 'the repository NCSC Ireland's references link' unless a cited page names the reporter, and say the CVE link to the repo comes from NCSC Ireland's reference list.
  class: attribution

#7 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · claim 7c288e3d0f · "The discoverer's repository says a crafted DNS response sent to the device's WAN interface corrupts the stack"
  Same unsupported 'discoverer' label as the first body clause: the repository page states no author or reporter (see the finding on claim 56773fac3b); the facts that follow are on the page, the label is not.
  class: attribution

#8 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · claim 8b994b9af5 · "The discoverer's repository ships a working proof of concept"
  The summary repeats the unsupported label: no cited page names yikesoftware as discoverer (see the finding on claim 56773fac3b). Write 'The PoC repository'.
  class: attribution

#9 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · claim 8e0ecd4cd1 · "The technical account is the discoverer's own repository, and NCSC Ireland's advisory relays the VulDB record"
  The sourcing note repeats the unsupported label: no cited page names yikesoftware as discoverer (see the finding on claim 56773fac3b). The rest of the note (NCSC Ireland relays the VulDB record, the repo marks no date) holds: the CVE record's CNA is VulDB and the PDF carries VulDB's wording.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 9, editorial: 2, advisory: 2)

Coverage: no missed angle found
Claims: 36 in scope, 36 with a verdict row (F13 4, F3 3, F4 2, ok 27)

### Findings summary (machine-readable)

```yaml
- code: "F3"
  category: "claim-not-supported"
  class: "modality"
  entry: "2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure"
  claim_id: "3ef0603b9d"
  url_or_quote: "TYPO3 states that, combined with TYPO3-CORE-SA-2026-036 (CVE-2026-149821, High), unauthenticated attackers could also delete files and folders in the file storage; alone, 036 needs a backend user who can configure finisher options (… typo3-core-sa-2026-036)"
  summary: "The cited SA-2026-036 page has no combination statement (a grep of its cached body for 'combin|unauthenticated|SA-2026-035' finds nothing) and says only 'Exploiting this vulnerability requires a valid backend user account with access to the form editor or to the form content element.' The sentence that unauthenticated attackers could also delete files in combination with 036 is on SA-2026-035: 'In combination with the vulnerability described in TYPO3-CORE-SA-2026-036, unauthenticated attackers could also delete files and folders in the file storage.' Cite 035 for the first half and 036 for the 'alone, 036 needs a backend user' half."
- code: "F3"
  category: "claim-not-supported"
  entry: "2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure"
  claim_id: "70f38af0f4"
  url_or_quote: "**Exposure:** … and sites running StaticFileCache with its PHP file generator ([TYPO3 Security Team, 2026-12-15](https://news.typo3.com/security/advisory/typo3-core-sa-2026-035))"
  summary: "The Exposure clause ends on the SA-2026-035 citation, but that page never mentions StaticFileCache; the PHP-file-generator condition is on TYPO3-EXT-SA-2026-054: 'Only installations with the PHP file generator (`enableGeneratorPhp`) enabled are affected.' Add the 054 citation to the StaticFileCache half of the clause."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure"
  claim_id: "677024d444"
  url_or_quote: "The StaticFileCache extension flaw CVE-2026-149917 (Critical) lets an unauthenticated attacker inject PHP; it is fixed in 15.2.4 and 16.3.2."
  summary: "The summary drops the bound the advisory puts on the StaticFileCache flaw. TYPO3-EXT-SA-2026-054 says 'Only installations with the PHP file generator (`enableGeneratorPhp`) enabled are affected' and that the pre-auth path needs `sendCacheControlHeaderRedirectAfterCacheTimeout` (default since 15.2.0). The summary states the flat 'lets an unauthenticated attacker inject PHP' with no condition, so a reader takes every StaticFileCache site below 15.2.4 for exposed. Add 'on installations with the PHP file generator enabled'."
- code: "F4"
  category: "hallucinated-fact"
  class: "scope"
  entry: "2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure"
  claim_id: "817549323f"
  url_or_quote: "The other core advisories of the same release (SA-2026-037 to 044) were not read."
  summary: "The sourcing note says 'The other core advisories of the same release (SA-2026-037 to 044) were not read', but SA-2026-040 is in that range and is cited and read in this entry (sources[] and the Development-context paragraph). The release's core advisories run 035 to 044 (all dated 2026-12-15). Say 037 to 039 and 041 to 044."
- code: "F4"
  category: "hallucinated-fact"
  entry: "2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure"
  claim_id: "5a7b3eeb2f"
  url_or_quote: "treat environment variables and site configuration (database, SMTP and encryption-key values) of an exposed Form Framework site as disclosed"
  summary: "No cited page names database, SMTP or encryption-key values. SA-2026-035 says only 'server parameters (including environment variables) and the site configuration'; SA-2026-036, -040 and EXT-054 add nothing to it (grep for database, SMTP, encrypt and credential on all four finds no match). The parenthetical is the entry's inference stated as what the leak contains. Drop it, or say 'secrets held in environment variables or site settings'."
- code: "F13"
  category: "analytical-link-as-fact"
  class: "attribution"
  entry: "2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912"
  claim_id: "56773fac3b"
  url_or_quote: "the discoverer's repository places it in the handler for CNAME records on DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S"
  summary: "No cited page says yikesoftware discovered the flaw, and the repository page carries no CVE id. The repo page (cached body and rendered page) has no credit, author or disclosure statement (grep for discover, credit, reported, disclos finds nothing); NCSC Ireland's PDF only lists the repo URL among its VulDB references, and its text 'A security flaw has been discovered in DrayTek …' is VulDB boilerplate that names no discoverer. The entry calls it 'the discoverer's repository' (body, twice), 'discoverer's PoC repository' (sources publisher). Use 'the PoC repository' or 'the repository NCSC Ireland's references link' unless a cited page names the reporter, and say the CVE link to the repo comes from NCSC Ireland's reference list."
- code: "F13"
  category: "analytical-link-as-fact"
  class: "attribution"
  entry: "2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912"
  claim_id: "7c288e3d0f"
  url_or_quote: "The discoverer's repository says a crafted DNS response sent to the device's WAN interface corrupts the stack"
  summary: "Same unsupported 'discoverer' label as the first body clause: the repository page states no author or reporter (see the finding on claim 56773fac3b); the facts that follow are on the page, the label is not."
- code: "F13"
  category: "analytical-link-as-fact"
  class: "attribution"
  entry: "2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912"
  claim_id: "8b994b9af5"
  url_or_quote: "The discoverer's repository ships a working proof of concept"
  summary: "The summary repeats the unsupported label: no cited page names yikesoftware as discoverer (see the finding on claim 56773fac3b). Write 'The PoC repository'."
- code: "F13"
  category: "analytical-link-as-fact"
  class: "attribution"
  entry: "2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912"
  claim_id: "8e0ecd4cd1"
  url_or_quote: "The technical account is the discoverer's own repository, and NCSC Ireland's advisory relays the VulDB record"
  summary: "The sourcing note repeats the unsupported label: no cited page names yikesoftware as discoverer (see the finding on claim 56773fac3b). The rest of the note (NCSC Ireland relays the VulDB record, the repo marks no date) holds: the CVE record's CNA is VulDB and the PDF carries VulDB's wording."
- code: "F8"
  category: "needs-more-research"
  entry: "2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure"
  url_or_quote: "**Defender takeaway:** update the core and the extension; until then, treat environment variables …"
  summary: "A post-update step the 054 advisory states is missing from the Defender takeaway and the Detection line: 'Cache files generated before the update are not changed by the update and may still contain injected code. After updating, remove all generated static files, for example by flushing the StaticFileCache in the backend module or by deleting the directory typo3temp/assets/tx_staticfilecache/.' The takeaway stops at 'update the core and the extension'. Add the flush and name the directory in Detection (the 'PHP files … that no normal page build produced' phrase is loose: per the advisory the injected code sits inside cache files the extension writes from the crafted URI)."
- code: "F8"
  category: "needs-more-research"
  entry: "2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912"
  url_or_quote: "fixed in 4.4.6.4"
  summary: "The fix claim (title, headline, cves[].fixed) rests on the repository and a VulDB relay only, and the entry never read DrayTek's own artifact although NCSC Ireland links the firmware directory. DrayTek's 4.4.6.4 release note for Vigor2962 (https://fw.draytek.com.tw/Vigor2962/Firmware/v4.4.6.4/DrayTek_Vigor2962_V4.4.6.4_release-note.pdf, read this pass) is typed 'Release Type: Critical – Upgrade immediately to address urgent security issues or major system risks' but lists no DNS, CNAME or DrayOS resolver fix (its security items name SQLite, the Web UI login page, TR-069 STUN CVE-2024-51138 and config restore); the directory listings of Vigor2962, 3910 and 3912 4.4.6.4 show the files modified 2026-11-24, six days before the PoC repository went public (2026-11-30). Either say the vendor note does not name the flaw and the fixed version rests on the researcher and VulDB, or state the 2026-11-24 availability; the entry says neither."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912"
  claim_id: "fbf0150784"
  url_or_quote: "the five listed models running DrayOS 4.4.6.3 or lower with a WAN interface that an untrusted network can reach"
  summary: "The Exposure line says all five models are exposed 'running DrayOS 4.4.6.3 or lower', but the repository it relies on bounds Vigor2962 and Vigor2962P at 3.9.3 and Vigor3912 and Vigor3912S at 4.3.5.1, as the entry's own cves[].affected states. Use the per-model ranges."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure"
  url_or_quote: "entities: [\"product:typo3-cms\"]"
  summary: "entities lists only product:typo3-cms; the registry also holds product:typo3-staticfilecache (coverage_lookup entity 'staticfilecache'), and the entry covers CVE-2026-149917 on that extension and names it in affected_products."
```

## Retro

The scope header counted the whole run (274 claims) while the shard held 36, which cost a moment to reconcile.
Claims that rest on absence (KEV status, no exploitation reported) carry no passage pointer; a prefilled cisa-kev result on such rows would save a call.
