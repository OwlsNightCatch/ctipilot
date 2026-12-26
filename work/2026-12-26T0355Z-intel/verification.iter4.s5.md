**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:24:49Z · ended_at=2026-12-26T05:30:53Z · duration_seconds=364

## Verification report: 2026-12-26T0355Z-intel (iter4.s5, role confirmation)

### F8 Needs more research

#1 · 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command · "**Detection:** requests to `/Discovery/UploadSnapshot/` on port 9001 from hosts that are not discovery clients, and command interpreters started by the Docusnap server process."
  Detection misses the two better signs in the cited advisory (https://www.redteam-pentesting.de/advisories/rt-sa-2026-002): the chain first asks the SignalR endpoint ('To get a valid discovery ID, the SignalR endpoint `OnlineDiscovery` can be used ... does not check whether the ID used is correct'), and it skips encryption with a server-recognised prefix ('this can be bypassed by using the filename prefix `DBG_`', product behaviour, not an indicator). Fix in the same line: requests to `/OnlineDiscovery/` then `/Discovery/UploadSnapshot/` on port 9001 from hosts that are not discovery clients, uploaded filenames starting `DBG_`, and processes started by the Docusnap server.

#2 · 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command · "RedTeam Pentesting reports that Docusnap Server, an IT inventory product, deserialises discovery snapshots"
  Two decision facts sit in RedTeam's companion post, which the cited advisory links as 'RedTeam Blog' and the CVE record references (https://blog.redteam-pentesting.de/2026/docusnap-deserialization/, 8 December; not yet in sources[]). (1) Impact and urgency: the tested server 'held a highly privileged Active Directory service account with a path to elevate us to Domain Admin'; nothing in the entry says why this inventory server matters, and it also bears on whether notable is enough (high). (2) After the upgrade: discovery authentication moved to 'per-discovery HMAC-SHA256 keys (can be disabled with `LegacyAuthEnabled`)', so check that legacy authentication is not left on. Fix: add the post to sources[]; replace ', an IT inventory product,' with the privileged-account fact, and add the LegacyAuthEnabled check after the upgrade.

### F11 Editorial / less-is-more flags

#3 · 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip · "It predates the CVE record published on 25 December"
  'It' follows 'RSA's advisory lists both', so the reader cannot tell what predates what, and as written the sentence changes nothing. Name it ('RSA's advisory, last modified 16 November, predates the CVE record of 25 December') or cut it.

#4 · 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip · "**Defender takeaway:** treat CT-KIP as open to anyone who can reach the Web Tier, and patch ahead of the regular cycle."
  The takeaway restates 'needs no authentication by design' and the patch action (a takeaway beside actions[] is optional). Cut it.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 2)

Coverage: no missed angle found
Claims: 34 in scope, 34 with a verdict row (ok 34)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  entry: 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command
  url_or_quote: "**Detection:** requests to `/Discovery/UploadSnapshot/` on port 9001 from hosts that are not discovery clients, and command interpreters started by the Docusnap server process."
  summary: "Detection misses the two better signs in the cited advisory (https://www.redteam-pentesting.de/advisories/rt-sa-2026-002): the chain first asks the SignalR endpoint ('To get a valid discovery ID, the SignalR endpoint `OnlineDiscovery` can be used ... does not check whether the ID used is correct'), and it skips encryption with a server-recognised prefix ('this can be bypassed by using the filename prefix `DBG_`', product behaviour, not an indicator). Fix in the same line: requests to `/OnlineDiscovery/` then `/Discovery/UploadSnapshot/` on port 9001 from hosts that are not discovery clients, uploaded filenames starting `DBG_`, and processes started by the Docusnap server."
- code: F8
  category: needs-more-research
  entry: 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command
  url_or_quote: "RedTeam Pentesting reports that Docusnap Server, an IT inventory product, deserialises discovery snapshots"
  summary: "Two decision facts sit in RedTeam's companion post, which the cited advisory links as 'RedTeam Blog' and the CVE record references (https://blog.redteam-pentesting.de/2026/docusnap-deserialization/, 8 December; not yet in sources[]). (1) Impact and urgency: the tested server 'held a highly privileged Active Directory service account with a path to elevate us to Domain Admin'; nothing in the entry says why this inventory server matters, and it also bears on whether notable is enough (high). (2) After the upgrade: discovery authentication moved to 'per-discovery HMAC-SHA256 keys (can be disabled with `LegacyAuthEnabled`)', so check that legacy authentication is not left on. Fix: add the post to sources[]; replace ', an IT inventory product,' with the privileged-account fact, and add the LegacyAuthEnabled check after the upgrade."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip
  url_or_quote: "It predates the CVE record published on 25 December"
  summary: "'It' follows 'RSA's advisory lists both', so the reader cannot tell what predates what, and as written the sentence changes nothing. Name it ('RSA's advisory, last modified 16 November, predates the CVE record of 25 December') or cut it."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip
  url_or_quote: "**Defender takeaway:** treat CT-KIP as open to anyone who can reach the Web Tier, and patch ahead of the regular cycle."
  summary: "The takeaway restates 'needs no authentication by design' and the patch action (a takeaway beside actions[] is optional). Cut it."
```

## Retro

The RSA advisory is a client-rendered shell in the cache (38 visible characters), so three claims' page had to be re-read through five WebFetch summariser calls.
Caching the composer's WebFetch text of a shell page as the body (marked as summariser transport) would make the next pass one grep.
