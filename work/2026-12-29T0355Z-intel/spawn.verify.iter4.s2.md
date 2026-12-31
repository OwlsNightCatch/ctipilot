# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-29T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-29T0355Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2026-12-29T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-29T0355Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-29/cacti-behind-nginx-with-php-fpm-unauthenticated.md
  - entries/2026-12-29/citrix-endpoint-management-cloud-breached-through-apache.md
  - entries/2026-12-29/cve-2026-160357-hitachi-content-platform.md
  - entries/2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code.md
  - entries/2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-29T0355Z-intel --diff --out work/2026-12-29T0355Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code.md (update, fields body, cves, sourcing_note, summary, title)
  - entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md (update, fields actions, body, cves, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, techniques, title)
- Threat model records this fire wrote (check only the scope's claims, each against the page or the entry file its `urls` name. An operator's own text is context, never a finding):
  - threat-model/events/EVT-2027-swiss-federal-elections.md
- Run record: runs/2026-12-29/2026-12-29T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-29T0355Z-intel --pre-verify at 2026-12-29T05:54:46Z):
  - PASS quote-literal: 30 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 2 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 108 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 6 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 112 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 30 page(s) mark none; 2 not in the cache
  - summary: 88 pass · 1 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-29T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-29T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 3. F18 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache: Ordinary web and proxy access logs record method, path and status, not request bodies, and a SOAP Fault is in the body (bulletin: 'Deserialisation of an inbound SOAP fault'), so as written the log check returns nothing on a default setup.… | applied: Citrix action and detection say the SOAP Fault check needs logs that keep request bodies. | now: "…patch, then check servers that were reachable before the fix: logs that keep request bodies (WAF or proxy body logging) for requests carrying a SOAP Fault, and shells or download tools started by the Java process."
- 6. F11 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The main-analysis sentence this fire added reports a 26 December event under a 21 December citation without naming the post's update (the section does). Start it 'An update to W3C's post says'. | applied: W3C main analysis names the later update to the post before the 26 December statement. | now: "A later update to the post says W3C discovered a secondary intrusion of smaller scope on 26 December and disabled more public services, publication tools among them, expecting to reopen them in early January ("
- 7. F11 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The change kind is 'exploited', but the delta reports no new exploitation of the flaw (the post does not tie the second intrusion to it) and asks nothing new of a team that already upgraded to 26.12.22. Make the record quiet (drop the chan… | declined: Kind stays "exploited": the change-record tool requires it when a CVE first appears with exploited status, and the change line states the discovery and the CVE id without claiming new exploitation.
- 8. F11 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache: Citrix reports one attacker ('an attacker gained unauthorized access ... and copied customer data'). Write 'An attacker exploited'. | applied: Citrix summary says "An attacker exploited", matching the notice. | now: "An attacker exploited CVE-2026-90436 to copy customer data from Citrix's Endpoint Management cloud; the flaw is also exploited against unmitigated self-hosted XenMobile Server. Cloud customers must rotate every configur…"
- 11. F8 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code: (low confidence) 'and later' can be read to cover 18.5 and 18.6, which lack some of these fixes. The cited WZ-IT page (https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/) says: 'On the intermediate versions… | applied: XWiki takeaway adds that 18.5 to 18.9 include all fixes from 18.7.0. | now: "Releases 17.10.11, 18.4.3 or 18.10.0 and later (on 18.5 to 18.9, from 18.7.0) fix all 13 advisories of 15 to 17 December, of which 16.10.18 covers 12, and as of 17 December current releases listed further embargoed fixe…"
- 13. F11 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: Two bulletin qualifiers are compressed away in actions[2]. The page says to restore 'a clean backup taken before any suspicious behavior was detected' (the previous action said 'from before the suspicious behaviour'), and names 'Unexpected… | applied: PaperCut actions[2] says unexpected .jar files and a backup from before the suspicious behaviour. | now: "…or changed scan actions, Site Servers or settings, unexpected .jar files in server/lib-ext/, a missing or edited server.log); if compromise is suspected, secure current backups, wipe and rebuild the Application Server,…"

## Notes from the main agent

- The W3C incident post (w3.org/blog/2026/security-incident-of-19-20-december-2026/) answers 403 to the container; it reads through WebFetch.
- The Citrix incident notice on community.citrix.com answers 403 from here; its full text is in the run's cached RSS feed (work/2026-12-29T0355Z-intel/quote-bodies/).
- A CVE-record page (cve.org) is not citable on an entry first published before ADR 0055; the gate refuses it.
