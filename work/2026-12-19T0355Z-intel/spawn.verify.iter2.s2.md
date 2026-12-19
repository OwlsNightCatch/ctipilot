# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-19T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-19T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-19T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-19T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-19T0355Z-intel --diff --out work/2026-12-19T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md (update, fields actions, body, cves, evidence, sources, sourcing_note, summary, techniques)
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md (update internal, fields cves, evidence, sources)
  - entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md (update, fields actions, body, evidence, headline, sources, sourcing_note, summary)
- Run record: runs/2026-12-19/2026-12-19T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-19T0355Z-intel --pre-verify at 2026-12-19T05:20:29Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 43 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 3 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 50 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 6 page(s) mark none; 6 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-19T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-19T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 9. F8 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: The fire's own new source (Datadog) gives broader containment than the Xint advice the action keeps: "allow only trusted clients to reach the database host on any port, because the listener can hand connections to XDB on other ports. If no… | applied: action and Defender takeaway now carry Datadog's any-port and DISPATCHERS advice
- 21. F11 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: Three of the eight new KEV evidence records carry the identical vulnerabilityName and URL (CVE-2026-146888, CVE-2026-155112, CVE-2026-146859). Keep one. | applied: two duplicate KEV evidence records removed
- 32. F5 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: no citation on the sentence. The only page that carries 1.9.3.1036 and 'one rated high and five medium' is Help Net Security (https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/: 'hotfix build… | applied: the earlier build and counts now cite Help Net Security
- 33. F9 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: in the '## Update — 2026-12-17T04:44:39Z' section as it now reads, 'five high and one medium' sits beside Help Net Security's singular 'the high-severity one'; Help Net Security wrote about build 1.9.3.1036 ('one rated high and five medium… | applied: the 2026-12-17 section attributes the one-high wording to the earlier build, the 2026-12-19 section carries the change
- 35. F8 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: the fire read the HF6 notice but not the Plesk one. Acronis's notice UPD-2612-2b75-effa (https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa, published 2026-12-17; jina snapshot in the run's quote-bodies, 6ca6e2fcb4ff32ed.jina… | applied: Plesk build 1.8.13.666 added to summary, fixes, exposure, actions and sources
- 36. F11 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: (summary and cves[CVE-2026-152070/152079].fixed) state '1.9.4 has no fixed build' with no date, a status the notice says is still 'being prepared' and so can change; the previous summary carried 'as of 2026-12-15'. Restore an 'as of <date>… | applied: as of 2026-12-15 added to the 1.9.4 statements
- 37. F11 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: record summary narrates the edit ('now gives'); state the current fact ('Acronis's update notice gives build 1.9.3.1039 (HF5) as the fixed build, replacing 1.9.3.1036') per the neutral-current-fact rule. | applied: record summary states the current fact
- 38. F3 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve: (low confidence) the notice's description paragraph names only SEC-12765 and SEC-12778, but the page now lists the advisories under it, with CVE ids and titles ('SEC-12778 • published December 17, 2026 Local privilege escalation due to OS… | applied: clause scoped to the notice's description text

## Notes from the main agent

- Acronis advisory pages (security-advisory.acronis.com) are client-rendered: the `.extract.txt` of a cached page is a JS shell; the readable copies are the `quote-bodies/*.jina.txt` snapshots. Link-text CVE ids on those pages are not visible to the gate.
- 1Password pages are cached as `b37218f7dddbfc57.extract.txt` (root-cause post) and `1d46e6945cb86e74.extract.txt` (technical analysis).
- Two iteration-1 findings were declined with a rebuttal in remediation.iter1.txt (#8 1Password event_date; #17 Keycloak CVE-2026-114461 auth pre-auth): check the rebuttals against the cited passages rather than re-raising them unseen.
