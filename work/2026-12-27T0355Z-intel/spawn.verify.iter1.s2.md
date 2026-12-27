# Brief verify.iter1.s2: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-27T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-27T0355Z-intel/scope.iter1.s2.yaml. Write verification.iter1.s2.claims.yaml, verification.iter1.s2.findings.yaml and verification.iter1.s2.notes.yaml under work/2026-12-27T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-27T0355Z-intel iter1.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md
  - entries/2026-12-27/rhysida-affiliate-built-its-intrusion-framework.md
- Run record: runs/2026-12-27/2026-12-27T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-27T0355Z-intel --pre-verify at 2026-12-27T04:56:10Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 3 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 21 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 18 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 5 page(s) mark none
  - summary: 81 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-27T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

Page dates and layout the tool cannot know:
- CCB Belgium warning prints dates as dd/mm/yyyy (07/12/2026 is 7 December 2026). It was written before CISA's 17 December removal note and still says the PingIDM flaws are exploited.
- PaperCut bulletin: dated 10 December in its title, "Last updated December 17, 2026" in its text. Its metadata carries no date.
- Previdian page: published 10 December, modified 26 December (JSON-LD), attempts "first observed on 2026-12-18".
- ZeroTier status post (API URL): the later FAQ is on the same page as the first notice.
- Atos report: text decoded from the PDF is at work/2026-12-27T0355Z-intel/atos.txt.
- Freshworks FAQ: "Modified on: Wed, 23 Dec, 2026" in the page text.
- konfipay: BornCity and S-EDV are German; evidence quotes are translated where marked.

verify_in_this_iteration: CVE-2026-80326 carries status [patch-available] while its CVE record names no fixed version; the basis is the CCB page's update advice and the affected ranges ending below 8.1.2 / 8.0.3 / 7.5.4. Say whether the pages support it.
