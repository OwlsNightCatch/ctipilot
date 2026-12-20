# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-20T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-20T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md
- Run record: runs/2026-12-20/2026-12-20T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 3, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 3.
- Gate result (check_run.py 2026-12-20T0355Z-intel --pre-verify at 2026-12-20T05:10:07Z):
  - PASS quote-literal: no web-sourced evidence quotes added by this run
  - PASS citation-cve: 16 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 21 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 97 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 13 page(s) mark none; 1 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-20T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F14 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The count is the entry's own subset and names no scope, and it undercounts: CVE-2026-142149 (8.1) is also a pre-authentication flaw on domain controllers (https://www.samba.org/samba/security/CVE-2026-142149.html: 'An unauthenticated clien… | applied: Samba summary: three more pre-authentication flaws hit domain controllers (CVE-2026-142149, 120375, 154253); body already scoped each
- 2. F14 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: A universal over the AD DC flaws that the entry's own body contradicts: CVE-2026-154253 is an AD DC flaw (Heimdal KDC with PKINIT enabled) whose page gives a workaround ('Disable PKINIT in the KDC (remove "enable-pkinit = yes" from the [kd… | applied: Samba action: the interim steps limit CVE-2026-125632 only and CVE-2026-135113 has no workaround (no blanket claim over the AD DC flaws)
- 3. F3 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The page bounds the demonstration: https://www.samba.org/samba/security/CVE-2026-142147.html says 'Together with a separate memory disclosure issue in the handling of Kerberos addresses (CVE-2026-154254, fixed in the same release) the repo… | applied: Samba CVE-2026-142147 clause: code execution as root demonstrated on one build together with a separate KDC memory-disclosure flaw (bound restored)
- 4. F11 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: The Debian tracker page states no publication date and its status changes in place; the clause names the day only in the citation label. A status that can change reads 'as of <date>' in the prose (the summary and actions[0] do), so write '… | applied: Samba Exposure: Debian bookworm status stated as of 2026-12-20 in the prose

## Notes from the main agent

- The Samba entry's CVE-2026-142147 clause (verify_in_this_iteration: delta 3) must keep the advisory's bound: code execution as root demonstrated on one specific build together with a separate memory-disclosure flaw. The Debian tracker page carries no publication date; the entry states its status as of 2026-12-20, the day the fire read it.
- The summary now counts three more pre-authentication domain-controller flaws (CVE-2026-142149, 120375, 154253); verify_in_this_iteration: delta 1 against each of those pages and the "no workaround" statements in the action and takeaway.
