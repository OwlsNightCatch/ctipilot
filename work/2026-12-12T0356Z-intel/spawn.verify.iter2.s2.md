# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md
  - entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md
  - entries/2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields summary, evidence, body)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:02:08Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 15 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 78 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 60 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 23 source date(s) match the publication date their page marks; 14 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter1*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F3 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: Aikido's page (dated 2026-12-09, last updated 2026-12-10) predates HashiCorp's 2026-12-11 'small subset' update and says only 'HashiCorp hasn't said how the attacker got into HCP Terraform or whether customer data such as secrets and state… | applied: the "no count" clause now rests on HashiCorp's bulletin, the Aikido clause keeps its own wording as of its 2026-12-10 update.
- 6. F3 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports: (low confidence) Inside IT writes 'Wie Bedag in einem kurzen Communiqué mitteilt ... Das Bundesamt für Cybersicherheit sei über den Angriff informiert worden.': the statement is Bedag's communique as relayed, not something Bedag told Insid… | applied: attributed to Bedag's communique as Inside IT relays it.
- 7. F3 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports: (low confidence) watson.ch writes, after the Bedag-to-Keystone-SDA ransom statement, 'Die kriminelle Aktion richtete sich ausschliesslich gegen den Bereich der Berner Kantonsverwaltung. Andere Auftraggeber waren nicht betroffen.' with no a… | applied: attributed to the Keystone-SDA report, takeaway reworded to "the reported scope".
- 13. F8 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports: The cited watson.ch page carries the Kantonspolizei Bern statement: 'Nach derzeitigen Erkenntnissen seien die Polizei und deren Anwendungen aber nicht direkt betroffen. Insbesondere gebe es keine Einschränkungen bei der Notrufentgegennahme… | applied: Kantonspolizei Bern statement added to Exposure with the watson.ch cite.
- 16. F6 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center: the probing claim that drives the title and headline rests on a news relay (Daily Security Review) of Shadowserver, while the Canadian Centre for Cyber Security's own advisory page, already cached this fire, states it: 'Update 1 (December… | applied: Canadian Cyber Centre advisory added as a source for the probing clause with its wider "prior to" range and Atlassian's introduced builds stated.
- 17. F8 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center: the entry never names the vulnerable component although two cited pages do: the CCB says 'The issue is associated with a request filter registered by Jira’s bundled Issue Collector plugin for legacy jQuery resource URLs under the download… | applied: Issue Collector plugin filter, legacy jQuery resource URLs under the download path and the double decode added to Exposure, Detection and the body.
- 18. F4 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center: (low confidence) 2026-12-09 is the CCB warning's date, a later article than the primary: the Atlassian ticket JSWSERVER-27106 was created 2026-11-12 (page 'Created: 12/Nov/2026'), the Canadian Cyber Centre advisory is dated 2026-11-17 with… | applied: event_date set to 2026-12-07, the earliest cited probing report.
- 20. F18 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center: (low confidence) the upgrade half is concrete and sourced, but the access-log half restates the body's Detection line ('Web access logs of the Jira front end for requests to static resource paths that carry encoded traversal sequences'); k… | applied: action reduced to the upgrade, the log check stays in Detection.
- 36. F13 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith: (low confidence) Microsoft's page lists SHA-256 indicators and Defender signatures for FrostyMorph samples and says only that FrostyMorph derives its key from the GUID metadata stream; no cited page says the obfuscation defeats hash or fil… | applied: causal clause dropped.
- 43. F11 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith: Microsoft's system component also does 'Host reconnaissance: Collects and serializes information about the compromised system' and 'Command execution: Launches processes'; T1082 (and a process-execution id) are described but unmapped. | applied: T1082 added to techniques (the body already describes the host reconnaissance).

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`.
- The NetScaler entry now carries the Console bulletin CTX697402 (read fresh this fire: Critical, initial publication 2026-12-10, CVE-2026-141122 and CVE-2026-141123, NetScaler Console 14.1-74.36). Check the new cves[] rows, the added sources[] row, the summary, action and Exposure clauses against that page and CTX697390.
- Finding 22 (Magnolia source date) and 27 (Magnolia priority) were declined with a rebuttal, see Deltas.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday.
