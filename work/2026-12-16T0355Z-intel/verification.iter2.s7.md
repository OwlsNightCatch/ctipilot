**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:21:08Z · ended_at=2026-12-16T05:26:58Z · duration_seconds=350

## Verification report: 2026-12-16T0355Z-intel (iter2.s7, role post-fix)

### Deltas

- 49 (actions[1] AD-query check): confirmed fixed, actions[1] now names local accounts, crontab entries and recurring beacons, all on the Sophos page
- 50 (movement into Active Directory tied to the appliances): confirmed fixed, takeaway and section now say Sophos saw no telemetry showing whether the implant or the tunnel enabled the movement
- 51 (cron baseline claim): confirmed fixed, the clause is now the three cron mechanisms Sophos describes
- 52 ('they' actors): fixed except a residual hardening, 'could not tie directly' versus Sophos 'difficult to establish' (low confidence finding on 5c81347f2b)
- 53 (KEV listing cited to Cisco advisory): fixed for CVE-2026-20079 (dateAdded 2026-09-09); the new CVE-2026-20316 clause carries the wrong label date, KEV dateAdded 2026-07-29 (finding on 9a8f6c129e)
- 54 (Cisco static-cred label): confirmed fixed, page prints First Published 2026 July 29, label and sources[] date read 2026-07-29
- 55 (uncited KEV addition): confirmed fixed, cited inline to the KEV feed, 2026-09-09 matches CVE-2026-20079
- 63-66 (discoverer label): confirmed fixed, summary, body, publisher and sourcing note no longer name a discoverer; the repo page has no credit or CVE id
- 68 (fix claim rests on repo plus relay): confirmed addressed, sourcing note states it; vendor firmware directory lists v4.4.6.4 dated 2026-11-24
- 69 (Exposure line ranges): confirmed fixed, per-model ranges match the repository

### F3 Citation does not support the claim

#1 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 9a8f6c129e · "The separate static low-privilege credential flaw CVE-2026-20316 on the same web interface is also KEV-listed ([CISA, 2026-09-09](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json))"
  the KEV feed (and fetch_source cisa-kev) gives CVE-2026-20316 dateAdded 2026-07-29; 2026-09-09 is the date CVE-2026-20079 was added. The label on the CVE-2026-20316 clause should read 2026-07-29 (or the clause should drop the date label).
  class: date

#2 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 5c81347f2b · "Sophos says other threat actors, whom it could not tie directly to the Cyclops Blink activity, fetched an open-source tunnelling tool with wget onto one FMC"
  (low confidence) Sophos writes 'a direct link to the Cyclops Blink activity was difficult to establish based on available logs', a hedge about the logs, not an inability to tie; 'could not tie directly' hardens it. Consider 'for which a direct link to the Cyclops Blink activity was difficult to establish from the available logs'.
  class: modality

#3 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · "Cisco has revised that check three times since, v2.1 and v2.2 the same day and v2.3 on 2026-08-03 ... ([Cisco PSIRT, 2026-08-03](.../cisco-sa-onprem-fmc-authbypass-5JPp45V2)); summary: 'most recently on 2026-08-03'"
  (pre-existing) the authbypass advisory prints 'First Published: 2026 March 4' and its revision table dates v2.3 'Updated CLI command. Indicators of Compromise' 2026-AUG-05 and v2.4 'Updated information about customer action with hot fixes. Indicators of Compromise and Fixed Software' 2026-AUG-05; no revision is dated 2026-08-03. The label and the 2.3 date match no row of the current table, and the check was revised a fourth time on 2026-08-05. Text this fire did not touch, so advisory only; the earlier text may rest on an earlier state of the page.
  class: revision

### F11 Editorial / less-is-more flags

#4 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · claim 9ecc49bff6 · "the repository page marks no publication date (sourcing_note) versus sources[].date '2026-11-30' and every body label '[yikesoftware, 2026-11-30]'"
  the note says the page marks no date while the entry labels it 2026-11-30 throughout. The repository's commit history (github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow/commits/main) lists 'Initial public release: DrayTek DrayOS DNS CNAME stack-based buffer overflow PoC' under 'Commits on Nov 30, 2026', so the label is supportable, but the note should say the label is the date of the initial public release commit.

#5 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · claim c2435b54a0 · "It rates the preconditions "Very low" and the defence "High (firmware upgrade only)""
  the repository's field is 'Defense Difficulty: High (firmware upgrade only)'; dropping 'difficulty' lets a reader take 'defence High' as a strong defence. Write 'the defence difficulty "High (firmware upgrade only)"'.

#6 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 44d7385943 · "made a downloaded file executable and began beaconing to the same remote address."
  'the same remote address' has no antecedent in the sentence; Sophos ties it to the address the file was downloaded from. Say 'to the address it was downloaded from'.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 5)

Coverage: no missed angle found
Claims: 35 in scope, 35 with a verdict row (F3 2, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "9a8f6c129e"
  url_or_quote: "The separate static low-privilege credential flaw CVE-2026-20316 on the same web interface is also KEV-listed ([CISA, 2026-09-09](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json))"
  summary: "the KEV feed (and fetch_source cisa-kev) gives CVE-2026-20316 dateAdded 2026-07-29; 2026-09-09 is the date CVE-2026-20079 was added. The label on the CVE-2026-20316 clause should read 2026-07-29 (or the clause should drop the date label)."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "5c81347f2b"
  url_or_quote: "Sophos says other threat actors, whom it could not tie directly to the Cyclops Blink activity, fetched an open-source tunnelling tool with wget onto one FMC"
  summary: "(low confidence) Sophos writes 'a direct link to the Cyclops Blink activity was difficult to establish based on available logs', a hedge about the logs, not an inability to tie; 'could not tie directly' hardens it. Consider 'for which a direct link to the Cyclops Blink activity was difficult to establish from the available logs'."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  url_or_quote: "Cisco has revised that check three times since, v2.1 and v2.2 the same day and v2.3 on 2026-08-03 ... ([Cisco PSIRT, 2026-08-03](.../cisco-sa-onprem-fmc-authbypass-5JPp45V2)); summary: 'most recently on 2026-08-03'"
  summary: "(pre-existing) the authbypass advisory prints 'First Published: 2026 March 4' and its revision table dates v2.3 'Updated CLI command. Indicators of Compromise' 2026-AUG-05 and v2.4 'Updated information about customer action with hot fixes. Indicators of Compromise and Fixed Software' 2026-AUG-05; no revision is dated 2026-08-03. The label and the 2.3 date match no row of the current table, and the check was revised a fourth time on 2026-08-05. Text this fire did not touch, so advisory only; the earlier text may rest on an earlier state of the page."
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912
  claim_id: "9ecc49bff6"
  url_or_quote: "the repository page marks no publication date (sourcing_note) versus sources[].date '2026-11-30' and every body label '[yikesoftware, 2026-11-30]'"
  summary: "the note says the page marks no date while the entry labels it 2026-11-30 throughout. The repository's commit history (github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow/commits/main) lists 'Initial public release: DrayTek DrayOS DNS CNAME stack-based buffer overflow PoC' under 'Commits on Nov 30, 2026', so the label is supportable, but the note should say the label is the date of the initial public release commit."
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912
  claim_id: "c2435b54a0"
  url_or_quote: "It rates the preconditions \"Very low\" and the defence \"High (firmware upgrade only)\""
  summary: "the repository's field is 'Defense Difficulty: High (firmware upgrade only)'; dropping 'difficulty' lets a reader take 'defence High' as a strong defence. Write 'the defence difficulty \"High (firmware upgrade only)\"'."
- code: F11
  category: editorial-advisory
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: "44d7385943"
  url_or_quote: "made a downloaded file executable and began beaconing to the same remote address."
  summary: "'the same remote address' has no antecedent in the sentence; Sophos ties it to the address the file was downloaded from. Say 'to the address it was downloaded from'."
```

## Retro

The KEV feed row cites one URL for two CVEs with different dateAdded values, and the scope passage for CVE-2026-20316 cut off before dateAdded; a per-CVE dateAdded in the passage would save a read
Revision-bound questions on Cisco advisories need the revision table; the passage matcher surfaced it only on the rating row
