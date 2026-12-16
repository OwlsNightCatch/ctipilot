# Brief verify.iter2.s5: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter2.s5.yaml. Write verification.iter2.s5.claims.yaml, verification.iter2.s5.findings.yaml and verification.iter2.s5.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter2.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter2.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields evidence, sources, techniques, body)
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-16T0355Z-intel --pre-verify at 2026-12-16T05:19:33Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 101 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 136 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 13 page(s) mark none; 5 not in the cache
  - summary: 76 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-16T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-16T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 5. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) ReversingLabs (https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals) says every request has "exactly this header set and nothing else": Host, User-Agent: Mozilla/5.0, Connection: close,… | applied: tail reworded to 'no Accept, Accept-Language, Accept-Encoding or Cookie headers'
- 12. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Record summary (claim 8472688eb9) credits both vendors with both points; the section and pages give the 404 point to Censys only (the ReversingLabs page does not mention 404) and the request markers to ReversingLabs. Split the attribution. | applied: record summary splits the attribution: Censys the 404 point, ReversingLabs the request markers
- 13. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The Hacker News prints only part of each list ("among others", "and more"), so a Swiss reader can take false comfort from the first half, and "ESET did not say" rests on a relay of ESET's X posts. Say the report prints only part of the lis… | applied: body now says the report prints only part of the country lists and its account gives no infection count
- 58. F3 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: The cited SA-2026-036 page has no combination statement (a grep of its cached body for 'combin|unauthenticated|SA-2026-035' finds nothing) and says only 'Exploiting this vulnerability requires a valid backend user account with access to th… | applied: SA-035 cited for the combination, SA-036 for the backend-user condition
- 59. F3 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: The Exposure clause ends on the SA-2026-035 citation, but that page never mentions StaticFileCache; the PHP-file-generator condition is on TYPO3-EXT-SA-2026-054: 'Only installations with the PHP file generator (`enableGeneratorPhp`) enable… | applied: StaticFileCache half of the Exposure clause cited to EXT-SA-2026-054
- 60. F3 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: The summary drops the bound the advisory puts on the StaticFileCache flaw. TYPO3-EXT-SA-2026-054 says 'Only installations with the PHP file generator (`enableGeneratorPhp`) enabled are affected' and that the pre-auth path needs `sendCacheC… | applied: summary and body carry the PHP-file-generator bound
- 61. F4 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: The sourcing note says 'The other core advisories of the same release (SA-2026-037 to 044) were not read', but SA-2026-040 is in that range and is cited and read in this entry (sources[] and the Development-context paragraph). The release'… | applied: sourcing note says 037 to 039 and 041 to 044
- 62. F4 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: No cited page names database, SMTP or encryption-key values. SA-2026-035 says only 'server parameters (including environment variables) and the site configuration'; SA-2026-036, -040 and EXT-054 add nothing to it (grep for database, SMTP,… | applied: '(database, SMTP and encryption-key values)' dropped; 'secrets held in them' cited to SA-035
- 67. F8 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: A post-update step the 054 advisory states is missing from the Defender takeaway and the Detection line: 'Cache files generated before the update are not changed by the update and may still contain injected code. After updating, remove all… | applied: takeaway adds the flush of the generated static files and Detection names the cache directory, both cited to EXT-SA-2026-054
- 70. F11 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: entities lists only product:typo3-cms; the registry also holds product:typo3-staticfilecache (coverage_lookup entity 'staticfilecache'), and the entry covers CVE-2026-149917 on that extension and names it in affected_products. | applied: product:typo3-staticfilecache added to entities

## Notes from the main agent

- Oracle CSPU page (cspudec2026.html) prints no release date; its footer says patches are released on the third Tuesday of each month, which is 2026-12-15, and Tenable's post says Oracle released it on December 15. The page's own metadata reads 2026-12-10 (pre-staging). The 2026-12-15 label stands.
- The three CISA ADP records cited by the Trellix entry are raw JSON files; their `dateUpdated` is 2026-12-15 and the SSVC `Exploitation` option reads none in each.
- The DrayTek 4.4.6.4 release note carries no date and is not cited; the entry says the fixed version rests on the repository and the VulDB relay.
- The Broadcom 39639 page prints Initial Publication Date 18 November 2026; the Java4shell entry's labels now read 2026-11-18. The Cisco static-credential advisory prints First Published 2026 July 29; the FMC entry's label now reads 2026-07-29.
- New entry this iteration: the Swiss wastewater plant entry (single 20 Minuten article of 2026-12-03, read fresh by the fire; routine incident floor, empty techniques[] by design).
