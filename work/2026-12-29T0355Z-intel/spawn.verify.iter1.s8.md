# Brief verify.iter1.s8: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-29T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-29T0355Z-intel/scope.iter1.s8.yaml. Write verification.iter1.s8.claims.yaml, verification.iter1.s8.findings.yaml and verification.iter1.s8.notes.yaml under work/2026-12-29T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-29T0355Z-intel iter1.s8` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module.md
  - entries/2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code.md
  - entries/2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed.md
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
