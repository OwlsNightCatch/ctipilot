# Brief verify.iter2.s6: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter2.s6.yaml. Write verification.iter2.s6.claims.yaml, verification.iter2.s6.findings.yaml and verification.iter2.s6.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter2.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter2.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields evidence, sources, sourcing_note, summary, body)
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md (update, fields body, evidence, sources, sourcing_note, summary)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:18:42Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 96 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 83 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 22. F3 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports: On https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php the third-party statement 'Systeme von nichtkantonalen Kunden (Drittkunden) sind nach aktuellem Erkenntnisstand nicht betroffen' sits under the status entri… | applied: Bedag statements dated 2026-12-11 and 2026-12-12
- 23. F9 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: (low confidence) The summary (read against the 2026-12-17 section, check 10g) still says BACS's page reports every known case succeeded and that BACS has published no breakdown. The 2026-12-16 BACS report, which the new section cites, says… | applied: BACS: "about 40 a month before November", the every-case-succeeded statement dated 2026-11-24, sectors named but no per-sector counts; summary cut to the bound
- 25. F11 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: 'until now' is a relative time reference in reader-facing text; the BACS page says 'Bisher' with no date. Write 'about 40 a month before November' or 'as of 2026-12-16'. | applied: BACS: "about 40 a month before November", the every-case-succeeded statement dated 2026-11-24, sectors named but no per-sector counts; summary cut to the bound
- 66. F3 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives: The cited agus.red page says "Memory only: nothing touches disk, and a reboot or `drop_caches` restores `su`" and never mentions integrity checking (the word does not occur on the page). The sentence about disk-based integrity checks is ca… | applied: Dirty Wrap: integrity-check clause cited to The Hacker News, takeaway scoped to hosts with an affected kernel, distribution-status sentence added
- 67. F14 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives: (low confidence) "every Linux host" is a scope word the cited page does not use for hosts, and the entry's own body and cves[] say RHEL 7.9 is not affected; agus.red's table also lists SLES 12 SP5 (4.12.14) as "not affected". Say "on every… | applied: Dirty Wrap: integrity-check clause cited to The Hacker News, takeaway scoped to hosts with an affected kernel, distribution-status sentence added
- 68. F8 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives: The body carries no distribution fix status although The Hacker News supplies it and the sourcing note says it was added: "The Debian tracker shows the fix in the unstable branch and in a trixie security update, while its bookworm packages… | applied: Dirty Wrap: integrity-check clause cited to The Hacker News, takeaway scoped to hosts with an affected kernel, distribution-status sentence added

## Notes from the main agent

- Acronis update notice (UPD-2612-a721-d5bc): its page body carries no date line; the extract copy is a script shell and the jina copy (`6c6677ef580dacf2.jina.txt`) holds the text. The label date 2026-12-15 is the publication date in Acronis's advisory-database feed. Read the jina copy for the quotes and the Fixed build line.
- Limes changelog (plc2shell.com/.../changelog/): the page's own `article:modified_time` is 2026-12-16, so every inline label and the sources[] row for it now read 2026-12-16 (they read 2026-12-09 before this round).
- verify_in_this_iteration: Cisco Fixed Releases table (ASA 9.20.4.54, 9.22.3.50, 9.24.10.3; FTD hot fixes) against the SSL VPN advisory's Fixed Releases section, and that "heap-based" is attributed to CISA only. Barracuda and FortiWeb are now `critical` with an `immediate_action`: check the exploitation, first-report and no-default-mitigation facts behind the v4.95 bar. The CODESYS record is retyped `update` and `updated_at` moved to the record's `at`.
