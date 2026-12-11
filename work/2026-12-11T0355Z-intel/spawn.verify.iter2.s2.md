# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin.md
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves, headline, summary)
  - entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md (update, fields body, sources, sourcing_note, summary)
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

- 8. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: The cited Canadian Centre table (AL26-031) also lists Windows 11 version 26H1 (prior to 10.0.28000.3782), Windows 11 26H2 (prior to 10.0.26300.10251), Windows Server 2016 (10.0.14393.9784), Windows Server 2019 (10.0.17763.9625) and a secon… | applied: IIS body lists the Canadian Centre rows for 26H1, 26H2, Server 2016 and 2019 and mentions the 10187 rows (table re-read in the cached page)
- 9. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: Censys (cited): affected assets are 'Windows 11 24H2, 25H2, 26H1, and 26H2, and Windows Server 2016, 2019, 2022, and 2025'; fixed builds include 10.0.28000.3782 (26H1) and 10.0.26300.10251 (26H2); the Canadian Centre and watchTowr list the… | applied: IIS cves[] affected and fixed completed from the same table
- 10. F13 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: The Canadian Centre ('Microsoft indicates that CVE-2026-105519 is exploited in the wild') and Tenable ('Microsoft lists it as exploited') do restate Microsoft. The CISA alert says only 'based on evidence of active exploitation' and names n… | applied: sourcing_note reworded: CISA lists it without naming its evidence, no cited page shows a second assessor
- 11. F12 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: The entry's own sourcing_note says one assessor, yet verification is multi-source. Verification counts who looked, not who republished; the store's vendor-advisory entries with restating CERTs carry single-source. Set verification to singl… | applied: verification set to single-source
- 12. F16 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: Microsoft's record and blog: exploited in the wild ('we are aware of active exploitation'), first reported 2026-12-10, unauthenticated network attacker (AV:N/PR:N/UI:N), Critical severity, in CISA KEV the same day, and Microsoft says to pa… | applied: priority raised to critical with an immediate_action: exploited, unauthenticated, network-reachable, widely deployed web infrastructure, no default vendor mitigation
- 13. F8 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: The hunt is the composer's inference (MSRC carries no log guidance), while two cited pages give source-stated pointers the line drops: the Canadian Centre says to 'Monitor IIS and security logs for suspicious activity, including unusual en… | applied: Detection adds the Canadian Centre's encoded-path-character pointer and Censys's pre-patch log review, each cited
- 16. F3 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin: (low confidence) SOCRadar's sentence is 'Because the alleged compromised FortiGate backdoor account is designed to survive beyond password resets and firmware updates, previously remediated organizations may remain vulnerable.' The entry d… | applied: Contracon: "the account it describes is designed to survive ..."
- 20. F3 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: Ubuntu's page (Last updated 10 December 2026, read fresh) lists fixed kernels for 24.04 LTS noble too: 'linux-aws-7.0 | 24.04 LTS noble | Fixed in 7.0.0-1021.22~24.04.1', 'linux-azure-fde-7.0 ... Fixed in 7.0.0-1023.23~24.04.1', 'linux-gcp… | applied: nfs2root: scoped to the generic kernel package (cloud 7.0 flavours on 24.04 LTS read in the cached Ubuntu page)
- 21. F4 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: Uncited and contradicted for 24.04 LTS by Ubuntu's page: linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0 and linux-oracle-7.0 each show '24.04 LTS noble | Fixed in 7.0.0-10xx...~24.04.1'. 22.04 LTS has no fixed row. Fix: 'No fixed generi… | applied: nfs2root section sentence scoped and cited
- 22. F4 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: Headline repeats the same overstatement: Ubuntu's page lists fixed 24.04 LTS kernels for the cloud 7.0 flavours (linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0, linux-oracle-7.0). Narrow to 'no fixed generic Ubuntu 24.04 or 22.04 kernel… | applied: nfs2root headline reads "no generic Ubuntu 24.04 or 22.04 kernel yet"
- 23. F4 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: Summary: 'only' is contradicted by Ubuntu's page, which marks 24.04 LTS noble 'Fixed in 7.0.0-1021.22~24.04.1' (linux-aws-7.0) and three other 7.0 cloud flavours; the generic `linux` package is the one marked 'Vulnerable work in progress'.… | applied: nfs2root summary scoped
- 24. F4 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: actions[0]: Ubuntu 24.04 LTS lists fixed kernels in linux-aws-7.0, linux-azure-fde-7.0, linux-gcp-7.0 and linux-oracle-7.0 ('24.04 LTS noble | Fixed in ...~24.04.1'); only 22.04 LTS lists none. Say 'the generic Ubuntu 24.04 LTS and 22.04 L… | applied: nfs2root actions[0] scoped

## Notes from the main agent

- Fortinet PSIRT FG-IR-26-280 (FortiWeb entry 2026-12-11/cve-2026-142383-...): the "Known Exploited: No" line and the acknowledgement panel are visible only through WebFetch (the trafilatura extract drops that info panel), so the cached body cannot confirm them. The entry states the conflict with NCSC-CH post 13337 and does not tag the CVE exploited. Read the PSIRT page with WebFetch and the outbound-links template for those lines.
- The IIS entry (CVE-2026-105519) was raised to priority critical after iteration 1 and is single-source (Microsoft); its watchTowr source was dropped because nothing cites it.
- Living pages already re-read this fire: Exchange Team post, Ubuntu CVE page for CVE-2026-99362, Xerox XRX26-016 and XRX26-022, Rapid7 N-able post, GTIG PLUME post. Use the cached copies unless the cached body lacks the passage.
- Three existing entries (PAN-OS CVE-2026-0342, FortiManager CVE-2026-147577, TeamCity CVE-2026-136858) gained a CISA KEV alert source, a cisa-kev tag, an evidence[] line and a rewritten sourcing_note this fire; check that each sourcing_note and the CISA line match the alert.
