# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T0355Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-20T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-20T0355Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md
- Run record: runs/2026-12-20/2026-12-20T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 1, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - Contradiction not carried: linuxcompatible.org says CVE-2026-125632 is exploited; no first-hand source does, and the Samba entry states the advisory does not.
  - - Single-source carve-outs: the Samba entry (the vendor's own advisories are the primary, BSI and the Debian tracker restate them); the BTEE SA entry stays `single-source-victim` (the victim statement is read through FrenchBreaches; the new archives rest on FrenchBreaches and Cyberattaque.org analy…
- Gate result (check_run.py 2026-12-20T0355Z-intel at 2026-12-20T04:50:41Z):
  - PASS quote-literal: no web-sourced evidence quotes added by this run
  - PASS citation-cve: 16 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 21 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 92 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 10 page(s) mark none; 1 not in the cache
  - summary: 69 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-20T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The cited CVE-2026-125636 page carries only 'accounts with UF_SERVER_TRUST_ACCOUNT (8192) in userAccountControl that are not known domain controllers, and ... unexpected changes of privileged groups'. 'primaryGroupID is 512 (Domain Admins)… | applied: Detection clause split, each audit hint cited to the advisory that states it (125636, 135112, 142144)
- 2. F12 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The entry's own sourcing_note says 'Samba's advisories are the sole assessor of the flaws ... BSI and the Debian tracker restate the release and the distribution's own fix state'. The eight Samba pages are one vendor, the BSI page ('Samba… | applied: verification set to single-source, the vendor's advisories being the only assessor; run-record carve-out line added
- 3. F8 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The release fixes 15 CVEs (the BSI page lists CVE-2026-120375, 125632, 125636, 135112, 135113, 135115, 142144-142147, 142149, 151236, 154252-154254; the Samba index row lists the same 15) and the entry covers 8 without saying so. The omitt… | applied: one sentence now names CVE-2026-120375 and CVE-2026-154253 with their pages, both added to cves[] and sources[], and the 15-CVE count cited to BSI
- 4. F8 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: Exposure qualifiers the sources state are missing: the CVE-2026-135113 page says '32-bit systems are not affected by the overflow' (it is 64-bit only, via talloc truncation of a >4 GB size), and the CVE-2026-125632 page says that before Sa… | applied: 32-bit exemption, the pre-4.16.0 svcctl scope and the system-talloc rebuild added as clauses, each cited to its page
- 5. F11 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: Second sentence of sourcing_note is composition rationale about an unnamed outlet that no cited page identifies (the statement is on https://www.linuxcompatible.org/story/samba-4254-42411-and-42315-patches-15-flaws-several-enabling-full-do… | applied: second sentence of the sourcing note dropped (the body states the advisory does not state exploitation); the outlet is named in the run record

## Notes from the main agent

- Samba: two siblings of the release (CVE-2026-120375, CVE-2026-154253) were added to the entry with their own pages (cached); the BSI page (cached) lists 15 CVEs for the release. The `verification` value is now single-source.
- Red Hat Quay: the CSAF record (cached, revision 3) carries ten vendor_fix errata URLs; its initial_release_date is 2026-11-11, which is the date the citations and sources[] now use. The action was cut to the update and the /keys restriction.
- BTEE SA: the headline, the sourcing note, the Exposure line and the section opener were reworded; no page ties the released archives to the publication Ven0m announced on 18 and 19 December, and the section no longer says so.
