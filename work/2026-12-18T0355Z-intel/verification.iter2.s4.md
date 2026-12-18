**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:08:26Z · ended_at=2026-12-18T05:14:23Z · duration_seconds=357

## Verification report: 2026-12-18T0355Z-intel (iter2.s4, role post-fix)

### Deltas

- 19 (nginx record summary, Private 5G): confirmed fixed; the record summary now names only Central On-Premises and ArubaOS-CX, matching the HPE advisory revision 2.
- 32 (Redis sourcing_note, release checks): confirmed fixed; StepSecurity 'Nothing released since the attack traces to the attacker' and Aikido 'We checked releases across the Redis orgs since 7 December' carry the partial public-record checks.
- 33 (Redis update closing sentence): confirmed fixed, same passages.
- 34 (Redis Aikido vs redis.io): confirmed fixed; Aikido's assessment is dated 2026-12-16 and the update reconciles it with Redis's three-repository statement. No new defect.
- 36 (Redis actions[0] StepSecurity key paths): StepSecurity-attributed paths removed as asked, but the replacement points to APT and RPM instructions the post's extract does not carry (low-confidence F18).
- 42 (HashiCorp headline scope): still wrong; the new headline 'no evidence of customer-data access via the platform' drops the bulletin's 'through a compromise of the platform or its cryptographic systems' (F3).
- 43 (HashiCorp 'team and user tokens' in actions): confirmed fixed; 'customer API tokens' used, no 'team token' or 'user token' left in the entry.
- 44 (HashiCorp team and user tokens in body): confirmed fixed.
- 45 (HashiCorp pin advice as-of date): confirmed fixed; body and summary say 'as of 2026-12-17' and the 2026-12-17 bulletin withdraws nothing.

### F3 Citation does not support the claim

#1 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · claim 0666514905 · "HashiCorp CI compromise: no evidence of customer-data access via the platform, but customer API tokens possibly misused"
  The bulletin (https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) bounds the finding: 'no evidence that customer data within the HCP Terraform platform was accessed through a compromise of the platform or its cryptographic systems', and in the same update says the API tokens 'were used within the scope of their existing permissions on the HCP Terraform platform'. The headline drops 'through a compromise of' and reads as no customer-data access via the platform at all, which sits against its own second clause and the body (tokens used on the platform). Restore the bound, for example 'no evidence customer data was reached through a platform compromise, but customer API tokens possibly misused' (watch the length cap).
  class: scope

#2 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · claim 1dfe2a3e25 · "HashiCorp suspended HCP Terraform on 2026-12-09 and restored it on 2026-12-15"
  (low confidence) The bulletin dates the notice, not the restoration: 'December 15, 2026 (05:33 UTC) ... We have fully restored service of HCP Terraform', after the 14 December block 'We expect return to service will be achieved by 8pm Eastern/5pm Pacific on Monday December 14, 2026'. The earlier wording 'on 2026-12-15 said it had restored the service' dated the notice; 'restored it on 2026-12-15' dates an event the page does not date. Say 'said on 2026-12-15 that it had restored it'.
  class: date

#3 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · claim 4aab1949a1 · "with the end of its HCP Terraform investigation: it found no evidence that customer data within HCP Terraform was accessed"
  (low confidence) The bulletin says 'Our investigation into HCP Terraform customer data access is now complete'; it does not say the whole HCP Terraform investigation ended, and its closing paragraph says 'Our immediate priorities remain safeguarding the HCP Terraform platform'. Name the scope: 'the end of its investigation into customer-data access'. The colon clause narrows it, hence low confidence.
  class: scope

#4 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · claim 3599aa4038 · "Its update of 2026-12-17 closes the HCP Terraform review: no evidence that customer data was accessed"
  (low confidence) Same scope as the section sentence: the bulletin completes 'Our investigation into HCP Terraform customer data access', not the HCP Terraform review as a whole. Say 'closes its review of customer-data access'.
  class: scope

#5 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · claim 331fe8c38a · "HashiCorp's 2026-12-17 bulletin update closes its HCP Terraform review: no evidence that customer data was accessed through a compromise of the platform"
  (low confidence) Record summary repeats the same scope: the page completes the investigation into HCP Terraform customer data access only. Align with the narrowed section wording.
  class: scope

#7 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · claim 1a70719258 · "new releases are paused while build systems are rebuilt"
  (low confidence) Redis writes 'New Redis releases are paused while we restore our build and release systems with new credentials and signing keys held outside those systems'. 'Rebuilt' is a different act from 'restore'; the section body keeps 'restores'. Use 'restored'.
  class: modality

#8 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · claim abc4383fc7 · "New Redis releases are paused while its build systems are rebuilt."
  (low confidence) Same wording as the summary: the page says 'restore our build and release systems', not rebuild.
  class: modality

### F9 Surface contradiction

#6 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · "the credential exposure and the attacker's technique are Aikido's and StepSecurity's reading of run logs and public events, and HashiCorp has not confirmed which credentials left"
  (low confidence) sourcing_note, changed this fire, treats the credential exposure as the researchers' reading, but the 2026-12-17 bulletin it now cites says the CI activity was 'resulting in exposure of internal automation credentials'. HashiCorp confirms exposure of that category, not which credentials; say so (the specific release keys remain Aikido's reading).

#10 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · "Aikido and StepSecurity ran partial checks of public releases through 2026-12-16 and found none traceable to the attacker"
  (low confidence) The entry cites Aikido, whose page still advises 'keep automatic upgrades of Redis software suspended and stay pinned to versions released before 14 December', while Redis's 2026-12-17 update says 'you do not need to roll back, pin, or reinstall any version'. The entry follows Redis without telling the reader that the cited Aikido advice predates the review; one clause dating it (written 2026-12-16, before Redis's review) would resolve it.

### F18 Action-item discipline

#9 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · claim 0d751f22cd · "remove the old signing key and configure Redis's replacement (follow the APT and RPM instructions in Redis's incident post)"
  (low confidence) The post says 'remove the old signing key and configure the new one ... (see the APT and RPM instructions in the December 16 update below)', but the cached and a fresh read of the post carry no APT or RPM key steps: the 16 December 18:00 UTC block says only 'remove the old key and configure the replacement', and the original post says 'We will provide an update with instructions to update current APT keys'. The action points to steps the reader cannot find on the page. If the steps exist behind a collapsed element, name where; otherwise say Redis has not published the key location on the page.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 9)

Coverage: no missed angle found (shard s4 holds no whole-run checks)
Claims: 36 in scope, 36 with a verdict row (F18 1, F3 7, ok 28)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  claim_id: "0666514905"
  url_or_quote: "HashiCorp CI compromise: no evidence of customer-data access via the platform, but customer API tokens possibly misused"
  summary: "The bulletin (https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) bounds the finding: 'no evidence that customer data within the HCP Terraform platform was accessed through a compromise of the platform or its cryptographic systems', and in the same update says the API tokens 'were used within the scope of their existing permissions on the HCP Terraform platform'. The headline drops 'through a compromise of' and reads as no customer-data access via the platform at all, which sits against its own second clause and the body (tokens used on the platform). Restore the bound, for example 'no evidence customer data was reached through a platform compromise, but customer API tokens possibly misused' (watch the length cap)."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  claim_id: "1dfe2a3e25"
  url_or_quote: "HashiCorp suspended HCP Terraform on 2026-12-09 and restored it on 2026-12-15"
  summary: "(low confidence) The bulletin dates the notice, not the restoration: 'December 15, 2026 (05:33 UTC) ... We have fully restored service of HCP Terraform', after the 14 December block 'We expect return to service will be achieved by 8pm Eastern/5pm Pacific on Monday December 14, 2026'. The earlier wording 'on 2026-12-15 said it had restored the service' dated the notice; 'restored it on 2026-12-15' dates an event the page does not date. Say 'said on 2026-12-15 that it had restored it'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  claim_id: "4aab1949a1"
  url_or_quote: "with the end of its HCP Terraform investigation: it found no evidence that customer data within HCP Terraform was accessed"
  summary: "(low confidence) The bulletin says 'Our investigation into HCP Terraform customer data access is now complete'; it does not say the whole HCP Terraform investigation ended, and its closing paragraph says 'Our immediate priorities remain safeguarding the HCP Terraform platform'. Name the scope: 'the end of its investigation into customer-data access'. The colon clause narrows it, hence low confidence."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  claim_id: "3599aa4038"
  url_or_quote: "Its update of 2026-12-17 closes the HCP Terraform review: no evidence that customer data was accessed"
  summary: "(low confidence) Same scope as the section sentence: the bulletin completes 'Our investigation into HCP Terraform customer data access', not the HCP Terraform review as a whole. Say 'closes its review of customer-data access'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  claim_id: "331fe8c38a"
  url_or_quote: "HashiCorp's 2026-12-17 bulletin update closes its HCP Terraform review: no evidence that customer data was accessed through a compromise of the platform"
  summary: "(low confidence) Record summary repeats the same scope: the page completes the investigation into HCP Terraform customer data access only. Align with the narrowed section wording."
- code: F9
  category: surface-contradiction
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  url_or_quote: "the credential exposure and the attacker's technique are Aikido's and StepSecurity's reading of run logs and public events, and HashiCorp has not confirmed which credentials left"
  summary: "(low confidence) sourcing_note, changed this fire, treats the credential exposure as the researchers' reading, but the 2026-12-17 bulletin it now cites says the CI activity was 'resulting in exposure of internal automation credentials'. HashiCorp confirms exposure of that category, not which credentials; say so (the specific release keys remain Aikido's reading)."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-17/redis-development-systems-compromised-secret-dumping-github
  claim_id: "1a70719258"
  url_or_quote: "new releases are paused while build systems are rebuilt"
  summary: "(low confidence) Redis writes 'New Redis releases are paused while we restore our build and release systems with new credentials and signing keys held outside those systems'. 'Rebuilt' is a different act from 'restore'; the section body keeps 'restores'. Use 'restored'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-17/redis-development-systems-compromised-secret-dumping-github
  claim_id: "abc4383fc7"
  url_or_quote: "New Redis releases are paused while its build systems are rebuilt."
  summary: "(low confidence) Same wording as the summary: the page says 'restore our build and release systems', not rebuild."
- code: F18
  category: action-item-discipline
  entry: 2026-12-17/redis-development-systems-compromised-secret-dumping-github
  claim_id: "0d751f22cd"
  url_or_quote: "remove the old signing key and configure Redis's replacement (follow the APT and RPM instructions in Redis's incident post)"
  summary: "(low confidence) The post says 'remove the old signing key and configure the new one ... (see the APT and RPM instructions in the December 16 update below)', but the cached and a fresh read of the post carry no APT or RPM key steps: the 16 December 18:00 UTC block says only 'remove the old key and configure the replacement', and the original post says 'We will provide an update with instructions to update current APT keys'. The action points to steps the reader cannot find on the page. If the steps exist behind a collapsed element, name where; otherwise say Redis has not published the key location on the page."
- code: F9
  category: surface-contradiction
  entry: 2026-12-17/redis-development-systems-compromised-secret-dumping-github
  url_or_quote: "Aikido and StepSecurity ran partial checks of public releases through 2026-12-16 and found none traceable to the attacker"
  summary: "(low confidence) The entry cites Aikido, whose page still advises 'keep automatic upgrades of Redis software suspended and stay pinned to versions released before 14 December', while Redis's 2026-12-17 update says 'you do not need to roll back, pin, or reinstall any version'. The entry follows Redis without telling the reader that the cited Aikido advice predates the review; one clause dating it (written 2026-12-16, before Redis's review) would resolve it."
```

## Retro

The Redis page's APT and RPM instructions are not in the extract, so the action's pointer to them could not be checked; a note in the scope row on pages whose extract drops steps would save a fresh read.
Absence-claim mentions lists were enough for the Redis and HashiCorp 'does not say' clauses without extra greps.
Reading each cached body once and judging all of its claims from it kept the pass to a few calls; no change needed.
