# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-24T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-24T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-24T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-24T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-24T0355Z-intel --diff --out work/2026-12-24T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited.md (update, fields body, cves, evidence, headline, sources, sourcing_note, summary, tags, title, verification)
  - entries/2026-12-23/dicker-data-temporary-access-passes-delegated-admin.md (update, fields body, evidence, sources, summary)
- Run record: runs/2026-12-24/2026-12-24T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-24T0355Z-intel --pre-verify at 2026-12-24T05:07:35Z):
  - PASS quote-literal: 27 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 127 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 19 source date(s) match the publication date their page marks; 30 page(s) mark none; 4 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-24T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-24T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-24T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 19. F3 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: (low confidence) Quantum writes 'The investigation indicates that attackers exploited a vulnerability ... to create unauthorized administrator user accounts'; the summary drops 'indicates' (the body keeps it). Attribution to Quantum surviv… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 20. F11 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: After the second CVE was added, 'listed' does not say it means the KEV catalogue, and 'the CVE record' is now two records while the main analysis never names CVE-2026-156441 for the one it describes. Write 'CISA added two flaws to its Know… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 22. F3 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest: The issue says "Proxmox VE 9.2 directly (...), and Debian 13 (10 of 10), Ubuntu 26.04 (...) and AlmaLinux 10.2 with SELinux enforcing (10 of 12) together with a libvirt bug": the separate libvirt bug is needed for Debian 13 and Ubuntu 26.0… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 23. F3 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest: Proxmox says the bug "could be exploited ... resulting in code execution as root on the host" and Red Hat "This could lead to a denial of service or host code execution"; all three surfaces say a flat "lets". The headline also says "take o… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 24. F3 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest: Red Hat states the containment only for its own product ("On Red Hat Enterprise Linux, QEMU processes run under libvirt ... confined by SELinux to a per-guest sVirt domain"), and the reporter says he reached host root on AlmaLinux 10.2 "wi… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 28. F8 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest: The same Debian tracker table marks bookworm (and bookworm security), trixie (and trixie security) and forky/sid all "vulnerable", and the Ubuntu table shows "Needs evaluation" for every release including 26.04 LTS, the one the reporter de… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 29. F8 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest: The entry carries poc-public (tags and cves status) but the body never says what is public. The issue attaches a guest trigger program (vqreset.c, "Build the attached vqreset.c ... use it as /init") whose observer shows the kernel writing… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 32. F3 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest: (low confidence) The GitLab API record for the issue gives created_at 2026-11-25T00:27Z and updated_at 2026-12-22T09:27Z, confidential false; the text ("because this issue will become public") suggests it was confidential until about 22 De… | declined: kept: the issue page states no publication date and the low-confidence finding offers no dated page that does

## Notes from the main agent

- IBM's bulletin node/7301977 writes the CVE-2026-16995 base score as "9"; the entry's 9.0 is the same value, not a defect.
- The GitLab issue page for CVE-2026-137688 marks no publication date; finding 32 was declined for that reason.
