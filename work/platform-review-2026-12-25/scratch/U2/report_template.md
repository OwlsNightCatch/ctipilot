# U2: entries cut to the essentials

Lane report for wave 3. Nothing outside `wave3/U2.md` and `scratch/U2/` was changed. All words are counted without citation parentheses unless a line says "gate count". Ranges read "median / 90th percentile".

## The answer in short

- **An entry is about twice as long as its job needs.** The main analysis has a median of 385 words over the last 14 days (gate count) and 509 since 1 October. Ten rewrites carry the same decisions in 40% of the words: 7,995 to @@NEWSUM@@.
- **The bound made it long.** The 550-word limit of v4.17 became a target. Entries landing at 500 to 550 words went from 3 to 16% a month before October to 49% in October and 57% in November.
- **Half of the narrative changes no decision.** In a random sample of 120 narrative sentences, 60 carry nothing a responder uses.
- **Prose rules alone did not work.** The operator asked for short entries on 2026-08-28. The prompts said so and the text grew. The fix is a budget per part that the gate enforces, and fewer rules that push text in.
- **The proposal cuts @@NETCUT@@ bytes from the prompts**, moves the decision to the top at render time for all 1,307 entries, and lets the audit trim the live window with cut-only records.

## 1. Measurements

373 entries were first published since 2026-10-01, 75 of them since 2026-12-12. The store holds 1,307.

| Part (gate count) | Since 1 Oct | Last 14 days | Today's bound |
|---|---|---|---|
| Title | 31 / 50 | 18 / 22 | 160 characters |
| Headline | 16 / 19 | 15 / 17 | 120 characters |
| Summary | 94 / 135 | 75 / 95 | 100 words |
| Main analysis | 509 / 550 | 385 / 543 | 550, deep dive 1,100 |
| of it narrative | 269 / 349 | 197 / 322 | none |
| Exposure | 51 / 92 | 52 / 95 | 3 sentences |
| Detection | 77 / 124 | 67 / 104 | 3 sentences |
| Triage | 38 / 55 | 25 / 45 | 3 sentences |
| Defender takeaway | 58 / 101 | 52 / 93 | 3 sentences |
| One update section | 138 / 322, max 703 | 122 / 254, max 328 | **none** |
| One action | 57 / 91, max 225 | 46 / 71, max 93 | **none** |
| `immediate_action` | 90 / 125 | 87 / 99 | 60 (v4.157) |
| `sourcing_note` | 63 / 112 | 38 / 71 | 90 |
| Whole entry without quotes | 782 / 1,463 | 635 / 986 | **none** |

| Main analysis, gate count (entries) | Since 1 Oct | Last 14 days |
|---|---|---|
| critical | 525 / 666 (18) | 411 / 533 (5) |
| high | 541 / 570 (83) | 474 / 549 (18) |
| notable | 517 / 550 (237) | 366 / 538 (41) |
| routine | 257 / 419 (35) | 176 / 219 (11) |
| vulnerability | 498 / 550 | 395 / 543 |
| incident | 444 / 550 | 257 / 542 |
| threat | 541 / 550 | 501 / 548 |
| research, policy, annual report | 492, 339, 421 / 524 to 544 | too few |

**The bound became the target.** Monthly medians of the main analysis: May 323, June 207, July 368, August 613, September 537, October 541, November 520, December 435. 335 of 373 entries since October run past 300 words, 19 past 550. No entry since October is marked a deep dive.

**The reader waits for the decision.** Before the first labelled line stand 5 sentences and 183 words (last 14 days). Before the takeaway stand 8 sentences and 299 words. Sentences are long: 33 / 56 words, and 45% exceed 35. 477 of 735 narrative paragraphs since October exceed 100 words.

**Much is said twice.** 82% of summary sentences have at least three quarters of their content words in the main analysis. Actions share 80% of their words with it. One third of update-section sentences repeat the main analysis. A version, date or CVE id stands on 2.33 surfaces on average, and 32% stand on three or more. 21% of the 6,681 citations directly repeat the citation before them.

**The repeats are where the errors are.** Over six fires (20 to 25 December, 881 first-pass claims), title, headline, summary, immediate action, actions and record summaries hold 26% of the claims and 39% of the defects (62 of 161).

| Surface | Claims | Defect rate |
|---|---|---|
| headline | 46 | 33% |
| title | 39 | 33% |
| summary | 60 | 28% |
| actions | 48 | 23% |
| main analysis | 368 | 18% |
| changelog section | 122 | 7% |

**Length costs money.** A checked claim row costs about 0.03 USD. Verification averages 14.6 of 36.3 USD a fire, 40%.

### Where the length comes from

1. **A single high ceiling.** 550 words for a routine theft report and a critical zero-day alike. `entry_record.py outline` prints "headroom", which invites filling it.
2. **Rules that ask for text.** "3 to 6 sentence narrative", "one to three sentences each" for four labels, "every telemetry class, never a selection", a takeaway "on every entry", "each entry carries the specificity its sources support".
3. **The verifier only pushes in.** Check 16 flags every supported field that "dropped out" (F8: 76 findings on first passes since 10 December). Repetition (F11) is advisory, and no check asks about length. Between first and last pass, 67 of 82 new entries grew and 7 shrank, by 35 words on average (314 to 353 at the median).
4. **Missing bounds.** Update sections, actions, label length and sentence length have none.
5. **The worked example is long.** The "worked good" fragment in `prompts/entry-template.md` has 245 words and opens with a 73-word sentence. It is the text every fire imitates.

## 2. The ten filler patterns

Two counts. "Sample" is a hand classification of 120 random narrative sentences (seed 1225). "Store" is a pattern search over all 2,417 narrative sentences since 1 October, which undercounts.

| # | Pattern | Sample | Store: sentences, entries | Example |
|---|---|---|---|---|
| 1 | What no source says | 14 | 154, 134 (36%) | "None of the four critical CVEs was in CISA's KEV catalogue as of its 2026-12-15 release" |
| 2 | Victim story and scale numbers | 13 | 58, 50 (13%) | Oracle's release "carries 305 new patches; Tenable counts 281 unique CVEs" |
| 3 | Disclosure chronology | 9 | 89, 76 (20%) | "ENISA's entry appeared on 2026-11-27, the day heise reported the flaw" |
| 4 | Versions repeated from `cves[]` | 6 | 141, 102 (27%) | The four branch ranges of Vite, in `cves[]`, Exposure, narrative and action |
| 5 | Who relays whom | 3 | 131, 100 (27%) | "Singapore's CSA relayed F5 Labs' report of a campaign exploiting a different flaw" |
| 6 | KEV or CERT restatement | with 5 | 114, 91 (24%) | "CERT-FR issued an alert the same day" |
| 7 | Actor history and attribution colour | 7 (with 8) | 85, 69 (18%) | Lumen's history of an actor's router network |
| 8 | Company profile | with 7 | 37, 36 (10%) | "Axpo, the largest Swiss electricity producer, which belongs to …" |
| 9 | Second scores | 5 | not searched | "The CNA scores it CVSS 4.0 9.4 and Red Hat CVSS 3.1 9.9" |
| 10 | Credits, revisions, narration of the document | 3 | 82, 67 (18%) | "The other two sets show what follows an intrusion" |

The sample split is 60 used, 60 not used, which is 49% of the words. One rater (me), margin about 9 points. 35 of 341 Detection lines since October say that there is nothing to detect (7 of 62 in the last 14 days). The gate has warned about that opening since v4.157.

## 3. The budget

### Principles

1. **Decision first.** What to do, am I exposed, how does it show. The mechanism follows.
2. **Every fact stands once.** Versions, scores and exploitation status are fields. Steps are actions. Prose explains.
3. **A sentence that changes no decision is cut**, however well sourced.
4. **Silence is allowed.** A part with nothing to say is absent. It never says that it is empty.
5. **A bound is a ceiling the gate holds**, not a length to reach.

### What is a field and no longer prose

| Fact | Where it stands | Prose |
|---|---|---|
| Affected and fixed versions, CVSS, vector, auth | `cves[]` | only in the patch action |
| Exploited, on KEV, no patch | `cves[].status` | only where it is the news |
| What no source knows | `sourcing_note`, one clause | never |
| Steps to take | `actions[]` | takeaway adds only what they lack |
| ATT&CK ids | `techniques[]` | never, except in a depth part |
| Who else reported it | `sources[]` | never |

### Words per part

| Part | routine | notable | high | critical |
|---|---|---|---|---|
| Summary | 45 | 45 | 45 | 45 |
| Main analysis | 100 | 200 | 250 | 250 |
| One labelled line | 80 | 80 | 80 | 80 |
| One update section | 60 | 60 | 60 | 60 |
| One action | 60 | 60 | 60 | 60 |
| `immediate_action` | n/a | n/a | n/a | 45 |
| `sourcing_note` | 35 | 35 | 35 | 35 |
| One sentence or list item | 40 | 40 | 40 | 40 |

- **Kind does not change the budget.** Priority does. The ten rewrites cover vulnerability, threat and incident and all fit. Policy, research and annual reports were not rewritten. They follow the priority row until a fire shows a need.
- **Citations do not count.** Today the anchors count, so a tight bound would push out sources. That must not happen.
- **Order in the file stays** Exposure, Detection, Triage, Defender takeaway. 939 entries, the gate, the exports and triage agents rely on it. The site shows the decision first.
- **An update section** opens with the change and closes with its consequence. Nothing that stayed the same appears.
- **A deep dive** keeps the same short entry and adds a `## Depth` part of at most 600 words. The site folds it. A fire writes one only for `deep_dive: true`, which no fire has used since September.

### Which check holds which bound

All from prompt version v4.159. Entries of earlier fires are never judged again.

| Bound | Check | New entry | Entry this fire updated |
|---|---|---|---|
| Main analysis | `entry-shape` | WARN above, FAIL above 1.5 times | WARN when the fire grew it past the bound (rule of v4.24, new number) |
| Summary, immediate action | `entry-shape` | WARN, FAIL above 1.5 times | same, when the fire changed the field |
| Labelled line | `labelled-lines` | WARN, FAIL above 1.5 times | WARN when the fire grew that line |
| Update section | `entry-shape` | n/a | WARN, FAIL above 1.5 times, this fire's section only |
| Action, sourcing note | `action-items`, sourcing-note check | WARN, FAIL above 1.5 times | when the fire changed the field |
| Sentence or list item | `entry-shape` | WARN | WARN, this fire's section only |
| Takeaway or an action present | `labelled-lines` | FAIL when both are missing | WARN |

A WARN already stops a push (`publish_run.py push` exits 4) unless the fire accepts it by name. FAIL cannot be accepted. The gap between the two leaves room for the rare entry that needs 300 words.

**Effect if judged on today's entries:** of the 75 entries of the last 14 days, 69 exceed the main-analysis bound and 50 exceed one and a half times it. This is a real change of habit, not a trim.

## 4. Proof: ten entries rewritten

Words are summary, main analysis, sections, actions, note and immediate action. "Claims" is what `tools/claim_ledger.py` would hand to a verifier. "First screen" is headline, first summary sentence, actions, takeaway and Exposure.

@@TABLE@@

- **Totals:** @@TOTALS@@
- **First screen** falls from 254 to 127 words at the median. At 240 words a minute that is about 32 seconds. The whole entry falls from 878 to @@MED@@ words, about 1.4 minutes.
- **No new facts.** A script compared every version, date, count, CVE id and code token with the published entry. None was introduced.
- **Every rewrite fits the budget** on every part.
- **Labelled lines.** All survive but one: Bedag's Detection line, which said there was nothing to hunt. DEUTZ gains a Triage line from facts the entry already cites.
- **Some repetition stays on purpose.** Bedag and SIG state the current fact in the main analysis and in the dated section that brought it. The changelog rule wants both.
- **Gate trial.** I ran today's `labelled-lines` and `entry-shape` checks over them as new entries. Two warned on the three-sentence cap, which the word cap replaces. 15 of 52 sources lost their last citation. That is by design for relays. A page that supports only a field or an action keeps one evidence quote, which the gate already accepts (request P1 says so).

### What was removed, and why it is not needed

Reasons: **F** stands in a field, **A** stands in an action, **D** changes no decision, **S** superseded, **O** another flaw or product.

| Entry | Removed claims |
|---|---|
| Cisco ASA/FTD | KEV date and CISA's class name (F). Scores and descriptions of the four companion flaws, build list (F). "The advisory does not say who or how many" (D, note keeps it). |
| PaperCut | Who briefed the vendor, "second AI attack in a few months", "no knowledge of the attackers", CERT-FR's alert (D). 10 December build numbers (F, covered by "before 25.0.15 and 26.0.8"). Cleanup steps in the takeaway (A). VPN advice for administrators (D, a convenience, the block stands). |
| NetScaler | Publication date, score per flaw, bulletin quote, KEV absence, SSVC (F, D). FIPS builds in prose (F, A). Full list of data-path functions, 54 hours to first exploit, PoC format differences, doubts about AI use (D). |
| STARFACE | Vendor profile, missing CVE id, number of partners, second press link (D). Number spoofing with banks (D, the toll-fraud risk stays). Shield module (O). Repeated cleanup steps (A). |
| Ivanti ITSM | 13 environments, "a handful", Expel's five organisations, wave times, certificate expiry (D). Tool brand behind the automation (D). "No zero-day", the unrelated 8 December flaw (O). Press timeline (D). |
| DEUTZ Serdia | "Hundreds of enterprises", first detector, upload ratio, seven revisions in two hours, tool attribution (D). Unconfirmed update script (D). |
| Vite | KEV and EUVD dates, score, version ranges in prose (F, A). September scanning of CVE-2026-39364 (O). 700 addresses, three payload versions, timing after the CVE id, Unit 42 relay, how the implant hooks Node, loader language (D). |
| Redis | 27 commits, 8.4 MB, access-key service dates (D). Aikido's earlier view, the older post's wording, older pinning advice (S). Terraform checks (D). |
| SIG | Relay chain, businesses not affected, suspended services, speculation nobody confirms (D). |
| Bedag | Denials of a ransom demand, fishing licences, statements of other cantons, status times (D). "No vector to hunt" (says nothing). |

### What survived

| Entry | Who is affected | How to tell | What to do | How to detect | What changed |
|---|---|---|---|---|---|
| Cisco | yes | yes | yes | yes | yes |
| PaperCut | yes | yes | yes | yes | no update |
| NetScaler | yes | yes | yes | yes | yes |
| STARFACE | yes | yes | yes | yes | no update |
| Ivanti | yes | yes | yes | yes | yes |
| DEUTZ | yes | yes | yes | yes | no update |
| Vite | yes | yes | yes | yes | yes |
| Redis | yes | yes | yes | yes | yes |
| SIG | yes | yes | yes | no source gives any | yes |
| Bedag | yes | yes | yes | no source gives any | yes |

**Limits.** I classified, rewrote and checked alone. The rewrites were compared with the published text, not with the source pages. "Nothing lost" needs a second reader before v4.159 ships. A replay costs little: one fresh reader gets each pair and names any decision it can take only from the old text. All ten files are in `scratch/U2/rewritten/`.

### Pair 1: PaperCut (critical), @@W1@@

**Before**

@@OLD1@@

**After**

@@NEW1@@

### Pair 2: Vite (notable, with an update section), @@W2@@

**Before**

@@OLD2@@

**After**

@@NEW2@@

## 5. The entries that exist

### At render time, for all 1,307 entries, with no file changed

912 entries carry a takeaway, 505 an Exposure line, 478 a Detection line. 1,063 have a takeaway or an action. 239 have neither labels nor actions and keep today's order.

1. **Decision first on the entry page.** Order: immediate action, actions, takeaway, Exposure, Detection, Triage, "What happened", updates, evidence, sources. Nothing is dropped.
2. **Fold a long narrative.** Above 120 words, show the first two sentences and fold the rest under "Full analysis". Folded text stays in the HTML, so search, print and jumps to anchors keep working (`_fold` and `app.js` do this today).
3. **Fold older updates to one line.** `render_update_sections` keeps the newest section open instead of three. A folded row shows date, type and the first sentence of the record summary.
4. **One marker for a repeated source.** When a citation repeats the one before it in the same paragraph, print one short marker that keeps the link and carries the full label as its title. That hits 21% of citations.
5. **Lists as lists.** In Detection and Exposure, three or more parts split by semicolons become bullets.
6. **The card shows the short form.** `render_entry_card` prints the whole analysis, all quotes and every section today. It should print summary, actions, takeaway and Exposure, then a link. U1 owns the card, this is the text it should take. The feed bodies and `data/briefbook.json` keep the whole text.

Effect on the last 14 days: the words a reader meets first go from 466 / 748 (headline, actions, analysis, sections) to 194 / 278. Across the store: 525 / 1,114 to 160 / 290.

### Trimming through the changelog

Yes, for the live window only, as cut-only internal records. The mechanism exists since v4.101 and needs no section.

| Active at 2026-12-25 16:00Z | Entries | Over the new bound | Critical or high, over | of them over 1.5 times |
|---|---|---|---|---|
| 7 days | 67 | 62 | 26 | 20 |
| 14 days | 106 | 100 | 41 | 32 |

- **Which first:** the 20 critical and high entries of the 7-day window over one and a half times the bound. Then the other 6. Then stop.
- **How many:** about 20 to 25 per weekly audit. Notable and routine entries leave the window by themselves within days.
- **How far:** whole sentences and paragraphs only, no rewording. Removing the unused half of the narrative brings 14 of the 15 critical and high entries of the last 14 days that exceed one and a half times the bound below that mark. It brings only 2 of the 22 over the bound itself within it. A cut-only trim reaches "acceptable", not "short". Do not order a rewrite: each reworded sentence is a new claim to verify.
- **Cost:** a cut leaves every other claim id unchanged, so a post-fix pass gets no new claim from it. The work is one `outline`, one read and one line in an `apply` batch file. My estimate is 0.10 to 0.20 USD per entry and 2 to 5 USD per audit. It is not measured. The audit of 13 December did two such trims and no cost was split out.
- **Natural decay:** 26 of the 67 entries active in 7 days were first published before that window. An update that rewrites an analysis over its bound brings it down in the same record (request P7), so old entries shrink when they matter again.
- **Not proposed:** a wave over the 1,114 store entries above 200 words. Render-time folding covers them.

## 6. Requests

### 6.1 Prompts

I applied every change below to a copy and counted bytes. The composed blocks stay in sync (`compose_prompts.py --check`), and `test_prompt_commands.py` passes 7 of 7. The heading "The actionability contract" keeps its name, because `CLAUDE.md`, two other prompts, the entry template, the verifier definition and `check_run.py` refer to it.

@@BYTES@@

`scratch/U2/patch.py` holds the anchors and applies all changes in one run to a copy. The text to cut is the old passage from the start anchor to its end. The text to add is whole:

@@PATCHES@@

What each cut replaces, and what must not get lost:

- **P1** replaces "one to three sentences each" and "never a selection". Every telemetry class a source names is still named, once and in a few words.
- **P5** drops the instruction to reserve 30 words. The scope clause stays.
- **P6** keeps all three tests, the compromise check and the required steps beyond the patch.
- **P7** keeps the full list of surfaces, the rule on dated sections and the re-read of revised pages. It drops its incident stories, and P5, P6 and P14 drop theirs. Some are not in `prompts/CHANGELOG.md` yet, so the v4.159 entry names their dates (2026-12-02, 12-04, 12-05, 12-06, 12-20, 12-24).
- **V1** is the change that stops the growth. F8 is now a missing fact that changes a decision. It names the sentence it can replace. F11 asks for the cut.
- **V2** lets one citation cover the uncited sentences before it in the same paragraph. Each sentence is still a claim row with a page to check, see 6.2.

Also needed in the same commit: banner bump and CHANGELOG entry for v4.159 in both master prompts, the bounds in `docs/pipeline.md` (lines 148, 443, 1460 and 1466), and a decision record "A word budget the gate enforces" that refers to 0008 (triage-ready entries) and 0016 (one entry per finding).

**CLAUDE.md:** no bound stands there. One clause changes: "Every entry closes with the labelled lines its sources support" gets "within the word budget of Phase 4".

### 6.2 Gate and claim ledger

| # | File | Change | Reason |
|---|---|---|---|
| G1 | new `BUDGET` table in `site/content_model.py` | One table: words by part and priority. `reader_words(text)` counts without citation parentheses. | The bound is hard-coded in `check_run.py` (lines 6062, 6386, 6454), `entry_record.py` (579) and `window_review.py` (166). |
| G2 | `check_entry_shape_v417` | Read the table. Add the update-section, sentence and 1.5 times rules of section 3. Version gate v4.159. | Six bounds are missing or loose. |
| G3 | `check_labelled_lines` | Replace the three-sentence cap by 80 words. FAIL only when takeaway and actions are both missing. | Three sentences of 62 words pass today, four of 15 words do not. |
| G4 | `action-items`, `_SOURCING_NOTE_MAX_WORDS`, `SUMMARY_MAX_WORDS`, `IMMEDIATE_MAX_WORDS` | 60 new, 90 to 35, 100 to 45, 60 to 45. | Section 3. |
| G5 | internal trim rule (line 6062) | Use the bound of the entry's priority for a v4.159 fire. | Without it the audit cannot trim an entry between 250 and 550 words. |
| G6 | `claim_ledger._prose_claims` | An uncited sentence followed by a citation in the same paragraph gets that citation's URLs and passages. It stays its own row. | One citation per run of sentences must not weaken verification. Today such a sentence is a row without a page. |
| G7 | `check_run.py` page checks | Same rule for number and CVE checks in uncited sentences. | Same reason. |
| G8 | `_WORD_FIGURE_RE` (line 4744) | Accept the new bounds beside 550 and 1,100. | The audit's word figures stay checked. |

G6 ships before or with P1, never after.

**Saving:** 26% fewer claims at an unchanged rate is about 3.8 USD of an average 36.3 USD fire. This assumes cost follows claim rows.

### 6.3 `tools/entry_record.py`

| # | Change | Reason |
|---|---|---|
| E1 | `outline` prints each part as `words/bound` and marks only what is over. The word "headroom" goes. | Printing free space invites filling it. |
| E2 | `add`, `apply` and `amend` print the section's words against 60 and refuse above 90. | The writer learns it before the gate. |
| E3 | `apply` accepts a deleted sentence as an empty replacement and prints words before and after per entry. | A trim batch of 20 entries needs one file and one call. |
| E4 | `run_record.py` (line 562) and `window_review.py` read G1's table. | One number in one place. |

### 6.4 Site

| # | Place | Change |
|---|---|---|
| S1 | `render_entry_page` | Decision first, order of section 5. Entries without labels keep today's order. |
| S2 | `render_entry_page` | Fold the narrative above 120 words after two sentences. Fold `## Depth` always. |
| S3 | `render_update_sections` | `keep_open=1`, each older section one line with its first sentence. |
| S4 | `enhance_brief_item_html` | Marker for a repeated citation, bullets for semicolon lists. |
| S5 | `render_entry_card` | Short form for the page, whole text for feeds and `briefbook.json`. With U1. |
| S6 | pages that lift the takeaway | Fall back to the first action when there is no takeaway. |

### 6.5 Order of work

1. S1 to S4 and S6. They help every reader at once and need no prompt change.
2. A second reader checks the ten pairs.
3. G1 to G8 and E1 to E4 with their tests.
4. P1 to P14, T1, T2, V1 and V2 as v4.159, in one commit with the gate.
5. The next audit trims the first 20 entries and measures the cost per entry.
6. After two weeks, measure again. Success is a median main analysis of at most 180 words, F8 findings no higher than today per entry, and a first screen under 150 words. If more than a third of the entries land within 10% of a bound, the bound is a target again and goes down.
