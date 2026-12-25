# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-25T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-25T0355Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-25T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-25T0355Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed.md
  - entries/2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-25T0355Z-intel --diff --out work/2026-12-25T0355Z-intel/verify.iter2.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields actions, body, sources, summary)
- Run record: runs/2026-12-25/2026-12-25T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 1, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - Single-source items: `2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing`, `2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina` and the Swiss and German incident entries rest on the affected party's own account; each says so in its sourcing note. SEPPmail's…
  - - Two cited pages answer this container with errors by design or transport: the Adoptium API notice is served with HTTP 403, and the TSM press-release PDF resets direct fetches (read through WebFetch).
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

- 10. F4 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed: False. https://github.com/adoptium/infrastructure/issues/4634 was opened by vignesh2731, signing "Vignesh SafeDep Threat Intel" (authorAssociation NONE), an outside researcher and not the project; the only member comment is gdams "Looking… | applied: issue relabelled as SafeDep's, sourcing note rewritten, Adoptium API notice added
- 11. F3 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed: StepSecurity's pause is for apt only: "apt users of packages.adoptium.net: pause new installs and upgrades from this repository" and recovery step 1 "Pause installs and upgrades from the Adoptium apt repository". For rpm it says "dnf/yum u… | applied: "pause apt installs" on headline, summary, action and takeaway
- 12. F3 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed: The page bounds it: "No new package was seen in the indexes we checked as of 16:15 UTC." The summary drops the bound. Fix: "No new package was in the indexes StepSecurity checked at 16:15 UTC" (SafeDep also reports no change at about 18:20… | applied: summary bounds the no-new-package statement to StepSecurity's checked indexes
- 13. F3 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed: StepSecurity's table says "No direct route found" for the Official Image. The hedge was dropped, turning an absence of finding into a fact. Fix: "no direct route was found to the official eclipse-temurin image". | applied: "no direct route was found"
- 14. F8 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed: The most decision-relevant fact of the cited page is missing: the leaked login was used. StepSecurity's timeline has "13:13 to 13:52 | (Artifactory user adoptium-bot) | packages.adoptium.net | Probe files uploaded to the deb, rpm and apk r… | applied: probe uploads stated
- 15. F8 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed: Adoptium took its API offline, which breaks builds now. https://api.adoptium.net/v3/info/available_releases returns HTTP 403: "API temporarily offline ... as a precaution while we investigate a security incident. If you use the API in CI o… | applied: API offline stated with the api.adoptium.net notice as source
- 16. F8 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed: A second independent analysis was available and the run saw it (research telemetry lists it as claimed, then it was not used): SafeDep, "Eclipse Temurin JDK Metadata Signing Key and Infrastructure Secrets Leaked", https://safedep.io/blog/a… | applied: SafeDep analysis added; verification multi-source, credibility 1
- 20. F3 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: The cited watson page says only "Die am 23. Dezember ergriffene Massnahme gilt noch bis und mit 29. Dezember"; it has no "evening" (raw page checked). The evening wording is on the canton's page https://www.zh.ch/de/planen-bauen/baubewilli… | applied: "evening" dropped
- 21. F3 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: This fire's rewrite lost two things. "BACS reported its first AI-agent-supported attacks" reads as attacks on BACS; it received reports of attacks on Swiss companies and critical-infrastructure operators (the body's first sentence). And "a… | applied: summary restores "received reports" and the Keystone-SDA attribution
- 22. F8 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: The cited watson page also lists Appenzell Ausserrhoden: "Auch im Kanton Appenzell Ausserrhoden sind seit Dienstag Online-Dienste eingeschränkt" (its social-insurance services reachable only from CH, LI, DE, AT and IT until 4 January 2027)… | applied: Appenzell Ausserrhoden added to summary, section and record summary
- 27. F4 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner: The only cited page (Swissinfo) nowhere says RailAway is an SBB subsidiary (neither the extract nor the raw page has "Tochter"). It is true: the Keystone-ATS wire says "RailAway SA est une filiale des CFF" (https://www.bluewin.ch/fr/infos/… | applied: blue News Keystone-ATS wire added, states the SBB affiliation
- 28. F8 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner: The stolen data set is under-reported. The same-day Keystone-ATS wire lists "des noms, des prénoms, des adresses postales, des adresses électroniques ainsi que des dates de naissance", varying by profile, with payment data, passwords and p… | applied: names and e-mail addresses added to headline, summary, body, takeaway and registry summary
- 48. F4 2026-12-25/cleverreach-data-theft-dkim-keys-and-api-tokens: The only cited page never says data was stolen, copied or exfiltrated. It says the intruders briefly gained access ('kurzfristig Zugriff ... verschafft'), that this access affected personal data, and informs 'vorsorglich über etwaige Zugri… | applied: retitled "CleverReach breach", slug and registry name changed
- 61. F11 2026-12-25/cleverreach-data-theft-dkim-keys-and-api-tokens: 'says processing data' does not tell the reader what to look for in the notification e-mail. The notice's label is 'Auftragsverarbeitungs-Daten' (data processed on the customer's behalf): name it with that gloss. | applied: notice label "Auftragsverarbeitungs-Daten" named

## Notes from the main agent

- TSM press release (dbmilch) resets direct fetches from this container: its text is at work/2026-12-25T0355Z-intel/tsm-press-release.txt (read via WebFetch plus pdftotext).
- https://api.adoptium.net/v3/info/available_releases serves Adoptium's offline notice with HTTP 403: read the body with curl.
- Findings 47 and 56 were declined: the gate's shared-product dedup check requires the references[] entry. Do not re-raise unless the older entry is wrong for that purpose.
