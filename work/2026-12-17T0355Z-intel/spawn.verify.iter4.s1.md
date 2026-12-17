# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields cves, entities, evidence, sources, body)
  - entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md (improvement, fields evidence, sources, sourcing_note, body)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 3, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - New critical: the Cisco ASA and FTD entry (CVE-2026-131524 and four siblings) meets the exploited-edge bar; it references the 2026-10-30 ASA entry as a distinct finding. The NemesIIS entry stays critical after Microsoft's exploitation statement for CVE-2026-145705 and its Autohunt detail. The Bar…
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:42:18Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 98 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 85 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F4 runs/2026-12-17/2026-12-17T0355Z-intel: The FortiWeb entry's own body says "the NCSC-CH advisory of 2026-12-10 had given the status as 'Exploited according to Fortinet, not yet in KEV catalog'", and the cached NCSC-CH page https://security-hub.ncsc.admin.ch/#/posts/13337 (Publis… | applied: Run-record note: FortiWeb moved to critical on CISA listing of 2026-12-16, which confirms the exploitation NCSC-CH relayed on 2026-12-10 and Fortinet page still denies
- 4. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The page prints 'Released 2026-12-08 (2026-Dec), last revised 2026-12-16' and its Revisions table starts '1 2026-12-08: Information published.'; the entry labels this citation with the revision date. The publication date is the label (the… | applied: NemesIIS: MSRC labels and sources[] date are the release date 2026-12-08, revision named in prose
- 5. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The page prints 'Released 2026-12-08 (2026-Dec), last revised 2026-12-16' and its Revisions table starts '1 2026-12-08: Information published.'; the entry labels this citation with the revision date. The publication date is the label (the… | applied: NemesIIS: MSRC label 2026-12-08 on the heap-memory sentence
- 6. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The page prints 'Released 2026-12-08 (2026-Dec), last revised 2026-12-16' and its Revisions table starts '1 2026-12-08: Information published.'; the entry labels this citation with the revision date. The publication date is the label (the… | applied: NemesIIS: MSRC label 2026-12-08 on the per-product fix sentence
- 7. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) The cited MSRC page names the flaw 'Windows HTTP.sys Information Disclosure Vulnerability' and never uses the nickname IIS2Bleed (grep of the cached body finds none). The nickname-to-CVE tie is carried by Unit 42 ('CVE-202… | applied: NemesIIS: HTTP.sys flaw named by CVE, IIS2Bleed attributed to Unit 42 with its inline citation
- 8. F3 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows: (low confidence) Onapsis' ICM2SHELL page says 'for 7.93 a higher patch level does not always mean a fixed one: PL 419, for example, is still affected. Only the updated PL 401 Stack Kernel, PL 402 (once released) and PL 420 or higher includ… | applied: SAP cves[].fixed for CVE-2026-89126 and CVE-2026-76964: updated PL 401 stack kernel or PL 420 and higher
- 9. F16 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows: (low confidence) Carried from iterations 1 and 2 (declined there: an ERP application server is outside the edge, mail, identity or management class). Read cold, the pattern of check 13 may still fit: CVE-2026-120017 is in KEV (first exploi… | declined: SAP NetWeaver AS ABAP SAML2 service provider is an ERP application server, not an identity provider or edge appliance: v4.95 class not met, priority stays high (advisory, third time)

## Notes from the main agent

- Redis page carries two states: the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line and says the secrets were "likely" obtained (Aikido's hedge). The keyring path, `rpm --import` and pin-or-mirror advice are StepSecurity's.
- F5 and CODESYS: source labels are publication dates (CCCS 2026-05-13, MSRC 2026-12-08 on the NemesIIS entry); a living page's change is named in prose ("Update 1 (2026-12-16) of its F5 advisory AV26-461"). No page names F5 16.1 as past end of technical support; the entry no longer says it. The 2026-10-21 F5 record summary is an earlier fire's append-only text and is a logged residual.
- FortiWeb moved to critical on CISA's KEV listing of 2026-12-16 (v4.95 class: unauthenticated management GUI, exploitation confirmed, no workaround listed). SAP stays `high` (NetWeaver AS ABAP is outside the v4.95 class, declined three times) and Oracle stays `single-source` (declined).
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract. The page says the patch was deployed to appliances with automatic patching on, not that this is the default.
- BACS: the report PDF's text is flattened (words split by spaces, "User - Agent s"); the User-Agent and egress passages are separate bullets.
- tl incident entry: the 20 Minutes article of 2026-12-16 dates the start to "Tuesday evening"; the entry carries no derived calendar date.
