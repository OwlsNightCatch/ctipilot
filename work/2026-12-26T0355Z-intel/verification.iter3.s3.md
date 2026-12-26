**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:17:26Z · ended_at=2026-12-26T05:22:10Z · duration_seconds=284

## Verification report: 2026-12-26T0355Z-intel (iter3.s3, role post-fix)

### Deltas

- #5 SEPPmail German quote: confirmed fixed, the English sentence is verbatim on the status page.
- #7 Adminer 'driver is enough': confirmed fixed, the sentence now matches The Hacker News on MySQL-only installs.
- #8 RSA 'it validates': confirmed fixed, the WAF or proxy validates, as RSA-2026-21 (WebFetch) puts it.
- #9 RSA both CVE ids: confirmed fixed, EUVD calls it related to CVE-2026-90436 and RSA lists both.
- #10 RSA Detection order: confirmed fixed, the KEV row carries the SOAP fault delivery.
- #19 MongoDB 7.0 action: confirmed fixed, release notes state 7.0 end of life (minor wording advisory on 'or later').
- #20 MongoDB reset sign: confirmed fixed, it covers any local account.

### F11 Editorial / less-is-more flags

#1 · 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password · "move 7.0 installations, now end of life, to 8.0.29 or later (actions[0])"
  '8.0.29 or later' reads as including 9.0.0 to 9.0.2, which are affected (EUVD-2026-164823: 'Ops Manager 9.0.0 <9.0.3'). Write 'to 8.0.29 or 9.0.3'.
  class: version

#2 · 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password · "Ops Manager logs for newly registered accounts whose names resemble administrators' names through Unicode spelling (Detection line)"
  The twin-account sign is limited to administrators, while the reset sign beside it now covers any local account. The cited page: a twin's 'username or identifier matches a target user's except for uppercase/lowercase Unicode character variations', and the flaw resets 'any local user' (its own log advice does name administrators). Optional wording: 'accounts whose names differ from an existing account's only in Unicode letter case'.
  class: scope

#3 · 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · "devices, administrators or network settings in ZeroTier Central that nobody on the team added (Detection line)"
  Settings are changed, not added, so a reader could skip a modified route or rule. The notice says an adversary 'could modify user network configurations, including adding unauthorized devices'. Write 'devices or administrators nobody on the team added, and network settings nobody on the team changed'.

#4 · 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina · "updates[] summary: "SEPPmail released hotfix 15.1.2.2 on 25 December, available in the appliance interface from 15:30; only it closes the GINA flaw, and hotfix 15.1.2.1 does not.""
  The record summary states less than its section, which also reports the CVSS 8.6 rating with a CVE id pending and a second fix in the same hotfix (release notes: 'S/MIME certificates uploaded by GINA users were not fully checked', CVSS 7.2). Add one clause for the second fix, or leave as is.

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 29 in scope, 29 with a verdict row (ok 29)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: version
  entry: 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password
  url_or_quote: "move 7.0 installations, now end of life, to 8.0.29 or later (actions[0])"
  summary: "'8.0.29 or later' reads as including 9.0.0 to 9.0.2, which are affected (EUVD-2026-164823: 'Ops Manager 9.0.0 <9.0.3'). Write 'to 8.0.29 or 9.0.3'."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password
  url_or_quote: "Ops Manager logs for newly registered accounts whose names resemble administrators' names through Unicode spelling (Detection line)"
  summary: "The twin-account sign is limited to administrators, while the reset sign beside it now covers any local account. The cited page: a twin's 'username or identifier matches a target user's except for uppercase/lowercase Unicode character variations', and the flaw resets 'any local user' (its own log advice does name administrators). Optional wording: 'accounts whose names differ from an existing account's only in Unicode letter case'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be
  url_or_quote: "devices, administrators or network settings in ZeroTier Central that nobody on the team added (Detection line)"
  summary: "Settings are changed, not added, so a reader could skip a modified route or rule. The notice says an adversary 'could modify user network configurations, including adding unauthorized devices'. Write 'devices or administrators nobody on the team added, and network settings nobody on the team changed'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina
  url_or_quote: "updates[] summary: \"SEPPmail released hotfix 15.1.2.2 on 25 December, available in the appliance interface from 15:30; only it closes the GINA flaw, and hotfix 15.1.2.1 does not.\""
  summary: "The record summary states less than its section, which also reports the CVSS 8.6 rating with a CVE id pending and a second fix in the same hotfix (release notes: 'S/MIME certificates uploaded by GINA users were not fully checked', CVSS 7.2). Add one clause for the second fix, or leave as is."
```

## Retro

The RSA advisory is a client-rendered shell: the cached bodies hold no text and extract --fresh fails, so only WebFetch reads it. Caching the composer's WebFetch text would let a later pass grep it.
