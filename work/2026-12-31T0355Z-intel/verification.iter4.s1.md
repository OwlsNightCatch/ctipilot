**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:18:59Z · ended_at=2026-12-31T06:25:19Z · duration_seconds=380

## Verification report: 2026-12-31T0355Z-intel (iter4.s1, role post-fix)

### Deltas

- #1 (Ravada, uncited no-exploitation sentence): confirmed fixed, the Orange Cyberdefense citation now closes it and the record reads is_exploited_in_the_wild false.
- #5 (SOGo, change line wider than section): confirmed fixed, the section now says which log requests to search and what a status 200 means, matching the Alinto advisory.
- #6 (SOGo, unbounded secrets): confirmed fixed, bounded to sogo.conf and the mail master password (the summary's dropped log-gap trigger is a separate advisory).
- #7 (SOGo, compromise check hidden under a standalone label): confirmed fixed, actions[2] now addresses every exposed server, mailcow included.
- #8 (SOGo, nocanon default): confirmed fixed, the advisory says 'our default configuration uses' it.
- #26 (glibc, Debian 11 missing from cves[].fixed): confirmed fixed.
- #33 (Mobiliar, 11 December forward statement): confirmed fixed, 'remain restricted' is cited to cash.ch of 30 December.
- Run record: no delta and no changed note line falls on it.

### F3 Citation does not support the claim

#1 · 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network · "**Exposure:** hosts that started a server with a port and no host argument on a reachable network ([Pluto Security, 2026-12-28](https://pluto.security/blog/cvss-10-in-bytedance/))"
  The version bound is missing, so the line also counts fixed 1.2.30 installs as reachable from the network. Pluto bounds this exposure to copies with the '::' default: 'On npm, that means mcp-http-server 1.2.0 through 1.2.4, and the command and filesystem servers from 1.2.0 through 1.2.29.' StepSecurity (https://www.stepsecurity.io/blog/bytedance-ui-tars-cve-2026-81735-filesystem-server-escape) says of 1.2.30: 'We started all three with --port and no host, and each listened only on 127.0.0.1.' Fix: 'hosts that started a server on mcp-http-server 1.2.4 or older (command and filesystem servers up to 1.2.29) with a port and no host argument on a reachable network'.
  class: version

### F11 Editorial / less-is-more flags

#2 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim 7db1db6a02 · "record summary: 'after a successful exploit request change every password and secret in sogo.conf and the mail master password'"
  The record summary keeps only one of the two triggers its section gives ('Then, or if an exposed server's logs fall short, change every password and secret'). Alinto (GHSA-q32f-prv7-wr9v): 'If you do not have enough logs and your server was exposed, we recommend changing these passwords anyway.' Fix: 'after a successful exploit request, or where logs fall short, change ...'.
  class: scope

#3 · 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass · "summary: 'earlier builds and 13.1 FIPS are exposed with any Gateway or AAA virtual server. Run at least 14.1-73.64 or 13.1-64.43 and terminate sessions.'"
  The summary names 13.1 FIPS as exposed and then gives only the non-FIPS builds (the record summary repeats them). The cited SOCRadar table gives 'NetScaler ADC 13.1 FIPS and NDcPP | 13.1-37.296', which the section and actions[0] carry. Fix: add '(13.1 FIPS/NDcPP 13.1-37.296)' after the two builds in the summary.
  class: version

#4 · 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers · claim 89328af601 · "summary: 'Names, customer numbers and e-mail addresses were exposed.'"
  The summary reads as the complete list of what could be viewed and leaves out the most sensitive part. cash.ch says 'in einigen Fällen auch Vertrags- und Schadensdokumente', and the body and the takeaway use it. Fix: 'Names, customer numbers and e-mail addresses were exposed, in some cases also contract and claims documents.'
  class: scope

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 3)

Coverage: no whole-run check in a post-fix pass
Claims: 37 in scope, 37 with a verdict row (ok 37)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network
  url_or_quote: "**Exposure:** hosts that started a server with a port and no host argument on a reachable network ([Pluto Security, 2026-12-28](https://pluto.security/blog/cvss-10-in-bytedance/))"
  summary: "The version bound is missing, so the line also counts fixed 1.2.30 installs as reachable from the network. Pluto bounds this exposure to copies with the '::' default: 'On npm, that means mcp-http-server 1.2.0 through 1.2.4, and the command and filesystem servers from 1.2.0 through 1.2.29.' StepSecurity (https://www.stepsecurity.io/blog/bytedance-ui-tars-cve-2026-81735-filesystem-server-escape) says of 1.2.30: 'We started all three with --port and no host, and each listened only on 127.0.0.1.' Fix: 'hosts that started a server on mcp-http-server 1.2.4 or older (command and filesystem servers up to 1.2.29) with a port and no host argument on a reachable network'."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: "7db1db6a02"
  url_or_quote: "record summary: 'after a successful exploit request change every password and secret in sogo.conf and the mail master password'"
  summary: "The record summary keeps only one of the two triggers its section gives ('Then, or if an exposed server's logs fall short, change every password and secret'). Alinto (GHSA-q32f-prv7-wr9v): 'If you do not have enough logs and your server was exposed, we recommend changing these passwords anyway.' Fix: 'after a successful exploit request, or where logs fall short, change ...'."
- code: F11
  category: editorial-advisory
  class: version
  entry: 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass
  url_or_quote: "summary: 'earlier builds and 13.1 FIPS are exposed with any Gateway or AAA virtual server. Run at least 14.1-73.64 or 13.1-64.43 and terminate sessions.'"
  summary: "The summary names 13.1 FIPS as exposed and then gives only the non-FIPS builds (the record summary repeats them). The cited SOCRadar table gives 'NetScaler ADC 13.1 FIPS and NDcPP | 13.1-37.296', which the section and actions[0] carry. Fix: add '(13.1 FIPS/NDcPP 13.1-37.296)' after the two builds in the summary."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers
  claim_id: "89328af601"
  url_or_quote: "summary: 'Names, customer numbers and e-mail addresses were exposed.'"
  summary: "The summary reads as the complete list of what could be viewed and leaves out the most sensitive part. cash.ch says 'in einigen Fällen auch Vertrags- und Schadensdokumente', and the body and the takeaway use it. Fix: 'Names, customer numbers and e-mail addresses were exposed, in some cases also contract and claims documents.'"
```

## Retro

fetch_source.py --grep prints a BrokenPipeError line whenever its output is piped to head; handling SIGPIPE quietly would remove the noise and the doubt whether the grep was cut short.
Claims covering several pages (SOGo, vCenter summaries) still need extra greps beyond the two pre-located passages; otherwise the scope file and review views were cheap to use.
