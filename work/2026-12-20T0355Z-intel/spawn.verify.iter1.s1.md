# Brief verify.iter1.s1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-20T0355Z-intel/scope.iter1.s1.yaml. Write verification.iter1.s1.claims.yaml, verification.iter1.s1.findings.yaml and verification.iter1.s1.notes.yaml under work/2026-12-20T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-20T0355Z-intel iter1.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md
- Run record: runs/2026-12-20/2026-12-20T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-20T0355Z-intel --pre-verify at 2026-12-20T04:38:27Z):
  - PASS quote-literal: no web-sourced evidence quotes added by this run
  - PASS citation-cve: 14 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 21 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 82 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 4 source date(s) match the publication date their page marks; 9 page(s) mark none; 2 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Samba per-CVE pages print no publication date; the entry's source date 2026-12-17 comes from BSI CERT-Bund WID-SEC-2026-5387 (published 2026-12-17), which the entry cites for the date.
- Red Hat Quay: the cached CVE pages carry a fixed-releases table (errata per branch, no version numbers); the eight version numbers rest on the CVE-2026-110697 page's update instruction. The CSAF record (cached, revision 3, current release 2026-11-26) lists Quay 5.0 and the mirror registry 2.0 under fixed.
- BTEE SA update: the FMEP page is cached under its requested URL (f-d-ration-...), whose canonical URL differs; the JM Contactless alert and Kimai page are cached; cyberattaque.org prints its time as 2026-12-19T21:48Z.
- SIG update: the 20 Minutes article (date_published 2026-12-19) is the only source for the count, the hedged form flaw and the actor suggestion; the Tribune de Genève article behind it was not read, so the entry attributes those claims to the Tribune through 20 Minutes.
