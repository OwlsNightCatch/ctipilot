# Brief verify.iter5.s2: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter5.s2.yaml. Write verification.iter5.s2.claims.yaml, verification.iter5.s2.findings.yaml and verification.iter5.s2.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter5.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race.md
  - entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter5.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md (update, fields body, affected_products, cves, sources, evidence, summary, immediate_action, actions)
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

- 2. F14 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center: (low confidence) The CCB advisory covers CVE-2026-21606 only ('CVE/CVSS: CVE-2026-21606: 8.7'; 'CVE-2026-21606 is a path traversal vulnerability ... A public proof of concept (PoC) is available. However, no exploitation in the wild has bee… | applied: Jira summary and body name CVE-2026-21606 as the only flaw the CCB warning covers.
- 11. F8 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: (low confidence) cves[].affected now lists Visual Studio but cves[].fixed and the body name no Visual Studio fixed build, while MSRC's affectedProduct data for CVE-2026-105519 (https://api.msrc.microsoft.com/sug/v2.0/en-US/affectedProduct… | declined: MSRC's affectedProduct API (read fresh) does give Visual Studio fixed builds, but no page the entry cites carries them (the readable MSRC extract drops the Security Updates table) and the gate refuses fixed values no cited page states; the…

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia entry cites the CISA KEV catalogue feed for "not in KEV" (catalogue release 2026-12-11; `python3 tools/fetch_source.py cisa-kev CVE-2026-141170` prints "not in KEV"). Its priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday. The Czech entry's Detection sentence carries no date for the same reason: Novinky gives the fix day as a weekday.
- Secret Blizzard: the entry now carries Google's malicious-RDP-file delivery route for STOCKSTAY (section "Deployment via Malicious RDP Files") and Microsoft's outbound-RDP guidance. The IIS entry names no Visual Studio fixed build on purpose: no cited page carries one.
- Iteration 4 fixes to check first: Vite EUVD wording; Jira CVE-2026-21606-only CCB clause; Czech Detection citation; Secret Blizzard Exposure, Detection, takeaway and summary; NetScaler FIPS affected strings; Booba record summary and sourcing_note; run-record Vite and Huntress notes.
