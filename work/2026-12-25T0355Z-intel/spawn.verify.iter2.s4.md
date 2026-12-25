# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-25T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-25T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2026-12-25T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-25T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw.md
  - entries/2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-25T0355Z-intel --diff --out work/2026-12-25T0355Z-intel/verify.iter2.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md (update, fields body, cves, sources, sourcing_note, summary)
- Run record: runs/2026-12-25/2026-12-25T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-25T0355Z-intel --pre-verify at 2026-12-25T04:52:28Z):
  - PASS quote-literal: 19 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions: https://www.tsmsolutions.ch/wp-content/uploads/2026/12/TSM_Pressemitteilung_Cyberangriff_23122026_DE.pdf), so the verifier checks these by hand
  - PASS citation-cve: 4 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 58 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 34 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 18 page(s) mark none; 4 not in the cache
  - summary: 73 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-25T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-25T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 49. F4 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: None of the six cited pages says Debian testing is affected (the Debian news item covers the unstable upload only; Apiiro names 'Raspbian testing'). The fact is true: https://tracker.debian.org/pkg/anacron (read in this pass) lists 'testin… | applied: Debian tracker page added for testing
- 50. F3 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: Apiiro (oss-sec 1324) says 'The Ubuntu 26.10 desktop manifest and the 27.04 daily desktop manifest both list anacron 2.3-50ubuntu1, so it is installed by default there': the summary drops 'desktop' and widens it to every 26.10 install. Als… | applied: "desktop" restored, "No use has been reported" removed
- 51. F3 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: The cited post (1324) does not contain '2.3-46' or the range (grep of extract and raw page: 0 hits); it names only 2.3-53 and 2.3-50ubuntu1. The range is on https://seclists.org/oss-sec/2026/q4/1312 ('affecting versions 2.3-46 through 2.3-… | applied: range cited to post 1312, desktop default to 1324
- 52. F3 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: The cited post says anacron 'appends mail headers, a Message-ID line with the base64 hash, and the payload text' and that 'If the payload prints anything, the output overwrites the start of the file, so hashing the first 4096 bytes can fai… | applied: appended content and overwrite behaviour stated
- 53. F8 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: The same cited EUVD/CNA text gives the mitigating factor that decides how urgent this is, and the entry drops it everywhere: 'the content that matches the specific hash may realistically only be known by the backdoor's author'. A reader no… | applied: CNA mitigating factor added
- 54. F8 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: The entry never says whether Debian stable is affected, the first question of anyone running Debian servers. https://tracker.debian.org/pkg/anacron (read in this pass) lists 'o-o-stable: 2.3-30 oldstable: 2.3-36 stable: 2.3-43 testing: 2.3… | applied: Debian release versions stated
- 55. F11 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: This is a content statement the body already carries, not provenance. Replace with two sentences on the sourcing: Google's disclosure on oss-security, Debian Security's revert, Apiiro's binary test and Chainguard's Ubuntu status. | applied: sourcing note rewritten as provenance
- 56. F11 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: The referenced entry is a Linux NFS server kernel heap overflow; it shares only the Debian and Ubuntu product entities with this backdoor and nothing cited relates them. Remove the reference. | declined: same as 47: shared Debian and Ubuntu entities must be declared in references[]
- 57. F11 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: 'a file of its' is unclear and the check is not executable as written: name anacron's temporary-file pattern (/tmp/anacron-*, on posts 1312 and 1324; a naming pattern of the program, not an indicator). The body also says the backdoor 'keep… | applied: /tmp/anacron-* named (the program's own temp pattern), T1564 added
- 58. F8 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: The update reports attempts against CVE-2026-155121 in NuPoint Unified Messaging, but the Detection and Exposure lines still name only AWV/conferencing and the Client Service, so a responder following them does not look at the component no… | applied: NuPoint added to Detection and Exposure
- 59. F11 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: The record summary states more than its section (advice the section does not give) and less (it omits the unverified public PoC that the same record added to cves[] as poc-public). Make it match the section. | applied: record summary matches the section
- 60. F11 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: The citation is dated six days before the observations it carries: name the page state in the prose ('Previdian's page, updated 25 December, ...'). The sourcing_note could also say that the attempts on CVE-2026-155121 rest on Previdian's s… | applied: page's 24 December update named; sourcing note states sensor-only basis

## Notes from the main agent

- TSM press release (dbmilch) resets direct fetches from this container: its text is at work/2026-12-25T0355Z-intel/tsm-press-release.txt (read via WebFetch plus pdftotext).
- https://api.adoptium.net/v3/info/available_releases serves Adoptium's offline notice with HTTP 403: read the body with curl.
- Findings 47 and 56 were declined: the gate's shared-product dedup check requires the references[] entry. Do not re-raise unless the older entry is wrong for that purpose.
