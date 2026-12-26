# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/adminer-unauthenticated-remote-code-execution-through.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter2.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync.md (update, fields cves, evidence, headline, sources, sourcing_note, summary, tags, title, body)
  - entries/2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december.md (update, fields body, cves, headline, sources, summary)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T05:07:29Z):
  - PASS quote-literal: 17 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 19 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 64 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 71 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 22 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 11. F8 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: The rewrite removed the only date for the start of exposure, so no line of the entry now says the backdoor has been shipping since December 2025, which sets how far back a responder looks on testing and unstable hosts and images (tracker.d… | applied: 18 December 2025 restored in Exposure; takeaway scoped to affected hosts and images
- 12. F8 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: The update carries no change line although the section tells a team that already worked the entry to do something new: before this run the 26.10 backport was only in preparation, now 26.10 hosts can be patched and a version-range check sti… | declined: change line not allowed: entry is notable and its diff requires no kind (entry_record change_problems refuses kind fix); the section and record summary carry the news
- 13. F11 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: The record summary is narrower than its section, which also reports 2.3-53.1 in Debian testing and Kali rolling and the version-range trap; 'Fixed builds ... for Ubuntu 26.10' also reads as a leftover plural. Name testing and Kali in the s… | applied: record summary names testing and Kali rolling
- 54. F12 2026-12-26/adminer-unauthenticated-remote-code-execution-through: The flaw has one source, the maintainer's advisory. The Hacker News restates it ('according to the security advisory', 'the advisory says', 'The advisory reports the attack shown on...'); its own check covers only the Docker image tags. Se… | applied: single-source with sourcing_note
- 55. F8 2026-12-26/adminer-unauthenticated-remote-code-execution-through: Who is exposed is unclear: a team using Adminer only for MySQL will read these as not applying. The Hacker News says 'An organization that uses Adminer only for MySQL can still have the PostgreSQL driver installed. Whether the driver is pr… | applied: driver installed is enough; headline, title and summary reworded
- 56. F8 2026-12-26/adminer-unauthenticated-remote-code-execution-through: The compromise check misses the persistence the sources name. Advisory: 'In the Docker image that user owns the web root, so the attacker can change Adminer itself and collect the database logins of everyone who uses it'. The Hacker News:… | applied: known-good comparison and login rotation added
- 57. F8 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync: The log check cannot be run: every WordPress site logs requests to admin-ajax.php and the sentence gives no sign to look for. It also never says to check the folder, so 'also' and 'either' have nothing to refer to. SecurityWeek says 'check… | applied: folder check sentence rewritten
- 58. F9 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync: SecurityWeek, added by this update, gives 'CVE-2026-32475 (CVSS score of 9.8)'; the entry says 9.0 and does not mention the difference. 9.0 is right (CNA Patchstack record), so keep the score and, if wanted, add one sentence to sourcing_no… | applied: sourcing_note records the 9.8 versus 9.0 difference
- 61. F11 2026-12-26/adminer-unauthenticated-remote-code-execution-through: Unclear wording that can read as 'search first, patch later'. Say 'also search logs from before the update'. | applied: wording changed
- 62. F11 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync: The record summary states less than its section: it omits the newest fact, Censys's operator sending the exploit to 90 sites in December with 13 forms accepting it. Add that clause to the summary. | applied: record summary names the Censys December figures

## Notes from the main agent

None.
