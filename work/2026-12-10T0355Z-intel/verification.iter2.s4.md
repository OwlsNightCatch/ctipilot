**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T05:26:06Z · ended_at=2026-12-10T05:33:56Z · duration_seconds=470

## Verification report: 2026-12-10T0355Z-intel (iter2.s4, role post-fix)

### Deltas

- 7 (Nestlé guest accounts): confirmed fixed. Exposure now reads 'may be among the records the groups claim'; BleepingComputer says only that the samples include external guest accounts.
- 8 (registry actor:emperador Holcim clause): confirmed fixed. coverage_lookup shows the registry summary with no Holcim clause.
- 11 (T1087.004, declined): still weakly supported, restated as a low-confidence F4 with T1657 (extortion, which the pages state) as the mapping the pages do support.
- 31 (T1059.006 / THN): confirmed fixed. The Hacker News (dated 2026-12-09) says 'small Python tool'; T1565.001 is supported by 'overwrite the values'.
- 32 (Dragos sourcing_note): confirmed fixed; matches the post's xOT customers wording and the THN relay.
- 33 (Dragos takeaway): confirmed fixed; limited to reachability, communicating sources and a known-good record, all on the post.
- 34 (Dragos exposure/detection): applied and verified (models, cellular sites, CIP Security via THN, changed passwords and IPs); one further THN detail is still dropped, the altered tag classes (F8 raised).
- 39 (F5 CNA record): partially fixed as stated; TMM data-plane impact and EoTS caveat verified on EUVD. The iRule workaround text ('Contact F5 support for an iRule mitigation') is only on the CVE record API, so 'F5's mitigation' stays unspecific; accepted.
- 40 (F5 exploited since): confirmed fixed; EUVD prints 'Exploited since Dec 9, 2026', KEV added 2026-12-09, entry wording matches.

### F3 Citation does not support the claim

#1 · 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador · claim 18b87fb11d · "Nestlé has not confirmed data theft or said how the intruders got in."
  BleepingComputer (https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/) says only 'Nestlé has not confirmed whether any data was stolen or disclosed how the incident occurred', and that it is 'unclear whether the groups are connected, obtained the data from a common third party, or independently breached Nestlé's systems'. 'How the intruders got in' presupposes an intrusion into Nestlé that no page confirms (Nestlé says 'indications of a cybersecurity incident'). The body already words it 'how the incident occurred'; use that in the summary.
  class: modality

#6 · 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write · "tags: [vulnerabilities, pre-auth, actively-exploited, patch-available]"
  (low confidence) The only exploitation source is Tom's Hardware relaying one Reddit user's post, and the page says 'Large-scale exploitation has so far been limited to older CVEs, but one Reddit user recently got bit by one of the latest bugs, suggesting that the tide may be changing'. Synology's advisory does not mention exploitation and the CVE is not in KEV (cisa-kev lookup: not in KEV). The body and headline hedge correctly ('one owner reports'); the tag 'actively-exploited' over-reads a single unconfirmed report. Consider dropping the tag and keeping the status as is.
  class: exploitation

#7 · 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · claim 8da9b0496e · "CERT-FR writes that F5 indicates CVE-2026-145717 and a second flaw in its bulletin, CVE-2026-144435, are actively exploited"
  (low confidence) CERT-FR says only 'F5 indique que les vulnérabilités CVE-2026-145717 et CVE-2026-144435 sont activement exploitées' and lists three F5 bulletins (K000163962, K000163963, K000164431); CISA names CVE-2026-144435 as 'F5 AI Guardrails and Red Team Server-Side Request Forgery', a different product from the APM bulletin K000163963 that NCSC-NL references for CVE-2026-145717. 'In its bulletin' can be read as F5's single bulletin; say 'in the same CERT-FR advisory'.
  class: exploitation

### F4 Unsupported / hallucinated facts

#2 · 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador · claim eefaa110e6 · "techniques: [T1087.004]"
  (low confidence) Same point as iteration 1, read cold. T1087.004 is Cloud Account Discovery, an adversary enumerating cloud accounts. BleepingComputer and finanzen.ch describe no account enumeration: only claims of stolen Entra ID directory records, and 'it is unclear whether the groups ... obtained the data from a common third party, or independently breached Nestlé's systems'. What the page does state is extortion ('demanding an $80 million ransom', 'extortion site'), which maps to T1657 Financial Theft (python3 tools/attack_data.py --lookup T1657: active, impact) and is left unmapped. Consider T1657 in place of or beside T1087.004.
  class: attribution

### F8 Needs more research

#4 · 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet · claim 09153948da · "**Detection:** network telemetry on the controller segment: Dragos recommends reviewing EtherNet/IP and CIP sessions between controllers and external addresses ..."
  The cited Hacker News article (quoting Dragos's Jay Deen) names what TURNTAG changed: 'Alarm and fault timers were extended, bypass and shutdown-status bits were forced, limits were moved out of range, equipment was switched on, and alarm notifications were turned off or redirected', after the tool 'records the current value of every listed tag, and overwrites it'. The entry tells the owner to compare current values with a known-good record but never says which values to check first. Add these tag classes to Detection or the takeaway, attributed to Dragos via The Hacker News.

### F9 Surface contradiction

#3 · 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet · claim 5c0b39af9f · "Dragos has not corroborated a CyberAv3ngers connection and tracks STRUVITE as a separate group"
  The Hacker News, which the same entry cites as corroborating, says 'the group shares overlaps with Cyber Aveng3rs (aka Bauxite), a pro-Iranian hacktivist persona', while Dragos's post says 'Dragos has not corroborated any connection and tracks STRUVITE as a separate group'. The entry gives Dragos's side and never tells the reader that its co-cited article states the opposite. Add one clause: The Hacker News reports an overlap with Cyber Aveng3rs, which Dragos's own post does not corroborate.
  class: attribution

#5 · 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write · "so every affected branch now has a fixed release (section '## Update — 2026-11-29T14:47:27Z')"
  Synology's revision table (https://www.synology.com/en-global/support/security/Synology_SA_26_21) shows '5 | 2026-12-09 | Update fix status for DSM 6.2', and the new section says revision 5 'now lists 6.2.4-25556-9 as the fixed release'. So on 2026-11-29 DSM 6.2 had no fixed release, yet the 11-29 section (the sentence before the one this fire dated) still asserts every affected branch had one. Scope that sentence to DSM 7.x and BeeStation OS, or add that DSM 6.2 followed on 2026-12-09. The 11-29 record summary in updates[] carries the same wording but is append-only.
  class: revision

### Verdict

NEEDS_FIXES (truth: 1, editorial: 3, advisory: 3)

Coverage: no missed angle found (shard s4 only; whole-run checks 19 and 20 belong to shard s1)
Claims: 69 in scope, 69 with a verdict row (F3 2, F4 1, ok 66)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador
  claim_id: 18b87fb11d
  url_or_quote: "Nestlé has not confirmed data theft or said how the intruders got in."
  summary: "BleepingComputer (https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/) says only 'Nestlé has not confirmed whether any data was stolen or disclosed how the incident occurred', and that it is 'unclear whether the groups are connected, obtained the data from a common third party, or independently breached Nestlé's systems'. 'How the intruders got in' presupposes an intrusion into Nestlé that no page confirms (Nestlé says 'indications of a cybersecurity incident'). The body already words it 'how the incident occurred'; use that in the summary."
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador
  claim_id: eefaa110e6
  url_or_quote: "techniques: [T1087.004]"
  summary: "(low confidence) Same point as iteration 1, read cold. T1087.004 is Cloud Account Discovery, an adversary enumerating cloud accounts. BleepingComputer and finanzen.ch describe no account enumeration: only claims of stolen Entra ID directory records, and 'it is unclear whether the groups ... obtained the data from a common third party, or independently breached Nestlé's systems'. What the page does state is extortion ('demanding an $80 million ransom', 'extortion site'), which maps to T1657 Financial Theft (python3 tools/attack_data.py --lookup T1657: active, impact) and is left unmapped. Consider T1657 in place of or beside T1087.004."
- code: F9
  category: surface-contradiction
  class: attribution
  entry: 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet
  claim_id: 5c0b39af9f
  url_or_quote: "Dragos has not corroborated a CyberAv3ngers connection and tracks STRUVITE as a separate group"
  summary: "The Hacker News, which the same entry cites as corroborating, says 'the group shares overlaps with Cyber Aveng3rs (aka Bauxite), a pro-Iranian hacktivist persona', while Dragos's post says 'Dragos has not corroborated any connection and tracks STRUVITE as a separate group'. The entry gives Dragos's side and never tells the reader that its co-cited article states the opposite. Add one clause: The Hacker News reports an overlap with Cyber Aveng3rs, which Dragos's own post does not corroborate."
- code: F8
  category: needs-more-research
  entry: 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet
  claim_id: 09153948da
  url_or_quote: "**Detection:** network telemetry on the controller segment: Dragos recommends reviewing EtherNet/IP and CIP sessions between controllers and external addresses ..."
  summary: "The cited Hacker News article (quoting Dragos's Jay Deen) names what TURNTAG changed: 'Alarm and fault timers were extended, bypass and shutdown-status bits were forced, limits were moved out of range, equipment was switched on, and alarm notifications were turned off or redirected', after the tool 'records the current value of every listed tag, and overwrites it'. The entry tells the owner to compare current values with a known-good record but never says which values to check first. Add these tag classes to Detection or the takeaway, attributed to Dragos via The Hacker News."
- code: F9
  category: surface-contradiction
  class: revision
  entry: 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write
  url_or_quote: "so every affected branch now has a fixed release (section '## Update — 2026-11-29T14:47:27Z')"
  summary: "Synology's revision table (https://www.synology.com/en-global/support/security/Synology_SA_26_21) shows '5 | 2026-12-09 | Update fix status for DSM 6.2', and the new section says revision 5 'now lists 6.2.4-25556-9 as the fixed release'. So on 2026-11-29 DSM 6.2 had no fixed release, yet the 11-29 section (the sentence before the one this fire dated) still asserts every affected branch had one. Scope that sentence to DSM 7.x and BeeStation OS, or add that DSM 6.2 followed on 2026-12-09. The 11-29 record summary in updates[] carries the same wording but is append-only."
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write
  url_or_quote: "tags: [vulnerabilities, pre-auth, actively-exploited, patch-available]"
  summary: "(low confidence) The only exploitation source is Tom's Hardware relaying one Reddit user's post, and the page says 'Large-scale exploitation has so far been limited to older CVEs, but one Reddit user recently got bit by one of the latest bugs, suggesting that the tide may be changing'. Synology's advisory does not mention exploitation and the CVE is not in KEV (cisa-kev lookup: not in KEV). The body and headline hedge correctly ('one owner reports'); the tag 'actively-exploited' over-reads a single unconfirmed report. Consider dropping the tag and keeping the status as is."
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution
  claim_id: 8da9b0496e
  url_or_quote: "CERT-FR writes that F5 indicates CVE-2026-145717 and a second flaw in its bulletin, CVE-2026-144435, are actively exploited"
  summary: "(low confidence) CERT-FR says only 'F5 indique que les vulnérabilités CVE-2026-145717 et CVE-2026-144435 sont activement exploitées' and lists three F5 bulletins (K000163962, K000163963, K000164431); CISA names CVE-2026-144435 as 'F5 AI Guardrails and Red Team Server-Side Request Forgery', a different product from the APM bulletin K000163963 that NCSC-NL references for CVE-2026-145717. 'In its bulletin' can be read as F5's single bulletin; say 'in the same CERT-FR advisory'."
```

## Retro

The scope's passages for body clauses cited to a re-reporting page (CERT-FR French text, NCSC-NL Dutch text) were enough to settle most rows, but the CERT-FR 'its bulletin' ambiguity needed the full avis; a --grep on the page's Documentation section in the scope's mentions would have saved a read.
KEV-tag records (v4.88) have no cited page on the entry; the scope's passages for the record-summary row pointed at unrelated Exchange pages. Pointing that row at the cisa-kev tool output would make it cheaper.
The F5 bulletin and the Reddit post are client-rendered or challenge walled; WebFetch confirmed the F5 shell, Reddit returns a JS challenge. A note in the scope when a cited page's own citation is walled would help.
