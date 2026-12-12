# Brief verify.iter5.s4: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter5.s4.yaml. Write verification.iter5.s4.claims.yaml, verification.iter5.s4.findings.yaml and verification.iter5.s4.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter5.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter5.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update, fields summary, immediate_action, actions, body)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:36:05Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 84 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 23 source date(s) match the publication date their page marks; 17 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter4*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 5. F5 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: The Detection line added in the iteration-3 fix states the flaw's CVE id, its fix date and its exploited status with no inline citation, and the narrative above cites Novinky and Deník N only for the unconfirmed ministry link, so the line… | applied: Czech Detection sentence cites Novinky.cz for the same-day fix and the exploited status of CVE-2026-142748 (the page gives the day as a weekday, so the sentence carries no date).
- 6. F11 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: Reader-facing prose still points at another entry ('that flaw's entry'), the cross-reference shape iteration 3 asked to remove. State the check in a clause (for example 'check hosts that were unpatched and reachable since 2026-12-08 and ro… | applied: Czech Detection states the check in a clause ("check hosts that were unpatched and reachable since the fix was released for compromise") with no cross-reference to an entry.
- 12. F11 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: cves[] CVE-2026-141111, -141112 and -141113 name the FIPS and NDcPP fixed builds (14.1-73.64 FIPS, 13.1-37.296) but their affected strings omit the FIPS builds the bulletin lists as affected ('Citrix NetScaler ADC FIPS BEFORE 14.1-73.64 FI… | applied: FIPS and NDcPP affected builds from the CTX697390 affected list added to the affected strings of CVE-2026-141111, -141112 and -141113.

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia entry cites the CISA KEV catalogue feed for "not in KEV" (catalogue release 2026-12-11; `python3 tools/fetch_source.py cisa-kev CVE-2026-141170` prints "not in KEV"). Its priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday. The Czech entry's Detection sentence carries no date for the same reason: Novinky gives the fix day as a weekday.
- Secret Blizzard: the entry now carries Google's malicious-RDP-file delivery route for STOCKSTAY (section "Deployment via Malicious RDP Files") and Microsoft's outbound-RDP guidance. The IIS entry names no Visual Studio fixed build on purpose: no cited page carries one.
- Iteration 4 fixes to check first: Vite EUVD wording; Jira CVE-2026-21606-only CCB clause; Czech Detection citation; Secret Blizzard Exposure, Detection, takeaway and summary; NetScaler FIPS affected strings; Booba record summary and sourcing_note; run-record Vite and Huntress notes.
