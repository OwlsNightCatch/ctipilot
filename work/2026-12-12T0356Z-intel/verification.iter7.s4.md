**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:56:47Z · ended_at=2026-12-12T06:02:12Z · duration_seconds=325

## Verification report: 2026-12-12T0356Z-intel (iter7.s4, role post-fix)

### Deltas

- 5. F3 god-mode Exposure cite (diplomatic or service passports): confirmed fixed. The clause is now cited to 20 Minuten, whose text carries 'Nummern und Ablaufdaten von Diplomaten- und Dienstpässen' per Bayerischer Rundfunk; Eaton Works keeps the country-system list (Nigeria, Ethiopia, Fiji, Ghana applications; Zambia traveller database; Sri Lanka RCMS), all on the page. No new defect introduced.

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim ea4d51bdbb · "and the canton of Neuchâtel took its services offline again on 2026-12-11."
  (low confidence) The record summary puts 2026-12-11 on the act of taking the services offline, but the cited release (https://www.ne.ch/communiques-de-presse/nouvelle-vulnerabilite-detectee-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives, Publié le 11 décembre 2026) dates only the announcement: it says the canton 'a décidé de désactiver temporairement' its services, that Microsoft's update came 'durant la nuit de jeudi à vendredi' and that 'pour certains sites, la connexion est rétablie', and gives no day for the suspension. The section itself writes 'announced on 2026-12-11'. Align the record to 'announced on 2026-12-11 a precautionary shutdown of its internet-facing services'.
  class: date

### Verdict

CLEAN

Coverage: no missed angle found in shard s4 (whole-run checks 19 and 20 belong to s1)
Claims: 49 in scope, 49 with a verdict row (F3 1, ok 48)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: ea4d51bdbb
  url_or_quote: "and the canton of Neuchâtel took its services offline again on 2026-12-11."
  summary: "(low confidence) The record summary puts 2026-12-11 on the act of taking the services offline, but the cited release (https://www.ne.ch/communiques-de-presse/nouvelle-vulnerabilite-detectee-sur-les-serveurs-de-publication-web-le-canton-de-neuchatel-prend-des-mesures-preventives, Publié le 11 décembre 2026) dates only the announcement: it says the canton 'a décidé de désactiver temporairement' its services, that Microsoft's update came 'durant la nuit de jeudi à vendredi' and that 'pour certains sites, la connexion est rétablie', and gives no day for the suspension. The section itself writes 'announced on 2026-12-11'. Align the record to 'announced on 2026-12-11 a precautionary shutdown of its internet-facing services'."
```

## Retro

The scope gave no passages for the 20 Minuten and Dark Reading rows, and the German and French pages needed hand-built alternations; a language-aware token hint in the scope would save one grep round.
The two updated entries' review views were enough context; no further entry reads were needed.
