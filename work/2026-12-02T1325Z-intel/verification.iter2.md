**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T14:03:25Z · ended_at=2026-12-02T14:09:36Z · duration_seconds=371

## Verification report: 2026-12-02T1325Z-intel (iter2, role post-fix)

All 36 claims in scope have a verdict row in `verification.iter2.claims.yaml` (ledger coverage 36/36). Pages read fresh this pass: Onapsis analysis (extract and raw HTML for the JSON-LD dates), Accenture APEX Labs report (extract, raw HTML, GitHub commits API for the repository history), SAP Patch Day bulletin 2025 (extract), me.sap.com note page (sign-in redirect); CISA alert and ENISA EUVD record read from the run's body cache (same pages iteration 1 read, no revision markers on either).

### Deltas

- #1 SAP date (Onapsis labels): fixed. Raw HTML has `"datePublished":"2026-11-25T17:35:32+00:00"`, `"dateModified":"2026-12-01T17:38:22+00:00"`, timeline row `2026-11-25 | Release of this article to the general public`. Every citation label and sources[3].date read 2026-11-25; `grep 2026-12-01` on the entry returns nothing.
- #2 SAP modality: fixed. Title, headline and summary say "can reach" code execution; body adds "though Onapsis says the achievable impact depends on the gadget chains available on a given system and on deserialization filtering", matching the page ("That depends on the libraries present on the system and on any deserialization filtering ... the achievable impact remains tied to the gadget chains available on a given system"). Exploitation is stated as "first exploitation attempts" (page: "recorded the first exploitation attempts", "Only one request was well-formed"), KEV as "listed ... as exploited". No sentence asserts successful in-the-wild code execution.
- #3 SAP actions[1] population: fixed. "reachable and unpatched during calendar week 45 of 2026" is the page's own population ("check systems that were reachable and unpatched during CW45").
- #4 Accenture date: fixed. The raw page carries only `<time datetime="2026-12">December 2026</time>` and no other publication marker (other dates on the page are the 24 November 2026 VirusTotal capture and October/July investigation dates). The GitHub commits API for `artex-intrusion/index.html` returns a single commit, "Add files via upload", 2026-12-01T21:15:32Z, so the sourcing note's statement ("the date used is that of the commit that added it to the publisher's repository") holds. sources[0].date, event_date and all citation labels read 2026-12-01.
- #5 Accenture summary "rather than indicators": fixed; now "favors sequence and velocity detections over static indicators", which matches the page ("detection logic that favors attack sequences and velocity").
- #6 Accenture "no product or CVE named": fixed; Exposure and sourcing_note say "no vulnerable product or CVE is named", true of the page (it names Azure storage, API Management, Nuclei, Auth0 testing, no CVE); affected_products lists the two abused Azure services, which resolve to registry product records the run added.
- #7 SAP Detection, web-accessible directories: fixed, matches the page's Server bullet ("Also look for new files in web-accessible directories, for example under …/j2ee/cluster/apps/…").
- #8 Accenture Detection, converter probing and volume: fixed; both added and matched to the page's "Probing of converters and document services" and "Volume and egress" bullets.
- #9 SAP record summary: fixed. It states mechanism, CVSS 10.0 against 6.5, first attempts in calendar week 45, both notes, the endpoint block and the compromise check, each of which the Update section carries; `fields` names every changed frontmatter line in `git diff HEAD`; `updated_at` equals the record's `at`; the section heading carries the same `at`.
- #10 Accenture techniques: fixed. T1098.005 (Device Registration, attacker-enrolled TOTP) and T1565.001 (Stored Data Manipulation, 13 documents in 19 seconds) are active ids per `attack_data.py --lookup`, and the page describes both behaviors.
- #11 Accenture relevance ground: partially applied by the main agent (Exposure line, FBI government sentence, BACS entry in references[]). Accepted; it was advisory in iteration 1 and the entry now carries the transferable chain and the cited government-targeting sentence.
- #12 SAP "independent": removed; the note now says CISA lists the flaw as exploited without describing a case and Onapsis reports its own sightings. Both statements hold (CISA: "based on evidence of active exploitation"; Onapsis: "Onapsis Research Labs recorded exploitation attempts"). No new defect introduced.
- #13 SAP actions[1] restating Detection: fixed. The action is now a one-line compromise-assessment task scoped to calendar week 45 and carries none of the Detection telemetry.

### Truth defects (F1 to F4, F13 to F15)

None confirmed. Every claim in scope passes checks 1 to 11 on the pages read, including the class-sweep claims (actions, attribution, date, modality, scope).

### Advisory findings

#1 (low confidence) F3, modality, `2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial`, claim `e6b36f1344`. Entry: "APEX says sequence and velocity will outlast static indicators because ARTEX infrastructure and tool fingerprints change". Page: "Detecting attack sequences and velocity is likely to be more effective than relying on static indicators, because ARTEX infrastructure and tool fingerprints change" and "the detections below ... we assess will be more effective" (the nearest unhedged line is "static indicators will age quickly"). "Will outlast" drops the hedge and changes "more effective" into a durability claim. Fix: "APEX judges sequence and velocity detections likely to be more effective than static indicators, because ARTEX infrastructure and tool fingerprints change." Advisory only, the passage is a short paraphrase and the page does say indicators will age quickly.

### Other checks

- Update contract (check 10) on the SAP entry: `updated_at` 2026-12-02T13:48:01Z equals the only non-internal update record's `at`; the section is the same finding with a genuine delta (mechanism, 10.0 against 6.5, first exploitation attempts, second note, endpoint block); all changed frontmatter fields are named in `fields`; no superseded statement remains (title, headline, summary, Exposure, Detection and takeaway all read from the new state); no pipeline vocabulary in the section; no em dash outside the section heading.
- Evidence quotes: all 6 SAP and 4 Accenture quotes are contiguous substrings of the cited pages.
- Frontmatter: SAP cvss 6.5 is carried by the SAP bulletin row and ENISA (baseScoreVersion 3.1), 10.0 by Onapsis; SAP's "note text is behind SAP's login" confirmed (me.sap.com/notes/3660969 redirects to "SAP for Me: Sign In"); classification B/2 on both entries is consistent with the sourcing (SAP multi-source with exploitation corroboration, Accenture single vendor-research source); verification values and sourcing notes are present.
- Run record: entries_published 1 / entries_updated 1 / updated_entry_ids match the store; the Onapsis dates (published 2026-11-25, modified 2026-12-01) are right; KEV window 0 additions matches `kev-window.txt`; the registry additions (two Azure product records, ScopeWeaver, the incident key) are on disk; the "dropped by the 11:35Z fire too" note for the CISA agentic-framework alert is supported by that fire's `findings.S4.yaml`.
- Dedup (`coverage_lookup.py check`): no other store entry carries the Accenture ARTEX-intrusion report or the Onapsis analysis; the new entry declares the related ARTEX, BACS, Kudelski, Barracuda, Okta, CSIRT Italia, Microsoft and Zammad entries in references[] as distinct findings; the SAP update sits on the one entry for CVE-2025-42884.

### Verdict

CLEAN (truth: 0, editorial: 0, advisory: 1, the single item is a `(low confidence)` modality note). Coverage: no missed angle found (KEV window empty, dedup lookups surface no uncovered in-window item for these two findings; one web search for in-window exploited-vulnerability items returned nothing dated 2026-12-02).

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial
  claim_id: e6b36f1344
  url_or_quote: "APEX says sequence and velocity will outlast static indicators because ARTEX infrastructure and tool fingerprints change"
  summary: "(low confidence) The page's bullet reads 'Detecting attack sequences and velocity is likely to be more effective than relying on static indicators, because ARTEX infrastructure and tool fingerprints change' and its detection section says the sequence-and-volume detections 'we assess will be more effective'. 'Will outlast' drops the 'likely' / 'we assess' hedge and swaps 'more effective' for a durability claim (the page's nearest unhedged line is 'static indicators will age quickly'). Reword to the page's modality, for example 'APEX judges sequence and velocity detections likely to be more effective than static indicators, because ARTEX infrastructure and tool fingerprints change'."
```

## Retro

- The scope file's passage pointers for the SAP Detection and update-section rows pointed at the Onapsis reference list instead of the relevant paragraph; a pointer ranked by sentence overlap rather than token overlap would save a re-read.
- The fetcher's `extract` reports the Onapsis page `date` as the modification stamp (2026-12-01), so the JSON-LD datePublished had to be read from raw HTML again; a `datePublished`-first metadata line in `extract` output would remove that step.
