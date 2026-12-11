# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter2.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields body, sources, sourcing_note)
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md (update, fields body, cves, evidence, sources, summary)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, evidence, sources, sourcing_note, summary, techniques)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T05:30:25Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 58 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 69 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F3 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693: The Exchange Team post was published 2026-12-08 (byline 'Dec 08, 2026', page data datePublished '12/8/2026', postTime 2026-12-08T10:03:45-08:00) and revised on 2026-12-09 and 2026-12-10 (its own 'Updates to this blog post' list). A revised… | applied: Exchange Team post label and sources[].date set to 2026-12-08 (byline Dec 08, 2026 in the cached page; the 2026-12-10 revision stays in the prose)
- 5. F9 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693: (low confidence) The MSRC FAQ answers 'will the Exchange Server be protected from this vulnerability? No, if you install the Exchange SE CU1, you must then install the December 2026 security update', which reads as if the December update c… | applied: Exchange: the CU1 FAQ sentence now says it sets the installation order, the "therefore" is gone
- 27. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Truesec's sentence is bounded: "Among the organizations listed here, it is the only one reporting attempts to execute ransomware on IIS servers, including ransomware identified as Mallox. It does not report completed encryption." (the list… | applied: NemesIIS: Truesec's "among the organizations listed here" bound carried in the section, the evidence quote and the record summary
- 29. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Elastic: "In our lab, the hunt matched 8 of 8 exploit artifacts and 0 of 8 benign controls. This is a small controlled test, not a production false-positive estimate. Results depend on the artifacts remaining in the cache." The entry gives… | applied: NemesIIS: the Elastic hunt figures carry the small-lab-test caveat
- 30. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) Elastic's lab sentence is "A cookie generated off-host changed a protected request from 302 to 200, remained accepted after the vulnerable HTTP/2 entry path was disabled, and failed only after key rotation", with the key e… | applied: NemesIIS: the lab sentence now states what Elastic tested (cookie forged with an IIS2Bleed-exposed key, accepted after the HTTP/2 path was disabled, failed after rotation)
- 34. F9 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: The BACS report this fire cites is an authority source for the Swiss second-wave impact ("Von der zweiten Welle waren auch Geschäfte in der Schweiz betroffen. Ein Unternehmen musste kurze Zeit seinen Betrieb schliessen") and says "In most… | applied: Danfoss: sourcing_note now says BACS reports the Swiss cases and most intrusions used default credentials or lacked basic precautions
- 35. F2 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) The cited URL is the whole KEV catalogue feed (1,825 records), not a page about this CVE; the reader has to search a 29,000-line file for the record whose knownRansomwareCampaignUse is "Known". The claim itself is right (r… | declined: the KEV catalogue JSON record is the only page that carries the known-ransomware flag, no per-CVE page states it, and the verifier confirmed the claim
- 36. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The record summary ends by narrating the section's contents instead of the new facts, and the section's last line "has its own entry" (CVE-2026-105519) is a cross-reference to the brief's structure; entry references[] is empty. State the f… | applied: NemesIIS record summary states facts and the section's last line states what the IIS flaw is

## Notes from the main agent

- Fortinet PSIRT FG-IR-26-280 (FortiWeb entry 2026-12-11/cve-2026-142383-...): the "Known Exploited: No" line and the acknowledgement panel are visible only through WebFetch (the trafilatura extract drops that info panel), so the cached body cannot confirm them. The entry states the conflict with NCSC-CH post 13337 and does not tag the CVE exploited. Read the PSIRT page with WebFetch and the outbound-links template for those lines.
- The IIS entry (CVE-2026-105519) was raised to priority critical after iteration 1 and is single-source (Microsoft); its watchTowr source was dropped because nothing cites it.
- Living pages already re-read this fire: Exchange Team post, Ubuntu CVE page for CVE-2026-99362, Xerox XRX26-016 and XRX26-022, Rapid7 N-able post, GTIG PLUME post. Use the cached copies unless the cached body lacks the passage.
- Three existing entries (PAN-OS CVE-2026-0342, FortiManager CVE-2026-147577, TeamCity CVE-2026-136858) gained a CISA KEV alert source, a cisa-kev tag, an evidence[] line and a rewritten sourcing_note this fire; check that each sourcing_note and the CISA line match the alert.
