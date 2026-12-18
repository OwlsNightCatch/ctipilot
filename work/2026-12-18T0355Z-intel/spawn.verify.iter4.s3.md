# Brief verify.iter4.s3: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter4.s3.yaml. Write verification.iter4.s3.claims.yaml, verification.iter4.s3.findings.yaml and verification.iter4.s3.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter4.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username.md
  - entries/2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter4.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md (update internal, fields cves, evidence, sources, sourcing_note, tags, verification)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:32:56Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 24 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 131 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 100 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 13 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 7. F4 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: SIG's own notice https://ww2.sig-ge.ch/vol-donnees (fetched this iteration) says 'Le 16 décembre, SIG a été victime d'un vol de données concernant plusieurs milliers de clients particuliers' and 'Les entreprises ne sont pas touchées'. It i… | applied: SIG: rewritten around SIG's own notice (several thousand private customers, data classes as the notice lists them), notice set as primary source, relays corroborating.
- 8. F4 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: Registry summary of the incident record: 'SIG ... publishes no ... customer count' is contradicted by SIG's own notice https://ww2.sig-ge.ch/vol-donnees ('concernant plusieurs milliers de clients particuliers'). Align with the entry fix: n… | applied: SIG: sourcing_note and body counts aligned to the notice; relay count claims removed.
- 9. F4 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: (low confidence) SIG's own page is readable now: https://ww2.sig-ge.ch/vol-donnees (title 'Vol de données clients', no printed date; it is also the target of the banner on https://www.sig-ge.ch/). I cannot know what was reachable when the… | applied: SIG: the notice prints no date, so its source date is the day it was read (2026-12-18); the relays' 2026-12-17 statement is named in prose.
- 10. F6 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: The first-hand source is a wire relay while the victim's own statement is readable: https://ww2.sig-ge.ch/vol-donnees (fetched in this iteration; the page prints no date, so name the day it was read, 2026-12-18). Add it as the primary and… | applied: SIG registry note for the incident record reworded to the notice's data classes and the takeaway says SIG gives no vector.
- 11. F11 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username: (low confidence) 'administrative changes' presupposes that the elevated access is administrative, while the body says 'No cited source states what the elevated access covers' and the iteration-2 fix removed the same presupposition (console… | applied: PingAM Detection and actions: "review the changes made, accounts created and tokens issued" on both surfaces (body, actions, immediate_action).
- 12. F14 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username: (low confidence) The cited KEV row limits the flaw to 'default, unhardened self-hosted deployments when self-service registration is exposed in the top-level realm', and the entry's own Exposure line says 'in one of the listed ranges'. 'an… | applied: PingAM Exposure: "any self-hosted PingAM in a listed range".

## Notes from the main agent

- SIG Geneva: SIG's own notice (ww2.sig-ge.ch/vol-donnees) prints no date; its source date is the day it was read (2026-12-18). The Keystone-ATS relay via bluewin and 20 Minutes carry SIG's 2026-12-17 statement.
- Barracuda and Drupal (internal records): the KEV source is CISA's 2026-12-17 alert page "CISA Adds Three Known Exploited Vulnerabilities to Catalog", which lists the Barracuda, Drupal and PingAM CVE lines. PingAM and FileMaker keep the KEV feed JSON as source because their quotes come from its shortDescription row.
- Mitel: the revised advisory page no longer names the hardening script for MiCollab v10.2 SP1 FP2 and v9.8 SP3 FP2; the section says so neutrally.
- Zimbra: the CVE record (updated 2026-12-10) lists 10.1.16 to 10.1.21 as affected; Rapid7 confirmed CVE-2026-93645 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23.
- Redis, HashiCorp, FortiWeb: living pages; dates in prose are update dates, source dates stay the first publication dates.
