# Brief verify.iter5.s1: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter5.s1.yaml. Write verification.iter5.s1.claims.yaml, verification.iter5.s1.findings.yaml and verification.iter5.s1.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter5.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md
  - entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter5.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, cves, entities, evidence, sources, sourcing_note, techniques, immediate_action)
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields summary, evidence, body)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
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

- 1. F3 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: (low confidence) The EUVD text reads 'A remote unauthenticated attacker can inject an import that adds an outside file to the server.fs module allow list'; 'module graph' and 'outside the project' are the Vite advisory's PoC wording ('This… | applied: Vite clause now uses EUVD's wording: "adds an outside file to the server.fs module allow list".
- 3. F4 runs/2026-12-12/2026-12-12T0356Z-intel: (low confidence) The Vite GHSA (published 2026-11-10, updated 2026-11-30) carries no exploitation statement at all, and CISA's KEV page gives no origin for its evidence ('based on evidence of active exploitation'); the entry's own sourcing… | applied: run-record Vite note rewritten: exploitation rests on CISA's KEV listing and ENISA's EUVD record; the GitHub advisory owns the technical facts and states none.
- 4. F4 runs/2026-12-12/2026-12-12T0356Z-intel: (low confidence) Huntress Update #7 says 'impacted since the first exploitation we observed on December 8'. The Background paragraph says only 'On December 9, Huntress observed exploitation of NemesIIS against multiple IIS servers' with no… | applied: run-record Huntress note now says Update #7 gives 2026-12-08 as first observed and the Background paragraph reports observing exploitation on 2026-12-09.
- 9. F8 2026-12-12/secret-blizzard-microsoft-reverse-engineering-shadowwraith: Dropped field the cited sources support: Google reports STOCKSTAY deployment through phishing emails carrying malicious RDP files (an early-2025 defence-academy lure, later a compromised diplomatic education platform), and Microsoft's guid… | applied: Secret Blizzard Exposure, Detection and takeaway now carry the Google-reported RDP-file phishing route, its telemetry class and Microsoft's outbound-RDP restriction, each cited.

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia entry cites the CISA KEV catalogue feed for "not in KEV" (catalogue release 2026-12-11; `python3 tools/fetch_source.py cisa-kev CVE-2026-141170` prints "not in KEV"). Its priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday. The Czech entry's Detection sentence carries no date for the same reason: Novinky gives the fix day as a weekday.
- Secret Blizzard: the entry now carries Google's malicious-RDP-file delivery route for STOCKSTAY (section "Deployment via Malicious RDP Files") and Microsoft's outbound-RDP guidance. The IIS entry names no Visual Studio fixed build on purpose: no cited page carries one.
- Iteration 4 fixes to check first: Vite EUVD wording; Jira CVE-2026-21606-only CCB clause; Czech Detection citation; Secret Blizzard Exposure, Detection, takeaway and summary; NetScaler FIPS affected strings; Booba record summary and sourcing_note; run-record Vite and Huntress notes.
