# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-24T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-24T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-24T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-24T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-24T0355Z-intel --diff --out work/2026-12-24T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields actions, evidence, sources, summary, body)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves, headline, sources, summary)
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

- 5. F3 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: Basel-Stadt only geo-blocks: its release (bs.ch, 2026-12-22) says "Geoblocking-Massnahme ... Aus der Schweiz sind die Online-Dienste erreichbar" and RTS says Basel-Stadt and Jura "ont restreint l'accès à des services en ligne depuis l'étra… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 9. F11 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: Hard to parse: the 200 are online procedures (RTS: "les plus de 200 démarches"), but the sentence attaches them to web pages, applications and procedures. Write "of its more than 200 online procedures, it keeps those that must be available… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 11. F3 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: Only the generic linux package (and many flavours) is fixed. The cited Ubuntu page lists 22.04 linux-aws, linux-lowlatency, linux-kvm, linux-gke, linux-azure-fde (Vulnerable) and linux-intel-iotg (work in progress), and 24.04 linux-azure-n… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 12. F9 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: The section says 20.04 and 18.04 LTS are fixed (page: 5.4.0-259.279 and 4.15.0-275.287), but the action, the takeaway and cves[].fixed stop at 22.04, so a 20.04 or 18.04 operator reads that no kernel exists. Add the two versions to cves[].… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 13. F8 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: The cited Red Hat record (already in this fire's cache) now lists fixed CoreOS images for OpenShift 4.12 (RHSA-2026:113734, 12-17), 4.14 (113726), 4.16 (115935), 4.17 (116565), 4.18 (115812, 12-18), 4.22 (113670) and 5.0 (113675, 12-15); o… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 14. F3 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated: IBM says the flaw 'could allow a remote unauthenticated attacker to execute arbitrary systems commands' and the bypass rows likewise say 'could allow'. Title, headline and summary state command execution and bypasses flat. Write 'a flaw th… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 15. F3 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated: The page says CVE-2026-13261 'in certain configurations may provide weaker than expected cryptographic validation' and CVE-2026-16995 'could allow a remote attacker to execute arbitrary code'. The entry drops the configuration condition an… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 16. F5 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated: Neither cited bulletin describes the product as a reverse proxy or access-management front end, says where it sits, or says which interface or component CVE-2026-125351 is in (only CVE-2026-11924 and 11935/12006 name the management interfa… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 17. F8 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated: The first cited bulletin also fixes CVE-2026-111497 (Google Brotli decoder, 9.8), which CISA's KEV catalogue lists as exploited since 2026-10-27. The bulletin does not say so or whether the product path is reachable, and the entry never me… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 18. F16 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated: (low confidence) The entry itself tells the reader to decide ahead of the regular cycle on an unauthenticated 9.8 command execution flaw in an access-management product with no workaround, which is the high bar (plausible exposure plus a d… | declined: kept notable: no exploitation, proof of concept or workaround information, doubt resolves to notable, and acting beyond the regular cycle is the bar every vulnerability entry meets
- 21. F11 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated: 'one' reads as 'a login' (the nearest noun) instead of 'the regular cycle'. Write 'should not wait for the regular cycle' or cut the clause. | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim

## Notes from the main agent

- IBM's bulletin node/7301977 writes the CVE-2026-16995 base score as "9"; the entry's 9.0 is the same value, not a defect.
- The GitLab issue page for CVE-2026-137688 marks no publication date; finding 32 was declined for that reason.
