**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-11-30T04:42:27Z · ended_at=2026-11-30T04:50:21Z · duration_seconds=474

## Verification report — 2026-11-30T0355Z-intel (iteration 2)

Scope: all 29 claims of claims.iter2.yaml walked (29/29 rows in verification.iter2.claims.yaml; `claim_ledger.py --coverage 2`: 0 missing). Pages read this pass: CloudSEK (extract, raw HTML, and the chart image under "The Victim Roster"), Hunt.io (extract), Tribune de Genève, Libnanews and watson.ch (saved Phase 4 bodies, quotes re-checked literally), CISA KEV via the bridge for CVE-2026-72898. All 14 evidence quotes (10 Hunt entry, 4 TPG) are verbatim on their pages, originals checked against the French text. Main analysis of the Hunt entry is 543 words by the gate's own `_main_words`.

### Prior-iteration deltas (all eight confirmed)

1. TPG headline conditional: "may have exposed customer data now used in phishing". TdG: "aurait permis à des tiers non autorisés d'accéder...". Title ("could have exposed"), summary ("could have given"), body ("could have allowed") agree. Confirmed.
2. evomoov: TdG carries only "plateformes de gestion evomoov destinées aux employeurs et aux collectivités". Title, summary, body and Exposure now say only that; "no report says whether data held there was exposed" holds on all three pages; takeaway says "other employers that use evomoov" (conditional). Confirmed.
3. Hunt `verification: single-source` with sourcing_note "each vendor is the only source for its own claim": consistent with CloudSEK's single sentence on the Swiss office. Confirmed.
4. CVE-2026-72898 named in the foothold clause and Exposure, both cited to CloudSEK ("A single Metabase flaw (CVE-2026-72898)"; Chain A). CVE id also confirmed in the CISA KEV catalogue pulled this pass; mechanism (unauthenticated password-reset SQLi, forged admin session) matches the existing Metabase entry in `references`. Confirmed.
5. Record summary no longer narrates "joins the entry" (ends "is added"). Confirmed; but see F11 #3 (summary vs section).
6. Update section no longer repeats the ransomware-stage tooling; main analysis paragraph 3 carries it once. Confirmed.
7. techniques[] T1053.005 and T1021.002 added: CloudSEK "schedules a backup-deletion task" and "copies the encryptor to every host's administrative share". All ids active in the pinned ATT&CK v20.1 (T1685 = Disable or Modify Tools). Confirmed.
8. TPG sourcing_note is two sentences of provenance; body is four narrative sentences plus four labelled lines. Confirmed (see F11 #6 for residual length question).

### Citation does not support the claim

- F3 #1 (low confidence). entries/2026-11-30/tpg-geneva-webshop-data-leak-phishing-wave, body sentence 2: "The e-mails and SMS of that wave, which began on 2026-11-24, used TPG's visual identity ([watson.ch, 2026-11-26](...))". watson.ch says TPG reacted "en diffusant mardi un email d'alerte" and that the identity "est utilisée dans des emails et SMS frauduleux"; it never states that the wave began on 24 November. The date is on TdG ("Mardi, les escrocs avaient envoyé des courriels imitant les communications de la régie") and Libnanews ("campagne d'hameçonnage du 24 novembre"). Fix: cite one of those for the start date.
- F3 #2 (low confidence). entries/2026-11-28/hunt-io-open-directories-swiss-tax-office-ntds-ifm, Exposure: "Active Directory domain controllers and Java application servers that load third-party JARs; in CloudSEK's account, VPN gateways without MFA, Metabase instances exposed to CVE-2026-72898 ([CloudSEK, 2026-11-29](...))". CloudSEK carries the second clause only; Java servers loading third-party JARs is Hunt.io's JDBC-provider material (the line carried a Hunt.io citation before this run's rewrite). Fix: add the Hunt.io citation after the first clause.

### Editorial / less-is-more flags (advisory)

- F11 #3. Hunt entry, record summary vs section (changelog contract (d)): the summary ends "The affiliate's ransomware-stage tooling it describes (Defender disabled by Group Policy, Veeam backups deleted before encryption, AzCopy exfiltration) is added." The `## Update` section no longer mentions that tooling and carries a Swiss-victim caveat the summary omits. Amend the summary or the section so they state the same thing.
- F11 #4. Hunt entry sourcing_note runs five sentences and ends "The report's internal domain label and addresses for the Swiss environment are deliberately left out here." (composition rationale). The run rewrote this field; contract is two sentences of provenance.
- F11 #5 (low confidence). Hunt entry Update, last sentence: "publishes its victim roster as an image, so the Swiss victim still rests on Hunt.io's recovered files". The image under CloudSEK's "The Victim Roster" heading is a "Sectors and Countries Targeted by the Rhysida Ransomware" bar chart (confirmed victim organisations: Switzerland 1, Government / Judiciary 1), no names. The Defender takeaway says the victim "rests on two vendors' readings of recovered files"; the two phrasings disagree. Align them.
- F11 #6 (low confidence). TPG evidence quote 4 ("No intrusion has been detected to date, but no avenue is ruled out") is TPG's 2026-11-26 position, predates the 2026-11-27 disclosure, and the body no longer uses it; beside the incident disclosure it reads as a current denial.
- F11 #7 (low confidence). TPG body: the run's own triage disposition promised "two to three sentences plus labelled lines"; the narrative is four long sentences and the Detection line is generic phishing telemetry. Leave if the downstream phishing behaviour is judged to lift it above the no-behaviour floor.

### Checks with no finding

- Relevance, priority, classification: TPG `routine`, B/2, `single-source-victim` and the Hunt entry `notable`, B/3, `single-source` are calibrated ("doubt resolves to notable"); no watchlist, org_triage or em dash in reader-facing text, no IOCs or pipeline vocabulary in either entry.
- Dedup: no TPG or Rhysida coverage in prior_coverage.json other than the updated entry; the BabidiGhost Metabase entry (2026-11-24) is a different actor and not needed in `references`.
- Update section (4c): same finding, genuine delta (attribution change, new vendor, ransomware stage), `at`/`updated_at` agree, `fields` cover every changed frontmatter line in `git diff HEAD`, main analysis reads as today's truth, no superseded statement left.
- Run record: the record on disk is the Phase 4 skeleton (`verification_iterations: 0`, `iterations: []`) although the spawn message says the block holds iteration 1; the notes body is pending, so nothing to verify yet. Timing (started 03:55:49, completed 04:35:00, 2351 s), counts (1 published, 1 updated), `updated_entry_ids` and `entities_added` hold on disk. The tpg.ch 403 and the jina HTTP 402 claims are consistent with what I saw (tpg.ch extract returns an empty page; WebFetch 403).
- Missed angles: none found for a weekend lull (KEV window empty; no in-window Swiss municipal or cantonal incident surfaced beyond what triage.json logs as borderline drops). Coverage looks complete.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 5)

### Findings summary (machine-readable)

See work/2026-11-30T0355Z-intel/verification.iter2.findings.yaml (7 records: F3 x2, F11 x5).
