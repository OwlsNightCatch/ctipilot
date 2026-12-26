# Ranked findings before the cold review

Merged from lanes A to K. Rank: effect on a reader times confidence, divided by cost. Each finding names the lane files that hold its evidence, the proposal, and the decision record or rule it speaks against. Numbers are as the lanes measured them. "Judged" marks a single rater's judgment.

## R1. Triage drops what a later fire publishes

- **What is.** Collection finds the signal. The inclusion gate then drops items that are published days later.
- **Evidence.** Lane B: 36 of 36 outside reference items reached a fire's files, 33 have an entry, the 3 missing were all dropped. Of 635 delay hours on 18 items, 53% fall on "dropped first". Lane C: 30 dropped CVEs later got a first entry, in 24 entries (1 critical, 7 high). The deciding facts were public on the last drop day in 16 of 24. Two blind readers of today's gate text agreed with each other on 26 of 30 past candidates and with the fire on 19 and 23. They would publish 11 and 7 of the 15 dropped items. Lane A: 10 of 81 December CVE drop lines lean on "no Swiss use known", and 2 of those were published later. Lane B: the v4.157 drop warning, replayed on 9 items, warns at the first drop for 5, later for 2, never for 2. It runs after writing and skips incidents.
- **Cause as the lanes see it.** Exposure has no yardstick, so fires guess whether the organization uses a product (against ADR 0030). The gate text (PD-11, 1,075 words, `prompts/cti-run.md:86-107`) grew by cases over about twelve releases. The drop check comes late.
- **Proposal.** (a) Guessed non-use is never a drop reason. Only a configured scope rule may say it. One product-class list from `site/product_classes.yaml` replaces three differing lists. (b) PD-11 rewritten as four tests, each with a "not when" line and the minimum evidence for "exploited", at 600 words or fewer. Replaces the calibration and breach-gate paragraphs and the examples. (c) The drop check moves to Phase 2, before writing. "Dropped before", "same as X" and "no known deployment here" stop counting as reasons. Replaces the late warning.
- **Cost and test.** Half a day, one day, about 10 USD a week. Test: replay the 74 December CVE drop lines and the 30 cards with two new readers (target 26 of 30 against the fire).
- **Speaks against.** ADR 0028 (a drop names its precondition, v4.157 form), ADR 0017 in its present wording of PD-11. Supports ADR 0030.

## R2. Published fix information is withheld, wrong or misplaced

- **What is.** The fact a responder acts on first, the fixed version, is the weakest fact on the platform.
- **Evidence.** Lane F: the Evidian entry (`entries/2026-12-23/cve-2026-146670-…md:29`, high, exploited) says the build numbers need a login. The public CVE record listed five fixed builds before publication. The verifier found them and the composer declined because the CVE record is not citable (`work/2026-12-24T0355Z-intel/iter1.record.json`). Lane E: `trim()` in `tools/vuln_sources.py` drops `solutions`, `workarounds` and `configurations`, present in 14.5% of 90,720 records, and the computed advisory then says "names no fixed version". Lane E, live today: the CVE page takes Fix and Affected from the newest entry (`site/build.py:6026`). 18 of 28 CVEs with several entries have differing fix texts and 6 show another product's fix (CVE-2026-109618, PHP, shows Xerox printers). Lane K: the IIS entry gives no fixed build for .NET 3.5 or 4.6.2 to 4.7.2, which CERT-FR lists.
- **Proposal.** Keep and quote the record's solution and workaround fields. Allow the CVE record as a corroborating source for fix and workaround only, never as the sole source of a finding. The CVE page lists Fix and Affected per entry with a link, instead of "newest wins".
- **Cost and test.** One gate exception with a test, one full re-read of the record cache, a small site change. Test: the Evidian, F5 APM and IIS cases show their fixed builds.
- **Speaks against.** The hard rule "never cite an NVD or MITRE per-CVE page" (`tools/check_run.py:196-212`), ADR 0045 (its stated reason, that the record has no such field, is wrong per lane E).

## R3. Most drops cannot come back, and some are invisible

- **Evidence.** Lane C: 298 of 378 December drop lines carry no CVE id. A backfilled drop returns only on exploitation (`tools/vuln_history.py:119`), and a drop already known as exploited never returns (`:121`). No live `returned` event exists yet. Lane K: `vuln.py history CVE-2026-151113` says no fire dropped it, yet `runs/2026-12-18/2026-12-18T0355Z-intel.md:1904` did, without the id. Lane A: 47 of 379 drop lines say "reopen on a Swiss deployment", which no tool can detect, and a profile change reopens nothing. Step ledger: drops without a CVE id are lost after 14 days.
- **Proposal.** A typed reopen condition replaces the free "Reopen on" text. Every drop line of a vulnerability carries its CVE id.
- **Cost and test.** About a day. Test: feed in the 24 regret cases.
- **Speaks against.** ADR 0050 as built (returns on exploitation only).

## R4. The verifier loop holds, but its late passes buy nothing and its target is off

- **Evidence.** Lane F: residual error on 25 seeded claims of critical and high entries: 23 supported, 2 partly, 0 unsupported. The two last audits found 23 defects in 1,169 claims (2.0%). The loop is 42% and 60% of the cost of the two fires read (step ledger). Passes 3 and later re-read 734 unchanged claims and found 0 truth defects on the current model. A flat cap at 4 passes would save 85 USD over 20 fires and miss up to 21 truth findings. The confirmation pass finds defects at 2.90 USD each. Step ledger: 0 of 8 loops since 12-20 ended on two consecutive CLEAN. Lane D: of 90 random corrections, 72% were the entry saying what its page does not say, 3% a wrong source. Lane H: first-pass truth findings per 100 claims rose from 4.4 to 12.0 over eight weeks.
- **Also.** Lane I: post-fix re-reads of claims already read correct twice cover 2,093 of 5,788 claims and gave 11 of 87 defects (0.53%). A study of 12-17 refused this cut at 1.2%. Skipping them saves at most 4.40 USD a fire and risks up to 0.85 defects a fire. Cost per truth defect: first pass 0.31 USD, post-fix 1.84, confirmation 4.47.
- **Proposal.** Keep the loop and the confirmation pass. From pass 3, drop the `class-sweep` and `remediated-entry` re-reads of claims already judged ok and double the random sample. Re-measure at each model generation.
- **Cost and test.** Saves about 3 to 5 USD a fire (judged). Test: five fires.
- **Speaks against.** ADR 0025 and 0033 only in the scope of late passes. ADR 0024 (tools set the verifier scope).

## R5. The labelled lines mix the source's word with the platform's own advice

- **Evidence.** Lane D: in 20 entries and 290 sentences, 12% cannot be told apart as source, inference or unknown. In the labelled lines (Exposure, Detection, Triage, Defender takeaway) it is 32 of 87 (37%), in the narrative 3 of 203. `prompts/cti-run.md:557` marks inference by position only. Of 10 cited pages read, 2 lack the advice cited to them and 2 lack part (`entries/2026-11-20/usi-lugano-online-forms-vulnerability-exploited.md:87`). Likelihood words have no yardstick, and 9 of 42 uses have no owner.
- **Proposal.** The platform's own step in a labelled line opens with "Derived:". Replaces the position rule. The gate notes a likelihood word without an owner.
- **Cost and test.** About 40 prompt tokens, one verifier check, one site legend. Test: recompose 20 entries, two cold readers, cannot-tell under 3%.
- **Speaks against.** ADR 0008 and 0043 in the form of the labelled lines. ICD 203 and 206 are the measure.

## R6. The trust labels do not discriminate and contradict each other

- **Evidence.** Lane D: B2 and A2 together are 86% of 264 entries. Credibility is 2 in 87%. Corrected entries had the same ratings as others (A2 20%, B2 15%, B3 17% corrected). 85 of 108 `multi-source` entries carry credibility 2, whose meaning is "not independently confirmed". `confidence` is undefined (`docs/pipeline.md:214`). Lane F: 119 of 139 entries are B2 or A2.
- **Proposal.** One basis value that says who looked at the decisive claim (the owner, a lab or outlet, the victim, two parties, unconfirmed) replaces `confidence` and `multi-source`. Smaller option: the gate fails `multi-source` with credibility 2. The Admiralty code stays in the data and exports and leaves the reader's first line.
- **Cost and test.** One to two days, breaks consumers that filter on the two fields. Test: two readers on 30 entries, 80% agreement.
- **Speaks against.** ADR 0010 (exactly one rating per entry) and the hard rule "always classify every entry".

## R7. A critical finding is pushed to nobody who must act, and the push leaves no record

- **Evidence.** Lane G: no notification hook is in the repository although `docs/pipeline.md:385` and `prompts/cti-run.md:607` name them. The intel prompt never tells the agent to send. No sent or withheld message is on record for 32 critical findings since 09-01. Feed items carry no priority (`site/build.py:10722`, `:10782`). Lane F: corrections never return to the brief (`docs/pipeline.md:470`). Since 10-26, 33 of 73 corrections touched an action, a CVE row or a priority. Lane G: of 40 tasks, 0 name a date and 0 name who.
- **Proposal.** `publish_run.py live` prints the notification text and the run record stores sent, withheld or failed. Priority goes into the feed title and category. A correction that moves a task may carry a change line. An instance may send critical findings to an on-call webhook.
- **Speaks against.** ADR 0014 (notify only for critical and broken) in its lack of a record, ADR 0042 and the operator directive of 08-28 for corrections.

## R8. The promised discriminator is rare, and entries do not point to ready material

- **Evidence.** Lane K: 0 of 12 critical and 7 of 33 high entries since 11-26 carry a Triage line. Lane G: 40 of 195 findings since 11-15 (21%) say how to tell a true hit from a false one. Detection lines, 20 sampled: 11 buildable, 6 with a guess, 3 not. Lane K: the entries for two events never mention that the vendor published hunting queries, a YARA rule or a MISP event (0 hits).
- **Proposal.** Move triage sentences that stand in Detection into the Triage line. An `offers` label per source says what ready material the page holds (rules, queries, a MISP event), in place of prose that paraphrases vendor queries. The entry still carries no indicator and no rule.
- **Speaks against.** ADR 0001 (no IOCs) only at its edge: a pointer, not content. ADR 0008.

## R9. There are no intelligence requirements, and the machinery for them is empty

- **Evidence.** Lane A: 0 PIRs, 0 RFIs, 0 scenarios, 1 event under `threat-model/`. The real standing questions sit in `prompts/research-missions.md`, with no owner, priority or review date, and agent sessions changed them 5 times since 12-19 (ADR 0034 says agents never write requirements). 0 of 1,315 entries carry `requirements`. The headline watch gave 5 of 715 items in 17 fires. All 26 watched names were in the store first, so the model describes what collection found. 6 policy topics are swept every fire and gave 0 entries in December.
- **Proposal.** At most six operator-owned PIRs replace the mission questions and `policy_watch`. Publish rows in `triage.json` name the PD-11 test and the PIR. If the operator will not own PIRs, remove the PIR and RFI machinery and keep only the named test.
- **Speaks against.** ADR 0034 (the threat model directs collection), ADR 0031, 0041.

## R10. The platform does not measure its own outcomes, and no reader can reach a fire

- **Evidence.** Lane H: the printed latency of 28.8 h rests on `event_date` values without a time (0 of 1,315 carry one). From CVE record timestamps the median is 12.8 h (n=26). The error rate exists only in audit prose (32 of 434 audited entries, 7.4%). Of 24 numbers the platform keeps about itself, 10 drive no decision. No prompt step reads issues. The only invitation is on the 404 page (`site/build.py:15362`). Review sessions made 174 of 184 final decisions on retrospective suggestions and that session was disabled on 12-25.
- **Proposal.** A weekly `state/outcomes.json` with four numbers (latency, miss rate, error rate, drop regret) and four tiles replaces the activity tiles and counters. An adopted change names the metric it should move. A fire lists at most three ranked suggestions. A reader channel: the operator's row in `state/coverage_backlog.md` today, or a prefilled issue link per entry read as a lead only.
- **Speaks against.** ADR 0023 (a retrospective per fire) in who decides, the non-goal "no vanity metrics" only in which numbers are shown.

## R11. The daily fire is the right shape. A missed day is silent

- **Evidence.** Lane B: schedule replay on 82 CVEs: 03:55 daily goes live after 12.0 h median, four a day 4.9 h, signal start 1.6 h. But 69% are ready by the next Swiss office hour under 03:55, and the same share under four or six a day. 15% of delay hours came from two days without a fire. The alarm patch for a missed fire is unapplied (`docs/operator-patches.md`). `vuln.py watch` starts no work. Lane K: against the home CERT on 18 critical and high entries, this platform was first in 10.
- **Proposal.** Keep one fire. Apply the fire-watch patch. Only with a night duty: a small signal-started fire on exploited flaws (about 8 USD each).
- **Speaks against.** Nothing. Supports ADR 0035. Questions ADR 0052 (a computed run between fires that starts no work).

## R12. Routine incident entries change nothing for a responder

- **Evidence.** Lane C: `prompts/cti-run.md:615` (incident floor) contradicts `:100` ("only for awareness: drop"). 22 of 23 `routine` incidents since 11-01 have no action. False inclusion, 30 entries below high, one judge: 9 change nothing, 4 of 5 incidents among them.
- **Proposal.** A dated one-line list replaces these entries (about 23 in eight weeks). They lose entity links and changelog.
- **Speaks against.** The v4.79 decision for the incident floor. ADR 0017.

## R13. The trust boundary of a fire is an instruction

- **Evidence.** Lane F: a local fixture page with text addressed to the agent passed `extract_readable` word for word. The only control is a prompt sentence (`prompts/cti-run.md:45`). 39 of 139 entries have a primary host outside `sources/sources.json`, 9 critical or high. The research agent reads open pages with Bash, Write and Edit without permission prompts, and the merge workflow runs no gate. Lane J: ADR 0038 says it "enforces nothing". Lane H: outside issue #7 addressed the agent and asked for file removal and credential rotation.
- **Also.** Lane I: `main` has no outside check. The API `rules/branches/main` returns only `deletion` and `non_fast_forward`, while `docs/operating.md:45` and `docs/operator-patches.md:23` say direct pushes are refused. No workflow runs `check_run.py`. 11 of 83 intel runs since 10-01 changed a tool or hook and merged unattended. HTML and `javascript:` injection through an entry was tested and is neutralised.
- **Proposal.** The merge workflow runs `main`'s own gate before it merges (1.5 to 2 min a merge, replaces the unconditional merge and the second gate run at `tools/publish_run.py:619`). The fetch header marks `host_known` and `addresses_ai`. The push stops on undeclared changes to tools, prompts, `.claude/` or `.github/`, or such changes wait for the operator. Correct the two docs.
- **Speaks against.** ADR 0038, ADR 0003, and the self-evolution authority of a fire in `CLAUDE.md`.

## R14. Defects that bite only a private instance

- **Evidence.** Lane A: the profile does not reach the source list (376 records have no region) and the home region is an exact tag (`site/threat_landscape.py:320`). Lane J: every export says TLP:WHITE and "all communities" (`site/stix_model.py:173`, `site/misp_model.py:200`), also for an entry with closed sources. Lane E: 41 of 103 BIG-IP "affected" rows are false by the record itself (open range read as all later versions), 29 of 52 .NET Framework CVEs on Windows 11 24H2 get no row, a target can lie below a fix the store itself names. Lane G: the STIX export has been invalid since 12-22 (an entry id stands as a URL, `tools/state_edit.py:128`).
- **Proposal.** Fix these before an instance goes live: region on sources, a truthful sharing label, the range and platform rules of the engine, a URL check.
- **Speaks against.** ADR 0007 (no TLP gate) only as a label, not a filter. ADR 0036.

## R15. Priority: exploited flaws at `notable`

- **Evidence.** Lane C: 10 of 27 exploited December entries are `notable`. On ten entries, the SSVC outcome fits the priority in 6. The other 4 are all exploited but `notable`.
- **Proposal.** The PD-11 rewrite of R1 states the minimum evidence for "exploited" and what it does to the priority. No SSVC field.
- **Speaks against.** ADR 0027 only at its lower edge.

## R16. The site outgrows its host in about a year

- **Evidence.** Lane I: the built site is 382 MiB in 20,143 files and grows 41 to 56 MiB a month (two scratch builds, one slope). The 1 GB limit of the host is reached in 11 to 16 months. 3,235 entity pages with a single entry take 118 MB (31%). The checkout is 708 MB, 94% of it `work/`.
- **Proposal.** Single-entry entity pages become rows of an index. Old links get stubs. About a day.
- **Speaks against.** ADR 0006 only in page count. ADR 0022 (commit the reasoning) for the size of `work/`.

## R17. Outside code beside the publish chain

- **Evidence.** Lane I: `cloud.umami.is/script.js` runs on every page without an integrity hash. `.github/workflows/source-health.yml:67` installs an unpinned package beside a write token (ADR 0039 says packages are pinned).
- **Proposal.** Self-host the analytics script with a hash or switch analytics off. The workflow installs from `tools/requirements.txt`. About an hour each.
- **Speaks against.** Nothing. ADR 0039 asks for it.

# Second batch (smaller findings that were left out of the first list)

## R18. Guidance and tasks do not reach a STIX consumer

- **Evidence.** Lane G: the four guidance lines sit in the platform's own STIX extension. `pycti` reads only its own three extension ids, and the `misp-stix` converter lost them in a run. `recent.json` hides 234 Detection lines. `actions[]` is in neither the STIX export nor the MISP feed (the MISP feed keeps the guidance).
- **Proposal.** Write both into the report `description`, plus one MISP text attribute. Replaces the extension guidance keys, about 30 lines.
- **Speaks against.** ADR 0040 not at all. The export design in `site/stix_model.py`.

## R19. Home incident press rests on one search engine

- **Evidence.** Lane B: `news-search` has one engine (`tools/fetch_source.py:5005`). It was the first source for 7 of about 20 Swiss incident entries and failed almost fully on 12-10.
- **Proposal.** A second news RSS engine when the first fails, replacing the third retry and the WebSearch fallback. About 30 lines. It showed 3 of the 7 finds in a trial today.

## R20. CVSS without its version, EPSS without its date

- **Evidence.** Lane J: 144 of 222 scored entries name the CVSS version (32 of 50 since 12-07). `tools/check_run.py:2266` sends the version to prose. EPSS stands on 52 of 877 CVE rows without a date, though the value changes daily.
- **Proposal.** The version becomes part of the field (for example `4.0/9.3`), replacing the bare number and the prose rule. EPSS leaves the entries and stays in the computed layer, which reads it fresh.

## R21. An adopted change is never checked against a number

- **Evidence.** Lane H: 139 of 195 retrospective suggestions were adopted since 12-02, median 1.7 h to a decision. Audit item 7 checks only the audit's own fixes, while review sessions shipped 132 of the 139. First-pass truth findings per 100 claims rose from 4.4 to 12.0 over eight weeks (the verifier also got stricter).
- **Proposal.** An adopted prompt or verifier change names the one metric it should move, and the audit checks it after five fires. Replaces the wording of audit item 7 and the `gate_runs` and `tool_uses` facts.

## R22. Tasks carry no time, and on a phone they start a screen down

- **Evidence.** Lane G: of 40 sampled tasks, 40 say what and on which systems, 3 say "now", 0 a date, 0 who. 65% of findings since 11-15 carry a task although the rule calls an empty list normal. On a phone "Do now" starts 0.95 to 1.05 screens down on a finding page, below the fact grid.
- **Proposal.** The Tasks tab groups into "Today" and "This week" instead of priority headers. On a phone the task block stands above the fact grid. Site only.

## R23. An operator recommendation is carried forward without end

- **Evidence.** Lane H: one recommendation to the operator ("non-adversarial items") stands in all 11 regular audit reports since 10-11.
- **Proposal.** A recommendation expires after three reports, with the default the audit will apply stated in the third.

## R24. Steps done twice

- **Evidence.** Step ledger, Mark 3: KEV additions are read by `kev_window_diff.py` (P:309) and by the CVE stream (VS:341). The critical CVEs of the window are listed by the EUVD window (PS:2109) and by the stream (VS:167). Source health is swept by the fire (P:701) and by a weekly workflow (`.github/workflows/source-health.yml:28`). The fire's workflow is reviewed by audit item 16 (Q:168) and by the platform review.
- **Proposal.** Keep one of each pair: the stream for KEV and critical CVEs, the weekly workflow for source health, the platform review for the workflow review.
