# Brief verify.iter2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-02T2329Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-02T2329Z-intel/scope.iter2.yaml. Write verification.iter2.claims.yaml, verification.iter2.findings.yaml and verification.iter2.notes.yaml under work/2026-12-02T2329Z-intel/ and close with `python3 tools/verify_close.py 2026-12-02T2329Z-intel iter2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md
- Run record: runs/2026-12-02/2026-12-02T2329Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-02T2329Z-intel --pre-verify at 2026-12-02T23:51:41Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 7 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 4 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 0 source date(s) match the publication date their page marks; 1 page(s) mark none
  - summary: 60 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-02T2329Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-02T2329Z-intel/verification.iter1*.findings.yaml and work/2026-12-02T2329Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858: The advisory bounds the disregard: 'Entries with an empty token ("") are expected and can be disregarded for this check.' The entry drops 'for this check', which widens a check-specific triage rule into a general one. Restore the bound (fo… | applied: Restored the advisory's bound: empty-token entries "can be disregarded for this check".
- 2. F4 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858: The cited advisory (https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/) never says JetBrains is the CNA; the only page that does (ENISA EUVD record EUVD-2026-141890, assigner JetBrains) is not cited. 'The advisory is the only sou… | applied: sourcing_note no longer calls JetBrains the CNA (the cited page does not), says "only source cited", and carries the page's own hedge on exploitation.
- 3. F4 runs/2026-12-02/2026-12-02T2329Z-intel: MSRC's FAQ (msrc cve CVE-2026-112732, revision 1.2, 2026-12-02) says only 'If an Exchange server uses the vulnerable Visio filter to automatically process the attachment for indexing, exploitation could occur without the recipient opening… | applied: Run-record drop line now says the FAQ makes the zero-click path conditional on an Exchange server using the Visio filter for attachment indexing, no "non-default".
- 4. F8 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858: A per-CVE score from the CNA was read this fire and dropped: ENISA EUVD record EUVD-2026-141890 (assigner JetBrains, https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-141890) gives baseScore 9.1, CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:… | partial: Kept cvss null: the cited advisory prints no score, and a score no cited source carries is a defect; the sourcing_note states that plainly and matches what the cited page says.
- 5. F18 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858: (low confidence) The patch half is a start-now task, but the search clause restates the body's Detection line and the patch clause repeats the Defender takeaway; the single action carries two tasks. Consider an action limited to the patch… | applied: Action limited to the patch step, the log search stays in the Detection line.
- 6. F3 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858: (low confidence) The page files the reverse-proxy restriction under 'Additional mitigation' ('As an additional mitigation, configure your reverse proxy ...'), not as an interim measure until patching. 'Until then' frames it as temporary, w… | applied: "JetBrains also suggests, as an additional mitigation" replaces "Until then".

## Notes from the main agent

The entry cites one page, the JetBrains advisory (date printed 2026-12-02). cvss stays null on purpose: the cited advisory prints no numeric score. verify_in_this_iteration: remediation lines 1, 2 and 6 restored the advisory's own bounds ("for this check", "additional mitigation", the exploitation hedge), line 3 reworded a run-record drop line about the Visio FAQ, line 5 trimmed actions[0] to the patch step.
