**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T04:49:35Z · ended_at=2026-12-26T04:53:51Z · duration_seconds=256

## Verification report: 2026-12-26T0355Z-intel (iter1.s5, role first)

### F3 Citation does not support the claim

#1 · 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command · claim 51adf91dd6 · "**Exposure:** ... and 14.x before 14.0.2895.26300"
  RedTeam gives 'Affected Versions: <14.0.2895.26300, <15.0.517.26300' and the CVE record (EUVD-2026-167270) 'Docusnap Docusnap <14.0.2895.26300' (CNA range starts at 0), with no lower bound of 14.0. '14.x before' tells a team on Docusnap 13 or older (both listed on the vendor's site) that it is not affected. Fix: 'and releases before 14.0.2895.26300, older major versions included'.
  class: version

#2 · 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command · claim 54222bdc2f · "cves[CVE-2026-108172].affected: "Docusnap 15 before 15.0.528.26302, including SP1; 14.x before 14.0.2895.26300""
  Same narrowing in the CVE row: RedTeam and EUVD say all versions below 14.0.2895.26300, not only 14.x. Fix: '...; all releases before 14.0.2895.26300'.
  class: version

#3 · 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · claim edcc04c06d · "**Exposure:** releases 2026.5.8 and earlier, and up to 2026.8.6"
  As written, 'up to 2026.8.6' covers everything below 2026.8.7, so the fixed 2026.5.9 reads as affected, against the upgrade advice. The cached EUVD-2026-167330 says 'before 2026.5.9 and 2026.8.0 before 2026.8.7' (the cves[] rows already say so). Fix: 'releases before 2026.5.9, and 2026.8.0 to 2026.8.6', citing the EUVD record beside the advisory.
  class: version

#4 · 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · claim 3674b0f90f · "summary: "... and, where a provider accepts federated OIDC JWTs, impersonation of any user.""
  GHSA-6v2c says 'Anyone who can get such a source to issue a JWT with a username of their choice can act as any existing user wherever that provider's tokens are accepted'. The summary drops the attacker's precondition, so it reads as open to anyone once federated JWTs are accepted. Fix: 'impersonation of any existing user by whoever can get such a source to issue a chosen username'.
  class: scope

#5 · 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · claim 325cf4013e · "so whoever can get the source to issue a chosen username can act as that user, which also turns the account into a service account"
  The advisory bounds the impersonation: 'can act as any existing user wherever that provider's tokens are accepted'. The sentence drops that bound, which is what tells a defender which applications are exposed. Fix: 'can act as that user wherever that provider's tokens are accepted'.
  class: scope

### F8 Needs more research

#7 · 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · "authentik events for accounts that unexpectedly became service accounts."
  The detection leans on 'unexpectedly' with no baseline. The cited GHSA-6v2c gives the sign: exploitation 'turns that user's account into a service account'. Replace with 'a person's user account that has turned into a service account' (no cited page names an authentik event that records it, so do not promise one).

#8 · 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command · "**Detection:** requests to the discovery snapshot upload endpoint on port 9001 from hosts that are not discovery clients"
  The cited RedTeam advisory names the path a rule needs ('https://docusnap:9001/Discovery/UploadSnapshot/{MD5}'). Replace 'the discovery snapshot upload endpoint' with '`/Discovery/UploadSnapshot/`' (same length, product path, not an indicator).

### F11 Editorial / less-is-more flags

#9 · 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command · "sourcing_note: "... the vendor and CVE record name 15.0.528.26302, used here.""
  'used here' is composition rationale in a reader-facing field. Fix: 'RedTeam Pentesting names 15.0.517.26300 as the fixed Docusnap 15 build. Docusnap's release notes and the CVE record name 15.0.528.26302.'

#10 · 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command · "No source has published a sign of exploitation."
  A universal negative that no cited page states and the run cannot establish. Narrow to what was read: 'Neither RedTeam Pentesting, Docusnap nor the CVE record reports exploitation.'

### F12 Single-source item without its flag

#6 · 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · claim 3bcc31484f · "verification: multi-source (sourcing_note: null)"
  Both primaries are authentik's own advisories and the two EUVD records restate the VulnCheck CVE entries ('Assigner: VulnCheck', referencing the GHSA pages); VulnCheck's forward-auth advisory, read in this pass, credits the same reporters and states no own test. That is one independent look. Set verification: single-source and a sourcing_note such as 'Both flaws are documented by authentik's own security advisories. The ENISA EUVD records restate the CVE entries assigned by VulnCheck and add no independent confirmation.'

### Verdict

NEEDS_FIXES (truth: 5, editorial: 3, advisory: 2)

Coverage: no missed angle found within this shard (whole-run checks 19 and 20 belong to shard s1)
Claims: 38 in scope, 38 with a verdict row (F12 1, F3 5, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command
  claim_id: "51adf91dd6"
  url_or_quote: "**Exposure:** ... and 14.x before 14.0.2895.26300"
  summary: "RedTeam gives 'Affected Versions: <14.0.2895.26300, <15.0.517.26300' and the CVE record (EUVD-2026-167270) 'Docusnap Docusnap <14.0.2895.26300' (CNA range starts at 0), with no lower bound of 14.0. '14.x before' tells a team on Docusnap 13 or older (both listed on the vendor's site) that it is not affected. Fix: 'and releases before 14.0.2895.26300, older major versions included'."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command
  claim_id: "54222bdc2f"
  url_or_quote: "cves[CVE-2026-108172].affected: \"Docusnap 15 before 15.0.528.26302, including SP1; 14.x before 14.0.2895.26300\""
  summary: "Same narrowing in the CVE row: RedTeam and EUVD say all versions below 14.0.2895.26300, not only 14.x. Fix: '...; all releases before 14.0.2895.26300'."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
  claim_id: "edcc04c06d"
  url_or_quote: "**Exposure:** releases 2026.5.8 and earlier, and up to 2026.8.6"
  summary: "As written, 'up to 2026.8.6' covers everything below 2026.8.7, so the fixed 2026.5.9 reads as affected, against the upgrade advice. The cached EUVD-2026-167330 says 'before 2026.5.9 and 2026.8.0 before 2026.8.7' (the cves[] rows already say so). Fix: 'releases before 2026.5.9, and 2026.8.0 to 2026.8.6', citing the EUVD record beside the advisory."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
  claim_id: "3674b0f90f"
  url_or_quote: "summary: \"... and, where a provider accepts federated OIDC JWTs, impersonation of any user.\""
  summary: "GHSA-6v2c says 'Anyone who can get such a source to issue a JWT with a username of their choice can act as any existing user wherever that provider's tokens are accepted'. The summary drops the attacker's precondition, so it reads as open to anyone once federated JWTs are accepted. Fix: 'impersonation of any existing user by whoever can get such a source to issue a chosen username'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
  claim_id: "325cf4013e"
  url_or_quote: "so whoever can get the source to issue a chosen username can act as that user, which also turns the account into a service account"
  summary: "The advisory bounds the impersonation: 'can act as any existing user wherever that provider's tokens are accepted'. The sentence drops that bound, which is what tells a defender which applications are exposed. Fix: 'can act as that user wherever that provider's tokens are accepted'."
- code: F12
  category: single-source-flag-missing
  entry: 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
  claim_id: "3bcc31484f"
  url_or_quote: "verification: multi-source (sourcing_note: null)"
  summary: "Both primaries are authentik's own advisories and the two EUVD records restate the VulnCheck CVE entries ('Assigner: VulnCheck', referencing the GHSA pages); VulnCheck's forward-auth advisory, read in this pass, credits the same reporters and states no own test. That is one independent look. Set verification: single-source and a sourcing_note such as 'Both flaws are documented by authentik's own security advisories. The ENISA EUVD records restate the CVE entries assigned by VulnCheck and add no independent confirmation.'"
- code: F8
  category: needs-more-research
  entry: 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
  url_or_quote: "authentik events for accounts that unexpectedly became service accounts."
  summary: "The detection leans on 'unexpectedly' with no baseline. The cited GHSA-6v2c gives the sign: exploitation 'turns that user's account into a service account'. Replace with 'a person's user account that has turned into a service account' (no cited page names an authentik event that records it, so do not promise one)."
- code: F8
  category: needs-more-research
  entry: 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command
  url_or_quote: "**Detection:** requests to the discovery snapshot upload endpoint on port 9001 from hosts that are not discovery clients"
  summary: "The cited RedTeam advisory names the path a rule needs ('https://docusnap:9001/Discovery/UploadSnapshot/{MD5}'). Replace 'the discovery snapshot upload endpoint' with '`/Discovery/UploadSnapshot/`' (same length, product path, not an indicator)."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command
  url_or_quote: "sourcing_note: \"... the vendor and CVE record name 15.0.528.26302, used here.\""
  summary: "'used here' is composition rationale in a reader-facing field. Fix: 'RedTeam Pentesting names 15.0.517.26300 as the fixed Docusnap 15 build. Docusnap's release notes and the CVE record name 15.0.528.26302.'"
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command
  url_or_quote: "No source has published a sign of exploitation."
  summary: "A universal negative that no cited page states and the run cannot establish. Narrow to what was read: 'Neither RedTeam Pentesting, Docusnap nor the CVE record reports exploitation.'"
```

## Retro

The GitHub release pages' date_guess is derived from the version number (2026.8.7 read as 2026-08-07); the publication date needed the GitHub API.
Otherwise none: the scope passages were accurate and every page read from cache or one fresh fetch.
