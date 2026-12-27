# Brief verify.iter1.s1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-27T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-27T0355Z-intel/scope.iter1.s1.yaml. Write verification.iter1.s1.claims.yaml, verification.iter1.s1.findings.yaml and verification.iter1.s1.notes.yaml under work/2026-12-27T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-27T0355Z-intel iter1.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-27/freshworks-intruder-reached-freshdesk-production-databases.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-27T0355Z-intel --diff --out work/2026-12-27T0355Z-intel/verify.iter1.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags)
  - entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md (update, fields body, evidence, summary, tags, techniques)
- Run record: runs/2026-12-27/2026-12-27T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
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
