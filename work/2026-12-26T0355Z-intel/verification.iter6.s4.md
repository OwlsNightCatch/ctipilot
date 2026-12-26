**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:47:58Z · ended_at=2026-12-26T05:51:01Z · duration_seconds=183

## Verification report: 2026-12-26T0355Z-intel (iter6.s4, role confirmation)

### F11 Editorial / less-is-more flags

#1 · 2026-12-26/adminer-unauthenticated-remote-code-execution-through · "Processes on the host started by the web server."
  The advisory shows the attack under 'Apache mod_php and with nginx and php-fpm', and its proof of concept serves Adminer with 'php -S': under php-fpm the command is a child of php-fpm, not of the web server, so a parent-process rule on nginx misses it. Suggested wording: 'Shells or other commands started by the PHP or web-server process that serves Adminer.'

#2 · 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · "https://status.zerotier.com/api/posts/PEAUZTB"
  (low confidence) The cited primary is the status page's JSON endpoint, so a reader who clicks gets escaped JSON. CyberInsider links the readable notice at https://status.zerotier.com/posts/details/PEAUZTB (fetched: a script-rendered page whose raw HTML lacks the notice text, so I could not confirm the rendered content). Switch only if the quote gate can still read it; otherwise keep the API URL.

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 35 in scope, 35 with a verdict row (ok 35)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/adminer-unauthenticated-remote-code-execution-through
  url_or_quote: "Processes on the host started by the web server."
  summary: "The advisory shows the attack under 'Apache mod_php and with nginx and php-fpm', and its proof of concept serves Adminer with 'php -S': under php-fpm the command is a child of php-fpm, not of the web server, so a parent-process rule on nginx misses it. Suggested wording: 'Shells or other commands started by the PHP or web-server process that serves Adminer.'"
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be
  url_or_quote: "https://status.zerotier.com/api/posts/PEAUZTB"
  summary: "(low confidence) The cited primary is the status page's JSON endpoint, so a reader who clicks gets escaped JSON. CyberInsider links the readable notice at https://status.zerotier.com/posts/details/PEAUZTB (fetched: a script-rendered page whose raw HTML lacks the notice text, so I could not confirm the rendered content). Switch only if the quote gate can still read it; otherwise keep the API URL."
```

## Retro

Scope passages and the four cached pages covered every claim; the only extra read was the human-readable ZeroTier notice, which is a script shell.
A fetch_source recipe that resolves status.zerotier.com/posts/details/<id> to its JSON would let entries cite the readable URL and keep the quote gate working.
