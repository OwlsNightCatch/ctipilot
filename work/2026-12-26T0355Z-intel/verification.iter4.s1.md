**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:24:49Z · ended_at=2026-12-26T05:31:17Z · duration_seconds=388

## Verification report: 2026-12-26T0355Z-intel (iter4.s1, role confirmation)

### F4 Unsupported / hallucinated facts

#1 · runs/2026-12-26/2026-12-26T0355Z-intel.md · "Backlog: all nine open rows published or recorded and moved to Struck."
  False for the amendes.gouv.fr row. state/coverage_backlog.md (this fire's diff) marks it 'published on 2026-12-26 as `2026-12-26/amendes-gouv-fr-anssi-confirms-compromise-of-french-fine` by `2026-12-26T0355Z-intel`', but no such file exists (entries/2026-12-26/ holds 8 other entries) and the same notes list amendes.gouv.fr as 'borderline-drop'. Fix: rewrite that Struck row as dropped on 2026-12-26 with the drop reason, and make the note say eight published or recorded and one (amendes.gouv.fr) dropped.
  class: count

### F11 Editorial / less-is-more flags

#2 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · "On Ubuntu, the openjdk-17 fix for 18.04 and 20.04 and the openjdk-21 fix for 20.04 come only with Ubuntu Pro"
  A status that can change is stated without a date in the main analysis; Ubuntu's page adds 'A community fix might become publicly available in the future'. The new section already says 'as of 26 December'; add the same date to this sentence.
  class: date

#3 · 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina · "attackers also try already-fixed flaws in older versions, so check an appliance that ran below 15.1.2 for more than this one"
  The takeaway names no check, sign or log for 'more than this one', and the cited notice only recommends updating ('Wir empfehlen deshalb dringend, auf Version 15.1.2 zu aktualisieren, am besten direkt auf den Hotfix 15.1.2.1'). Either point to a concrete check carried by a cited source or cut the second half.

#4 · 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync · "Any PHP file in `/wp-content/uploads/elementor/forms/` is a strong sign of compromise; if one is there, look for backdoors"
  The first half repeats the Triage line of the main analysis ('any .php ... file under wp-content/uploads/elementor/forms/ is a compromise indicator'). Only 'look for backdoors' is new; the section could say just that.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 3)

Coverage: no missed angle found
Claims: 35 in scope, 35 with a verdict row (ok 35)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: count
  entry: runs/2026-12-26/2026-12-26T0355Z-intel.md
  url_or_quote: "Backlog: all nine open rows published or recorded and moved to Struck."
  summary: "False for the amendes.gouv.fr row. state/coverage_backlog.md (this fire's diff) marks it 'published on 2026-12-26 as `2026-12-26/amendes-gouv-fr-anssi-confirms-compromise-of-french-fine` by `2026-12-26T0355Z-intel`', but no such file exists (entries/2026-12-26/ holds 8 other entries) and the same notes list amendes.gouv.fr as 'borderline-drop'. Fix: rewrite that Struck row as dropped on 2026-12-26 with the drop reason, and make the note say eight published or recorded and one (amendes.gouv.fr) dropped."
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  url_or_quote: "On Ubuntu, the openjdk-17 fix for 18.04 and 20.04 and the openjdk-21 fix for 20.04 come only with Ubuntu Pro"
  summary: "A status that can change is stated without a date in the main analysis; Ubuntu's page adds 'A community fix might become publicly available in the future'. The new section already says 'as of 26 December'; add the same date to this sentence."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina
  url_or_quote: "attackers also try already-fixed flaws in older versions, so check an appliance that ran below 15.1.2 for more than this one"
  summary: "The takeaway names no check, sign or log for 'more than this one', and the cited notice only recommends updating ('Wir empfehlen deshalb dringend, auf Version 15.1.2 zu aktualisieren, am besten direkt auf den Hotfix 15.1.2.1'). Either point to a concrete check carried by a cited source or cut the second half."
- code: F11
  category: editorial-advisory
  entry: 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync
  url_or_quote: "Any PHP file in `/wp-content/uploads/elementor/forms/` is a strong sign of compromise; if one is there, look for backdoors"
  summary: "The first half repeats the Triage line of the main analysis ('any .php ... file under wp-content/uploads/elementor/forms/ is a compromise indicator'). Only 'look for backdoors' is new; the section could say just that."
```

## Retro

The false backlog resolution sits in state/coverage_backlog.md, which no scope file lists; it surfaced only by checking the run note against the diff.
Gate check: fail a Struck backlog row that names an entry id with no file under entries/; that would catch it mechanically after a verification drop.
