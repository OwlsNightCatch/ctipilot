# Brief verify.iter1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-03T0356Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-03T0356Z-intel/scope.iter1.yaml. Write verification.iter1.claims.yaml, verification.iter1.findings.yaml and verification.iter1.notes.yaml under work/2026-12-03T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-03T0356Z-intel iter1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-03T0356Z-intel --diff --out work/2026-12-03T0356Z-intel/verify.iter1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves, sources, summary)
  - entries/2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat.md (update, fields actions, body, classification, confidence, entities, evidence, headline, sources, sourcing_note, summary, techniques, title, verification)
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md (improvement internal, fields sources, body)
- Run record: runs/2026-12-03/2026-12-03T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-03T0356Z-intel --pre-verify at 2026-12-03T04:16:45Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 19 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 10 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 1 source date(s) match the publication date their page marks; 1 page(s) mark none; 1 not in the cache
  - summary: 65 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-03T0356Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Microsoft Threat Intelligence post (SoftwareOK entry): the URL path reads /2026/12/02/ but the page's JSON-LD datePublished and dateModified are 2026-12-03, which is the date the entry carries in `sources[]` and the inline citations. The page prints no visible date line.
- NFS2ROOT entry: the Red Hat Security Data CVE record (hydra JSON) is a living record: its RHEL 7 Extended Lifecycle Support rows (RHSA-2026:107000, kernel-rt RHSA-2026:107001, release_date 2026-12-02) and the RHEL 6 and OpenShift CoreOS "Affected" package states are what this fire's record rests on; read it fresh. The entry cites that API URL since its first fire.
- TeamCity entry: internal improvement only (EUVD citation moved from the record API to the record page); check that the page carries the same record and that no reader-facing text changed.
