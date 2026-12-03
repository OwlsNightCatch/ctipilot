# Brief verify.iter2: cold-reader verification, iteration 2, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-03T0356Z-intel
- Iteration: 2, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-03T0356Z-intel/scope.iter2.yaml. Write verification.iter2.claims.yaml, verification.iter2.findings.yaml and verification.iter2.notes.yaml under work/2026-12-03T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-03T0356Z-intel iter2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-03T0356Z-intel --diff --out work/2026-12-03T0356Z-intel/verify.iter2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves, sources, summary, sourcing_note)
  - entries/2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat.md (update, fields actions, body, classification, confidence, entities, evidence, headline, sources, sourcing_note, summary, techniques, title, verification)
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md (improvement internal, fields sources, body)
- Run record: runs/2026-12-03/2026-12-03T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-03T0356Z-intel --pre-verify at 2026-12-03T04:24:15Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 19 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 10 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 1 source date(s) match the publication date their page marks; 1 page(s) mark none; 1 not in the cache
  - summary: 64 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-03T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-03T0356Z-intel/verification.iter1*.findings.yaml and work/2026-12-03T0356Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat: ASEC's Table 2 reads '7zr.exe | Legitimate 7-Zip tool to decompress files' and the text 'the downloaded 7zr.exe is a legitimate 7-Zip tool to decompress files'; the page has no 'console' or command-line wording (grep for console, command-l… | applied: ASEC's page has no console or command-line wording for 7zr.exe (grep on the cached body: only 'Legitimate 7-Zip tool to decompress files'); 'console' dropped.
- 2. F3 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat: (low confidence) The cited Microsoft post conditions both steps: 'Isolate devices with confirmed backdoor execution using Microsoft Defender for Endpoint' and 'Where exposure is established, revoke sessions and rotate affected credentials… | applied: Blanket stance kept as the entry's own advice and tied to ASEC's hedge; Microsoft's own statements (neither component removed by reinstalling, withdraw packages) moved to a separate Microsoft-cited sentence.
- 3. F3 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat: (low confidence) The Microsoft post says 'As of November 9, 2026, Microsoft Threat Intelligence investigated ... Microsoft identified that threat actors tampered with installers and updaters', but never states independence, and its Referen… | applied: 'independently' dropped from the body; Microsoft's References list ASEC.
- 4. F17 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat: (low confidence) Credibility 1 (confirmed by independent sources, consistent with other information) sits beside the entry's own statement that the vendor's release notes contradict ASEC on two of the five listed versions, and the Microsof… | applied: credibility set to 2: the vendor's release notes contradict ASEC on two versions and Microsoft cites ASEC.
- 5. F11 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat: Check 10(d): the section of that date says the Python tool's persistence means 'closing or replacing the utility does not remove it' and that a native backdoor followed on some devices, but never says the native backdoor survives reinstall… | applied: record summary trimmed to what the section states (native backdoor survival after reinstall is in the labelled line, not the section).
- 6. F11 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: (pre-existing) The sourcing_note runs to four sentences and ends with composition rationale ('the entry uses the errata dates'); the contract is two sentences of provenance. The date discrepancy it records is real (errata Issued 2026-12-01… | applied: pre-existing: composition-rationale clause removed from the NFS2ROOT sourcing_note, declared in the record's fields.

## Notes from the main agent

- Microsoft Threat Intelligence post (SoftwareOK entry): the URL path reads /2026/12/02/ but the page's JSON-LD datePublished and dateModified are 2026-12-03, which is the date the entry carries in `sources[]` and the inline citations. The page prints no visible date line.
- NFS2ROOT entry: the Red Hat Security Data CVE record (hydra JSON) is a living record: its RHEL 7 Extended Lifecycle Support rows (RHSA-2026:107000, kernel-rt RHSA-2026:107001, release_date 2026-12-02) and the RHEL 6 and OpenShift CoreOS "Affected" package states are what this fire's record rests on; read it fresh. The entry cites that API URL since its first fire.
- TeamCity entry: internal improvement only (EUVD citation moved from the record API to the record page); check that the page carries the same record and that no reader-facing text changed.
