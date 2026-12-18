**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:20:06Z · ended_at=2026-12-18T05:26:22Z · duration_seconds=376

## Verification report: 2026-12-18T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 2 (F3, CVE-2026-93645 affected): range and the four tested builds now match CVE-2026-93645.md ('ZCS 10.1.0 through 10.1.23'; 'ZCS 10.1.16, 10.1.21, 10.1.22 and 10.1.23'); the qualifier 'introduced release unknown' rests on that page, which is not in sources[] (new F5).
- 3 (F8, Zimbra 10.1.23 release notes): confirmed fixed; the notes (Dec 17, 2026) list 'restricting sudo permissions for the zmunbound utility', the source is in sources[] and cited in the section, and cves[CVE-2026-93640].fixed names it beside Rapid7's incomplete-fix finding.
- 4 (F3 low, root-escalation wording): confirmed fixed; 'three escalations ... root command execution and a fourth that reads and writes root-owned files' matches Rapid7's Overview.
- 8 (F14 low, Ti&m): body and summary now read 'Inside IT names/reports no vector, actor or data' and match the page; the sourcing_note still says 'no second outlet reports the incident' (F14 low confidence) and the summary wording 'reports no ... data' sits against 'no such data left' (F11).

### F3 Citation does not support the claim

#2 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 59ebe60c3d · "Fixing one flaw in a demonstrated combination breaks that combination, while other routes to root remain"
  (low confidence) Rapid7's post bounds the second half: 'Other routes to root remain wherever an attacker can reach an unpatched RCE and an applicable local escalation.' The entry drops the condition and reads as an unconditional statement. Restore 'wherever an attacker can reach an unpatched RCE and an applicable local escalation'.
  class: modality

### F5 Claims missing inline citation

#1 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 5af2cc100d · "cves[CVE-2026-93645].affected: "ZCS 10.1.0 through 10.1.23, introduced release unknown; Rapid7 confirmed it on 10.1.16, 10.1.21, 10.1.22 and 10.1.23""
  The qualifier 'introduced release unknown' is on no page the entry cites: the tracker index row reads '10.1.0–10.1.23 | No confirmed fix' and the Rapid7 part 4 post says only 'We tested all four findings on ZCS 10.1.16, 10.1.21, 10.1.22 and 10.1.23'. It is carried by https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93645.md ('affected_versions | ZCS 10.1.0 through 10.1.23; exact introduced release unknown'; 'The exact introduced release is not established'), which is not in sources[] and not cited inline. Add that page to sources[] as corroborating (it is in the update's declared sources field) or drop the qualifier.
  class: scope

### F11 Editorial / less-is-more flags

#4 · 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based · "Ti&m calls it AI-based, says productive customer systems were not attacked or compromised and no such data left ... Inside IT reports no vector, actor or data"
  The summary says Ti&m states no such data left ('Auch seien keine entsprechenden Daten abgeflossen') and two sentences later that Inside IT 'reports no ... data' (the body repeats it: 'Inside IT names no vector, actor or data.'). Read together it looks contradictory: the article reports Ti&m's statement about data, and names no data category or volume. Say 'names no vector, actor or data category'.
  class: scope

### F14 Quantifier without source

#3 · 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based · claim c06eb1e3ec · "Ti&m's own announcement of 2026-12-13 could not be found and no second outlet reports the incident."
  (low confidence) The first clause is bounded to the search ('could not be found'), the second is an absolute statement about all outlets that no cited page makes: Inside IT (https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217) names no other outlet and nobody read the rest. My own search surfaced no second report, so the claim may be true; bound it ('no second outlet was found reporting it'), the same shape as the iteration-2 'No source names ...' fix.
  class: scope

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 3)

Coverage: no missed angle found (shard s2 only; whole-run checks 19 and 20 belong to shard s1)
Claims: 34 in scope, 34 with a verdict row (F14 1, F3 1, F5 1, ok 31)

### Findings summary (machine-readable)

```yaml
- code: F5
  category: missing-citation
  class: scope
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: "5af2cc100d"
  url_or_quote: "cves[CVE-2026-93645].affected: \"ZCS 10.1.0 through 10.1.23, introduced release unknown; Rapid7 confirmed it on 10.1.16, 10.1.21, 10.1.22 and 10.1.23\""
  summary: "The qualifier 'introduced release unknown' is on no page the entry cites: the tracker index row reads '10.1.0–10.1.23 | No confirmed fix' and the Rapid7 part 4 post says only 'We tested all four findings on ZCS 10.1.16, 10.1.21, 10.1.22 and 10.1.23'. It is carried by https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93645.md ('affected_versions | ZCS 10.1.0 through 10.1.23; exact introduced release unknown'; 'The exact introduced release is not established'), which is not in sources[] and not cited inline. Add that page to sources[] as corroborating (it is in the update's declared sources field) or drop the qualifier."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: "59ebe60c3d"
  url_or_quote: "Fixing one flaw in a demonstrated combination breaks that combination, while other routes to root remain"
  summary: "(low confidence) Rapid7's post bounds the second half: 'Other routes to root remain wherever an attacker can reach an unpatched RCE and an applicable local escalation.' The entry drops the condition and reads as an unconditional statement. Restore 'wherever an attacker can reach an unpatched RCE and an applicable local escalation'."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based
  claim_id: "c06eb1e3ec"
  url_or_quote: "Ti&m's own announcement of 2026-12-13 could not be found and no second outlet reports the incident."
  summary: "(low confidence) The first clause is bounded to the search ('could not be found'), the second is an absolute statement about all outlets that no cited page makes: Inside IT (https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217) names no other outlet and nobody read the rest. My own search surfaced no second report, so the claim may be true; bound it ('no second outlet was found reporting it'), the same shape as the iteration-2 'No source names ...' fix."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based
  url_or_quote: "Ti&m calls it AI-based, says productive customer systems were not attacked or compromised and no such data left ... Inside IT reports no vector, actor or data"
  summary: "The summary says Ti&m states no such data left ('Auch seien keine entsprechenden Daten abgeflossen') and two sentences later that Inside IT 'reports no ... data' (the body repeats it: 'Inside IT names no vector, actor or data.'). Read together it looks contradictory: the article reports Ti&m's statement about data, and names no data category or volume. Say 'names no vector, actor or data category'."
```

## Retro

The scope file was one read and its pages: block mapped claims to cached bodies, so the walk took one grep per page.
A cves[] row whose affected range rests on a per-CVE tracker page the entry does not list (CVE-2026-93645.md) is invisible to the ledger passages; a passage from the entry's own sources[] only would flag it earlier.
none
