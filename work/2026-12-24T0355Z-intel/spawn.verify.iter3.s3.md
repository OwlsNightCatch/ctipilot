# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-24T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-24T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-24T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-24T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated.md
  - entries/2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-24T0355Z-intel --diff --out work/2026-12-24T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves, headline, sources, summary)
  - entries/2026-12-23/dicker-data-temporary-access-passes-delegated-admin.md (update, fields body, evidence, sources, summary)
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

- 10. F3 2026-12-23/dicker-data-temporary-access-passes-delegated-admin: (low confidence) The cited check guide never mentions the Owner role; it says 'Partner access to Azure is separate, so also check Access control IAM and Service providers in the Azure portal'. The Owner detail this fire added to the takeaw… | applied: Owner-role clause cites the 2026-12-23 post
- 12. F3 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: The cited Ubuntu CVE page (raw page; the extract drops the chip) marks both of those fixes as subscription-only: '20.04 LTS focal Fixed in 5.4.0-259.279 Ubuntu Pro Fix available with Ubuntu Pro' and the same for 18.04 4.15.0-275.287; 22.04… | applied: Ubuntu Pro added to 20.04 and 18.04 on every surface
- 13. F14 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: The same Ubuntu page lists the 20.04 hardware-enablement kernel as still unfixed: 'linux-hwe-5.15 | 20.04 LTS focal | Vulnerable' (HWE kernels install as linux-image-generic-hwe-NN.04, the naming the cached notices show for other releases)… | applied: 20.04 5.15 HWE kernel stated as still vulnerable
- 14. F9 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: Superseded by this fire's own section, summary and cves[] ('fixed CoreOS images for OpenShift 4.12, 4.14, 4.16, 4.17, 4.18, 4.22 and 5.0'); the record's affected_release rows for those are dated 2026-12-15 to 2026-12-18, only OpenShift 5 c… | applied: superseded CoreOS clause removed from the main analysis
- 15. F4 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated: The entry's sources[] and body also cite CISA's KEV feed (added by the iteration 1 fix for the Brotli sentence), so 'IBM is the only source' is false as written. Narrow to: 'IBM is the only source on the flaws in its own product; CISA's ca… | applied: sourcing_note narrowed to the product flaws
- 23. F3 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do: Introduced by the fix for finding 53. The cited Fluxpunkt page says nothing about a missing hotfix: its "STARFACE 9 und älter" row is about the Shield module ("Shield bietet diesen Schutz hier nicht. Anlage abschotten, auf STARFACE 11 aktu… | applied: release notes list hotfixes for 9, 10, 11; Fluxpunkt advice for older
- 24. F8 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do: The cited source puts evidence preservation before any cleanup and the entry drops it, so the reader removes modules or reinstalls first and loses the evidence. Fluxpunkt, step 3 of "Die richtige Reihenfolge": "Beweise sichern. Erstellen S… | applied: evidence preservation added to takeaway and action
- 25. F11 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do: The vendor also reports the data read-out: STARFACE's partner mail, reproduced on the cited BornCity page, says "konnten wir feststellen, dass SIP-Zugangsdaten ausgelesen wurden". Fix: keep Fluxpunkt for the attack path and persistence and… | applied: sourcing_note credits the partner notice for the SIP read-out

## Notes from the main agent

- IBM's bulletin node/7301977 writes the CVE-2026-16995 base score as "9"; the entry's 9.0 is the same value, not a defect.
- The GitLab issue page for CVE-2026-137688 marks no publication date; finding 32 was declined for that reason.
- YOOtheme (CVE-2026-154967) stays priority notable: no source shows YOOtheme Pro use in the constituency and no exploitation is reported. Its action keeps the web-root check because mySites.guru advises it. Both were decided in iteration 2; report them again only with a new source fact.
- The Quantum CatDV bulletin page prints no publication day, so it is cited as read on 2026-12-24.
