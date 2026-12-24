**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T04:53:57Z · ended_at=2026-12-24T05:01:23Z · duration_seconds=446

## Verification report: 2026-12-24T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim e17c58b254 · "one runs operating-system commands without login"
  Headline states the impact flatly. Six Apart says the flaw "could allow arbitrary OS commands to be executed" (movabletype.org mt-932) and JVN73624238 says "arbitrary OS commands may be executed"; reports of attacks do not say what they reached. Write "one may let an unauthenticated attacker run operating-system commands".
  class: modality

#2 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim 399a5a519f · "Upgrade to 9.3.3, 9.0.13 or 8.8.9 (Premium 2.21), or delete mt-wizard.cgi and disable or restrict the Data API."
  The summary offers the workaround as an equal alternative and drops mt.cgi. mt-933 calls the steps "temporary mitigation steps", says "upgrading to the latest version is the only way to fully resolve the issues" and also restricts the Admin Panel (mt.cgi), so CVE-2026-139968 stays reachable through it. Write "Upgrade ...; until then delete mt-wizard.cgi and disable or restrict the Data API and mt.cgi". The same summary's "hidden data exposed" should keep "could be retrieved".
  class: fix

#3 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim 1d4764ad32 · "CVE-2026-144980 lets an unauthenticated party retrieve hidden information through Data API list endpoints, again with attacks observed ([JVN, 2026-12-22](https://jvn.jp/en/jp/JVN87281170/); CVSS 3.0 7.5)"
  JVN87281170 never mentions the Data API or list endpoints (raw page grepped) and says "Sensitive information may be obtained by a remote unauthenticated attacker". Cite movabletype.org mt-933 ("hidden information could be retrieved via Data API list endpoints") for that part, and write "could let" instead of "lets".
  class: modality

#4 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim 2417482303 · "Until then delete mt-wizard.cgi and disable mt-data-api.cgi or limit it and mt.cgi to trusted addresses ... ([JPCERT/CC, 2026-12-22](https://www.jpcert.or.jp/english/at/2026/at260042.html))"
  JPCERT-AT-2026-0042 covers only the 2026-12-22 flaws and never mentions mt-wizard.cgi (raw page grepped); its mitigations are "Disable the Data API" and "Restrict access to mt.cgi and mt-data-api.cgi". Cite movabletype.org mt-932 after "delete mt-wizard.cgi".
  class: fix

#5 · 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland · claim 23de23c31c · "take offline the internet-facing services that need not run over the holidays and limit access from abroad (geo-blocking or an allow-list) on the rest, as Geneva, Solothurn and the two Basel cantons are doing."
  Basel-Stadt only geo-blocks: its release (bs.ch, 2026-12-22) says "Geoblocking-Massnahme ... Aus der Schweiz sind die Online-Dienste erreichbar" and RTS says Basel-Stadt and Jura "ont restreint l'accès à des services en ligne depuis l'étranger"; no cited page says it takes services offline. Write "as Geneva, Solothurn and Basel-Landschaft are doing" (Basel-Stadt restricts foreign access only). The entry summary's "or" is already correct.
  class: actions

### F4 Unsupported / hallucinated facts

#6 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim 9522071450 · "event_date: "2026-12-23""
  2026-12-23 is the date of CISA's KEV alert, a corroborating source. The primary advisory movabletype.org mt-933 is "Posted December 22, 2026" (mt-932 is 2026-12-01). The store keeps the advisory date when CISA lists later (e.g. 2026-12-09 entries with 2026-12-10 alerts). Set event_date to 2026-12-22.
  class: date

### F5 Claims missing inline citation

#7 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim 6fb107aa18 · "**Defender takeaway:** upgrade now to 9.3.3, 9.0.13 or 8.8.9 (Premium 2.21)."
  No body sentence cites the fixed versions, and the paragraph's only citation (JPCERT/CC) does not carry Premium 2.21. Cite JVN87281170 or sixapart.jp 22-1100 (both list 9.3.3 / 9.0.13 / 8.8.9 and Premium 2.21) on that sentence.
  class: uncited

### F8 Needs more research

#8 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · "Alfasado's PowerCMS is also affected by CVE-2026-125615 ([JVN, 2026-12-09](https://jvn.jp/en/jp/JVN47533099/))."
  The cited JVN page gives what a PowerCMS operator needs and the entry drops it: affected "7.2 and earlier", "6.84 and earlier", "5.44 and earlier" (plus Cloud and unsupported 4 series and older; Cloud's mt-wizard.cgi already disabled) and the fix "Delete mt-wizard.cgi". The entry lists PowerCMS in affected_products, but no line or action gives its versions or remedy (actions[0] upgrades Movable Type only). Add them to Exposure and the takeaway.
  class: version

### F11 Editorial / less-is-more flags

#9 · 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland · "keeping those that must be available round the clock out of more than 200"
  Hard to parse: the 200 are online procedures (RTS: "les plus de 200 démarches"), but the sentence attaches them to web pages, applications and procedures. Write "of its more than 200 online procedures, it keeps those that must be available around the clock".
  class: scope

#10 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · "Search web access logs for requests to mt-wizard.cgi"
  The compromise-check action covers only one of the two exploited flaws. For CVE-2026-144980 Six Apart asks for the same log check on mt-data-api.cgi (sixapart.jp 22-1100), which the Detection line names. Extend this action to both scripts.
  class: actions

### Verdict

NEEDS_FIXES (truth: 6, editorial: 2, advisory: 2)

Coverage: no missed angle found (the Aargau holiday restriction is the one in-window cantonal item left out; the run record discloses it as an unverified gap)
Claims: 34 in scope, 34 with a verdict row (F3 5, F4 1, F5 1, ok 27)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "e17c58b254"
  url_or_quote: "one runs operating-system commands without login"
  summary: "Headline states the impact flatly. Six Apart says the flaw \"could allow arbitrary OS commands to be executed\" (movabletype.org mt-932) and JVN73624238 says \"arbitrary OS commands may be executed\"; reports of attacks do not say what they reached. Write \"one may let an unauthenticated attacker run operating-system commands\"."
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "399a5a519f"
  url_or_quote: "Upgrade to 9.3.3, 9.0.13 or 8.8.9 (Premium 2.21), or delete mt-wizard.cgi and disable or restrict the Data API."
  summary: "The summary offers the workaround as an equal alternative and drops mt.cgi. mt-933 calls the steps \"temporary mitigation steps\", says \"upgrading to the latest version is the only way to fully resolve the issues\" and also restricts the Admin Panel (mt.cgi), so CVE-2026-139968 stays reachable through it. Write \"Upgrade ...; until then delete mt-wizard.cgi and disable or restrict the Data API and mt.cgi\". The same summary's \"hidden data exposed\" should keep \"could be retrieved\"."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "1d4764ad32"
  url_or_quote: "CVE-2026-144980 lets an unauthenticated party retrieve hidden information through Data API list endpoints, again with attacks observed ([JVN, 2026-12-22](https://jvn.jp/en/jp/JVN87281170/); CVSS 3.0 7.5)"
  summary: "JVN87281170 never mentions the Data API or list endpoints (raw page grepped) and says \"Sensitive information may be obtained by a remote unauthenticated attacker\". Cite movabletype.org mt-933 (\"hidden information could be retrieved via Data API list endpoints\") for that part, and write \"could let\" instead of \"lets\"."
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "2417482303"
  url_or_quote: "Until then delete mt-wizard.cgi and disable mt-data-api.cgi or limit it and mt.cgi to trusted addresses ... ([JPCERT/CC, 2026-12-22](https://www.jpcert.or.jp/english/at/2026/at260042.html))"
  summary: "JPCERT-AT-2026-0042 covers only the 2026-12-22 flaws and never mentions mt-wizard.cgi (raw page grepped); its mitigations are \"Disable the Data API\" and \"Restrict access to mt.cgi and mt-data-api.cgi\". Cite movabletype.org mt-932 after \"delete mt-wizard.cgi\"."
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
  claim_id: "23de23c31c"
  url_or_quote: "take offline the internet-facing services that need not run over the holidays and limit access from abroad (geo-blocking or an allow-list) on the rest, as Geneva, Solothurn and the two Basel cantons are doing."
  summary: "Basel-Stadt only geo-blocks: its release (bs.ch, 2026-12-22) says \"Geoblocking-Massnahme ... Aus der Schweiz sind die Online-Dienste erreichbar\" and RTS says Basel-Stadt and Jura \"ont restreint l'accès à des services en ligne depuis l'étranger\"; no cited page says it takes services offline. Write \"as Geneva, Solothurn and Basel-Landschaft are doing\" (Basel-Stadt restricts foreign access only). The entry summary's \"or\" is already correct."
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "9522071450"
  url_or_quote: "event_date: \"2026-12-23\""
  summary: "2026-12-23 is the date of CISA's KEV alert, a corroborating source. The primary advisory movabletype.org mt-933 is \"Posted December 22, 2026\" (mt-932 is 2026-12-01). The store keeps the advisory date when CISA lists later (e.g. 2026-12-09 entries with 2026-12-10 alerts). Set event_date to 2026-12-22."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "6fb107aa18"
  url_or_quote: "**Defender takeaway:** upgrade now to 9.3.3, 9.0.13 or 8.8.9 (Premium 2.21)."
  summary: "No body sentence cites the fixed versions, and the paragraph's only citation (JPCERT/CC) does not carry Premium 2.21. Cite JVN87281170 or sixapart.jp 22-1100 (both list 9.3.3 / 9.0.13 / 8.8.9 and Premium 2.21) on that sentence."
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  url_or_quote: "Alfasado's PowerCMS is also affected by CVE-2026-125615 ([JVN, 2026-12-09](https://jvn.jp/en/jp/JVN47533099/))."
  summary: "The cited JVN page gives what a PowerCMS operator needs and the entry drops it: affected \"7.2 and earlier\", \"6.84 and earlier\", \"5.44 and earlier\" (plus Cloud and unsupported 4 series and older; Cloud's mt-wizard.cgi already disabled) and the fix \"Delete mt-wizard.cgi\". The entry lists PowerCMS in affected_products, but no line or action gives its versions or remedy (actions[0] upgrades Movable Type only). Add them to Exposure and the takeaway."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
  url_or_quote: "keeping those that must be available round the clock out of more than 200"
  summary: "Hard to parse: the 200 are online procedures (RTS: \"les plus de 200 démarches\"), but the sentence attaches them to web pages, applications and procedures. Write \"of its more than 200 online procedures, it keeps those that must be available around the clock\"."
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  url_or_quote: "Search web access logs for requests to mt-wizard.cgi"
  summary: "The compromise-check action covers only one of the two exploited flaws. For CVE-2026-144980 Six Apart asks for the same log check on mt-data-api.cgi (sixapart.jp 22-1100), which the Detection line names. Extend this action to both scripts."
```

## Retro

news-seen.tsv stores headlines as sorted word bags, so the missed-angle check took many greps; a list of in-window titles with no disposition would make check 20 much cheaper.
coverage_lookup.py check "W3C" prints NO MATCH although entry 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code exists; a title or slug match would save a second search.
none beyond these
