**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T04:55:48Z · ended_at=2026-12-23T05:00:25Z · duration_seconds=277

## Verification report: 2026-12-23T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- #26 (Dicker takeaway): confirmed fixed. The guide says 'turn off Temporary Access Pass if you do not use it' and to look for a pass 'the person does not recognise'.
- #30 (Xerox PHP 8.2.35): confirmed fixed. PHP 8.2.35 is now scoped to VersaLink, as in the v8 VersaLink row.
- #31 (29800 parenthetical): confirmed fixed. Both cves fixed fields no longer carry it, and fixed (123.PPP.006.34400) no longer clashes with affected.
- #32 (interim measures scope): confirmed fixed. The paragraph names the mitigated-only models and cites v8.
- #33 (in-the-wild exploitation): confirmed fixed in summary, section and record summary. v8 says 'Exploited in the wild'.
- #34 (EC8036 and EC8056): confirmed fixed in takeaway and record summary.
- #35 (SPAR scope): confirmed fixed. XRX26-022's table lists only AltaLink and VersaLink.
- #55 (end date of the earlier intrusion): confirmed fixed. Record summary and section both say 'ran undetected until February 2025'.
- #56 (stated reason and Metnar answer): confirmed fixed in the section. The record summary still omits the stated reason (F11 below).
- #57 (techniques): T1078 and T1199 are supported by the Lupa and forum24 passages. The takeaway stays unchanged as recorded, which is advisory only.

### F8 Needs more research

#1 · 2026-12-23/dicker-data-temporary-access-passes-delegated-admin · claim 6f02eb4d9d · "**Detection:** in Entra ID sign-in logs filter cross-tenant access type to service provider, and review unexpected Microsoft Azure CLI sign-ins, unrecognised authentication methods including Temporary Access Passes, admin role assignments, application secrets and consent events"
  The Detection line drops the intruder's two main actions, although the same cited guide gives the check for each: 'review Add user, Update user and any password reset activity', 'Look for apps created since 18 December', and unrecognised user accounts. The statement also says to look for accounts 'created on 19 or 20 December'. Add unrecognised or new accounts, password resets and new app registrations, with the guide's window from 18 December. Optionally name the statement's 'default Microsoft GDAP access' in Exposure.
  class: scope

### F11 Editorial / less-is-more flags

#2 · 2026-12-23/dicker-data-temporary-access-passes-delegated-admin · claim 1fbe44e682 · "It then used its delegated administrative access to create accounts, assign administrator privileges and reset passwords"
  The antecedent of 'its' reads as the intruder's own access. The statement says 'They then used our delegated administrative access'. Write 'The intruder then used Dicker Data's delegated administrative access'.
  class: attribution

#3 · 2026-12-23/dicker-data-temporary-access-passes-delegated-admin · claim c9294ddc14 · "Cloud reseller breach: Temporary Access Passes beat MFA, delegated admin hit partner tenants"
  The headline calls Dicker Data a reseller. The company calls itself a 'cloud distributor' whose partners are the resellers, and the entry body says 'distributor'. Write 'Cloud distributor breach'.
  class: attribution

#4 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 3fdfacf88f · "The government dismissed the head of the NÚKIB cyber agency, who says he warned about poorly separated networks; ... kept using the infrastructure"
  The record summary pairs the dismissal with Kintr's warning and leaves out what the section now states, that Babiš says the attack was not the main reason (CTK headline: 'nebyl podle Babiše hlavním důvodem'). It reads as a dismissal for the warning or the attack. It also drops 'potentially compromised' from 'kept using the infrastructure'. Add 'Babiš says the attack was not the main reason' and restore 'potentially compromised'.
  class: scope

#5 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 15ec535678 · "and that the two differed on how the office should work"
  'The two' has no antecedent in the sentence, and the sentence before names Kintr and Krejčí. CTK means Babiš and Kintr ('se rozcházeli ve filozofii fungování úřadu'). Write 'that he and Kintr differed'.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 4)

Coverage: no missed angle found (run-level checks belong to shard s1)
Claims: 40 in scope, 40 with a verdict row (ok 40)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/dicker-data-temporary-access-passes-delegated-admin
  claim_id: "6f02eb4d9d"
  url_or_quote: "**Detection:** in Entra ID sign-in logs filter cross-tenant access type to service provider, and review unexpected Microsoft Azure CLI sign-ins, unrecognised authentication methods including Temporary Access Passes, admin role assignments, application secrets and consent events"
  summary: "The Detection line drops the intruder's two main actions, although the same cited guide gives the check for each: 'review Add user, Update user and any password reset activity', 'Look for apps created since 18 December', and unrecognised user accounts. The statement also says to look for accounts 'created on 19 or 20 December'. Add unrecognised or new accounts, password resets and new app registrations, with the guide's window from 18 December. Optionally name the statement's 'default Microsoft GDAP access' in Exposure."
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-12-23/dicker-data-temporary-access-passes-delegated-admin
  claim_id: "1fbe44e682"
  url_or_quote: "It then used its delegated administrative access to create accounts, assign administrator privileges and reset passwords"
  summary: "The antecedent of 'its' reads as the intruder's own access. The statement says 'They then used our delegated administrative access'. Write 'The intruder then used Dicker Data's delegated administrative access'."
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-12-23/dicker-data-temporary-access-passes-delegated-admin
  claim_id: "c9294ddc14"
  url_or_quote: "Cloud reseller breach: Temporary Access Passes beat MFA, delegated admin hit partner tenants"
  summary: "The headline calls Dicker Data a reseller. The company calls itself a 'cloud distributor' whose partners are the resellers, and the entry body says 'distributor'. Write 'Cloud distributor breach'."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: "3fdfacf88f"
  url_or_quote: "The government dismissed the head of the NÚKIB cyber agency, who says he warned about poorly separated networks; ... kept using the infrastructure"
  summary: "The record summary pairs the dismissal with Kintr's warning and leaves out what the section now states, that Babiš says the attack was not the main reason (CTK headline: 'nebyl podle Babiše hlavním důvodem'). It reads as a dismissal for the warning or the attack. It also drops 'potentially compromised' from 'kept using the infrastructure'. Add 'Babiš says the attack was not the main reason' and restore 'potentially compromised'."
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: "15ec535678"
  url_or_quote: "and that the two differed on how the office should work"
  summary: "'The two' has no antecedent in the sentence, and the sentence before names Kintr and Krejčí. CTK means Babiš and Kintr ('se rozcházeli ve filozofii fungování úřadu'). Write 'that he and Kintr differed'."
```

## Retro

The v8 bulletin's cached PDF text is one JSON blob, so a short decode script was needed before it could be read.
none
