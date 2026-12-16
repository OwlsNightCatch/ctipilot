**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:59:08Z · ended_at=2026-12-16T06:03:45Z · duration_seconds=277

## Verification report: 2026-12-16T0355Z-intel (iter5.s1, role post-fix)

### Deltas

- 6. Oracle BI row label: confirmed fixed. The page reads 'CVE-2026-127566 | Oracle Business Intelligence Enterprise Edition | BI Platform Security | TLS | Yes | 9.1', and 'CVE-2026-114820 | ... ASAP | Security' and 'CVE-2026-91403 | ... Network Analytics Data Director | Security' carry the plain label; the body now says exactly that. My tally of the matrices (305 rows parsed) gives 31 rows, 27 CVEs at 9.0+ without auth, 7 at 9.8 in four components, 2 Siebel, 1 UA at 10.0, 2 Brotli, 19 others (4 Linux kernel, 9 UA, 2 Utilities Framework, 1 each BI, Management Cloud Engine, ASAP, Network Analytics Data Director), 9 rows at 9.0 to 9.9 marked No; Tenable's 40 critical patches equal 31 + 9.
- Main-agent note (sourcing notes): the Oracle note's 'tallied from the matrices' own columns' is method provenance for derived counts, and the BTEE note's 'no second outlet was found' states the single-source basis; neither says a page was not read.

### F3 Citation does not support the claim

#1 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · "entities/registry.yaml, key actor:ven0m (line 14881), summary: "announced a publication for 18 and 19 December 2026 (FrenchBreaches, 2026-12-15)"; the relation note on incident:btee-awhm-developer-hosting-intrusion-2026-12 (line 14894) reads "announced a publication""
  The cited FrenchBreaches page (https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo) says 'Les pirates ont annoncé une possible publication des données les 18 et 19 décembre 2026, sans que le calendrier exact de divulgation puisse être établi'. The entry (summary, body, Defender takeaway) keeps 'possible' since the iteration 3 fix, but the registry summary, which site/build.py renders as the subtitle of the Ven0m entity page, drops it (the relation note also). Write 'announced a possible publication for 18 and 19 December 2026'.
  class: modality

### F4 Unsupported / hallucinated facts

#2 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · "entities/registry.yaml, key actor:ven0m (line 14881), summary: "Extortion group whose leak site listed claims against Swiss organisations in December 2026""
  (low confidence) the one page the registry summary cites (https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo, read whole, cached extract and raw HTML) never mentions a leak site; it says 'le groupe cybercriminel Ven0m a revendiqué la compromission de données' and ties the CHF 2,500 demand to 'la publication annoncée'. The related FrenchBreaches blog post it links sits behind a challenge page, so a leak-site statement there could not be checked. Re-read before acting; if no source states it, write 'Extortion group that claims data of Swiss organisations in December 2026'.
  class: scope

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 1)

Coverage: no missed angle found (whole-run checks 19 and 20 not run on a post-fix pass; the run-record notes carry no changed line)
Claims: 40 in scope, 40 with a verdict row (ok 40)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  url_or_quote: "entities/registry.yaml, key actor:ven0m (line 14881), summary: \"announced a publication for 18 and 19 December 2026 (FrenchBreaches, 2026-12-15)\"; the relation note on incident:btee-awhm-developer-hosting-intrusion-2026-12 (line 14894) reads \"announced a publication\""
  summary: "The cited FrenchBreaches page (https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo) says 'Les pirates ont annoncé une possible publication des données les 18 et 19 décembre 2026, sans que le calendrier exact de divulgation puisse être établi'. The entry (summary, body, Defender takeaway) keeps 'possible' since the iteration 3 fix, but the registry summary, which site/build.py renders as the subtitle of the Ven0m entity page, drops it (the relation note also). Write 'announced a possible publication for 18 and 19 December 2026'."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  url_or_quote: "entities/registry.yaml, key actor:ven0m (line 14881), summary: \"Extortion group whose leak site listed claims against Swiss organisations in December 2026\""
  summary: "(low confidence) the one page the registry summary cites (https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo, read whole, cached extract and raw HTML) never mentions a leak site; it says 'le groupe cybercriminel Ven0m a revendiqué la compromission de données' and ties the CHF 2,500 demand to 'la publication annoncée'. The related FrenchBreaches blog post it links sits behind a challenge page, so a leak-site statement there could not be checked. Re-read before acting; if no source states it, write 'Extortion group that claims data of Swiss organisations in December 2026'."
```

## Retro

The Oracle extract header says 'date_guess 2026-12-10 ... states no date'; the revision-history row '2026-December-15 | Rev 1. Initial Release.' sits lower in the body, and a pages: dates entry for such a row would settle the date claim without a grep.
Registry summaries of new entities (here actor:ven0m) are rendered reader-facing text but are in no claim ledger, so a dropped hedge fixed in the entry survives there; the ledger could carry the registry summary of each new entity key.
