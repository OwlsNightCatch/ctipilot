# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-02T2049Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-02T2049Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.md, verification.iter3.s1.findings.yaml and verification.iter3.s1.claims.yaml under work/2026-12-02T2049Z-intel/.
- Updated entries (read each whole, check this fire's section and every field its record names, and that the record summary states what the section states; `python3 tools/entry_record.py review <id> --run-id 2026-12-02T2049Z-intel` shows the changes):
  - entries/2026-08-06/veeam-service-provider-console-veeam-one-ten-cves.md (update, fields body, evidence, sources, sourcing_note, summary, title, headline, cves, actions)
- Run record: runs/2026-12-02/2026-12-02T2049Z-intel.md
- Gate result (check_run.py 2026-12-02T2049Z-intel --pre-verify at 2026-12-02T21:36:08Z):
  - PASS quote-literal: 3 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 3 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 25 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 31 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 4 source date(s) match the publication date their page marks
  - summary: 63 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-02T2049Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-02T2049Z-intel/verification.iter2*.findings.yaml and work/2026-12-02T2049Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F14 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: Five flaws need no credentials, not two: kb4892 describes CVE-2026-58075 as 'allowing an unauthenticated attacker to read arbitrary files from the host' (vector PR:N), kb4893 describes CVE-2026-58067 ('an unauthenticated attacker to exhaus… | applied: takeaway now says the unauthenticated flaws decide the risk, above all CVE-2026-64633 and CVE-2026-58073, instead of 'the two flaws that need no credentials'
- 2. F14 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: kb4893 puts AC:H on CVE-2026-58073 only, and the same four vectors carry other limiters: CVE-2026-58072 is AT:P/PR:L and CVE-2026-58071 is AT:P. Bishop Fox, which the entry cites elsewhere, has a Preconditions section ('A vulnerable versio… | applied: 'the one meaningful brake on the four' dropped, the sentence says only that the vendor's vector records high attack complexity for CVE-2026-58073
- 3. F8 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: The entry carries no `**Exposure:**` or `**Detection:**` line, although Bishop Fox now clearly supports both: exposure (agent channel TCP/9999 usually internal, Cloud Connect gateway TCP/6180 internet-facing by design, the three preconditi… | applied: Exposure and Detection lines added to the Veeam entry from Bishop Fox (ports, preconditions, log sequence, 9.3.0 write guards, certificate persistence), the generic telemetry sentence cut, the section keeps only the delta; paragraphs trimm…
- 4. F16 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: (low confidence) Repeat of an iteration 1 finding the main agent declined with a reason; advisory only. The entry now reports a national authority's in-the-wild exploitation claim for two flaws that Bishop Fox chains into unauthenticated R… | declined: priority stays notable: the exploitation claim is one authority's statement with no first-hand source, and doubt on a below-critical item resolves to notable (the ground 'no Swiss deployment evidenced' was dropped from the reasoning, the p…
- 5. F11 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: (low confidence) The record moves headline, summary and evidence to 'CCCS says exploited in the wild' but the two CVE records keep status [patch-available], so a reader filtering on status sees no exploitation. CCCS's own wording is 'are b… | declined: the two CVE records keep status patch-available deliberately because the CCCS claim is single-source and unsourced, the sourcing_note now says so
- 6. F9 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: (low confidence) CERT-FR's Documentation list reads 'Bulletin de securite Veeam kb4892 du 29 juillet 2026' while kb4892 prints 'Published: 2026-08-04' (Last Modified 2026-08-25). The entry follows Veeam's own page and does not note CERT-FR… | applied: sourcing_note names CERT-FR's 29 July 2026 date for the Veeam ONE bulletin against Veeam's page date
- 7. F5 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: (low confidence) None of the six cited pages (kb4892, kb4893, CERT-FR, NCSC-NL, CCCS, Bishop Fox) states that Veeam is the CVE Numbering Authority for these ids, and the cve.org partner page did not render in this pass. Pre-existing wordin… | applied: 'the CNA' dropped from the sourcing_note
- 8. F11 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: Three small wording items. (1) 'now list' is a relative-time word; 'as of 2026-08-25 (kb4892's last modification)' is absolute. (2) Update section: 'It puts the agent channel on TCP/9999' has no clear antecedent after 'Bishop Fox shows tha… | applied: 'list ... as of 2026-08-25' replaces 'now list', the antecedent sentence moved into the Exposure line, 'the entry follows Veeam' reworded

## Notes from the main agent

- Veeam entry: iteration 2 asked for Exposure and Detection lines, so the Veeam entry now carries both, taken from Bishop Fox (ports and preconditions, the log sequence on an unpatched console, the 9.3.0 write guards, certificate persistence), and its update section keeps only the delta (the CCCS statement, the chain and no-backport finding, the eleventh Veeam ONE CVE). The main analysis was trimmed to stay under 550 words. The takeaway no longer says only two flaws need no credentials. The two exploited-per-CCCS CVE records keep status patch-available deliberately and the sourcing_note says so.
- Bishop Fox's TCP/9999 and TCP/6180 exposure, the three preconditions (a TCP path, a logged-in agent, a known agent GUID), the unpatched-build log sequence and the 9.3.0 write-guard lines are on the page under Preconditions, Detecting It Safely and The File Write on Patched Servers.
- Date labels as in iteration 2 (Cisco 2026-11-18 First Published with the 1.6 revision in prose, Arista 2026-11-19, CCCS 2026-08-04, Bishop Fox 2026-08-26). The Veeam KB4892 raw page with the fixed-build lists is at work/2026-12-02T2049Z-intel/quote-bodies/49416437e68daa38.html.txt.
- Arctic Wolf: the update section now names the five frameworks Arctic Wolf observed and states that intervals were frequently measured in seconds against a 27-second median in one intrusion.
