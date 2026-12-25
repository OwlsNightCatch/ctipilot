# Brief verify.iter4: cold-reader verification, iteration 4, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-25T0355Z-intel
- Iteration: 4, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-25T0355Z-intel/scope.iter4.yaml. Write verification.iter4.claims.yaml, verification.iter4.findings.yaml and verification.iter4.notes.yaml under work/2026-12-25T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-25T0355Z-intel iter4` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned.md
  - entries/2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december.md
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md
- Run record: runs/2026-12-25/2026-12-25T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 3.
- Gate result (check_run.py 2026-12-25T0355Z-intel --pre-verify at 2026-12-25T05:09:17Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 5 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 63 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 36 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 18 page(s) mark none; 4 not in the cache
  - summary: 71 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-25T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-25T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F8 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: The entry never says since when the backdoor shipped, so a responder cannot bound which past images and hosts were exposed. The cited oss-security post is titled 'backdoor in upstream anacron since Dec 2025' (https://seclists.org/oss-sec/2… | applied: anacron Exposure: 2.3-46 reached unstable 18 December 2025 and testing 22 December 2025, cited to the tracker
- 2. F9 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: (low confidence) The cited Red Hat record (https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json), read fresh, also has a package_state row: 'Red Hat OpenShift Container Platform 5', package 'openshift/ose-rhel-coreos-1… | applied: NFS2ROOT: fix is for the RHEL 9 based 5.0 CoreOS image; OpenShift 5's RHEL 10 based image still listed affected (summary, cves, this fire's section; Red Hat JSON re-read)
- 3. F11 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned: Minor inventory gap. The cited EUVD record (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-163443) also lists 'Apple HomePod <27.3.1', 'Apple HomeView Software <27.3.1' and 'Apple Safari <27.3.1', which the Exposure line leaves out (… | applied: Apple Exposure: HomePod and HomeView software and Safari 27.3.1 added from the EUVD record

## Notes from the main agent

- TSM press release (dbmilch) resets direct fetches from this container: its text is at work/2026-12-25T0355Z-intel/tsm-press-release.txt (read via WebFetch plus pdftotext).
- https://api.adoptium.net/v3/info/available_releases serves Adoptium's offline notice with HTTP 403: read the body with curl.
- Findings 47 and 56 were declined: the gate's shared-product dedup check requires the references[] entry. Do not re-raise unless the older entry is wrong for that purpose.
