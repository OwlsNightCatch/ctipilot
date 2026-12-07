# Brief verify.iter1.s2: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-07T0356Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-07T0356Z-intel/scope.iter1.s2.yaml. Write verification.iter1.s2.claims.yaml, verification.iter1.s2.findings.yaml and verification.iter1.s2.notes.yaml under work/2026-12-07T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-07T0356Z-intel iter1.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-07T0356Z-intel --diff --out work/2026-12-07T0356Z-intel/verify.iter1.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes.md (update, fields entities, sources, techniques, body)
- Run record: runs/2026-12-07/2026-12-07T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-07T0356Z-intel --pre-verify at 2026-12-07T04:22:36Z):
  - PASS quote-literal: 3 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 3 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 13 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 1 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 1 source date(s) match the publication date their page marks; 2 page(s) mark none; 2 not in the cache
  - summary: 67 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-07T0356Z-intel <CVE|name|URL>`.

## Notes from the main agent

- MSRC CVE-2026-145693 was read through `fetch_source.py msrc cve` (the Security Update Guide is a JavaScript page); its 2026-12-06 date is the record's release date.
- The WordPress.org Kubio listing carries no publication date; 2026-12-06 is the date of the closure notice on the page and of Wordfence's post that reports it. The listing corroborates the closure only.
- Gambit's synthesis post has no visible date in the extracted text; its JSON-LD datePublished is 2026-12-06 (the sitemap lastmod of other Gambit posts is a re-save and means nothing).
- The Gambit entry was over its main-analysis word bound before this fire (legacy); the new section carries only the delta. Check the section against the post, not the bound.
- Exchange entry is rated high, not critical: exploitation needs a user to open a crafted mail in OWA and the mitigation already exists. Judge the calibration against the cited facts.
