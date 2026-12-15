# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/popup-maker-core-1-17-1-to-1-24-0-notification-feed-served.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields body, summary)
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, cves, summary)
  - entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md (update, fields actions, body, evidence, sources, sourcing_note, summary, techniques, verification)
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T05:09:55Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-15T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-15T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F13 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: (low confidence) SecurityWeek (https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/) names VulnCheck only in the first sentence ('In-the-wild exploitation targeting environment variables, VulnCheck say… | applied: Vite section splits the VulnCheck-attributed timing from "SecurityWeek adds that by 2 December attackers were seen deploying a backdoor".
- 4. F3 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: (low confidence) Lupovis's timeline bullet reads '15 Nov to 9 Dec: First exploitation on our sensors, by the family that names itself LILITH_VITE_V3' and the post says that family 'has been on our sensors since 15 November'; the summary dr… | applied: Vite summary says Lupovis "dates first exploitation ... to 15 November to 9 December".
- 5. F3 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: (pre-existing) (low confidence) The cached EUVD page (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792) now reads 'Published Nov 30, 2026, 10:25:25 PM, updated Dec 14, 2026, 1:59:12 PM. ... Exploited since Dec 11, 2026'; the sen… | applied: Vite body drops the EUVD update date: the record "lists it as exploited since 2026-12-11" (the cached record now reads updated Dec 14).

## Notes from the main agent

- Czech Novinky clause: the Novinky.cz page is Czech and its headline says Microsoft fixed the flaw two days before the attack ("dva dny před útokem"); the body says "Tuesday 8. prosince" for the announcement and fix. The entry states only the headline's "two days before the attack".
- NemesIIS: "to the list of affected products" is Siemens's own V1.2 revision-note wording ("Added SENTRON Powermanager V8, V9, and V10 to the list of affected products").
- Booba: the 2026-12-09 Wednesday date is the one the Nau.ch article of 2026-12-11 gives for ransomware.live's listing ("the Wednesday before" a Friday article).
- verify_in_this_iteration: Dystopia's LeMagIT and BleepingComputer sentence now states both accounts of the leak site.
