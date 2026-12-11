# Brief verify.iter8: cold-reader verification, iteration 8, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 8, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-11T0355Z-intel/scope.iter8.yaml. Write verification.iter8.claims.yaml, verification.iter8.findings.yaml and verification.iter8.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter8` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md
  - entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md
  - entries/2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries.md
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T06:43:47Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 80 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 18 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter7*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter7.txt (check each fix first).

## Deltas

Iteration 7 findings on this brief's entries, numbered as in remediation.iter7.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F18 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: The action sends the reader back into the body for the one thing it needs to be executable (which build is fixed), so it is not self-contained (F18 c). The Exposure line and cves[].fixed carry the builds. Fix: drop the pointer and say "Ins… | applied: IIS actions[0]: the Exposure-line pointer is gone; the action says to install the 2026-12-10 out-of-band update for each server's Windows release and restart it where the package needs one (Tenable notes some hotpatch packages do not)
- 2. F18 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: The Windows 11 builds are left to the Exposure line (not executable without re-reading the entry, F18 c), and "per Tenable:" sits in front of build numbers Tenable does not print (its table lists only the KB numbers and says the hotpatch p… | applied: IIS immediate_action lists the four Windows 11 builds (24H2, 25H2, 26H1, 26H2) and "per Tenable" now attaches to the no-restart statement only, the hotpatch builds being on the Microsoft Support KB pages
- 3. F3 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: (low confidence) The sourcing_note binds 'most of them' to the Swiss cases. BACS report section 2.3 (https://www.bacs.admin.ch/dam/de/sd-web/SrZt7FWjQoGM/20261210_Bericht_Cyberangriffe_Kuehlanlagen_DE.pdf) says 'Bei den meisten Fällen wurd… | applied: Danfoss sourcing_note: BACS "describes the attackers' approach in most cases as unsophisticated", no longer tied to the Swiss cases alone (BACS report section 2.3 and 3.2 re-read)
- 5. F4 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries: (low confidence) Read literally the clause is false: BleepingComputer published 'Chinese hackers use ARTEX AI in automated attacks against 200 orgs' on 2026-11-02 (https://www.bleepingcomputer.com/news/security/chinese-hackers-use-artex-ai… | applied: Vapor Panda sourcing_note: dropped "no second source has reported the campaign yet" (BleepingComputer restated CrowdStrike on 2026-11-02) for "the entry cites no source independent of CrowdStrike"; the transcripts basis says exposed contro…
- 6. F11 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The disputed exploitation field is a status of a living page that Fortinet can flip (the advisory prints only '2026-12-09: Initial publication' and was read 2026-12-11), yet the summary and body state it in the present tense with no 'as of… | applied: FortiWeb: "As of 2026-12-11" added to the summary and body statements of Fortinet's field; "carried as" replaced by "treated as" in the sourcing_note and body
- 7. F16 2026-08-15/france-dgfip-tax-authority-credential-intrusion: (low confidence) Read cold, a single-victim event dated 2026-08-14 (119 days before 2026-12-11) with no Swiss nexus and no decision inside 7 days beyond the regular cycle matches check 13's 'single-victim event older than 30 days' pattern… | applied: DGFiP priority high lowered to notable (the rubric says a single-victim event older than 30 days is notable at most and doubt resolves to notable; the CNIL notice adds a control-failure finding, no new technique or 7-day decision); record…

## Notes from the main agent

- Fix-check over iteration 7's fixes: IIS actions[0] and immediate_action (four Windows 11 builds listed, "per Tenable" on the no-restart statement only, hotpatch builds from the Microsoft Support KB pages for KB5143587 and KB5143588); Danfoss sourcing_note (BACS describes the approach in most cases as unsophisticated); Vapor Panda sourcing_note (the entry cites no source independent of CrowdStrike; exposed controller in the first report, one host in the second); FortiWeb summary and body ("As of 2026-12-11", "treated as"); DGFiP priority now `notable` (a single-victim event older than 30 days).
- Declined: N-able sourcing_note stale clause (advisory, low confidence, pre-existing).
