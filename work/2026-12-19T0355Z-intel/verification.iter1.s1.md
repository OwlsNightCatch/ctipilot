**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-19T05:05:50Z · ended_at=2026-12-19T05:14:08Z · duration_seconds=498

## Verification report: 2026-12-19T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2026-11-26/1password-employee-github-account-backend-compromise · claim c831c5a4b6 · "1Password rolled that service back 24 minutes after it went live and says vault contents and the keys that protect them were not affected ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident))"
  The cited 2026-11-25 post (read whole) has no rollback and no 24-minute figure; it says only that 1Password disabled the account, revoked the token and rotated credentials, and that vaults were not affected. The 24 minutes is on the root-cause report ("We rolled back the service 24 minutes after the malicious version went live") and the technical analysis (Stage eight). Cite the root-cause report for the rollback clause and keep the 2026-11-25 post for the vault statement.
  class: fix

#2 · 2026-11-26/1password-employee-github-account-backend-compromise · claim d33d76d043 · "The stolen user records carry a last successful authentication time only for activity before early 2023, since 1Password no longer tracks it there ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026))"
  The root-cause report lists the data classes (names, email addresses, identifiers, timestamps such as account creation) and says nothing of authentication times or 2023. The fact is on the technical analysis page: "Prior to early 2023, it also included when you last successfully authenticated. We no longer track auth activity here." Re-cite that clause to https://1password.com/blog/security-incident-technical-analysis-nov-2026 (the confirmation-code clause stays on the root-cause report).
  class: scope

#3 · 2026-11-26/1password-employee-github-account-backend-compromise · claim ee1a330a0d · "the tokens complete an invitation or recovery only together with an SSO sign-in or an emailed code, which 1Password lengthened from six numeric digits to ten alphanumeric characters ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026))"
  The root-cause report says only "Anyone using this link must also provide the confirmation code we send to your email address" and has no SSO sign-in alternative. "Only when combined with an SSO sign-in or a six digit code" is on the 2026-11-25 post (https://1password.com/blog/update-on-nov-2026-security-incident). Add that citation for the SSO half or drop it.
  class: scope

#4 · 2026-11-26/1password-employee-github-account-backend-compromise · claim 168faf8aa5 · "came from the `users` and `file_references` tables of the U.S. environment ... ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026))"
  The root-cause report says "a subset of rows from two database tables" and lists a "File references" data row; it names no `users` table. The table names are on the technical analysis ("the main `users` table and a `file_references` table") and SecurityWeek. Cite the technical analysis for the table names.
  class: scope

#5 · 2026-11-26/1password-employee-github-account-backend-compromise · claim d9fa7d57af · "and has engaged CrowdStrike to validate the investigation, which is ongoing ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026))"
  The cited technical analysis says "We also engaged CrowdStrike for a full independent investigation and advise on our containment efforts" and carries neither "validate" nor "ongoing" (no occurrence of "ongoing" on the page). "engaged CrowdStrike to validate our investigation, containment, and remediation. While their work is ongoing" is on the root-cause report. Re-cite that half to https://1password.com/blog/security-incident-root-cause-remediation-nov-2026.
  class: fix

### F4 Unsupported / hallucinated facts

#8 · 2026-11-26/1password-employee-github-account-backend-compromise · claim 380c744814 · "event_date: "2026-11-25""
  (low confidence) 2026-11-25 is the date of 1Password's first disclosure post. The primaries now give the incident's own dates ("On November 19, 2026, 1Password began investigating"; malicious code reached production and data was downloaded on 2026-11-19, last attacker activity 2026-11-26), and the event_date rule asks for the incident's date where the primary gives one. Pre-existing value, unchanged this fire; consider 2026-11-19.
  class: date

### F8 Needs more research

#9 · 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves · claim dd62cac6b6 · "restrict TCP/1521 to trusted clients and block the unused HTTP presentation path"
  The fire's own new source (Datadog) gives broader containment than the Xint advice the action keeps: "allow only trusted clients to reach the database host on any port, because the listener can hand connections to XDB on other ports. If nothing uses XDB, remove its entry from the `DISPATCHERS` parameter." An interim step limited to TCP/1521 leaves other listener ports and the DISPATCHERS entry out. Revise the interim clause of actions[0] (and the Defender takeaway's Xint sentence) to the any-port statement and the DISPATCHERS step, cited to Datadog.
  class: actions

### F11 Editorial / less-is-more flags

#10 · 2026-11-26/1password-employee-github-account-backend-compromise · "record summary of 2026-12-19T04:58:32Z and the "## Update" section"
  The record summary states facts the section itself does not ("U.S.-environment customers", "no vault data was accessed", "release tag that bypassed review"), which live in the rewritten main analysis, while the section's own new content (token dates, AWS key, GitHub App keys, AI-assistance assessment, last evidence 2026-11-26) is not summarised. The section also opens with "the account above carries the chain", a cross-reference to the body. Attacker minutiae such as eleven unsuspend attempts in under two minutes and five pushes within 21 minutes change no defender decision and could be cut.

#11 · 2026-11-26/1password-employee-github-account-backend-compromise · "Its root-cause report traces this to a fake recruiter on LinkedIn whose live coding challenge ... ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026))"
  The sentence attributes the LinkedIn lure to "its root-cause report" but links the technical analysis; the root-cause report says only "Someone claiming to be a recruiter contacted a developer" and does not mention LinkedIn. Name the technical analysis as the source of the LinkedIn detail.

#12 · runs/2026-12-19/2026-12-19T0355Z-intel.md · "the existing Mitel entry gains the `cisa-kev` tag through an internal record"
  (low confidence) The Mitel internal record (fields cves, evidence, sources) adds `cisa-kev` to eight CVE status lists, but the entry's top-level `tags` stay [vulnerabilities, rce, pre-auth, actively-exploited, patch-available] with no `cisa-kev`, as on the Oracle entry that carries it. The note (and bridge_uses "the Mitel entry got the KEV tag") says tag: say "CVE status", or add the tag if the entry-level tag is wanted.

### F13 Analytical link as fact

#7 · 2026-11-26/1password-employee-github-account-backend-compromise · claim a282f3ea2f · "a bot account's personal access token failed because the organization had already disabled classic personal access tokens"
  (low confidence) The technical analysis lists the bot token under "Failed" ("All repositories returned `404`, and the threat actor never tried the token again. Earlier in 2026 we disabled GitHub classic personal access token for this organization") but does not say the bot token was a classic token or that the block caused the failure. Reword to the page's two facts or hedge the causal link.
  class: scope

### F14 Quantifier without source

#6 · 2026-11-26/1password-employee-github-account-backend-compromise · claim 0e20550db1 · "**Exposure:** any organisation with 1Password accounts, since names, sign-in addresses and identifiers were copied"
  "any organisation with 1Password accounts" is wider than the sources: the data is "account records for a subset of our users in our U.S. environment", the root-cause report says "the Canadian (1Password.ca), European (1Password.eu), and other environments were not affected", "Not all user records were downloaded, and we have sent notices to all customers whose data was included". Scope the line to accounts on 1Password.com and add the discriminator a defender can use (a 1Password notice received, tenant region).
  class: scope

### Verdict

NEEDS_FIXES (truth: 6, editorial: 1, advisory: 5)

Coverage: no missed angle found (checked the Cisco ASA/FTD, VMware vCenter KEV and Keycloak items: all covered or published; MPTCP, Samba, VMSA-2026-0012 drops are reasoned)
Claims: 40 in scope, 40 with a verdict row (F13 1, F14 1, F3 5, F4 1, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  claim_id: c831c5a4b6
  url_or_quote: 1Password rolled that service back 24 minutes after it went live and says vault contents and the keys that protect them were not affected ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident))
  summary: The cited 2026-11-25 post (read whole) has no rollback and no 24-minute figure; it says only that 1Password disabled the account, revoked the token and rotated credentials, and that vaults were not affected. The 24 minutes is on the root-cause report ("We rolled back the service 24 minutes after the malicious version went live") and the technical analysis (Stage eight). Cite the root-cause report for the rollback clause and keep the 2026-11-25 post for the vault statement.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  claim_id: d33d76d043
  url_or_quote: The stolen user records carry a last successful authentication time only for activity before early 2023, since 1Password no longer tracks it there ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026))
  summary: 'The root-cause report lists the data classes (names, email addresses, identifiers, timestamps such as account creation) and says nothing of authentication times or 2023. The fact is on the technical analysis page: "Prior to early 2023, it also included when you last successfully authenticated. We no longer track auth activity here." Re-cite that clause to https://1password.com/blog/security-incident-technical-analysis-nov-2026 (the confirmation-code clause stays on the root-cause report).'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  claim_id: ee1a330a0d
  url_or_quote: the tokens complete an invitation or recovery only together with an SSO sign-in or an emailed code, which 1Password lengthened from six numeric digits to ten alphanumeric characters ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026))
  summary: The root-cause report says only "Anyone using this link must also provide the confirmation code we send to your email address" and has no SSO sign-in alternative. "Only when combined with an SSO sign-in or a six digit code" is on the 2026-11-25 post (https://1password.com/blog/update-on-nov-2026-security-incident). Add that citation for the SSO half or drop it.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  claim_id: 168faf8aa5
  url_or_quote: came from the `users` and `file_references` tables of the U.S. environment ... ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026))
  summary: The root-cause report says "a subset of rows from two database tables" and lists a "File references" data row; it names no `users` table. The table names are on the technical analysis ("the main `users` table and a `file_references` table") and SecurityWeek. Cite the technical analysis for the table names.
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  claim_id: d9fa7d57af
  url_or_quote: and has engaged CrowdStrike to validate the investigation, which is ongoing ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026))
  summary: The cited technical analysis says "We also engaged CrowdStrike for a full independent investigation and advise on our containment efforts" and carries neither "validate" nor "ongoing" (no occurrence of "ongoing" on the page). "engaged CrowdStrike to validate our investigation, containment, and remediation. While their work is ongoing" is on the root-cause report. Re-cite that half to https://1password.com/blog/security-incident-root-cause-remediation-nov-2026.
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  claim_id: 0e20550db1
  url_or_quote: '**Exposure:** any organisation with 1Password accounts, since names, sign-in addresses and identifiers were copied'
  summary: '"any organisation with 1Password accounts" is wider than the sources: the data is "account records for a subset of our users in our U.S. environment", the root-cause report says "the Canadian (1Password.ca), European (1Password.eu), and other environments were not affected", "Not all user records were downloaded, and we have sent notices to all customers whose data was included". Scope the line to accounts on 1Password.com and add the discriminator a defender can use (a 1Password notice received, tenant region).'
- code: F13
  category: analytical-link-as-fact
  class: scope
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  claim_id: a282f3ea2f
  url_or_quote: a bot account's personal access token failed because the organization had already disabled classic personal access tokens
  summary: (low confidence) The technical analysis lists the bot token under "Failed" ("All repositories returned `404`, and the threat actor never tried the token again. Earlier in 2026 we disabled GitHub classic personal access token for this organization") but does not say the bot token was a classic token or that the block caused the failure. Reword to the page's two facts or hedge the causal link.
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  claim_id: 380c744814
  url_or_quote: 'event_date: "2026-11-25"'
  summary: (low confidence) 2026-11-25 is the date of 1Password's first disclosure post. The primaries now give the incident's own dates ("On November 19, 2026, 1Password began investigating"; malicious code reached production and data was downloaded on 2026-11-19, last attacker activity 2026-11-26), and the event_date rule asks for the incident's date where the primary gives one. Pre-existing value, unchanged this fire; consider 2026-11-19.
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves
  claim_id: dd62cac6b6
  url_or_quote: restrict TCP/1521 to trusted clients and block the unused HTTP presentation path
  summary: 'The fire''s own new source (Datadog) gives broader containment than the Xint advice the action keeps: "allow only trusted clients to reach the database host on any port, because the listener can hand connections to XDB on other ports. If nothing uses XDB, remove its entry from the `DISPATCHERS` parameter." An interim step limited to TCP/1521 leaves other listener ports and the DISPATCHERS entry out. Revise the interim clause of actions[0] (and the Defender takeaway''s Xint sentence) to the any-port statement and the DISPATCHERS step, cited to Datadog.'
- code: F11
  category: editorial-advisory
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  url_or_quote: record summary of 2026-12-19T04:58:32Z and the "## Update" section
  summary: The record summary states facts the section itself does not ("U.S.-environment customers", "no vault data was accessed", "release tag that bypassed review"), which live in the rewritten main analysis, while the section's own new content (token dates, AWS key, GitHub App keys, AI-assistance assessment, last evidence 2026-11-26) is not summarised. The section also opens with "the account above carries the chain", a cross-reference to the body. Attacker minutiae such as eleven unsuspend attempts in under two minutes and five pushes within 21 minutes change no defender decision and could be cut.
- code: F11
  category: editorial-advisory
  entry: 2026-11-26/1password-employee-github-account-backend-compromise
  url_or_quote: Its root-cause report traces this to a fake recruiter on LinkedIn whose live coding challenge ... ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026))
  summary: The sentence attributes the LinkedIn lure to "its root-cause report" but links the technical analysis; the root-cause report says only "Someone claiming to be a recruiter contacted a developer" and does not mention LinkedIn. Name the technical analysis as the source of the LinkedIn detail.
- code: F11
  category: editorial-advisory
  entry: runs/2026-12-19/2026-12-19T0355Z-intel.md
  url_or_quote: the existing Mitel entry gains the `cisa-kev` tag through an internal record
  summary: '(low confidence) The Mitel internal record (fields cves, evidence, sources) adds `cisa-kev` to eight CVE status lists, but the entry''s top-level `tags` stay [vulnerabilities, rce, pre-auth, actively-exploited, patch-available] with no `cisa-kev`, as on the Oracle entry that carries it. The note (and bridge_uses "the Mitel entry got the KEV tag") says tag: say "CVE status", or add the tag if the entry-level tag is wanted.'
```

## Retro

Passages in the scope pointed at the right page but not the sentence for cited-page mismatches (the 24-minute rollback, the 2023 timestamp): a per-claim fact-token check against only the cited URL would surface F3 candidates directly.
The Oracle count (31 rows, 27 CVEs) needed a hand parser over the cached risk matrices; a ledger helper that tallies rows by score and auth flag would remove that step.
none beyond the above
