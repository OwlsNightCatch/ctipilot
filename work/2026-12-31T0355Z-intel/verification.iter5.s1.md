**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:29:38Z · ended_at=2026-12-31T06:35:47Z · duration_seconds=369

## Verification report: 2026-12-31T0355Z-intel (iter5.s1, role post-fix)

### Deltas

- 1 (UI-TARS exposure bound): still wrong. The upper bound was added but '1.2.4 or older' and 'up to 1.2.29' include 1.1.x releases that listened on localhost (F3 below).
- 2 (SOGo record summary, logs fall short): confirmed fixed, matches the section and Alinto's advisory.
- 4 (Mobiliar summary, contract and claims documents): confirmed fixed, matches cash.ch.
- 6 (Webmin sudo-bypass sentence dated as of 31 December): confirmed fixed, the page text matches.
- 7 (US agencies takeaway cited to NSA and BSI): confirmed fixed, both pages carry their sentence (a minor narrowing of the DH groups is listed as F11).
- 8 (Chrome private-PKI limit attributed to a later update): confirmed fixed, the post's 12/11/2026 update says it.
- 11 (DeadTag, no match does not clear a phone): confirmed fixed, iVerify says it verbatim.

### F3 Citation does not support the claim

#1 · 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network · claim 66a540b5fa · "**Exposure:** hosts that started a server on `mcp-http-server` 1.2.4 or older (command and filesystem servers up to 1.2.29) with a port and no host argument on a reachable network ([Pluto Security, 2026-12-28](https://pluto.security/blog/cvss-10-in-bytedance/))"
  The lower bound is missing, so the line counts 1.1.x and older installs that listened on localhost. Pluto: 'On npm, that means mcp-http-server 1.2.0 through 1.2.4, and the command and filesystem servers from 1.2.0 through 1.2.29' and 'The first version of the server, from May 2025, listened on 127.0.0.1'; StepSecurity: 'From version 1.2.0, the shared library mcp-http-server listened on every network interface by default'. npm does publish 1.1.x releases of all three packages (registry.npmjs.org, read this pass). Introduced by the iteration 4 fix. Fix: 'on mcp-http-server 1.2.0 through 1.2.4 (command and filesystem servers 1.2.0 through 1.2.29)', and write the same server range in cves[CVE-2026-81735].affected ('command and filesystem servers through 1.2.29').
  class: version

### F11 Editorial / less-is-more flags

#2 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · "**Defender takeaway:** mitigate DSA, IKE groups 22 to 24 and pairing-based cryptography immediately"
  The takeaway turns NSA's example into the whole set: the statement says 'DSA, the deprecated Diffie-Hellman groups, and pairing-based cryptography ... should be mitigated immediately', with IKE groups 22, 23 and 24 given as 'such as' (the first body paragraph keeps 'such as'). A reader acting on the takeaway would leave other deprecated groups. Fix: 'mitigate DSA, deprecated Diffie-Hellman groups (IKE 22 to 24 among them) and pairing-based cryptography immediately'.
  class: scope

#3 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "summary: 'Whitespace in the login name or Host header can turn a failed full-PAM-conversation login in Webmin into a root session. The option is off by default'"
  The summary this fire rewrote names one of the two preconditions. The 2.690 release notes say 'Fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled', which the body and cves[] carry. Over-inclusive only, so advisory. Fix, if wanted: 'With full PAM conversations and PAM-only users enabled, whitespace in ...'.
  class: scope

#4 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "https://webmin.com/security/"
  Page advisory: the cited page carries a section headed 'Instructions for AI agents' (guidance on verifying and reporting findings). It was read as data and not followed, and the entry takes nothing from it. No change needed.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 3)

Coverage: no missed angle found (post-fix pass, no whole-run check)
Claims: 38 in scope, 38 with a verdict row (F3 1, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network
  claim_id: "66a540b5fa"
  url_or_quote: "**Exposure:** hosts that started a server on `mcp-http-server` 1.2.4 or older (command and filesystem servers up to 1.2.29) with a port and no host argument on a reachable network ([Pluto Security, 2026-12-28](https://pluto.security/blog/cvss-10-in-bytedance/))"
  summary: "The lower bound is missing, so the line counts 1.1.x and older installs that listened on localhost. Pluto: 'On npm, that means mcp-http-server 1.2.0 through 1.2.4, and the command and filesystem servers from 1.2.0 through 1.2.29' and 'The first version of the server, from May 2025, listened on 127.0.0.1'; StepSecurity: 'From version 1.2.0, the shared library mcp-http-server listened on every network interface by default'. npm does publish 1.1.x releases of all three packages (registry.npmjs.org, read this pass). Introduced by the iteration 4 fix. Fix: 'on mcp-http-server 1.2.0 through 1.2.4 (command and filesystem servers 1.2.0 through 1.2.29)', and write the same server range in cves[CVE-2026-81735].affected ('command and filesystem servers through 1.2.29')."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first
  url_or_quote: "**Defender takeaway:** mitigate DSA, IKE groups 22 to 24 and pairing-based cryptography immediately"
  summary: "The takeaway turns NSA's example into the whole set: the statement says 'DSA, the deprecated Diffie-Hellman groups, and pairing-based cryptography ... should be mitigated immediately', with IKE groups 22, 23 and 24 given as 'such as' (the first body paragraph keeps 'such as'). A reader acting on the takeaway would leave other deprecated groups. Fix: 'mitigate DSA, deprecated Diffie-Hellman groups (IKE 22 to 24 among them) and pairing-based cryptography immediately'."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: "summary: 'Whitespace in the login name or Host header can turn a failed full-PAM-conversation login in Webmin into a root session. The option is off by default'"
  summary: "The summary this fire rewrote names one of the two preconditions. The 2.690 release notes say 'Fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled', which the body and cves[] carry. Over-inclusive only, so advisory. Fix, if wanted: 'With full PAM conversations and PAM-only users enabled, whitespace in ...'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: "https://webmin.com/security/"
  summary: "Page advisory: the cited page carries a section headed 'Instructions for AI agents' (guidance on verifying and reporting findings). It was read as data and not followed, and the entry takes nothing from it. No change needed."
```

## Retro

The previous pass proposed '1.2.4 or older' as a fix and it dropped the page's lower bound: a suggested fix wording should be checked against the passage it quotes before it is applied.
Checking the npm registry for which versions exist settled the bound in one call; a version-range claim with 'or older' could be flagged by the claim ledger when the cited page prints 'from X through Y'.
