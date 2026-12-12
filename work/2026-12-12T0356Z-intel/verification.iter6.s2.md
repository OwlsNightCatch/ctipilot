**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:48:23Z · ended_at=2026-12-12T05:53:18Z · duration_seconds=295

## Verification report: 2026-12-12T0356Z-intel (iter6.s2, role post-fix)

### Deltas

- 1 (F11 NemesIIS Neuchâtel clause): confirmed fixed. The section clause cites the canton's own 2026-12-11 communique (ne.ch, 'Publié le 11 décembre 2026', 'nouvelles vulnérabilités critiques', 'La durée de ces interruptions n'est pas connue', no CVE named); sources[] carries the ne.ch page and no Polizeiticker relay remains in the entry.
- 6 (F18 Magnolia action split): confirmed fixed. The module qualifier rests on the 6.4.11 known-issues page (Form and Public User Registration modules) and the 6.4.12-sp2 target on the 6.4.12 known-issues page (6.4.12 and earlier have security vulnerabilities, no module limit); no new defect introduced.
- 10 (F10 Citrix CTX697427): confirmed fixed. Source cited, section clause matches the page (NetScaler ADC, Gateway, Console not impacted; Virtual Apps and Desktops components apply the Microsoft .NET Framework update and restart; WAF signatures; Initial Publication 2026-12-10); record summary states it.
- Other iteration 5 fixes on this shard: Magnolia KEV clause cites the KEV feed (catalogue 2026.12.11), fetch_source cisa-kev prints not in KEV: confirmed.

### F3 Citation does not support the claim

#1 · 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries · claim df55d4f380 · "in particular on diplomatic or service passports ([Eaton Works, 2026-12-10](https://eaton-works.com/2026/12/10/god-mode-at-the-border/))"
  (low confidence) The Exposure sentence ends on the Eaton Works citation, but that page carries no 'service passports' and no Swiss federal, cantonal or communal officials (it shows a US State Department 'Diplomatic/Consular application' in Nigeria and Holy See diplomatic passports in Ethiopia). The diplomatic and service passport fields come from 20 Minuten relaying Bayerischer Rundfunk ('Nummern und Ablaufdaten von Diplomaten- und Dienstpässen'), which the body cites. Cite 20 Minuten for that clause (or split the sentence so Eaton Works vouches only for the country system list). Advisory: the labelled line restates a fact its narrative cites.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 36 in scope, 36 with a verdict row (F3 1, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries
  claim_id: df55d4f380
  url_or_quote: "in particular on diplomatic or service passports ([Eaton Works, 2026-12-10](https://eaton-works.com/2026/12/10/god-mode-at-the-border/))"
  summary: "(low confidence) The Exposure sentence ends on the Eaton Works citation, but that page carries no 'service passports' and no Swiss federal, cantonal or communal officials (it shows a US State Department 'Diplomatic/Consular application' in Nigeria and Holy See diplomatic passports in Ethiopia). The diplomatic and service passport fields come from 20 Minuten relaying Bayerischer Rundfunk ('Nummern und Ablaufdaten von Diplomaten- und Dienstpässen'), which the body cites. Cite 20 Minuten for that clause (or split the sentence so Eaton Works vouches only for the country system list). Advisory: the labelled line restates a fact its narrative cites."
```

## Retro

Scope file and per-page greps were enough; the 12-12 section's Microsoft and Huntress claims resolved in two greps.
none
