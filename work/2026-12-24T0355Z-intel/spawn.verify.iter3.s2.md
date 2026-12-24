# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-24T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-24T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-24T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-24T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command.md
  - entries/2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest.md
  - entries/2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-24T0355Z-intel --diff --out work/2026-12-24T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields actions, body, cves, entities, evidence, immediate_action, sources, summary, techniques)
  - entries/2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup.md (update, fields actions, body, cves, evidence, sources, sourcing_note, summary)
- Run record: runs/2026-12-24/2026-12-24T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-24T0355Z-intel --pre-verify at 2026-12-24T05:20:04Z):
  - PASS quote-literal: 27 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 94 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 128 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 19 source date(s) match the publication date their page marks; 31 page(s) mark none; 4 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-24T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-24T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-24T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command: The impact is stated as bare "arbitrary code execution". The cited movabletype.org mt-933 says the flaw "could allow the execution of arbitrary code". Write "CVE-2026-139968, a flaw in the Listing Framework (used by the admin panel and Dat… | applied: CVE-2026-139968 now "could allow arbitrary code execution"
- 3. F8 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command: PowerCMS Cloud is listed as affected with no word that it is already mitigated, although the cited JVN47533099 says "mt-wizard.cgi on PowerCMS Cloud has already been disabled through maintenance conducted by December 4, 2026". A Cloud cust… | applied: PowerCMS Cloud mt-wizard.cgi disabled by 4 December added to Exposure
- 4. F11 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command: mt-data-api.cgi is the normal Data API endpoint, so searching all requests to it returns legitimate traffic. Six Apart asks for suspicious requests (sixapart.jp 22-1100: "mt-data-api.cgi への不審なリクエストの有無", and the same wording for mt-wizard.c… | applied: action searches for suspicious requests
- 5. F11 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command: "Until then" now follows the PowerCMS sentence and reads as a PowerCMS interim step, although it means until the Movable Type upgrade. Move the PowerCMS clause to the end of the takeaway, or write "Until Movable Type is upgraded". | applied: PowerCMS clause moved after the interim steps, self-hosted
- 9. F3 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest: (low confidence) Red Hat scopes this to its own product: 'On Red Hat Enterprise Linux, QEMU processes run under libvirt as an unprivileged user, confined by SELinux to a per-guest sVirt domain'. The iteration-1 scope fix reached the takeaw… | applied: sVirt limit scoped to RHEL
- 22. F11 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup: The record summary states a heise recommendation the update section does not state (the section says only that every device able to run iOS 26 can run iOS 27), and heise words it softly: users "sollten diese Haltung womöglich überdenken" a… | applied: record summary now states only what the section does
- 28. F11 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs: Delta 41 is recorded as applied but the sourcing_note is unchanged: a use is still equated with a contributor. Write "the only use described is by a Forgejo contributor, against the Forgejo organisation on Codeberg". | applied: sourcing_note reworded
- 29. F11 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs: Introduced by the delta 38 fix: the past tense "leaked ... until the index is rebuilt" reads as closed history, while the release notes say a rebuild "is required for the change to be effective", so an upgraded instance on those indexers s… | applied: index-rebuild condition stated in the present

## Notes from the main agent

- IBM's bulletin node/7301977 writes the CVE-2026-16995 base score as "9"; the entry's 9.0 is the same value, not a defect.
- The GitLab issue page for CVE-2026-137688 marks no publication date; finding 32 was declined for that reason.
- YOOtheme (CVE-2026-154967) stays priority notable: no source shows YOOtheme Pro use in the constituency and no exploitation is reported. Its action keeps the web-root check because mySites.guru advises it. Both were decided in iteration 2; report them again only with a new source fact.
- The Quantum CatDV bulletin page prints no publication day, so it is cited as read on 2026-12-24.
