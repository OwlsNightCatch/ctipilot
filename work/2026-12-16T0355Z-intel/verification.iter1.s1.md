**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:00:52Z · ended_at=2026-12-16T05:10:41Z · duration_seconds=589

## Verification report: 2026-12-16T0355Z-intel (iter1.s1, role first)

### F2 Generic URLs

#7 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  (low confidence) The body, section and sources[] cite the whole KEV catalogue feed (1,828 records) for a one-record fact. CISA's per-day alert https://www.cisa.gov/news-events/alerts/2026/12/15/cisa-adds-two-known-exploited-vulnerabilities-catalog is a specific page; WebFetch read it this pass (title "CISA Adds Two Known Exploited Vulnerabilities to Catalog", Release Date December 15, 2026, lists "CVE-2026-123903 Broadcom VMware vCenter Server Improper Authentication Vulnerability"). The feed is an accepted store convention (16 entries) and the gate passes it, so this is advisory.

### F3 Citation does not support the claim

#1 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · claim 523c4cc457 · "vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix it; the advisory also fixes ESX I/O filter flaws CVE-2026-123910 and CVE-2026-123911 (9.8 each) that give code execution from network access."
  Broadcom's advisory (https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626, sections for CVE-2026-123910 and -123911) says "A malicious actor with network access to ESX may execute code on the host." The summary states it flat ("give code execution"), which the impact-statement rule makes F3 on every surface. Write "that may let an attacker with network access execute code on the host".
  class: modality

#2 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · claim a20ff8da21 · "because CVE-2026-123910 and CVE-2026-123911 give code execution from network access and the restriction resolves only a small portion of the advisory's issues"
  Same advisory wording: "A malicious actor with network access to ESX may execute code on the host." The action states it flat. Use "may let an attacker with network access execute code on the host". Advisory note: the TCP 9080 and KB463535 specifics could not be re-read this pass (the KB is a client-rendered shell and a sign-in wall on every transport); they rest on the 2026-11-25 read recorded in work/2026-11-25T0356Z-intel/deepread.A.md rows 55-57.
  class: modality

#3 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · claim d41b72d4a0 · "CISA's catalogue listing carries none of these details."
  The KEV record (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) says an unauthenticated attacker can "perform unauthorized privileged directory operations, potentially allowing administrator account creation and access to sensitive vCenter SSO information." Administrator creation and SSO access are two of the details the paragraph lists. Narrow to what the listing lacks: "CISA's listing names no victim, actor, technique or key theft and describes administrator creation only as a possible outcome".
  class: scope

#5 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 0b8732bf69 · "a minimal User-Agent that no real browser sends and no further headers"
  (low confidence) ReversingLabs (https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals) says every request has "exactly this header set and nothing else": Host, User-Agent: Mozilla/5.0, Connection: close, plus X-Cmd in one script mode, and that "There are no Accept, Accept-Language, Accept-Encoding, or Cookie headers." "No further headers" is wider than that and would mislead a log rule. Say "no Accept, Accept-Language, Accept-Encoding or Cookie headers".
  class: scope

### F4 Unsupported / hallucinated facts

#4 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · claim 5b9521b26a · "the exploitation details are Hive Pro's alone, from its own investigation, with no victim named beyond a Japanese organisation"
  The Hive Pro page (read whole) says nothing about how it obtained the details: no mention of its own investigation, telemetry or a honeypot. It gives only "Targeted country Japan" and "the Asia-Pacific region", and names no organisation. Rewrite to "the exploitation details rest on Hive Pro's advisory alone, which does not say how it obtained them and names no victim beyond the target country, Japan".
  class: scope

#8 · runs/2026-12-16/2026-12-16T0355Z-intel.md · "borderline-drop: FortiManager FG-IR-26-290 indicator-file pattern and Scalingo SSB-2026-009 — advisory-only, no exploitation. Reopen on exploitation."
  Scalingo's bulletin (https://doc.scalingo.com/security/bulletins/ssb-2026-009-fr, 2026-12-15) is a confirmed breach, not an advisory: "Nous avons confirmé un accès non autorisé à notre infrastructure de production osc-fr1" and "L'attaquant a copié des secrets présents dans les variables d'environnement", with a customer's databases exported and about 1,500 people concerned. The FortiManager flaw CVE-2026-147577 is itself exploited in the wild per its entry. The note's reason is false for Scalingo and loosely worded for FortiManager; give the real reason (no constituency nexus, or whatever was decided).

### F9 Surface contradiction

#6 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · "CVSS 9.3 in Workstation and Fusion and 8.4 in ESX ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626))"
  The advisory matrix prints 8.4 for CVE-2026-123912 on ESX, but the co-cited Broadcom questions and answers (github vmsa-2026-0011 README) say "9.3 for Workstation and Fusion, and 8.5 for ESX". The pre-fire body named this disagreement ("the questions and answers score CVE-2026-123912 at 8.5 for ESX where the response matrix prints 8.4"); this fire's edit deleted the sentence, so the entry now resolves it silently. Restore one clause saying the two Broadcom documents differ and that the advisory's 8.4 is used.

### F10 Missed angles

#9 · runs/2026-12-16/2026-12-16T0355Z-intel.md · "Scalingo SSB-2026-009 (S4#6 in the findings digest, victim-confirmed, 2026-12-15)"
  A victim-confirmed compromise of a French PaaS production region with theft of environment-variable and source-code secrets (the bulletin names AI-service keys among the search criteria) and a customer-rotation instruction is in-window and not in the store (coverage_lookup entity "Scalingo": NO MATCH). It was dropped on a reason the bulletin contradicts. Reconsider as a routine or notable incident on the transferable lesson (rotate platform-held secrets after a PaaS compromise). Search: Scalingo SSB-2026-009 osc-fr1 accès non autorisé secrets.

#10 · runs/2026-12-16/2026-12-16T0355Z-intel.md · "Backlog: the Swiss wastewater plant row stays held to 2026-12-21, no new detail."
  state/coverage_backlog.md row 2026-12-07 says "No hold condition: the next fire publishes or strikes it, expiry 2026-12-21" and the file header requires every later fire to publish the row or move it to Struck. This fire neither published nor struck a confirmed Swiss critical-infrastructure incident (communal wastewater plant, damage CHF 60,000 to 80,000) that the row itself says v4.79 keeps as a routine entry. Publish it as a routine entry or strike it with a reason. Search: Kläranlage Schweiz Cyberangriff 80'000 Franken Schaden (20min.ch story linked in the row).

### F11 Editorial / less-is-more flags

#11 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · "the second Directory Service authentication bypass in VMSA-2026-0011"
  Reads as if VMSA-2026-0011 holds two Directory Service bypasses; it holds one (CVE-2026-123903; -123905 to -123907 are vmdir denial-of-service flaws) and the "second" is relative to CVE-2026-123890 in VMSA-2026-0009 (README: "CVE-2026-123903 is a new and distinct issue"). Say "the second after CVE-2026-123890".

#12 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "Censys and ReversingLabs add that a 404 does not show a server is patched and give request markers for IIS logs"
  Record summary (claim 8472688eb9) credits both vendors with both points; the section and pages give the 404 point to Censys only (the ReversingLabs page does not mention 404) and the request markers to ReversingLabs. Split the attribution.

#13 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "Switzerland is not named in the lists the press reports, and ESET did not say how many servers the worm has infected"
  The Hacker News prints only part of each list ("among others", "and more"), so a Swiss reader can take false comfort from the first half, and "ESET did not say" rests on a relay of ESET's X posts. Say the report prints only part of the lists and that The Hacker News's account gives no infection count (claim c619d8a8e7).

#14 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · "techniques: [T1190, T1611, T1136, T1552.004]"
  Hive Pro describes offline cracking of the stolen SRP verifiers ("ran offline cracking with common wordlists") and the entry's section repeats it, with no T1110.002 (Password Cracking, active in the ATT&CK data). Add it or leave the cracking out of the section.

### Verdict

NEEDS_FIXES (truth: 5, editorial: 3, advisory: 6)

Coverage: 2 F10 findings (Scalingo SSB-2026-009 breach dropped on a false reason; wastewater backlog row neither published nor struck); no other missed angle found
Claims: 40 in scope, 40 with a verdict row (F3 4, F4 1, ok 34, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  claim_id: 523c4cc457
  url_or_quote: vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix it; the advisory also fixes ESX I/O filter flaws CVE-2026-123910 and CVE-2026-123911 (9.8 each) that give code execution from network access.
  summary: Broadcom's advisory (https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626, sections for CVE-2026-123910 and -123911) says "A malicious actor with network access to ESX may execute code on the host." The summary states it flat ("give code execution"), which the impact-statement rule makes F3 on every surface. Write "that may let an attacker with network access execute code on the host".
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  claim_id: a20ff8da21
  url_or_quote: because CVE-2026-123910 and CVE-2026-123911 give code execution from network access and the restriction resolves only a small portion of the advisory's issues
  summary: 'Same advisory wording: "A malicious actor with network access to ESX may execute code on the host." The action states it flat. Use "may let an attacker with network access execute code on the host". Advisory note: the TCP 9080 and KB463535 specifics could not be re-read this pass (the KB is a client-rendered shell and a sign-in wall on every transport); they rest on the 2026-11-25 read recorded in work/2026-11-25T0356Z-intel/deepread.A.md rows 55-57.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  claim_id: d41b72d4a0
  url_or_quote: CISA's catalogue listing carries none of these details.
  summary: 'The KEV record (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) says an unauthenticated attacker can "perform unauthorized privileged directory operations, potentially allowing administrator account creation and access to sensitive vCenter SSO information." Administrator creation and SSO access are two of the details the paragraph lists. Narrow to what the listing lacks: "CISA''s listing names no victim, actor, technique or key theft and describes administrator creation only as a possible outcome".'
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  claim_id: 5b9521b26a
  url_or_quote: the exploitation details are Hive Pro's alone, from its own investigation, with no victim named beyond a Japanese organisation
  summary: 'The Hive Pro page (read whole) says nothing about how it obtained the details: no mention of its own investigation, telemetry or a honeypot. It gives only "Targeted country Japan" and "the Asia-Pacific region", and names no organisation. Rewrite to "the exploitation details rest on Hive Pro''s advisory alone, which does not say how it obtained them and names no victim beyond the target country, Japan".'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 0b8732bf69
  url_or_quote: a minimal User-Agent that no real browser sends and no further headers
  summary: '(low confidence) ReversingLabs (https://www.reversinglabs.com/blog/threat-bulletin-additional-nemesiis-detection-signals) says every request has "exactly this header set and nothing else": Host, User-Agent: Mozilla/5.0, Connection: close, plus X-Cmd in one script mode, and that "There are no Accept, Accept-Language, Accept-Encoding, or Cookie headers." "No further headers" is wider than that and would mislead a log rule. Say "no Accept, Accept-Language, Accept-Encoding or Cookie headers".'
- code: F9
  category: surface-contradiction
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  url_or_quote: CVSS 9.3 in Workstation and Fusion and 8.4 in ESX ([Broadcom, 2026-11-24](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39626))
  summary: The advisory matrix prints 8.4 for CVE-2026-123912 on ESX, but the co-cited Broadcom questions and answers (github vmsa-2026-0011 README) say "9.3 for Workstation and Fusion, and 8.5 for ESX". The pre-fire body named this disagreement ("the questions and answers score CVE-2026-123912 at 8.5 for ESX where the response matrix prints 8.4"); this fire's edit deleted the sentence, so the entry now resolves it silently. Restore one clause saying the two Broadcom documents differ and that the advisory's 8.4 is used.
- code: F2
  category: generic-url
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  url_or_quote: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  summary: (low confidence) The body, section and sources[] cite the whole KEV catalogue feed (1,828 records) for a one-record fact. CISA's per-day alert https://www.cisa.gov/news-events/alerts/2026/12/15/cisa-adds-two-known-exploited-vulnerabilities-catalog is a specific page; WebFetch read it this pass (title "CISA Adds Two Known Exploited Vulnerabilities to Catalog", Release Date December 15, 2026, lists "CVE-2026-123903 Broadcom VMware vCenter Server Improper Authentication Vulnerability"). The feed is an accepted store convention (16 entries) and the gate passes it, so this is advisory.
- code: F4
  category: hallucinated-fact
  entry: runs/2026-12-16/2026-12-16T0355Z-intel.md
  url_or_quote: 'borderline-drop: FortiManager FG-IR-26-290 indicator-file pattern and Scalingo SSB-2026-009 — advisory-only, no exploitation. Reopen on exploitation.'
  summary: 'Scalingo''s bulletin (https://doc.scalingo.com/security/bulletins/ssb-2026-009-fr, 2026-12-15) is a confirmed breach, not an advisory: "Nous avons confirmé un accès non autorisé à notre infrastructure de production osc-fr1" and "L''attaquant a copié des secrets présents dans les variables d''environnement", with a customer''s databases exported and about 1,500 people concerned. The FortiManager flaw CVE-2026-147577 is itself exploited in the wild per its entry. The note''s reason is false for Scalingo and loosely worded for FortiManager; give the real reason (no constituency nexus, or whatever was decided).'
- code: F10
  category: missed-angle
  entry: runs/2026-12-16/2026-12-16T0355Z-intel.md
  url_or_quote: Scalingo SSB-2026-009 (S4#6 in the findings digest, victim-confirmed, 2026-12-15)
  summary: 'A victim-confirmed compromise of a French PaaS production region with theft of environment-variable and source-code secrets (the bulletin names AI-service keys among the search criteria) and a customer-rotation instruction is in-window and not in the store (coverage_lookup entity "Scalingo": NO MATCH). It was dropped on a reason the bulletin contradicts. Reconsider as a routine or notable incident on the transferable lesson (rotate platform-held secrets after a PaaS compromise). Search: Scalingo SSB-2026-009 osc-fr1 accès non autorisé secrets.'
- code: F10
  category: missed-angle
  entry: runs/2026-12-16/2026-12-16T0355Z-intel.md
  url_or_quote: 'Backlog: the Swiss wastewater plant row stays held to 2026-12-21, no new detail.'
  summary: 'state/coverage_backlog.md row 2026-12-07 says "No hold condition: the next fire publishes or strikes it, expiry 2026-12-21" and the file header requires every later fire to publish the row or move it to Struck. This fire neither published nor struck a confirmed Swiss critical-infrastructure incident (communal wastewater plant, damage CHF 60,000 to 80,000) that the row itself says v4.79 keeps as a routine entry. Publish it as a routine entry or strike it with a reason. Search: Kläranlage Schweiz Cyberangriff 80''000 Franken Schaden (20min.ch story linked in the row).'
- code: F11
  category: editorial-advisory
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  url_or_quote: the second Directory Service authentication bypass in VMSA-2026-0011
  summary: 'Reads as if VMSA-2026-0011 holds two Directory Service bypasses; it holds one (CVE-2026-123903; -123905 to -123907 are vmdir denial-of-service flaws) and the "second" is relative to CVE-2026-123890 in VMSA-2026-0009 (README: "CVE-2026-123903 is a new and distinct issue"). Say "the second after CVE-2026-123890".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: Censys and ReversingLabs add that a 404 does not show a server is patched and give request markers for IIS logs
  summary: Record summary (claim 8472688eb9) credits both vendors with both points; the section and pages give the 404 point to Censys only (the ReversingLabs page does not mention 404) and the request markers to ReversingLabs. Split the attribution.
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: Switzerland is not named in the lists the press reports, and ESET did not say how many servers the worm has infected
  summary: The Hacker News prints only part of each list ("among others", "and more"), so a Swiss reader can take false comfort from the first half, and "ESET did not say" rests on a relay of ESET's X posts. Say the report prints only part of the lists and that The Hacker News's account gives no infection count (claim c619d8a8e7).
- code: F11
  category: editorial-advisory
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  url_or_quote: 'techniques: [T1190, T1611, T1136, T1552.004]'
  summary: Hive Pro describes offline cracking of the stolen SRP verifiers ("ran offline cracking with common wordlists") and the entry's section repeats it, with no T1110.002 (Password Cracking, active in the ATT&CK data). Add it or leave the cracking out of the section.
```

## Retro

The KB463535 page (cited for TCP 9080) is a client-rendered shell and a sign-in wall on every rung, so its claims need a stored quote in the cache or a note; none exists in this fire's quote-bodies.
Scope passages for claims whose page is not cached (the 6 uncached, and absence claims) were word-overlap picks from unrelated pages; a pointer to the right page for the three release-notes claims would have saved reads.
None else: the page-by-page walk and the review view made the two updated entries cheap to read.
