# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md
  - entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update, fields summary, immediate_action, actions, body)
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields summary, evidence, body)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:25:02Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 15 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 84 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 23 source date(s) match the publication date their page marks; 16 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter3*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F4 runs/2026-12-12/2026-12-12T0356Z-intel: Huntress (https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) never says it saw ARTEX exploitation: Update #7 says 'since the first exploitation we observed on December 8' and Background says 'On December 9, Huntress observed e… | applied: run-record contradictions note now says Huntress dates the first NemesIIS exploitation it saw.
- 2. F4 runs/2026-12-12/2026-12-12T0356Z-intel: `ncsc-csh post 13353` is '[Advisory] Microsoft IIS: New Access Bypass Leading to RCE, Actively Exploited (CVE-2026-105519)' and `post 13320` is '[Advisory] Microsoft IIS & .NET Framework: Unauthenticated RCE via Code Injection (CVE-2026-14… | applied: ncsc-csh bridge_uses outcome relabelled: 13353 and 13320 are the two IIS advisories (CVE-2026-105519, CVE-2026-142748).
- 3. F4 runs/2026-12-12/2026-12-12T0356Z-intel: (low confidence) The NemesIIS entry cites the ne.ch communique of 2026-12-09 (https://www.ne.ch/communiques-de-presse/vulnerabilite-majeure-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives) and the r… | applied: Coverage gaps line now says only the ne.ch communique for the 2026-12-11 shutdown was unreachable; the 2026-12-09 one read cleanly.
- 7. F14 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: (low confidence) The CSA page (https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-124/, 17 September 2026) says only 'F5 Labs recently reported on a mass scanning campaign exploiting a high-severity vulnerability (CVE-2026-39364)… | applied: Vite: "Mass scanning of Vite dev servers was reported in September 2026 ... campaign exploiting a different flaw".

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia entry cites the 6.4.12 release notes and known-issues pages (read fresh this fire, both updated 2026-12-07) and labels the 6.4.11 release notes with the printed update date 2026-10-29 (its JSON-LD dateModified is 2026-12-02). Its priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday.
- The NetScaler entry carries the Console bulletin CTX697402 (Critical, published 2026-12-10, CVE-2026-141122 and CVE-2026-141123, fixed in NetScaler Console 14.1-74.36); its title was shortened to 154 characters this iteration.
- Iteration 3 fixes to check first: Czech entry Detection and takeaway now name CVE-2026-142748; Secret Blizzard "most prominently targeted" wording; Vite mass-scanning sentence; God Mode Exposure wording; run-record contradictions note, ncsc-csh bridge_uses outcome and Coverage gaps line.
