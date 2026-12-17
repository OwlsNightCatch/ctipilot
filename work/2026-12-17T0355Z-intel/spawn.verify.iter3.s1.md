# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap.md
  - entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - New critical: the Cisco ASA and FTD entry (CVE-2026-131524 and four siblings) meets the exploited-edge bar; it references the 2026-10-30 ASA entry as a distinct finding. The NemesIIS entry stays critical after Microsoft's exploitation statement for CVE-2026-145705 and its Autohunt detail. The Bar…
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:32:23Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 96 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 85 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap: (low confidence) 'releases before the first fixed releases' is the entry's own boundary wording, not Cisco's: the cited Cisco advisory says only that the flaw 'affects Cisco devices if they are running a vulnerable release' and is 'fixed i… | applied: Cisco cves[].affected now says a vulnerable release, with the first fixed releases and Censys affected builds named
- 2. F4 runs/2026-12-17/2026-12-17T0355Z-intel: True for Barracuda (advisory 2026-12-16) but not for FortiWeb: the FortiWeb entry's own text dates Fortinet's advisory FG-IR-26-280 to 2026-12-09 and NCSC-CH's advisory to 2026-12-10, and the entry was created by run 2026-12-11T0355Z-intel… | applied: Run-record note: Barracuda critical on the v4.95 bar; FortiWeb critical because CISA listing of 2026-12-16 is the first exploitation report, flaw disclosed 2026-12-09
- 5. F3 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack: This registry summary (entities/registry.yaml, key incident:transports-publics-lausannois-cyberattack-2026-12) still carries the wording the entry body dropped after iteration 1. No cited page says anything was taken offline: Le Matin says… | applied: Registry summary for the tl incident: still affected by protective measures tl took, tl says contained, cited to 20 Minutes

## Notes from the main agent

- Redis (verify_in_this_iteration, delta 16): the Redis page carries two states, the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line. The keyring path, `rpm --import` and the pin-or-mirror advice are StepSecurity's (TL;DR item 1 and the "no sign the key has been misused" paragraph); the entry does not copy the key fingerprint.
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract.
- F5 (delta 30): the cited ENISA record lists "F5 BIG-IP 16.1.0 <*" and the note that versions past end of technical support are not evaluated; no readable page names 16.1 as past end of technical support, so the entry no longer says it. The 2026-10-21 record's own summary, an earlier fire's append-only text, still says it.
- BACS (delta 22): the report PDF's text is flattened (words split by spaces: "User - Agent s"); read the flattened body for the User-Agent and egress passages.
- Limes changelog and detection pages carry 2026-12-16; SAP stays `high` (finding 6 declined: NetWeaver AS ABAP is outside the v4.95 class); Oracle stays `single-source` (finding 20 declined).
