**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T06:01:25Z · ended_at=2026-12-28T06:06:42Z · duration_seconds=317

## Verification report: 2026-12-28T0355Z-intel (iter6.s4, role confirmation)

### F8 Needs more research

#1 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "IIS logs: an anonymous `POST /api/Tickets`, then `POST /api/EmailTemplate/preview`. / actions[1]: "anonymous POSTs to /api/Tickets, above all one followed by POST /api/EmailTemplate/preview""
  The hunt misses the second vulnerable endpoint. Halo's status page (10:19 PM UTC, 27 Dec) says "A second endpoint with the same vulnerability has been identified" and its WAF rules add "/api/kbarticle/vote"; Huntress lists "POST /api/kbarticle/vote with extra_actions or sqllookup in the body" as a possible alternative entry point. The entry blocks that path in actions[0] but neither the Detection bullet nor the actions[1] compromise check looks for it, so a server hit there passes the check. Fix: add anonymous POSTs to /api/kbarticle/vote to both, saying Halo names it as the second endpoint. If words allow, the compromise check can also name the persistence places Field Effect lists ("Windows services, scheduled tasks, and local accounts"), which survive an upgrade.
  class: actions

### F11 Editorial / less-is-more flags

#2 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · ""snapshot it and copy the IIS logs before patching" (actions[1])"
  Huntress says "Snapshot the server and copy the IIS logs before you reboot, patch or clean up. The exploit deletes its own files." The action keeps only "patching"; write "before rebooting, patching or cleaning up".

#3 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · ""confirm unexpected password or payment requests from its ticket email by phone""
  Huntress names "unexpected password resets, payment changes or software installs"; software installs, the riskiest of the three, is dropped. Add "software install" to the takeaway.

#4 · 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce · ""The advisory also lists setting units to Strict mode as a mitigation, and Danfoss will remove the option to disable it""
  The sentence changes no task (upgrade and keep off the internet) and reads as if Strict mode protects an unpatched unit. Midnight Blue (https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a, read fresh; cited by the referenced 2026-10-13 entry) says "the session control mechanism itself also has at least one trivial pre-authentication memory corruption vulnerability" and that a working proof-of-concept was developed. Cut the sentence (the record summary then matches the section), or say Strict mode alone does not protect 5.4.0 and earlier.

#5 · 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce · ""Upgrade to 5.5.2 or later; keep the management interface off the public internet." (section 2026-12-28)"
  Third statement of the same advice, after actions[0] and the Defender takeaway. Cut the closing sentence of the section.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 4)

Coverage: no missed angle found in this shard (whole-run checks 19 and 20 belong to s1)
Claims: 34 in scope, 34 with a verdict row (ok 34)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: 'IIS logs: an anonymous `POST /api/Tickets`, then `POST /api/EmailTemplate/preview`. / actions[1]: "anonymous POSTs to /api/Tickets, above all one followed by POST /api/EmailTemplate/preview"'
  summary: 'The hunt misses the second vulnerable endpoint. Halo''s status page (10:19 PM UTC, 27 Dec) says "A second endpoint with the same vulnerability has been identified" and its WAF rules add "/api/kbarticle/vote"; Huntress lists "POST /api/kbarticle/vote with extra_actions or sqllookup in the body" as a possible alternative entry point. The entry blocks that path in actions[0] but neither the Detection bullet nor the actions[1] compromise check looks for it, so a server hit there passes the check. Fix: add anonymous POSTs to /api/kbarticle/vote to both, saying Halo names it as the second endpoint. If words allow, the compromise check can also name the persistence places Field Effect lists ("Windows services, scheduled tasks, and local accounts"), which survive an upgrade.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: '"snapshot it and copy the IIS logs before patching" (actions[1])'
  summary: Huntress says "Snapshot the server and copy the IIS logs before you reboot, patch or clean up. The exploit deletes its own files." The action keeps only "patching"; write "before rebooting, patching or cleaning up".
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: '"confirm unexpected password or payment requests from its ticket email by phone"'
  summary: Huntress names "unexpected password resets, payment changes or software installs"; software installs, the riskiest of the three, is dropped. Add "software install" to the takeaway.
- code: F11
  category: editorial-advisory
  entry: 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce
  url_or_quote: '"The advisory also lists setting units to Strict mode as a mitigation, and Danfoss will remove the option to disable it"'
  summary: The sentence changes no task (upgrade and keep off the internet) and reads as if Strict mode protects an unpatched unit. Midnight Blue (https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a, read fresh; cited by the referenced 2026-10-13 entry) says "the session control mechanism itself also has at least one trivial pre-authentication memory corruption vulnerability" and that a working proof-of-concept was developed. Cut the sentence (the record summary then matches the section), or say Strict mode alone does not protect 5.4.0 and earlier.
- code: F11
  category: editorial-advisory
  entry: 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce
  url_or_quote: '"Upgrade to 5.5.2 or later; keep the management interface off the public internet." (section 2026-12-28)'
  summary: Third statement of the same advice, after actions[0] and the Defender takeaway. Cut the closing sentence of the section.
```

## Retro

The sibling Danfoss entry (2026-10-13) is the only place the Strict-mode counter-evidence lives; the scope file does not point to it, so it took an extra store grep and a fresh Midnight Blue read.
A scope row for the omitted second-endpoint fact could not exist; reading the Halo status page whole was cheaper than grepping it per claim.
none further
