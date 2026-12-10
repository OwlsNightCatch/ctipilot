**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T06:07:15Z · ended_at=2026-12-10T06:13:38Z · duration_seconds=383

## Verification report: 2026-12-10T0355Z-intel (iter6.s1, role post-fix)

### Deltas

- iter5 #3 TeamViewer title modality: confirmed fixed, the title now reads 'could allow code execution over a network', matching the bulletin's 'could allow an attacker to execute code' (headline describes the chain's class and asserts no exploitation).
- iter5 #8 F5 'No cited source says how the exploitation was observed or by whom': confirmed fixed; the sentence is in the body, true on all four cited pages (NCSC-NL, CERT-FR, CISA, EUVD say nothing on how or by whom), and K000163963 is a client-rendered shell on a fresh extract this iteration.

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · claim 0312728a5d · "TeamViewer clients: critical vulnerability chain that could allow code execution over a network, fixed in 15.84.7 (CVSS 10.0)"
  (low confidence) the title says the chain is 'fixed in 15.84.7' for 'TeamViewer clients' as a whole, but the bulletin (https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) Fixed versions table gives 15.84.7 only for the Windows/Linux/macOS desktop clients, Portable and Windows ARM; mobile and AR builds are 15.84.325/.419/.326/.322/.425/.317/.316, v15.64 is 15.64.12, v14.7 is 14.7.48883, v13.2 is 13.2.36233/154025/154024. Scope the number ('fixed in 15.84.7 on current desktop clients') or drop it; cves[].fixed already lists every build.
  class: version

#2 · 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · claim 929cde47b9 · "TeamViewer CVE-2026-125690: network code-execution chain fixed in 15.84.7; no exploitation known, details withheld"
  (low confidence) same gap as the title: the bulletin's Fixed versions table gives 15.84.7 for the current desktop clients only, other client families carry different fixed builds (mobile 15.84.3xx/4xx, legacy 15.64.12, 14.7.48883, 13.2.x). Add 'on desktop clients' or drop the version from the headline.
  class: version

### F4 Unsupported / hallucinated facts

#5 · runs/2026-12-10/2026-12-10T0355Z-intel · "Primarschule Wilen (Booba Project claim of 2026-12-09): claim only, held, no press, school site shows no notice."
  (low confidence) the run record's 'Backlog rows' paragraph lists Primarschule Wilen as held, but state/coverage_backlog.md carries no Wilen row (grep count 0; the facts line says 2 open rows, Swiss wastewater and AIM Consulting SA). Either add the held row or say the claim was not carried and nothing was queued.
  class: uncited

### F9 Surface contradiction

#4 · 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet · "The first wave locked operators out of nearly 2,000 MicroLogix controllers"
  (low confidence) Dragos says a first wave 'locked operators out of nearly 2,000 MicroLogix controllers'; the cited Hacker News piece says that July 26-27 wave 'targeted about 1,800 MicroLogix controllers'. The entry uses Dragos's figure without noting the other count (targeted versus locked out may be different populations). Advisory: one clause naming both, or leave as Dragos's own number. Not in the scope file.
  class: count

### F14 Quantifier without source

#3 · 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet · "**Exposure:** any Rockwell controller reachable from the internet is the exposed set, because the tool needs no exploit or credentials"
  (low confidence) Dragos (https://www.dragos.com/blog/turntag-ics-malware-struvite) says 'The controllers it affected were those that adversary could access from the internet' and names MicroLogix 1100/1400 and CompactLogix as hit; it does not say every Rockwell controller is exposed, and the entry's own next sentence relays The Hacker News that TURNTAG fails against CompactLogix with CIP Security enabled. Name the families the page names (MicroLogix 1100/1400, CompactLogix; Dragos's inventory step adds ControlLogix) instead of 'any Rockwell controller'. This clause is not in the scope file.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (shard s1 run-record pass: counts, update-record types, KEV window arithmetic, entity additions and backlog diff checked on disk; two WebSearch spot checks for in-window zero-days and Swiss public-sector incidents surfaced nothing dated inside the window)
Claims: 44 in scope, 44 with a verdict row (F3 2, ok 42)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution
  claim_id: 0312728a5d
  url_or_quote: "TeamViewer clients: critical vulnerability chain that could allow code execution over a network, fixed in 15.84.7 (CVSS 10.0)"
  summary: "(low confidence) the title says the chain is 'fixed in 15.84.7' for 'TeamViewer clients' as a whole, but the bulletin (https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) Fixed versions table gives 15.84.7 only for the Windows/Linux/macOS desktop clients, Portable and Windows ARM; mobile and AR builds are 15.84.325/.419/.326/.322/.425/.317/.316, v15.64 is 15.64.12, v14.7 is 14.7.48883, v13.2 is 13.2.36233/154025/154024. Scope the number ('fixed in 15.84.7 on current desktop clients') or drop it; cves[].fixed already lists every build."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution
  claim_id: 929cde47b9
  url_or_quote: "TeamViewer CVE-2026-125690: network code-execution chain fixed in 15.84.7; no exploitation known, details withheld"
  summary: "(low confidence) same gap as the title: the bulletin's Fixed versions table gives 15.84.7 for the current desktop clients only, other client families carry different fixed builds (mobile 15.84.3xx/4xx, legacy 15.64.12, 14.7.48883, 13.2.x). Add 'on desktop clients' or drop the version from the headline."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet
  url_or_quote: "**Exposure:** any Rockwell controller reachable from the internet is the exposed set, because the tool needs no exploit or credentials"
  summary: "(low confidence) Dragos (https://www.dragos.com/blog/turntag-ics-malware-struvite) says 'The controllers it affected were those that adversary could access from the internet' and names MicroLogix 1100/1400 and CompactLogix as hit; it does not say every Rockwell controller is exposed, and the entry's own next sentence relays The Hacker News that TURNTAG fails against CompactLogix with CIP Security enabled. Name the families the page names (MicroLogix 1100/1400, CompactLogix; Dragos's inventory step adds ControlLogix) instead of 'any Rockwell controller'. This clause is not in the scope file."
- code: F9
  category: surface-contradiction
  class: count
  entry: 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet
  url_or_quote: "The first wave locked operators out of nearly 2,000 MicroLogix controllers"
  summary: "(low confidence) Dragos says a first wave 'locked operators out of nearly 2,000 MicroLogix controllers'; the cited Hacker News piece says that July 26-27 wave 'targeted about 1,800 MicroLogix controllers'. The entry uses Dragos's figure without noting the other count (targeted versus locked out may be different populations). Advisory: one clause naming both, or leave as Dragos's own number. Not in the scope file."
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: runs/2026-12-10/2026-12-10T0355Z-intel
  url_or_quote: "Primarschule Wilen (Booba Project claim of 2026-12-09): claim only, held, no press, school site shows no notice."
  summary: "(low confidence) the run record's 'Backlog rows' paragraph lists Primarschule Wilen as held, but state/coverage_backlog.md carries no Wilen row (grep count 0; the facts line says 2 open rows, Swiss wastewater and AIM Consulting SA). Either add the held row or say the claim was not carried and nothing was queued."
```

## Retro

Scope file was complete and the page-by-page layout worked; only the F5 and TeamViewer bodies needed a second look (full extract read instead of grep because the claim text depended on a whole table).
Out-of-scope clauses of an entry (Dragos Exposure, THN count) only surface by reading the whole entry; a note on whether findings outside the scope rows are wanted would save a decision.
none for tooling
