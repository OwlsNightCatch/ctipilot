# Lane D: analysis and tradecraft

Verdict: **holds with changes**. The narrative keeps sources, inference and unknowns apart. The labelled lines, the trust labels and the likelihood words do not carry a defined meaning to the reader.

Each statement is marked (measured) or (judged). Counts are over the store on 2026-12-26 at commit 0e4c1b6a. "Since November" means `discovered_at` from 2026-11-01, 264 entries.

## Standard measured against

- Admiralty 6x6 scale, in the public form of FIRST's CTI curriculum: https://www.first.org/global/sigs/cti/curriculum/source-evaluation. Reliability rests on the history of the source. Credibility 1 needs confirmation by independent sources.
- ICD 203, Analytic Standards: https://www.dni.gov/files/documents/ICD/ICD-203.pdf. Products must use one of two sets of likelihood terms with percentages, must not put a confidence level and a likelihood in one sentence, must keep source information apart from judgments, and should assess plausible alternatives.
- ICD 206, Sourcing Requirements: https://www.dni.gov/files/documents/ICD/ICD-206.pdf (a scanned file, pages 2 to 5 read as images). Section D.3.d wants a source summary statement: strengths, weaknesses, which sources corroborate or conflict. Section D.5 wants a record of a dynamic internet source kept for at least one year.
- PHIA probability yardstick: https://www.gov.uk/government/publications/explaining-uncertainty-in-uk-intelligence-assessment/explaining-uncertainty-in-uk-intelligence-assessment. Seven bands, for example "likely" is about 55 to 75 percent.

These are standards for government analysts. They are a yardstick here, not an obligation (judged).

## Question 1. Are source, inference and unknown kept apart?

In the narrative yes. In the labelled lines often not.

Method: 20 entries since 2026-11-15, seed 20261226, fixed quota by kind and priority. One reader (this lane) marked 290 sentences. No second reader checked the marks. Text only, not `actions[]` or `summary`.

| Mark | Sentences | Share |
|---|---|---|
| S, a named source states it | 232 | 80% |
| I, inference shown as such | 11 | 4% |
| U, stated as unknown | 12 | 4% |
| X, cannot tell | 35 | 12% |

32 of the 35 X stand in a labelled line (Exposure, Detection, Triage, Defender takeaway) or its paragraph. That is 32 of 87 labelled sentences (37%), against 3 of 203 in the narrative (1%) (measured).

Examples of X:

1. `entries/2026-11-20/usi-lugano-online-forms-vulnerability-exploited.md:87`: "check any forms, survey or application-intake system, your own or a supplier's". Cited to laRegione. The page holds no such advice.
2. `entries/2026-11-24/cve-2026-134624-n-able-mail-assure-spamexperts-ssrf-kev.md:96`: "re-issue the integrations that lost their tokens, confirm the fixed build on any Local Cloud". Cited to N-able. The page names neither tokens nor Local Cloud.
3. `entries/2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption.md:84`: the Detection line has no citation and no word that it is derived.
4. `entries/2026-12-23/dicker-data-temporary-access-passes-delegated-admin.md:66`: "This matters for any organisation whose Microsoft 365 tenant a reseller or managed service provider administers". A platform judgment without a mark.
5. `entries/2026-11-26/okta-ai-agents-mail-tm-disposable-signups-blocklist-decay.md:65`: "will very likely stop matching within weeks". This is Okta's judgment. The sentence does not say so.

The cause is a rule, not carelessness. `prompts/cti-run.md:557` says that the platform's own inference "stands after the citation", and that a citation vouches for the uncited sentences before it. Position is the only mark. No text on the site explains it (a grep of `site/build.py` for inference or judgment found nothing) (measured).

Check of the cited page: I read 10 pages that a takeaway or triage line cites. On two (N-able, laRegione) the advice is not there. On two (Grafana, ServiceNow) part of it is not: "anonymous-access dashboards first", "out of cycle". On six it is there or follows closely (Rapid7, SOCRadar, Hudson Rock, Okta, Dragos, StepSecurity). An eleventh page (Apiiro) returned no text (measured, small sample, not random).

Since November: takeaway lines 256, with 150 ending on a citation, 55 with an uncited tail, 51 with no citation. Of the 51, 45 name no owner and no derivation (measured, by pattern).

## Question 2. Are the words of likelihood used the same way?

No, and no yardstick exists. A grep for yardstick, ICD 203 and likelihood in the operating prompts, `docs/pipeline.md`, `config/` and the agent definitions finds none (measured). `prompts/cti-run.md` tells the composer to carry the source's modality word for word. That is right, and it moves each source's private scale into one store.

Counts in 264 bodies since November (measured): could 144, may 131, possible 39, assesses 27, likely 31, suspected 31, potentially 24, appear 22, appears 17, possibly 14, might 10, "high confidence" 10, "moderate confidence" 8, probably 3, unlikely 3, "highly likely" 3, "low confidence" 0.

- could and may are the vendor's impact wording, not estimates. They dominate and do no harm (judged).
- Of 42 uses of likely, unlikely, probably and believed, 33 have an owner earlier in the sentence and 9 have none (measured, by pattern, misses read by eye). Two that matter: the Okta case above, and "the payload probably ran" at `entries/2026-11-13/wfx-phantom-github-actions-ci-secret-stealer-stolen-tokens.md:94`.
- Okta's page prints the ICD 203 table with percentages. The entry kept "very likely" and dropped the scale and the owner. Two readers would not read the same number (judged).
- Confidence and likelihood in one sentence, which ICD 203 forbids, occurs because sources write it. Copying it with its owner is correct for a relay (judged).

The frontmatter field `confidence: high | medium | low` has no definition. `docs/pipeline.md:214` lists the values only. Since November it is high 132, medium 131, low 1. The page shows it beside the rating and the verification value (measured).

## Question 3. Do the Admiralty ratings discriminate?

No (measured).

| Set | Entries | B2 | A2 | All others |
|---|---|---|---|---|
| All, rated only | 999 | 43% | 33% | 25% |
| Since November | 264 | 43% | 43% | 14% |
| Since 2026-11-15 | 195 | 44% | 42% | 15% |

- D, E, 4, 5 and 6 are never used. F was used once. Credibility is 2 in 229 of 264 (87%).
- The letter mostly repeats the kind. A on 106 of 132 vulnerability entries. B on 50 of 59 threat entries.
- The rating does not follow error. Entries with a correction: A2 20%, B2 15%, B3 17%, A1 2 of 11. Confidence high 20%, medium 14%. No gradient in the expected direction. Limit: high-priority entries are read more, so more errors are found there.
- None of the 50 corrections since November touched `classification`, `verification` or `confidence`. A wrong claim never lowered a rating.
- Two labels contradict each other. 85 of 108 `multi-source` entries (79%) carry credibility 2, defined in the profile as "not independently confirmed". The reader sees "A2 multi-source" in one row (`site/build.py:3562`). Since 2026-12-20 it is 13 of 20. The gate checks only the other direction, credibility 1 with a single source (`tools/check_run.py:4791`).

What would discriminate: who looked at the decisive claim. I derived it from fields on file for the 264 entries: owner about its own product or jurisdiction 107, one lab or outlet 92, victim about itself 30, two parties looked 21, claim not confirmed 14. Entropy rises only from 1.73 to 1.93 bits (measured). The gain is meaning, not spread: each value tells a reader what to doubt (judged).

`sourcing_note` already does this work in words and matches the ICD 206 source summary statement. Its median length fell from 71 words in November to 26 since 2026-12-20. This part holds.

## Question 4. Alternatives and attribution

Holds (mostly judged).

- Entries with an actor entity since November: 36. 19 state a confidence level, "likely" or "suspected". 23 state a limit, an overlap or a non-attribution (measured, by pattern).
- In the 20-entry sample every attribution names the party that makes it. Where the evidence held a rival reading, the entry named it: the 82 and 143 municipality counts (BabidiGhost), CyberAv3ngers overlap (TURNTAG), the decoy target (NetScaler), the unreconciled injection times (OptimJack), Broadcom's silence on exploitation (vCenter), the "pentest" commit messages (Adoptium).
- An explicit "another explanation" formula appears in 2 of 264 entries. The platform reports rival readings of sources and does not create its own. For a relay product that is the right limit (judged).
- Registry: 81 `attributed-to` edges, all with a source entry. 32 have no note. 7 notes carry a confidence word (measured). An edge drawn from a leak-site claim and one from a national authority look the same unless the note is read. The entity page and the export lose the confidence that the entry states.

## Question 5. Does the two-source rule catch errors or delay true facts?

Neither, mainly. It works as a label.

**Corrections.** The store holds 452 corrections in 334 entries. I read a random 90 of the 287 on entries discovered since 2026-07-11 (seed 20261226) and named the cause (one reader):

| Cause | Of 90 | Could a second source have caught it? |
|---|---|---|
| The entry said something its cited page does not say | 65 (72%, 95% interval 62 to 80) | No |
| Metadata, priority, citation place, unit | 13 | No |
| True when written, overtaken by a newer fact | 9 | No |
| The source itself was wrong or withdrawn | 3 (3%, interval 1 to 9) | Yes |

The three: a proof-of-concept repository that was removed (DrayTek, single-source), a newspaper wider than the victim's own notice (Publica, multi-source), a vendor notice behind its own changelog (MikroTik, multi-source). Two of three already had two sources.

Corrected entries since July: multi-source 28%, single-source 20%, victim 17%, national CERT 14%. More sources come with more corrections, because more pages mean more restated facts (cause judged).

Limit: corrections show only what was found. An error that the rule stopped before publication leaves no correction. The audit checks an entry against its cited pages, so a wrong source is harder to find than a wrong paraphrase.

The verifier finds the same class. In run records since 2026-11-15, F3, F4, F13 and F14 (text beyond its source) are 1,241 of 2,387 coded findings. F17 (rating) is 7 (measured, line count).

**Delay.** 156 of 264 entries since November (59%) shipped on one source. The rule does not block. Of 434 borderline-drop lines since 2026-11-15, 89 mention sourcing and in about 36 it is the main reason (my reading). Four of these subjects were published later: FileMaker CVE-2026-86934 after 1 day, Trellix HX after 1 day, Matrix42 after 7 days, pCloud Pass after 2 days. None of the 36 was shown false in the store. The other 32 have no later record, so their truth is unknown.

One hold broke the rule itself. `runs/2026-12-17/2026-12-17T0355Z-intel.md:2355` drops FileMaker as "KEV listing only" and waits for "a second report". A CISA listing is a national authority's own advisory, which the carve-out accepts alone.

## Findings, ranked by effect on a reader

1. **Platform advice stands under a source's citation or under none.** 37% of the labelled sentences in the sample, the lines a responder and an agent act on. An agent that reads the Triage line cannot tell a vendor's discriminator from a derived one. Confidence high for the pattern, medium for the share.
2. **The trust labels do not inform and contradict each other.** Two values cover 86%. "Multi-source" and "not independently confirmed" stand together on 79% of multi-source entries. `confidence` is undefined. Confidence high.
3. **The error class is paraphrase, not bad sources.** 72% against 3%. Effort on source counting cannot lower it. Confidence medium to high.
4. **Likelihood words lose their owner in 9 of 42 uses**, and no scale is defined. Confidence high, effect small.
5. **Attribution edges drop their confidence.** 32 of 81 edges have no note. Confidence high, effect small.
6. **Cited pages vanish.** 3 of the 90 sampled corrections come from a page that moved or was removed. ADR 0022 keeps bodies out of git. ICD 206 D.5 asks for a one-year record. The `evidence[]` quote is the record, and it is required only for critical entries and exploited CVEs. No change proposed: storing pages costs more than it returns (judged).

## Proposals

### D1. Name the owner of advice in the labelled lines

- What is: position after the citation marks an inference (`prompts/cti-run.md:557`).
- Change: inside a labelled line, the platform's own step opens with "Derived:". A citation there covers only what the page states. One legend line on the entry page explains the word.
- Replaces: the sentence "Your own inference from a cited mechanism stands after the citation", and for labelled lines the rule that a citation vouches for the uncited sentences before it.
- Alternative: a structured field per advice item. Clearer for agents, but a schema change across site, gate and export.
- Cost: about 40 prompt tokens net, one word per derived step, a change to verifier check 4 and one site string. About half a day of work.
- Breaks: old entries lack the mark. The legend must give the start date.
- Test: recompose the labelled lines of the 20 sampled entries. Two cold readers mark S or derived. X must fall from 12% to under 3%, and the readers must agree on 90%.

### D2. One basis value in place of `confidence` and the `multi-source` label

- What is: three trust fields, one undefined, two in conflict.
- Change: `verification` gets the five values of question 3 (who looked at the decisive claim). `confidence` is removed. The Admiralty code stays in the data and in the export. The page shows the basis in words first.
- Replaces: `confidence`, the value `multi-source`, and the row "A2 multi-source".
- Smaller alternative: keep the fields and add the missing gate direction. `multi-source` with credibility 2 FAILs, so the composer must write that the second page restates the first. This costs one line in `tools/check_run.py`.
- Cost: enum change in `docs/pipeline.md`, `site/content_model.py`, gate, templates, exports. One to two days. Old values map by script from fields on file.
- Breaks: consumers that filter on `confidence` or `multi-source`.
- Test: map the 264 entries by script, then two cold readers assign the basis to 30 of them from the text. Agreement under 80% means that the values are not clear enough.

### D3. A single first-hand source is a label, never a drop reason

- What is: "single source" appears as a ground for a drop, once against the carve-out.
- Change: a drop line may not rest on sourcing when the owner, a national authority or the victim speaks first-hand. It names the missing relevance instead or the item ships with its basis.
- Replaces: the reopen condition "a second report" for these classes.
- Cost: one sentence in PD-5, no tool. Expected volume: 2 entries in six weeks (FileMaker, Trellix) in the replay above.
- Breaks: little. Relayed customer e-mails, leak-site claims and anonymous-source stories stay held.
- Test: apply the sentence to the 36 lines. FileMaker and Trellix must ship on the first day. No leak-site claim may.

### D4. A likelihood word stands with its owner

- What is: 9 of 42 uses without an owner.
- Change: the gate notes "likely", "probably", "believed" with no named owner in the sentence. The platform itself uses only the ICD 203 terms, and only after "Derived:".
- Replaces: the verifier's search for the same defect under F3 and F13.
- Cost: one pattern check, about two hours. In 264 entries it would have fired 9 times.
- Test: run the pattern on the store. More than 1 false hit in 10 means that it stays with the verifier.

## Questions for the operator

1. The Admiralty code is a hard rule (ADR 0010, "exactly one rating"). It gives two values in 86% of entries and never moved after an error. Keep it for exchange with other teams, at almost no cost, or drop it for the basis value and lose a code that such teams expect? My advice: keep it in the data, take it out of the first line a reader sees.
2. The two-source rule is a hard invariant (ADR 0002). The evidence does not speak against it. It says that the rule prevents few of the errors on file. Keep it as it is, and judge new verification effort by how it lowers paraphrase errors.

## Not tested

- Agreement between two raters, for the sentence marks, the ratings and the causes of correction. All were marked by one reader.
- The rating before a correction for entries older than November. The clone holds 50 commits, so earlier states were not read.
- How many errors the two-source rule stopped before publication. Nothing records them.
- Whether the 32 held items without a later record were true.
- ICS 206-01 on citing public information. Not read.
