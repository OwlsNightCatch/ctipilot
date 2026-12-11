# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md
  - entries/2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields body, sources, sourcing_note)
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md (update, fields body, cves, evidence, sources, summary)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T05:58:41Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 70 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 6. F9 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693: (low confidence) MSRC's FAQ (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693) is 'If the Exchange Subscription Edition (SE) Cumulative Update 1 is installed, will the Exchange Server be protected from this vulnerabili… | applied: Exchange section: the FAQ's question and answer are stated and set against the Exchange Team post, which says the December update does not address this flaw (both passages re-read)
- 11. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: Microsoft's blog (https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519) bounds the advice: 'If you suspect or detect threat actor activity on a server running classic A… | applied: IIS Detection restores Microsoft's bound (classic ASP.NET on .NET Framework)
- 12. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: (low confidence) The clause cites only https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519, whose msrc-api extract (cached and fresh) says 'Improper resolution of path equivalence in Microsoft Internet Information Service… | applied: IIS body: the CWE id is dropped, the cited MSRC page carries none
- 13. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: (low confidence) Tenable, cited in the entry (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched), says: 'Its update table marks the Windows Server 2025 and Windows 11… | declined: the hotpatch exception covers only the Windows Server 2025 and Windows 11 hotpatch packages, the cited MSRC page says to restart and the main analysis has no word budget for the exception; the Exposure line lists the builds

## Notes from the main agent

- CERT-FR advisory CERTFR-2026-AVI-1716 (2026-12-10) restates Palo Alto Networks' exploitation report for CVE-2026-0342; the PAN-OS sourcing_note no longer says anything about other national CERTs.
- The Xerox rows for WorkCentre 3655, EC7836, EC7856 and AltaLink C80xx and B80xx read Affected in v6 and Mitigated in v7; the entry's body cites v6 for its "stay affected" statement and the summary and the section cite v7.
- Iteration 3 declined three advisory points (DGFiP priority, the NemesIIS Bitdefender timing figures, the IIS hotpatch restart exception) with the reasons in remediation.iter3.txt.
- The IIS main analysis is at the 550-word bound after the fix; the Contracon action and takeaway gained SOCRadar's rebuild-and-rotate step.
