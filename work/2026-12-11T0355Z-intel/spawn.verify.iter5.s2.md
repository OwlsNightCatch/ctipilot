# Brief verify.iter5.s2: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter5.s2.yaml. Write verification.iter5.s2.claims.yaml, verification.iter5.s2.findings.yaml and verification.iter5.s2.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter5.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter5.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (update, fields body, cves, sources, summary, sourcing_note)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves, headline, summary)
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T06:08:34Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 71 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F3 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart: GTIG dates the investigations, not the access: 'Between July 2025 and July 2026, Google Threat Intelligence Group (GTIG) and Mandiant Consulting investigated multiple months-long intrusions conducted by a suspected People's Republic of Chi… | applied: PLUME summary: GTIG and Mandiant investigated the intrusions between July 2025 and July 2026, and patching or rebooting alone does not evict it (page's "alone" restored)
- 4. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: XRX26-022 (https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf) lists per model 'AltaLink C8270 | 122.040.036.21800 and previous | 122… | applied: Xerox cves[CVE-2026-109618].affected states the boundary per branch: 122.xxx builds up to 122.xxx.036.21800 (XRX26-022, all 16 model rows) and 123.xxx builds before 123.xxx.006.29800 or 30100
- 5. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: Same defect as the CVE-2026-109618 record: XRX26-022 gives '122.040.036.21800 and previous' as affected and '122.040.056.31800 (R26-08 SPAR) and later' as fixed, so 'before release 123.xxx.006.29800' over-reaches onto fixed 122.xxx SPAR bu… | applied: Xerox cves[CVE-2026-109619].affected, same
- 6. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: The cited v7 PDF shows these rows as 'Mitigated' ('A System Software Patch to Reduce Exposure to PHP2Shell Vulnerabilities is available for these products') and prints Fiery's 'November 9-23, 2026' dates, but carries no 'Affected' status f… | applied: Xerox section: the relabel clause cites v7 and v6
- 10. F11 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: The XRX26-022 statement that the flaws are exploitable by an unauthenticated remote attacker is true (the bulletin says 'Both vulnerabilities can be exploited by an unauthenticated remote attacker'), but the 2026-12-11 section never states… | applied: Xerox section states that both flaws can be exploited by an unauthenticated remote attacker, so the record summary and the section agree
- 11. F11 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: The entry is updated on 2026-12-11, 18 days after the last Fiery target date, and the newest Xerox revision read (v7, 2026-11-13; the bulletins index lists no later revision) still says 'Fiery patches are scheduled for release November 9-2… | applied: Xerox summary and Defender takeaway anchor the Fiery schedule to the 2026-11-13 revision (v7, cited), and the section names XRX26-016; no cited source says the patches shipped

## Notes from the main agent

- XRX26-022 lists 16 model rows, every one "122.xxx.036.21800 and previous" affected and "122.xxx.056.31800 (R26-08 SPAR) and later" fixed; the Xerox cves[].affected boundary is now stated per branch.
- The Xerox v7 bulletin of 2026-11-13 is the newest revision the bulletins index lists; no cited source says the Fiery patches shipped.
- Declined for the second time: DGFiP priority (advisory, low confidence); the IIS main analysis keeps "which need a restart" quoted from MSRC while the summary and immediate_action carry the Tenable hotpatch note.
- PLUME summary was reworded so the July 2025 to July 2026 window dates GTIG's investigations, not the actor's access.
