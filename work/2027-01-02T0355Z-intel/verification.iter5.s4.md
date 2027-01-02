**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T06:01:58Z · ended_at=2027-01-02T06:07:52Z · duration_seconds=354

## Verification report: 2027-01-02T0355Z-intel (iter5.s4, role confirmation)

### F8 Needs more research

#1 · 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data · "**Detection:** (three behavioural lines, no pointer to the published operator addresses)"
  The cited page's step 6 says "Search proxy, firewall and cloud sign-in logs for the two addresses below" and "An rsync or SSH session from any of your hosts to the server, or a token request from the egress address, is worth an incident". The entry omits this compromise check, so a team runs no retro-hunt. Add a Detection item that points to the two operator addresses Lupovis publishes, without the values (as the d0wnp0ur Detection item does for iVerify's hashes). It can replace "The insurer disclosed an incident on cloud-hosted customer support systems on 8 December 2026", which the sourcing note already states (main analysis is 275 words against a bound of 220).
  class: fix

#2 · 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data · "restrict sign-ins by location"
  (low confidence) The page says "Conditional Access for workload identities can block service principal sign-ins from outside named locations outright". The takeaway drops the object, so a reader can take it for user sign-in policies, which do not cover service principals. Fix: "restrict service-principal sign-ins to named locations".
  class: scope

#3 · 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data · "Dataverse bulk reads, with Dataverse activity logging on"
  (low confidence) The page says "Bulk retrieval by an application user, and reads of annotation file bodies, are the patterns here". The third item of the Audit logs line drops "by an application user", which the first two items keep, so a hunt can match every human export. Fix: "Dataverse bulk reads by application users".
  class: scope

### F11 Editorial / less-is-more flags

#4 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "whose automated Keychain, photo and app-container theft bugs keep inert"
  The clause reads as "theft bugs" and is hard to parse. The page says "implementation bugs inside its custom collection wrapper keep automated Keychain, photo and app-container theft inert". Fix: "where implementation bugs keep the automated theft of Keychain items, photos and app containers inert".

#5 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "iVerify asks for 27.3.1 or later, while the flaw the kit enters by is fixed in 27.3."
  After this update the kit has two entry flaws (CVE-2026-132519 fixed in 27.3, CVE-2026-112615 fixed in 27.2), so "the flaw the kit enters by" is stale. The update target is unaffected. Fix: name CVE-2026-132519, the first server's entry flaw.

#6 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "Ohey reports a second server using CVE-2026-112615 and older iOS routed to Coruna or DarkSword."
  The summary can be read as the second server doing the older-iOS routing. The section and change line give it to the first server's infected pages. Fix: "Ohey reports a second server using CVE-2026-112615, and older iOS routed by the first server to Coruna or DarkSword."
  class: attribution

#7 · 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data · "techniques: [T1552.001, T1078.004, T1550.001, T1069.003, T1213.002, T1530, T1119, T1560.001, T1048]"
  The cited page describes account discovery that has no id here: "_IDENTITIES.tsv maps each group to its members" with UPN, mail and job title, which the page maps to T1087.004. Add T1087.004.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 6)

Coverage: no missed angle found
Claims: 37 in scope, 37 with a verdict row (ok 37)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: fix
  entry: 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data
  url_or_quote: '**Detection:** (three behavioural lines, no pointer to the published operator addresses)'
  summary: 'The cited page''s step 6 says "Search proxy, firewall and cloud sign-in logs for the two addresses below" and "An rsync or SSH session from any of your hosts to the server, or a token request from the egress address, is worth an incident". The entry omits this compromise check, so a team runs no retro-hunt. Add a Detection item that points to the two operator addresses Lupovis publishes, without the values (as the d0wnp0ur Detection item does for iVerify''s hashes). It can replace "The insurer disclosed an incident on cloud-hosted customer support systems on 8 December 2026", which the sourcing note already states (main analysis is 275 words against a bound of 220).'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data
  url_or_quote: 'restrict sign-ins by location'
  summary: '(low confidence) The page says "Conditional Access for workload identities can block service principal sign-ins from outside named locations outright". The takeaway drops the object, so a reader can take it for user sign-in policies, which do not cover service principals. Fix: "restrict service-principal sign-ins to named locations".'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data
  url_or_quote: 'Dataverse bulk reads, with Dataverse activity logging on'
  summary: '(low confidence) The page says "Bulk retrieval by an application user, and reads of annotation file bodies, are the patterns here". The third item of the Audit logs line drops "by an application user", which the first two items keep, so a hunt can match every human export. Fix: "Dataverse bulk reads by application users".'
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: 'whose automated Keychain, photo and app-container theft bugs keep inert'
  summary: 'The clause reads as "theft bugs" and is hard to parse. The page says "implementation bugs inside its custom collection wrapper keep automated Keychain, photo and app-container theft inert". Fix: "where implementation bugs keep the automated theft of Keychain items, photos and app containers inert".'
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: 'iVerify asks for 27.3.1 or later, while the flaw the kit enters by is fixed in 27.3.'
  summary: 'After this update the kit has two entry flaws (CVE-2026-132519 fixed in 27.3, CVE-2026-112615 fixed in 27.2), so "the flaw the kit enters by" is stale. The update target is unaffected. Fix: name CVE-2026-132519, the first server''s entry flaw.'
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: 'Ohey reports a second server using CVE-2026-112615 and older iOS routed to Coruna or DarkSword.'
  summary: 'The summary can be read as the second server doing the older-iOS routing. The section and change line give it to the first server''s infected pages. Fix: "Ohey reports a second server using CVE-2026-112615, and older iOS routed by the first server to Coruna or DarkSword."'
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/lupovis-ai-agent-working-files-show-belgian-insurer-data
  url_or_quote: 'techniques: [T1552.001, T1078.004, T1550.001, T1069.003, T1213.002, T1530, T1119, T1560.001, T1048]'
  summary: 'The cited page describes account discovery that has no id here: "_IDENTITIES.tsv maps each group to its members" with UPN, mail and job title, which the page maps to T1087.004. Add T1087.004.'
```

## Retro

Reading the Lupovis and Ohey bodies whole was the main cost; the scope passages cut off inside their dense tables, which carried most version claims.
fetch_source.py --grep piped to head prints a BrokenPipeError line per URL; exiting silently on a closed pipe would keep the output clean.
