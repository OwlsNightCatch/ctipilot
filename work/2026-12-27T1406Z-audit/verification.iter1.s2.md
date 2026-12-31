**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-27T16:08:39Z · ended_at=2026-12-27T16:23:37Z · duration_seconds=898

## Verification report: 2026-12-27T1406Z-audit (iter1.s2, role first)

### F3 Citation does not support the claim

#3 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 71f157c74e · "and on macOS and Linux only sends machine details. JFrog says the campaign seems over since 24 December"
  JFrog: "Builds before 11:57 UTC on 21 Dec do nothing on macOS and ordinary Linux" (only later builds report machine details), and the payload "continues on Windows, or on Linux if it can find a mounted Windows C: drive", where the stealer runs, as the entry's own Exposure line says. The end is also dated as observation only: "as of" 24 Dec it "seems ... over for now". Fix: "on macOS and Linux without a mounted Windows drive, newer builds send only machine details and older ones do nothing"; "seemed over as of 24 December".
  class: scope

#8 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · claim 0ce8a5a89e · "YOOtheme Pro flaw exploited since 24 December: web shells on Joomla sites survive the update to 5.0.60"
  mySites.guru dates what it has seen, not the start of exploitation: "We added detection for these files from 24 December, so some of the hacks it found may be older." Fix: "exploited: web shells found on Joomla sites since 24 December" (the summary already words it this way).
  class: date

#9 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · claim 9a0d2b587e · "Exploited since 24 December, and the update leaves planted web shells in place."
  The change line dates the start of exploitation to 24 December; the page says it added detection from 24 December and "some of the hacks it found may be older". Fix: "Web shells found since 24 December (exploitation may be older), and the update leaves them in place."
  class: date

#10 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · claim 0d72d6fd06 · "treat a site that ran an affected version after 23 December as possibly compromised until its files are checked"
  No cited page gives this lower bound, and the cited post warns "some of the hacks it found may be older" than 24 December. A team that updated on 23 December would skip the check. Fix: "treat a site that ran an affected version as possibly compromised until its files are checked".
  class: date

#11 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · claim 13f3b4997e · "Of the 5.0.x sites it flagged and that are still marked hacked, 43.5% already run 5.0.60 [...] (mySites.guru, 2026-12-23)"
  The figure, the kit and its cleanup order come from the page's "Update, 26 December 2026" (dateModified 2026-12-26), but the section cites them only as 2026-12-23, a date before the compromises it reports. Fix: keep the label and say "in a 26 December update" in the prose.
  class: revision

#17 · 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions · claim 282446bb23 · "Initial access differed [...] and workflow-engine authentication bypass"
  Kestra's initial access is an assessment: "Microsoft assesses with high confidence that initial access likely occurred through exploitation of CVE-2026-49869". The correction added the hedge for LiteLLM and RAGFlow but left this clause flat. Fix: "likely a workflow-engine authentication bypass".
  class: modality

### F4 Unsupported / hallucinated facts

#1 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim cfb1564e00 · "One of its skills drops a Windows backdoor instead of the stealer"
  JFrog gives the backdoor to all 17 skills of the repository, not one: the lure was added "to all 17 SKILL.md files" with helper files "in every skill folder. The 17 helper files are identical", the new executable sits in that helper, and "If a skill from OrbitWalrusWeb8/agent-skills-kit ran on Windows, the machine has the backdoor". Fix: "Its 17 skills drop a Windows backdoor instead of the stealer".
  class: count

#2 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 02fe64e271 · "4,628 carry a Windows infostealer loader, and one a backdoor"
  The headline says one skill carries a backdoor. JFrog says a whole repository of 17 skills does (identical helper files in every skill folder; any skill from it that ran on Windows leaves the backdoor). Fix: "and 17 more a backdoor", or drop the backdoor clause.
  class: count

#14 · 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · claim f635668ceb · "actions[1]: on the products Siemens lists with no fix or no planned fix (..., SINEC INS, SITOP Manager, SICAM PAS CC and SICAM SCC) disable Brotli compression and decompression"
  Siemens gives no Brotli mitigation for SINEC INS or SITOP Manager: their SSA-242944 rows read only "Currently no fix is available", and the CSAF mitigation product lists (11 products plus PCS neo) omit both. Fix: apply the Brotli step only where Siemens gives it (SICAM PAS CC/SCC among the four) and say Siemens offers no mitigation for SINEC INS and SITOP Manager.
  class: actions

#15 · 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · claim 3914146fc4 · "Disable Brotli compression and decompression at the application or proxy layer on them as well, where it is not required."
  The sentence extends the mitigation to all four named products; SSA-045512 gives it for SICAM PAS CC and SCC, but SSA-242944 gives SINEC INS and SITOP Manager none ("Currently no fix is available"). Fix: limit the sentence to the SICAM products and state that Siemens offers no mitigation for the other two.
  class: fix

### F7 Drop

#23 · 2026-12-27/cve-2026-156884-pexip-infinity-improper-input-validation · "Pexip Infinity improper input validation (CVSS 9.8), priority notable"
  (low confidence) No exploitation or proof of concept is reported and code execution is only "potentially" and unprivileged, so the vulnerability bar (exploited, imminent, or pre-auth RCE on an exposed edge with public PoC) is not clearly met; no mitigation and exposed nodes argue to keep it.

### F8 Needs more research

#4 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · "long-lived WebSocket connections on an unusual port"
  The Detection line leans on "unusual" with no baseline; the cited page names it: "plain, unencrypted WebSocket on TCP port 406 (408 is also in its settings)". Fix: replace "on an unusual port" with "on TCP port 406 or 408", or cut "unusual".

#5 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · "updates[] record 2026-12-27T15:08:43Z (type update, no change line)"
  The section and Detection line now tell a team that already hunted the stealer to also check for a backdoor (Defender exclusions, WebSocket traffic) on machines that ran skills from that repository, yet the 5-day-old entry carries no change line. Fix: add one saying so.

#12 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · "change the database, administrator and hosting passwords"
  The cited step 7 reads "Change the database password, the Joomla secret, and the administrator, FTP and hosting passwords" (rx09_pwn.php prints configuration.php, so the secret leaks); steps 6 and 8 add checking cron jobs and unknown administrator accounts (one shell can hide an admin), and the page says to keep copies of files and access logs before deleting. A team following the section would keep a stolen Joomla secret. Fix: add "and the Joomla secret and FTP password; check cron jobs and administrator accounts".

#21 · 2026-12-27/cve-2026-156884-pexip-infinity-improper-input-validation · "The denial-of-service flaw affects everything before 42.2, so 41.3 leaves it open"
  The December table has a fourth flaw, CVE-2026-145753 (CVSS 8.3, a user can run code in other participants' browsers via the legacy Webapp2 chat), affected "All before 42.1", fixed 42.1. So 41.3 leaves it open too, which the advice "Choose 41.3 only if you must stay on version 41" and "these are the three that 42.2 fixes" hide. Page mitigation: disable chat or move to Webapp3. Fix: say 41.3 leaves both the denial of service and this Webapp2 chat flaw open (disable chat).

#22 · 2026-12-27/cve-2026-156884-pexip-infinity-improper-input-validation · "check for processes and outbound connections that conferencing does not need"
  (low confidence) The line names no baseline a reader could test against; it either needs a sign from a cited page or should be cut back to the abort check.

### F11 Editorial / less-is-more flags

#7 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · "takes orders over WebSocket"
  The section now describes WebSocket command and control, and techniques[] carries no id for it (T1071.001 Web Protocols).

#13 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · "updates[0].summary: mySites.guru reports that Joomla sites that ran an affected version have been compromised since 24 December 2026."
  The record summary omits the second half of the section (update does not remove the files, kit cleanup order), and repeats the unbounded "since 24 December" wording of the section's first sentence.

#18 · 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions · "updates record summary: Microsoft does not confirm that the LiteLLM vulnerability chain was used."
  The summary omits the section's second point (the first RAGFlow activity is only "possible SSRF-style reconnaissance").

#19 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · "The substitute teachers affected by the mailbox shutdown were waiting for their assigned school, not for school days."
  Narrates a wording slip that changes nothing a reader does; cut it from the section or make it an internal record.

### F14 Quantifier without source

#16 · 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · claim b911782d9d · "Four Siemens products belong on the list of those without a fix and were missing from the action"
  At least three more no-fix products are still missing from actions[1]: SSA-242944 lists SCALANCE LPE9413, LPE9433 and the SINEMA Remote Connect Edge Client with "Currently no fix is available", and the entry's own body names them. Fix: add them to the action and drop the count "Four" (section and record summary).
  class: count

#20 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim 976d9248bb · "teacher unions warn some classes may open in September with no assigned teacher"
  (pre-existing) The cited page quotes one union only, the departmental co-secretary of the SNES-FSU in Mayenne; "unions" is unsupported.
  class: count

#25 · 2026-12-27/geneva-university-hospitals-hug-storage-failure-takes · claim 4baf11c20c · "A shared service hosted at one partner, like Plexus Santé here, fails for every partner."
  (low confidence) RTS says Plexus Santé was "affected" and that CHUV care was not; "fails for every partner" is an unsupported absolute. "can affect every partner" matches the page.
  class: scope

### F17 Classification missing or inconsistent

#6 · 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills · claim 964da535b4 · "classification: {reliability: B, credibility: 2}, verification: multi-source"
  (pre-existing) The entry is multi-source (SafeDep "identified 10 of the campaign's repositories independently") but rates credibility 2, the code for an item not independently confirmed; 1 would match.

#24 · 2026-12-27/geneva-university-hospitals-hug-storage-failure-takes · claim 016396f3f8 · "classification: {reliability: A, credibility: 2}"
  (low confidence) The source is HUG's own statement about its own failure; the scheme grades a victim's own statement B (stated for intrusions, this is an outage).

### Verdict

NEEDS_FIXES (truth: 11, editorial: 4, advisory: 10)

Coverage: no missed angle found (whole-run coverage checks belong to shard s1)
Claims: 107 in scope, 107 with a verdict row (F14 3, F17 2, F3 6, F4 4, ok 92)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: count
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: cfb1564e00
  url_or_quote: One of its skills drops a Windows backdoor instead of the stealer
  summary: 'JFrog gives the backdoor to all 17 skills of the repository, not one: the lure was added "to all 17 SKILL.md files" with helper files "in every skill folder. The 17 helper files are identical", the new executable sits in that helper, and "If a skill from OrbitWalrusWeb8/agent-skills-kit ran on Windows, the machine has the backdoor". Fix: "Its 17 skills drop a Windows backdoor instead of the stealer".'
- code: F4
  category: hallucinated-fact
  class: count
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: 02fe64e271
  url_or_quote: 4,628 carry a Windows infostealer loader, and one a backdoor
  summary: 'The headline says one skill carries a backdoor. JFrog says a whole repository of 17 skills does (identical helper files in every skill folder; any skill from it that ran on Windows leaves the backdoor). Fix: "and 17 more a backdoor", or drop the backdoor clause.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: 71f157c74e
  url_or_quote: and on macOS and Linux only sends machine details. JFrog says the campaign seems over since 24 December
  summary: 'JFrog: "Builds before 11:57 UTC on 21 Dec do nothing on macOS and ordinary Linux" (only later builds report machine details), and the payload "continues on Windows, or on Linux if it can find a mounted Windows C: drive", where the stealer runs, as the entry''s own Exposure line says. The end is also dated as observation only: "as of" 24 Dec it "seems ... over for now". Fix: "on macOS and Linux without a mounted Windows drive, newer builds send only machine details and older ones do nothing"; "seemed over as of 24 December".'
- code: F8
  category: needs-more-research
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  url_or_quote: long-lived WebSocket connections on an unusual port
  summary: 'The Detection line leans on "unusual" with no baseline; the cited page names it: "plain, unencrypted WebSocket on TCP port 406 (408 is also in its settings)". Fix: replace "on an unusual port" with "on TCP port 406 or 408", or cut "unusual".'
- code: F8
  category: needs-more-research
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  url_or_quote: updates[] record 2026-12-27T15:08:43Z (type update, no change line)
  summary: 'The section and Detection line now tell a team that already hunted the stealer to also check for a backdoor (Defender exclusions, WebSocket traffic) on machines that ran skills from that repository, yet the 5-day-old entry carries no change line. Fix: add one saying so.'
- code: F17
  category: classification
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  claim_id: 964da535b4
  url_or_quote: 'classification: {reliability: B, credibility: 2}, verification: multi-source'
  summary: (pre-existing) The entry is multi-source (SafeDep "identified 10 of the campaign's repositories independently") but rates credibility 2, the code for an item not independently confirmed; 1 would match.
- code: F11
  category: editorial-advisory
  entry: 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills
  url_or_quote: takes orders over WebSocket
  summary: The section now describes WebSocket command and control, and techniques[] carries no id for it (T1071.001 Web Protocols).
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  claim_id: 0ce8a5a89e
  url_or_quote: 'YOOtheme Pro flaw exploited since 24 December: web shells on Joomla sites survive the update to 5.0.60'
  summary: 'mySites.guru dates what it has seen, not the start of exploitation: "We added detection for these files from 24 December, so some of the hacks it found may be older." Fix: "exploited: web shells found on Joomla sites since 24 December" (the summary already words it this way).'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  claim_id: 9a0d2b587e
  url_or_quote: Exploited since 24 December, and the update leaves planted web shells in place.
  summary: 'The change line dates the start of exploitation to 24 December; the page says it added detection from 24 December and "some of the hacks it found may be older". Fix: "Web shells found since 24 December (exploitation may be older), and the update leaves them in place."'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  claim_id: 0d72d6fd06
  url_or_quote: treat a site that ran an affected version after 23 December as possibly compromised until its files are checked
  summary: 'No cited page gives this lower bound, and the cited post warns "some of the hacks it found may be older" than 24 December. A team that updated on 23 December would skip the check. Fix: "treat a site that ran an affected version as possibly compromised until its files are checked".'
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  claim_id: 13f3b4997e
  url_or_quote: Of the 5.0.x sites it flagged and that are still marked hacked, 43.5% already run 5.0.60 [...] (mySites.guru, 2026-12-23)
  summary: 'The figure, the kit and its cleanup order come from the page''s "Update, 26 December 2026" (dateModified 2026-12-26), but the section cites them only as 2026-12-23, a date before the compromises it reports. Fix: keep the label and say "in a 26 December update" in the prose.'
- code: F8
  category: needs-more-research
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  url_or_quote: change the database, administrator and hosting passwords
  summary: 'The cited step 7 reads "Change the database password, the Joomla secret, and the administrator, FTP and hosting passwords" (rx09_pwn.php prints configuration.php, so the secret leaks); steps 6 and 8 add checking cron jobs and unknown administrator accounts (one shell can hide an admin), and the page says to keep copies of files and access logs before deleting. A team following the section would keep a stolen Joomla secret. Fix: add "and the Joomla secret and FTP password; check cron jobs and administrator accounts".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  url_or_quote: 'updates[0].summary: mySites.guru reports that Joomla sites that ran an affected version have been compromised since 24 December 2026.'
  summary: The record summary omits the second half of the section (update does not remove the files, kit cleanup order), and repeats the unbounded "since 24 December" wording of the section's first sentence.
- code: F4
  category: hallucinated-fact
  class: actions
  entry: 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo
  claim_id: f635668ceb
  url_or_quote: 'actions[1]: on the products Siemens lists with no fix or no planned fix (..., SINEC INS, SITOP Manager, SICAM PAS CC and SICAM SCC) disable Brotli compression and decompression'
  summary: 'Siemens gives no Brotli mitigation for SINEC INS or SITOP Manager: their SSA-242944 rows read only "Currently no fix is available", and the CSAF mitigation product lists (11 products plus PCS neo) omit both. Fix: apply the Brotli step only where Siemens gives it (SICAM PAS CC/SCC among the four) and say Siemens offers no mitigation for SINEC INS and SITOP Manager.'
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo
  claim_id: 3914146fc4
  url_or_quote: Disable Brotli compression and decompression at the application or proxy layer on them as well, where it is not required.
  summary: 'The sentence extends the mitigation to all four named products; SSA-045512 gives it for SICAM PAS CC and SCC, but SSA-242944 gives SINEC INS and SITOP Manager none ("Currently no fix is available"). Fix: limit the sentence to the SICAM products and state that Siemens offers no mitigation for the other two.'
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo
  claim_id: b911782d9d
  url_or_quote: Four Siemens products belong on the list of those without a fix and were missing from the action
  summary: 'At least three more no-fix products are still missing from actions[1]: SSA-242944 lists SCALANCE LPE9413, LPE9433 and the SINEMA Remote Connect Edge Client with "Currently no fix is available", and the entry''s own body names them. Fix: add them to the action and drop the count "Four" (section and record summary).'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions
  claim_id: 282446bb23
  url_or_quote: Initial access differed [...] and workflow-engine authentication bypass
  summary: 'Kestra''s initial access is an assessment: "Microsoft assesses with high confidence that initial access likely occurred through exploitation of CVE-2026-49869". The correction added the hedge for LiteLLM and RAGFlow but left this clause flat. Fix: "likely a workflow-engine authentication bypass".'
- code: F11
  category: editorial-advisory
  entry: 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions
  url_or_quote: 'updates record summary: Microsoft does not confirm that the LiteLLM vulnerability chain was used.'
  summary: The summary omits the section's second point (the first RAGFlow activity is only "possible SSRF-style reconnaissance").
- code: F11
  category: editorial-advisory
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  url_or_quote: The substitute teachers affected by the mailbox shutdown were waiting for their assigned school, not for school days.
  summary: Narrates a wording slip that changes nothing a reader does; cut it from the section or make it an internal record.
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: 976d9248bb
  url_or_quote: teacher unions warn some classes may open in September with no assigned teacher
  summary: (pre-existing) The cited page quotes one union only, the departmental co-secretary of the SNES-FSU in Mayenne; "unions" is unsupported.
- code: F8
  category: needs-more-research
  entry: 2026-12-27/cve-2026-156884-pexip-infinity-improper-input-validation
  url_or_quote: The denial-of-service flaw affects everything before 42.2, so 41.3 leaves it open
  summary: 'The December table has a fourth flaw, CVE-2026-145753 (CVSS 8.3, a user can run code in other participants'' browsers via the legacy Webapp2 chat), affected "All before 42.1", fixed 42.1. So 41.3 leaves it open too, which the advice "Choose 41.3 only if you must stay on version 41" and "these are the three that 42.2 fixes" hide. Page mitigation: disable chat or move to Webapp3. Fix: say 41.3 leaves both the denial of service and this Webapp2 chat flaw open (disable chat).'
- code: F8
  category: needs-more-research
  entry: 2026-12-27/cve-2026-156884-pexip-infinity-improper-input-validation
  url_or_quote: check for processes and outbound connections that conferencing does not need
  summary: (low confidence) The line names no baseline a reader could test against; it either needs a sign from a cited page or should be cut back to the abort check.
- code: F7
  category: drop
  entry: 2026-12-27/cve-2026-156884-pexip-infinity-improper-input-validation
  url_or_quote: Pexip Infinity improper input validation (CVSS 9.8), priority notable
  summary: (low confidence) No exploitation or proof of concept is reported and code execution is only "potentially" and unprivileged, so the vulnerability bar (exploited, imminent, or pre-auth RCE on an exposed edge with public PoC) is not clearly met; no mitigation and exposed nodes argue to keep it.
- code: F17
  category: classification
  entry: 2026-12-27/geneva-university-hospitals-hug-storage-failure-takes
  claim_id: 016396f3f8
  url_or_quote: 'classification: {reliability: A, credibility: 2}'
  summary: (low confidence) The source is HUG's own statement about its own failure; the scheme grades a victim's own statement B (stated for intrusions, this is an outage).
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-27/geneva-university-hospitals-hug-storage-failure-takes
  claim_id: 4baf11c20c
  url_or_quote: A shared service hosted at one partner, like Plexus Santé here, fails for every partner.
  summary: (low confidence) RTS says Plexus Santé was "affected" and that CHUV care was not; "fails for every partner" is an unsupported absolute. "can affect every partner" matches the page.
```

## Retro

Siemens multi-product tables needed a CSAF parse to settle which products carry a mitigation; printing the per-product mitigation map in the cached extract would save it.
The mySites.guru extract dropped the FAQ answer openings (the raw JSON-LD has them), and status.n-able.com refused direct reads with the jina pool dry, leaving only WebFetch.
Cache status.n-able.com and similar walled release notes at compose time so verifiers read the same text the composer read.
