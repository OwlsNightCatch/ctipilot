# Brief verify.iter7.s3: cold-reader verification, iteration 7, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 7, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter7.s3.yaml. Write verification.iter7.s3.claims.yaml, verification.iter7.s3.findings.yaml and verification.iter7.s3.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter7.s3` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter7.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries.md (update, fields body, headline, sources, summary, techniques, title, sourcing_note)
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (update, fields body, cves, sources, summary, sourcing_note, actions)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves, headline, summary)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, evidence, sources, sourcing_note, summary, techniques)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T06:33:53Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 80 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 18 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter6*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter6.txt (check each fix first).

## Deltas

Iteration 6 findings on this brief's entries, numbered as in remediation.iter6.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: The affected string ends '(bulletin XRX26-016 of 2026-11-06)', so the closing parenthetical attributes the whole list, including the clause added this fire 'AltaLink 82xx and 81xx on 122.xxx builds up to 122.xxx.036.21800' and the VersaLin… | applied: Xerox CVE-2026-109618 affected string: closing parenthetical now says the 122.xxx build boundaries come from bulletin XRX26-022 of 2026-12-10, XRX26-016 of 2026-11-06 for the rest (neither XRX26-016 revision contains 122.)
- 2. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: Same defect as the CVE-2026-109618 record: The affected string ends '(bulletin XRX26-016 of 2026-11-06)', so the closing parenthetical attributes the whole list, including the clause added this fire 'AltaLink 82xx and 81xx on 122.xxx build… | applied: Xerox CVE-2026-109619 affected string: same fix
- 3. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: (low confidence) The 2026-11-13 PDF (https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf) prints 'Updated: November 1… | applied: Xerox record summary: "Xerox's revision of XRX26-016 dated 2026-11-13" instead of "Revision 7" (the PDF prints no revision number)
- 4. F8 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: This fire's update is XRX26-022 (2026-12-10), which says 'This SPAR release (122.xxx.056.31800, R26 - 08) is for customers who want to stay on their current 122.xxx.xxx.xxx firmware release and do not wish to upgrade to the New General Rel… | applied: Xerox Defender takeaway, actions[0] and summary: SPAR 122.xxx.056.31800 for AltaLink and VersaLink devices that stay on the 122.xxx firmware (XRX26-022 passage re-read); record fields gain actions
- 7. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) coverage_lookup shows CVE-2026-105519 has its own entry (2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw) while this entry has references: []; a references[] link to that distinct finding would let the reade… | declined: NemesIIS references[]: advisory, low confidence; the body already names CVE-2026-105519 as a separate flaw and the new IIS entry carries the references[] link to the NemesIIS entry

## Notes from the main agent

- Iteration 6 fixes under review: Xerox affected strings now credit the 122.xxx boundaries to XRX26-022 (2026-12-10) and the rest to XRX26-016 (2026-11-06); Xerox takeaway, actions[0] and summary name SPAR 122.xxx.056.31800; the Xerox record summary says "Xerox's revision of XRX26-016 dated 2026-11-13" (the PDF prints no revision number).
- The PAN-OS record for this fire is now `type: update` (non-internal) with an `## Update` section and `updated_at` set to the record time, because the PSIRT clarification and the KEV listing postdate the entry; the run record counts it as one of eleven update records, with two internal KEV-tag records.
- IIS: the title says to complete any restart the package requires; hotpatch builds were added from the Microsoft Support KB pages for KB5143587 and KB5143588 (build notation as printed there, "OS Build 26100.33922"; the 10187 builds for Windows 11), and the Exposure line now says those rows are the hotpatch package.
- Danfoss: BACS wording narrowed in the sourcing_note, the section and the record summary to what BACS report sections 2.3 and 3.2 say (approach described as unsophisticated in most cases; newly found authentication-bypass flaws a second possible route).
- Nestle sourcing_note wording ("are known through").
- Declined: NemesIIS references[] link (advisory, the body names the separate CVE); DGFiP priority (fourth time, advisory, low confidence).
