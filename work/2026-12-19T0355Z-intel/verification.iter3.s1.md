**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-19T05:32:48Z · ended_at=2026-12-19T05:37:11Z · duration_seconds=263

## Verification report: 2026-12-19T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- 1. F3 verifier statement on the wrong page: confirmed fixed. The sentence cited to the root-cause report now carries 'Secure Remote Password verifiers, which give no way to sign in', and that page says 'The verifier is non-reversible, and possessing it does not give anyone a way to sign in or read a vault'; the SSO or emailed-code half is cited to the update post, which carries it.
- 2. F3 SCIM wording: confirmed fixed. Exposure now says 'automated identity-provider provisioning', matching the root-cause report's 'automated provisioning when 1Password is connected to an Identity Provider such as Okta or Microsoft's Entra ID'.
- 3. F3 CrowdStrike ongoing and notification: record summary confirmed fixed, each clause on its own page (technical analysis: first use 2026-11-17, three GitHub App keys, AI assistance; root-cause: CrowdStrike ongoing; update post: notified by 2026-12-01). The body sentence 'validate the investigation, which is ongoing' stays ambiguous (new low-confidence finding on b85acd7987).
- 4. F3 unreviewed-branch secrets fix: confirmed fixed. The list now carries 'move long-lived release tokens into protected environments', which the root-cause 'Credential scope reduced' item states. The same sentence now drops 'Linux' from the device-tooling fix (new finding on db36440baf).
- 5. F3 overview wording: confirmed fixed. The summary names '1Password's reports of 2026-12-17'; cloned repositories, workflows overwritten on unprotected branches and the release tag are in the technical analysis and root-cause report.
- 6. F11 stray comma: confirmed fixed. No comma before the citation in the Update section.

### F3 Citation does not support the claim

#1 · 2026-11-26/1password-employee-github-account-backend-compromise · claim db36440baf · "refuse access from devices without the full security tooling"
  The root-cause report (https://1password.com/blog/security-incident-root-cause-remediation-nov-2026) limits this fix to Linux: 'Linux devices can sign into sensitive company resources only if they are running the full and mandated security tooling stack' (SecurityWeek says the same: 'on Linux devices that can access sensitive resources'). The Defender takeaway drops 'Linux' and so widens the fix to every device; write 'refuse access from Linux devices without the full security tooling'.
  class: scope

#2 · 2026-11-26/1password-employee-github-account-backend-compromise · claim f958d99156 · "and changes to rulesets, environments or repository secrets"
  (low confidence) The Detection line says 'the attacker's path shows in audit logs as ... changes to rulesets, environments or repository secrets', cited to https://1password.com/blog/security-incident-technical-analysis-nov-2026. The page shows the attacker only reading rulesets and listing environment and secret names; 'changes to rulesets, environments, and repository secrets' appears only in 1Password's remediation list ('Detections: We improved detections for changes to rulesets, environments, and repository secrets in critical repositories'), not as something the attacker did. The line ends by calling itself analysis, hence low confidence; cut 'changes to ...' from the attacker-path list or present it as a hunt for tampering, not as the attacker's path.
  class: fix

#3 · 2026-11-26/1password-employee-github-account-backend-compromise · claim b85acd7987 · "it has engaged CrowdStrike to validate the investigation, which is ongoing"
  (low confidence) The root-cause report says 'We have also engaged CrowdStrike to validate our investigation, containment, and remediation. While their work is ongoing ...', and the update post's 2026-12-17 line says 'We have completed our investigation'. 'the investigation, which is ongoing' reads as 1Password's investigation being ongoing; write 'CrowdStrike's validation, which is ongoing', as the sourcing_note and record summary already do.
  class: scope

#4 · 2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal · "the university tells those concerned to be wary of fraudulent e-mails, texts and calls ([OnlineReports, 2026-12-18](...); [ATS via Blick, 2026-12-18](...))"
  Only OnlineReports carries the warning ('Sie ruft die betroffenen Personen zu erhöhter Wachsamkeit gegenüber betrügerischen E-Mails, SMS und Telefonanrufen auf'). The ATS/Blick text (https://www.blick.ch/fr/suisse/universite-de-bale-54000-enregistrements-derobes/1jcmdlk, 1809 chars read whole) has no mention of fraud, phishing, vigilance, SMS or calls. The co-cited Blick link ends a clause part it does not state; cite that part to OnlineReports alone.
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 2)

Coverage: no missed angle found (post-fix pass, whole-run checks not run)
Claims: 36 in scope, 36 with a verdict row (F3 3, ok 33)

### Findings summary (machine-readable)

```yaml
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-11-26/1password-employee-github-account-backend-compromise"
  claim_id: "db36440baf"
  url_or_quote: "refuse access from devices without the full security tooling"
  summary: "The root-cause report (https://1password.com/blog/security-incident-root-cause-remediation-nov-2026) limits this fix to Linux: 'Linux devices can sign into sensitive company resources only if they are running the full and mandated security tooling stack' (SecurityWeek says the same: 'on Linux devices that can access sensitive resources'). The Defender takeaway drops 'Linux' and so widens the fix to every device; write 'refuse access from Linux devices without the full security tooling'."
- code: "F3"
  category: "claim-not-supported"
  class: "fix"
  entry: "2026-11-26/1password-employee-github-account-backend-compromise"
  claim_id: "f958d99156"
  url_or_quote: "and changes to rulesets, environments or repository secrets"
  summary: "(low confidence) The Detection line says 'the attacker's path shows in audit logs as ... changes to rulesets, environments or repository secrets', cited to https://1password.com/blog/security-incident-technical-analysis-nov-2026. The page shows the attacker only reading rulesets and listing environment and secret names; 'changes to rulesets, environments, and repository secrets' appears only in 1Password's remediation list ('Detections: We improved detections for changes to rulesets, environments, and repository secrets in critical repositories'), not as something the attacker did. The line ends by calling itself analysis, hence low confidence; cut 'changes to ...' from the attacker-path list or present it as a hunt for tampering, not as the attacker's path."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-11-26/1password-employee-github-account-backend-compromise"
  claim_id: "b85acd7987"
  url_or_quote: "it has engaged CrowdStrike to validate the investigation, which is ongoing"
  summary: "(low confidence) The root-cause report says 'We have also engaged CrowdStrike to validate our investigation, containment, and remediation. While their work is ongoing ...', and the update post's 2026-12-17 line says 'We have completed our investigation'. 'the investigation, which is ongoing' reads as 1Password's investigation being ongoing; write 'CrowdStrike's validation, which is ongoing', as the sourcing_note and record summary already do."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal"
  url_or_quote: "the university tells those concerned to be wary of fraudulent e-mails, texts and calls ([OnlineReports, 2026-12-18](...); [ATS via Blick, 2026-12-18](...))"
  summary: "Only OnlineReports carries the warning ('Sie ruft die betroffenen Personen zu erhöhter Wachsamkeit gegenüber betrügerischen E-Mails, SMS und Telefonanrufen auf'). The ATS/Blick text (https://www.blick.ch/fr/suisse/universite-de-bale-54000-enregistrements-derobes/1jcmdlk, 1809 chars read whole) has no mention of fraud, phishing, vigilance, SMS or calls. The co-cited Blick link ends a clause part it does not state; cite that part to OnlineReports alone."
```

## Retro

The ledger left the second sentence of the Basel body and the Defender takeaway out of scope (no tagged class), so the Blick co-citation defect had to come from the whole-entry read.
ec77cbd7d7 carried no passage (page says 'notifying', the claim 'notified'); a stem match would have located it.
none otherwise
