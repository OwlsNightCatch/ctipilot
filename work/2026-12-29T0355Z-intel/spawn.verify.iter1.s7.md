# Brief verify.iter1.s7: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-29T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-29T0355Z-intel/scope.iter1.s7.yaml. Write verification.iter1.s7.claims.yaml, verification.iter1.s7.findings.yaml and verification.iter1.s7.notes.yaml under work/2026-12-29T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-29T0355Z-intel iter1.s7` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-29T0355Z-intel --diff --out work/2026-12-29T0355Z-intel/verify.iter1.s7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md (update, fields actions, body, evidence, sources, techniques)
  - entries/2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api.md (update, fields body, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command.md (update internal, fields cves, evidence, sources)
- Run record: runs/2026-12-29/2026-12-29T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-29T0355Z-intel --pre-verify at 2026-12-29T05:06:37Z):
  - PASS quote-literal: 30 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 86 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 105 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 14 source date(s) match the publication date their page marks; 28 page(s) mark none; 1 not in the cache
  - summary: 86 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- advisories.orangecyberdefense.com/api/advisories/<id>/ is a JSON record: read it with `fetch_source.py url --direct` (the HTML page renders nothing).
- security.hitachivantara.com/api/v1/security-advisories/29294 is JSON: read it with `url --direct`.
- www.systancia.com articles: `extract` returns the sidebar, read them with `--max-chars 0 url <article> --direct`.
- activemq.apache.org/security-advisories.data/CVE-<id>-announcement.txt is plain text: read with `url --direct`.
- status.haloservicesolutions.com and papercut.com/kb pages are living documents updated on 2026-12-29: compare against the page's own change log before calling a claim outdated.
- A page that answers 403 to the container is not broken when `cached <URL>` holds its body from this fire.
