# Brief verify.iter1.s4: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-11T0355Z-intel/scope.iter1.s4.yaml. Write verification.iter1.s4.claims.yaml, verification.iter1.s4.findings.yaml and verification.iter1.s4.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter1.s4` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter1.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields body, sources)
  - entries/2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries.md (update, fields body, headline, sources, summary, techniques, title)
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md (update internal, fields cves)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, evidence, sources, sourcing_note, summary, techniques)
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update internal, fields cves)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T05:10:25Z):
  - PASS quote-literal: 9 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 2 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 54 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 47 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 12 page(s) mark none; 10 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Living pages in this pass: the MSRC records (CVE-2026-142748 revision 2.1, CVE-2026-145693 revision 1.1, CVE-2026-105519), the Mitel MISA-2026-0015 advisory (revision 2.0 of 2026-12-10), the Ubuntu CVE page for CVE-2026-99362 and the Xerox XRX26-022 bulletin. The cached copies were re-read fresh by the composer this fire; read a living page fresh only where a claim rests on its revision state.
- The three new entries are single-vendor (PLUME CASTLE, Contracon) or one-assessor (CVE-2026-105519) by design, and the sourcing notes say so.
- Updated entries over 550 words of main analysis before this fire (DGFiP 701) were left as they stood; judge only this fire's section and changed fields.
- The N-able update's CVE-2026-148703 to -148710 rows take their CVSS from the ENISA EUVD records cited in sources[]; the N-able blog (2026-12-07) names Hotfix 5 and the eight CVEs.
