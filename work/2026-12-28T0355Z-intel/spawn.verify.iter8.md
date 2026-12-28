# Brief verify.iter8: cold-reader verification, iteration 8, role fix-check

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-28T0355Z-intel
- Iteration: 8, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-28T0355Z-intel/scope.iter8.yaml. Write verification.iter8.claims.yaml, verification.iter8.findings.yaml and verification.iter8.notes.yaml under work/2026-12-28T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-28T0355Z-intel iter8` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-28/basware-intruders-took-historical-supplier-and-invoice.md
  - entries/2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side.md
- Run record: runs/2026-12-28/2026-12-28T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 7.
- Gate result (check_run.py 2026-12-28T0355Z-intel --pre-verify at 2026-12-28T06:18:47Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 23 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 12 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 12 source date(s) match the publication date their page marks; 9 page(s) mark none; 1 not in the cache
  - summary: 84 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-28T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-28T0355Z-intel/verification.iter7*.findings.yaml and work/2026-12-28T0355Z-intel/remediation.iter7.txt (check each fix first).

## Deltas

Iteration 7 findings on this brief's entries, numbered as in remediation.iter7.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-28/basware-intruders-took-historical-supplier-and-invoice: Introduced by the fix to iteration 6 finding 2. The citation label and sources[].date 2026-12-24 are the page's modification date. The page marks datePublished 2026-12-22T15:12:27 and dateModified 2026-12-24T12:00:10, and prints 'Update 24… | applied: citation label and sources[].date set to the page's publication date 2026-12-22; the revision is named in the prose as the page writes it (24.12.2026) | now: "Ramirent listed supplier, invoice and user-account data as possibly affected; its 24.12.2026 update says Basware confirmed only a very limited amount was, with no sign of misuse ("
- 2. F11 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side: 11.8.0 is the fix for CVE-2026-110355 but no longer the newest release. The vendor's own release list (on the cited 11.8.0 page) shows 11.8.1, and https://portal.pirobase-imperia.com/pb/imperia/releases/imperia-1181 (last edited 17.09.2026… | applied: headline and actions[0] say 11.8.0 or later; no words about 11.8.1 added | now: (no claim row held the quoted text: check the file)

## Notes from the main agent

None.
