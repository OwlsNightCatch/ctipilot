# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-20T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-20T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md
- Run record: runs/2026-12-20/2026-12-20T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Gate result (check_run.py 2026-12-20T0355Z-intel --pre-verify at 2026-12-20T05:03:14Z):
  - PASS quote-literal: no web-sourced evidence quotes added by this run
  - PASS citation-cve: 16 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 20 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 97 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 13 page(s) mark none; 1 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-20T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F8 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: Delta 3 is only partly fixed: the sentence now gives the 15-CVE count but never says the entry covers 10 of the 15 or what the other five are (CVE-2026-142145, 142146, 142147, 154252, 154254, all on the BSI list and the Samba index row). O… | applied: Samba body names CVE-2026-142147 (8.8, any authenticated domain user, Heimdal KDC heap overflow, code execution as root demonstrated together with a separate KDC memory-disclosure flaw, no workaround) with its own page (cves[] row, source…
- 2. F14 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The count is a subset the entry derives and its scope ('authenticated') does not isolate the three: https://www.samba.org/samba/security/CVE-2026-135115.html says 'On an AD DC this allows taking over the domain' and the entry's own cves[]… | applied: Samba summary now says three flaws reachable over the network by a low-privileged domain account give domain takeover, CVE-2026-135115 the same locally
- 3. F8 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The three cited pages (CVE-2026-125636, 135112, 142144) all name the telemetry: 'The log levels dsdb_audit, dsdb_json_audit, dsdb_group_audit and dsdb_group_json_audit can help, see 'man smb.conf' for details.' The Detection line says only… | applied: Samba Detection names the dsdb_audit and dsdb_group_audit log levels and their JSON variants, from the CVE-2026-125636 page it cites
- 4. F11 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: sources[] lists https://www.samba.org/samba/security/CVE-2026-120375.html and https://www.samba.org/samba/security/CVE-2026-154253.html three times each (the fix of delta 3 appended them more than once). Keep one record per URL. | applied: Samba sources[] deduplicated to one record per URL
- 5. F11 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: Both interim measures come from the CVE-2026-125632 page and cover that flaw only; the page for CVE-2026-135113 (the DC flaw the body ranks first) says 'There is no workaround' and its LDAP, LDAPS and Global Catalog ports are not on 139/44… | applied: Samba action now says the interim steps limit CVE-2026-125632 only and the AD DC flaws have no workaround

## Notes from the main agent

- Red Hat solution 7149923 is subscriber-gated (readable text stops at "Subscriber Exclusive Content"); the Quay entry no longer cites it. verify_in_this_iteration: delta 9, that the NCSC 13178 post and the Red Hat CVE page state every clause the Quay prerequisite, persistence and Exposure sentences now rest on.
- The Samba entry now covers 11 of the release's 15 CVEs and says four are not detailed. verify_in_this_iteration: delta 1, the CVE-2026-142147 clause against its own advisory page (cached) and the BSI page for the count of 15.
- The Debian tracker page carries no publication date in its metadata; the entry dates it 2026-12-20, the day the fire read it.
