# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries.md (update, fields body, headline, sources, summary, techniques, title)
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (update, fields body, cves, sources, summary, sourcing_note)
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T05:30:25Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 58 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 69 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 17. F3 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart: The GTIG post attributes the rebuild guidance to NetScaler and scopes it by platform: 'NetScaler recommends following its incident response guidance in CTX694799 ... rebuild rather than attempting to clean the appliance in place: Virtual a… | applied: PLUME: the rebuild guidance is attributed to NetScaler's guidance relayed by GTIG, split by VPX, SDX and MPX (GTIG passage re-read in the cached page)
- 18. F3 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart: Same GTIG passage: trusted-media rebuild is the VPX path only; SDX is 'a factory reset, which clears the bootkit, then redeploy patched VPX instances' and MPX is 'engage NetScaler Support for recovery assistance' because self-service reset… | applied: PLUME actions[0] names the per-platform rebuild paths
- 19. F3 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart: (low confidence) The page lists this under 'Restrict Web-Tier Lateral Egress: Block IIS worker processes (`w3wp.exe`) on SharePoint and StoreFront servers from initiating outbound connections over SMB (TCP port 445), WinRM (TCP ports 5985… | applied: PLUME: the egress line is GTIG's recommendation to block, not a named telemetry class
- 25. F9 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: The source this fire added to sources[] (Xerox XRX26-022, 2026-12-10) says 'Known Exploitation: Publicly disclosed; exploitation against PHP web servers publicly reported. Not detected on Xerox devices', 'Xerox is not aware of any maliciou… | applied: Xerox: summary and sourcing_note scoped to XRX26-016, XRX26-022's "not detected on Xerox devices" and CVSS v4 9.2 added to the section, cves[].cvss set to 9.2, record fields extended
- 26. F11 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart: (low confidence) Headline lumps the SharePoint zero-day with persistence that 'outlasts patching', but CVE-2026-56164 has a vendor fix (MSRC, released 2026-07-14, patch-available in cves[]); GTIG's point is that the actor used the zero-day… | applied: PLUME headline now says the stolen keys and the zero-day reopen patched servers (GTIG: zero-day used to re-establish access to recently patched servers)
- 28. F3 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries: CrowdStrike (new-details page): "In a subset of recovered transcripts, worker agents wrote roughly 5,900 Python scripts, and common tools like sqlmap and nuclei were nearly absent." The entry drops the subset bound and states it of the age… | applied: Vapor Panda: "in a subset of recovered transcripts"
- 31. F14 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries: (low confidence) The page's Table 1 lists four malware families: BLOODALCHEMY (reported in the original post), Cobalt Strike ("Newly reported in this post", staged with a legitimate JetBrains executable that loads libcef.dll, no deployment… | applied: Vapor Panda: the two newly discovered implants are named and Cobalt Strike is named as newly reported
- 32. F9 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: This fire set cves[].status to include cisa-kev (cisa-kev recipe: CVE-2026-147577 added 2026-12-10, release 2026.12.10), but the sourcing_note still says Fortinet is the only source for exploitation and that the catalogue did not list the… | applied: FortiManager: CISA alert added to sources[] and evidence[], cisa-kev tag, sourcing_note rewritten
- 33. F9 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858: (low confidence) cves[].status now includes cisa-kev (cisa-kev recipe: CVE-2026-136858 added 2026-12-10; ENISA's record says "Exploited since Dec 10, 2026"), while sourcing_note, headline ("exploitation attempts seen") and summary ("exploi… | partial: TeamCity: CISA alert, evidence, cisa-kev tag and sourcing_note updated; the headline and summary keep watchTowr's exploitation attempts, which the KEV listing does not replace
- 37. F11 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries: The section says implants "are named" but gives neither name (Pressgang, Graphode in the CrowdStrike table), so a hunter cannot search them; entities[] carries no malware key for them either. | applied: Vapor Panda: implants named (Pressgang, Graphode)

## Notes from the main agent

- Fortinet PSIRT FG-IR-26-280 (FortiWeb entry 2026-12-11/cve-2026-142383-...): the "Known Exploited: No" line and the acknowledgement panel are visible only through WebFetch (the trafilatura extract drops that info panel), so the cached body cannot confirm them. The entry states the conflict with NCSC-CH post 13337 and does not tag the CVE exploited. Read the PSIRT page with WebFetch and the outbound-links template for those lines.
- The IIS entry (CVE-2026-105519) was raised to priority critical after iteration 1 and is single-source (Microsoft); its watchTowr source was dropped because nothing cites it.
- Living pages already re-read this fire: Exchange Team post, Ubuntu CVE page for CVE-2026-99362, Xerox XRX26-016 and XRX26-022, Rapid7 N-able post, GTIG PLUME post. Use the cached copies unless the cached body lacks the passage.
- Three existing entries (PAN-OS CVE-2026-0342, FortiManager CVE-2026-147577, TeamCity CVE-2026-136858) gained a CISA KEV alert source, a cisa-kev tag, an evidence[] line and a rewritten sourcing_note this fire; check that each sourcing_note and the CISA line match the alert.
