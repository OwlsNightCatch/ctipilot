**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:38:29Z · ended_at=2026-12-28T05:42:50Z · duration_seconds=261

## Verification report: 2026-12-28T0355Z-intel (iter4.s4, role confirmation)

### F8 Needs more research

#1 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "if one must stay up, block POST requests to /api/tickets and /api/kbarticle/vote at a web application firewall"
  The WAF stopgap drops the condition under which it holds. Field Effect (cited, fieldeffect.com/blog/halo2shell-could-compromise-windows-servers) says "Verify that the rules actively block requests rather than only logging them, and that variations in URL capitalization cannot bypass enforcement." Huntress gives the exploit request as POST /api/Tickets (capital T), as the entry's own second action and Detection line do, so a case-sensitive rule on /api/tickets typed from this action lets the chain through. Fix: in actions[0] require the rule to be in block mode and to match any capitalisation (Field Effect also says to stop direct access to the server that bypasses the WAF).
  class: actions

#2 · 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce · "and Danfoss will remove the option to disable Strict mode"
  The clause tells a team nothing to do and leaves out the step it can take now. The advisory (dsa-2026-12-01) lists under Mitigations "Configure the units to Strict mode, which ensures higher security levels on the product", and neither the section nor any other part of the entry says to set it. That decides what to do for units not yet on 5.5.2. Fix: replace the clause in the 2026-12-28 section, and in the record summary, with wording such as "and lists setting units to Strict mode as a mitigation, an option it will stop customers from disabling".

### F11 Editorial / less-is-more flags

#3 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "techniques: [T1190, T1098, T1059.001, T1134.001, T1070.004]"
  T1059.003 (Windows command shell) is a described behaviour with no id: Huntress says the payload gets the renderer "to launch `cmd.exe` and a staged PowerShell script", and the entry's Detection and Triage lines name cmd.exe.

#4 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "The INC ransomware gang has claimed the attack and threatened to publish the data unless paid"
  (low confidence) The registry holds actor:inc-ransom (aliases INC, Lynx), and this section names INC as claiming the Omaha attack, but entities carries no such key (the record fields are sources and body). Add the key with "entities" in the record fields if a gang's own claim is enough to list the entry on the actor page; otherwise leave it.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 2)

Coverage: no missed angle found in this shard (whole-run coverage checks belong to s1)
Claims: 36 in scope, 36 with a verdict row (ok 36)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: "if one must stay up, block POST requests to /api/tickets and /api/kbarticle/vote at a web application firewall"
  summary: 'The WAF stopgap drops the condition under which it holds. Field Effect (cited, fieldeffect.com/blog/halo2shell-could-compromise-windows-servers) says "Verify that the rules actively block requests rather than only logging them, and that variations in URL capitalization cannot bypass enforcement." Huntress gives the exploit request as POST /api/Tickets (capital T), as the entry''s own second action and Detection line do, so a case-sensitive rule on /api/tickets typed from this action lets the chain through. Fix: in actions[0] require the rule to be in block mode and to match any capitalisation (Field Effect also says to stop direct access to the server that bypasses the WAF).'
- code: F8
  category: needs-more-research
  entry: 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce
  url_or_quote: "and Danfoss will remove the option to disable Strict mode"
  summary: 'The clause tells a team nothing to do and leaves out the step it can take now. The advisory (dsa-2026-12-01) lists under Mitigations "Configure the units to Strict mode, which ensures higher security levels on the product", and neither the section nor any other part of the entry says to set it. That decides what to do for units not yet on 5.5.2. Fix: replace the clause in the 2026-12-28 section, and in the record summary, with wording such as "and lists setting units to Strict mode as a mitigation, an option it will stop customers from disabling".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: "techniques: [T1190, T1098, T1059.001, T1134.001, T1070.004]"
  summary: 'T1059.003 (Windows command shell) is a described behaviour with no id: Huntress says the payload gets the renderer "to launch `cmd.exe` and a staged PowerShell script", and the entry''s Detection and Triage lines name cmd.exe.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: "The INC ransomware gang has claimed the attack and threatened to publish the data unless paid"
  summary: '(low confidence) The registry holds actor:inc-ransom (aliases INC, Lynx), and this section names INC as claiming the Omaha attack, but entities carries no such key (the record fields are sources and body). Add the key with "entities" in the record fields if a gang''s own claim is enough to list the entry on the actor page; otherwise leave it.'
```

## Retro

The Halo status page's cached extract is a later fetch with no per-update timestamps; the 04:31 UTC update was found only in the .url.txt copy, after a manual tag strip.
The scope passages for the WAF action did not surface Field Effect's capitalisation condition; reading the three short secondary pages whole was what found it.
