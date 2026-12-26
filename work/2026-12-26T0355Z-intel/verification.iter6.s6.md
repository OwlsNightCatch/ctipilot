**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:47:58Z · ended_at=2026-12-26T05:52:48Z · duration_seconds=290

## Verification report: 2026-12-26T0355Z-intel (iter6.s6, role confirmation)

### F11 Editorial / less-is-more flags

#1 · 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip · claim 6add08f8b8 · "block direct CT-KIP traffic to the Web Tier and have the WAF or proxy validate requests against the CtkipService WSDL"
  RSA's page adds that 'The CtkipService WSDL will be provided by RSA.', so the WAF option cannot start from the entry alone; if the line has room, say the WSDL is obtained from RSA (https://community.rsa.com/s/article/RSA-2026-21-Critical-Security-Update-for-RSA-Authentication-Manager).
  class: actions

#2 · 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command · claim 0a740d2264 · "which `LegacyAuthEnabled` can disable: check that setting is off"
  The Exposure line and actions[0] ('check that `LegacyAuthEnabled` is off') state the same task twice; cut 'check that setting is off' from the Exposure line and keep the action.
  class: actions

### Verdict

CLEAN

Coverage: no missed angle found (whole-run coverage belongs to shard s1; CVE-2026-103052 and CVE-2026-108172 match only their own entries in the dedup lookup)
Claims: 36 in scope, 36 with a verdict row (ok 36)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip
  claim_id: "6add08f8b8"
  url_or_quote: "block direct CT-KIP traffic to the Web Tier and have the WAF or proxy validate requests against the CtkipService WSDL"
  summary: "RSA's page adds that 'The CtkipService WSDL will be provided by RSA.', so the WAF option cannot start from the entry alone; if the line has room, say the WSDL is obtained from RSA (https://community.rsa.com/s/article/RSA-2026-21-Critical-Security-Update-for-RSA-Authentication-Manager)."
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command
  claim_id: "0a740d2264"
  url_or_quote: "which `LegacyAuthEnabled` can disable: check that setting is off"
  summary: "The Exposure line and actions[0] ('check that `LegacyAuthEnabled` is off') state the same task twice; cut 'check that setting is off' from the Exposure line and keep the action."
```

## Retro

The RSA advisory is a client-rendered shell in the cache and under fresh extract; it took three WebFetch calls with short verbatim quotes to settle its claims.
One change: cache the rendered text of client-rendered vendor advisories at compose time, so every verifier pass reads the same body.
