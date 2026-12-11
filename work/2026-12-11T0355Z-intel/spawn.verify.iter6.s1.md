# Brief verify.iter6.s1: cold-reader verification, iteration 6, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 6, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter6.s1.yaml. Write verification.iter6.s1.claims.yaml, verification.iter6.s1.findings.yaml and verification.iter6.s1.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter6.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter6.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (update, fields body, cves, sources, summary, sourcing_note)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves, headline, summary)
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T06:18:05Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 80 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F11 runs/2026-12-11/2026-12-11T0355Z-intel.md: (low confidence) The run record's frontmatter and the generated facts line say 'probed: 344' (probe.json holds 344 probes, 4+155+184+1 = 344); sources.json registers 369 sources, so 'probed 369' in the Source health paragraph looks like th… | applied: run record: the source-health sweep line says it checked 369 registered sources, no probe count
- 3. F3 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart: GTIG (https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/) writes 'neither standard NetScaler firmware upgr… | applied: PLUME body: "neither standard firmware upgrades nor standard configuration resets"
- 4. F3 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart: Same page: 'neither standard NetScaler firmware upgrades nor standard configuration resets (`clear ns config full`) will remove FLASHHILL', while an SDX factory reset 'clears the bootkit'. The summary states the survival of configuration r… | applied: PLUME summary: "survives standard NetScaler firmware upgrades and configuration resets"
- 5. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: The only page carrying the 122.xxx.036.21800 boundary, XRX26-022 (https://security.business.xerox.com/wp-content/uploads/2026/12/Xerox-Security-Bulletin-XRX26-022-SPAR-Release-122.xxx_.056.31800-R26-08-Fixes-PHP2Shell-.pdf), has 16 model r… | applied: Xerox cves[CVE-2026-109618].affected: the 122.xxx boundary applies to AltaLink 82xx and 81xx only, EC81xx stays on 123.xxx.006.29800
- 6. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: Same defect on the CVE-2026-109619 record: XRX26-022's 16 rows (AltaLink 81xx/82xx and VersaLink) contain no EC81xx and the bulletin text says only 'AltaLink and VersaLink multifunction printers running 122.xxx'; fix: apply the 122.xxx cla… | applied: Xerox cves[CVE-2026-109619].affected, same
- 7. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: (low confidence) The v6 PDF the same sentence cites (2026-11-06) already prints 'Supplies Tracker Remediated' in its Apps table; v7 only adds 'Vulnerable PHP component removed by Xerox; no customer action required' and moves it to the Reme… | applied: Xerox section: only the Worldwide Ticketing Tool is attributed to the 2026-11-13 revision
- 8. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: (low confidence) The record summary repeats the same revision delta: v6 already listed 'Supplies Tracker Remediated', so only the Worldwide Ticketing Tool (Affected in v6) changed in revision 7; fix: name only the Ticketing Tool, or say th… | applied: Xerox record summary: same

## Notes from the main agent

- The PAN-OS entry's record for this fire was an internal KEV record; it is now a `correction` with a section, because the PSIRT page's timeline (2026-12-10, "Updated Workarounds and Mitigations section to clarify SSL Decryption requirements for Threat ID") shows the decryption condition changed and the entry's Defender takeaway had dropped it. The KEV listing is stated in that section too.
- Iteration 5 narrowed Xerox EC81xx back to the 123.xxx boundary only, because XRX26-022 lists no EC81xx row.
- Declined for the third time: DGFiP priority (advisory, low confidence).
- The Contracon evidence quote was replaced with a Forescout clause that carries no attacker-chosen account name.
