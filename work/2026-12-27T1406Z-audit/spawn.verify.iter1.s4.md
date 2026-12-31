# Brief verify.iter1.s4: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-27T1406Z-audit
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-27T1406Z-audit/scope.iter1.s4.yaml. Write verification.iter1.s4.claims.yaml, verification.iter1.s4.findings.yaml and verification.iter1.s4.notes.yaml under work/2026-12-27T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-27T1406Z-audit iter1.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-27/cve-2026-156971-lemonldap-ng-missing-saml-signature-check.md
  - entries/2026-12-27/cve-2026-75604-next-js-on-windows-servers-path-traversal.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-27T1406Z-audit --diff --out work/2026-12-27T1406Z-audit/verify.iter1.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232.md (correction, fields actions, body, cves, sourcing_note, summary, title)
  - entries/2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day.md (correction, fields actions, body, headline, sources, sourcing_note, summary)
  - entries/2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws.md (update, fields body, cves, sources)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields actions, body, immediate_action, sources)
  - entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md (improvement internal, fields sourcing_note)
  - entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md (correction, fields body, classification)
  - entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md (improvement internal, fields actions, cves)
  - entries/2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed.md (update, fields body, sourcing_note, summary)
- Run record: runs/2026-12-27/2026-12-27T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-27-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-27T1406Z-audit --pre-verify at 2026-12-27T16:02:06Z):
  - PASS quote-literal: 11 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 20 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 32 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 3 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 75 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 4 source date(s) match the publication date their page marks; 9 page(s) mark none; 2 not in the cache
  - summary: 82 pass · 4 warn · 2 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-27T1406Z-audit <CVE|name|URL>`.

## Notes from the main agent

- This is the weekly audit. On an updated entry only the claims this fire changed are in scope. Untouched text is context, and a defect in it is `(pre-existing)`.
- SP Page Builder (2026-08-02): the discloser writes that CVE-2026-65876 "is reported to be under active exploitation". CISA-ADP's SSVC of 2026-07-27 says "Exploitation: none" and the flaw is not in KEV. The entry says "reported to be exploited" on purpose.
- Webmin (2026-12-23): 2.690 is out since 2026-12-25 and the finder's repository still announced the proof of concept on 2026-12-27.
- Xen Orchestra (2026-12-02): Vates' pages carry no CVE ids. The ids come from NCSC-CH post 13401 alone.
- HUG outage (2026-12-27): the exposure and takeaway lines are the entry's own advice, not a source's.
- The audit report (`docs/audits/2026-12-27-quality-audit.md`) makes claims about files in this repository. Check them on disk, not on the web. Its line on the closing loop is still open and is written after the loop.
