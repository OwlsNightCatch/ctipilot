# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-25T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-25T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-25T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-25T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december.md
  - entries/2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-25T0355Z-intel --diff --out work/2026-12-25T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves)
  - entries/2026-12-23/vaudoise-personal-data-taken-through-a-connected-application.md (improvement internal, fields evidence, sources, sourcing_note)
  - entries/2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command.md (update, fields actions, body, cves, evidence, headline, summary, title)
- Run record: runs/2026-12-25/2026-12-25T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-25T0355Z-intel --pre-verify at 2026-12-25T05:01:29Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 5 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 60 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 36 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 18 page(s) mark none; 4 not in the cache
  - summary: 71 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-25T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-25T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F4 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: Stale and now false: this fire's section and cves[].fixed say the 20.04 HWE 5.15 kernel is fixed, and https://ubuntu.com/security/CVE-2026-99362 lists "linux-hwe-5.15 | 20.04 LTS focal | Fixed in 5.15.0-217.227~20.04.1 (Fix available with… | applied: NFS2ROOT Defender takeaway updated to the Ubuntu fixed kernels
- 4. F3 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: The cited page sets a further condition for 16.04: "Fixed in 4.4.0-300.334 (Fix available with Ubuntu Pro via Legacy Support add-on)". Ubuntu Pro alone does not deliver it, so a 16.04 operator with plain Pro would expect a kernel that is n… | applied: 16.04 fix needs the Legacy Support add-on: section, cves fixed, action and record summary
- 5. F3 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: Reads as the whole list, but the page also marks 20.04 linux-aws-5.15 and linux-gcp-5.15 (the 5.15 cloud kernels) "Vulnerable", as well as 20.04 linux-intel-iotg-5.15, 22.04 linux-intel-iotg and linux-raspi, and more. Beside "a fixed 5.15… | applied: NFS2ROOT kernel list stated as "among others", linux-aws-5.15 and linux-gcp-5.15 on 20.04
- 6. F3 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions: (low confidence) The page's customer letter is hedged: all data stored in dbmilch "könnten" (could) be affected, and whether any individual data left cannot be determined. Beside "passwords are not affected" the line reads as if the listed… | applied: dbmilch: "could be affected"
- 8. F3 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command: (low confidence) "Since 24 December" reads as if attacks on CVE-2026-139968 began that day. The source dates only its note: "《2026年12月24日 15:00 追記》 CVE-2026-139968 についても攻撃を観測しています" (note added 24 December: attacks on it are being observed… | applied: Movable Type: "as Six Apart added on 24 December"
- 15. F11 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: No payload is hidden in the packages: the body says 'Only the payload's hash is embedded', and the payload is a file a local user places. The title reads as if every install runs a payload. Write 'backdoor in Debian and Ubuntu packages let… | applied: anacron title: lets a planted file run as root
- 16. F11 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: This status is about to change (tracker: 'Migration status for anacron (2.3-53 to 2.3-53.1): Will attempt migration due to a hint'). Write 'listed testing at 2.3-53 as of 25 December', as the summary does. | applied: "listed testing at 2.3-53", past tense (a date there trips the citation-token gate)

## Notes from the main agent

- TSM press release (dbmilch) resets direct fetches from this container: its text is at work/2026-12-25T0355Z-intel/tsm-press-release.txt (read via WebFetch plus pdftotext).
- https://api.adoptium.net/v3/info/available_releases serves Adoptium's offline notice with HTTP 403: read the body with curl.
- Findings 47 and 56 were declined: the gate's shared-product dedup check requires the references[] entry. Do not re-raise unless the older entry is wrong for that purpose.
