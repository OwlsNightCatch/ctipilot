# Architecture challenge: 2026-12-26

**Program:** `prompts/architecture-challenge.md` v4.162 · **Base:** `main` at v4.162 · **Evidence:** `work/architecture-challenge-2026-12-26/` (`ledger.md`, `lanes/steps.md`, `lanes/A.md` to `K.md`, `lanes/cold.md`, `records/`) · **Changed:** nothing. This report judges and proposes.

Numbers marked "judged" rest on one reader. All others were counted or replayed. Rules v4.157 to v4.162 are two days old and one fire has run on them, so several findings say "measure first".

## 1. Verdict

- **The architecture holds.** Eleven lanes judged their area "holds with changes". None found a part that should be rebuilt, and a cold review that argued for the present design cut 9 of 24 findings.
- **World class:** the truth of what is published (0 of 25 sampled claims on critical and high entries unsupported, 2.0% defects in 1,169 audited claims), the reach of collection (36 of 36 outside reference items reached a fire), and one joined, current, sourced state per finding, which no comparator gave.
- **Not world class:** triage is not repeatable (two blind readers of the gate text match the fire at kappa 0.27 and 0.53, and 3 of 36 reference items were seen and dropped), the fixed version is the weakest fact on the platform, and the platform cannot see its own failures (a missed day, a push that was or was not sent, a latency figure that is an artefact).
- **Untested:** everything an organization's own instance would use. The requirement records, the scope rules, the rule advisories and the leads have never run live.
- **Three changes that matter most:** (1) show the right fix: per entry on the CVE page, and from the record's own fix fields (F1). (2) For a flaw with reported exploitation, a guess about the estate never decides a drop, and the drop check runs before writing (F2). (3) Make silent failures loud: apply the fire-watch patch, record every notification, and make the documents about `main` true (F3 to F5).

## 2. The measured state

@@MEASURED@@

## 3. The information step ledger

75 steps from the profile to the reader, read from the prompts, the tools and the fires of 12-24 and 12-26. Of these, 10 have no evidence that they work, 12 are tested but were never seen live, 5 lose information without a record, 7 keep a record nobody reads, and 23 belong to a pair that does the same work twice.

@@STEPS@@

## 4. Findings

Ranked by effect on a reader times confidence, divided by cost. Each is given in the form the cold review left it. The first proposals of the lanes are in the lane files.

### F1. The fixed version is the weakest fact. Recommendation: change

- **What is.** The CVE page takes Fix and Affected from the newest entry (`site/build.py:6026`). 28 of 1,645 CVEs stand in more than one entry, 18 of them with differing fix texts, and 6 show another product's fix. This is live: CVE-2026-109618 has 12 entries and shows the fix of the newest one, a printer vendor. The Evidian entry (`entries/2026-12-23/`, high, exploited) says the fixed builds need a login, while the public CVE record listed five. The verifier found them and the composer declined because the record may not be cited. The computed layer drops `solutions`, `workarounds` and `configurations` (present in 14.5% of 90,720 records, `tools/vuln_sources.py`) and then says "names no fixed version". ADR 0045 gives as a reason that no such field exists. It does (lane E).
- **Measured against.** The CVE record format and ENISA's "complete". **Alternatives:** lift the citation ban for fix data (question Q1, only one of three cases needs it). Leave it, since the public profile names no product.
- **Cost and what it breaks.** A small site change, a print path in `fetch_source.py cve-record`, one re-read of the record cache. No fire tokens. The CVE page gets longer for 28 CVEs.
- **Test.** CVE-2026-109618 shows each product's fix. `cve-record` prints the five Evidian builds.

### F2. Fires guess the estate and drop exploited flaws. Recommendation: change, narrowly

- **What is.** Collection finds the signal and triage drops it. 3 of 36 reference items have no entry, all three dropped. 53% of 635 delay hours fall on six items that were dropped first. 24 entries came from CVEs dropped earlier, and the deciding facts were public on the last drop day in 16. The base rate matters: 92% of 379 dropped CVEs stayed dropped. The clearest cause is a guess. 10 of 81 December CVE drop lines lean on "no Swiss use known" (about five for exploited flaws by the cold review's count), and ServiceNow came about 60 h late for it. ADR 0030 already says an unlisted product is "unknown, never excluded". The v4.157 drop check, replayed on nine items, warns at the first drop for five. It runs after writing.
- **Measured against.** SSVC, where exploitation is the first decision point, and the two-analyst test. **Alternatives:** rewrite PD-11 as four tests (cut: its test copies the bar it calls wrong, and one "not when" line would bring back the Abacus miss). A product class list (cut: 25 classes exclude nothing). A score rule (would drop 13 of 64 published entries, 5 of them high).
- **Cost and what it breaks.** One sentence in PD-11 and one call in Phase 2, at most about 10 USD a week (lane B). It limits the sentence "doubt about relevance resolves toward drop", so the operator confirms it (Q2).
- **Test.** Replay the 16 drop lines of lane B and the 10 of lane A. After five fires on v4.157 or later, give the same 30 cards to two new readers and compare the agreement with the fire.

### F3. A missed day is silent. Recommendation: change. The daily fire itself: keep

- **What is.** No fire ran from 12-07 to 12-10, 72 hours. Nobody was told. The landing page shows a badge after 36 h, the feeds and data files say nothing. Two missed days are 15% of the delay hours and explain three of the five entries that came more than 24 h after the home CERT. The fire-watch patch is item 2 in `docs/operator-patches.md` and is not applied.
- **The cadence holds.** A replay on 82 CVEs gives 12.0 h to live for one fire at 03:55, 4.9 h for four a day, 1.6 h for a signal start. But 69% are ready by the next Swiss office hour under one fire, and the same share under four or six. Against the home CERT the platform was first in 10 of 18.
- **Alternatives.** Four fires a day (four times the cost for readers who are not at work). A signal-started fire (8 to 18.50 USD each, no start route exists, ADR 0052 rejected more fires).
- **Cost and test.** No tokens, the operator applies the patch. Test: run the watch by hand against a day without a run record.

### F4. A notification leaves no record. Recommendation: change

- **What is.** 32 critical findings since 09-01 have no line that says a push was sent or withheld. `docs/pipeline.md:385` and `prompts/cti-run.md:607` name notification hooks that are not in the repository, and the intel prompt never tells the agent to send. Feed items carry no priority (`site/build.py:10722`).
- **Measured against.** ENISA's "timely" and "ingestible", and ADR 0014. **Alternatives:** a webhook for an instance (Q5). A change line for corrections (Q3).
- **Cost and what it breaks.** `publish_run.py live` prints the text and the run record stores sent, withheld or failed. The feed gets a priority category. The two sentences say what exists. About one call a fire. It breaks nothing.
- **Test.** The next critical finding's run record says `sent`.

### F5. The documents say `main` is protected. It is not. Recommendation: change the documents, the rest is the operator's

- **What is.** The API returns only `deletion` and `non_fast_forward` for `main`. `docs/operating.md:45` and `docs/operator-patches.md:23` say direct pushes are refused. No workflow runs the gate, and 11 of 83 intel runs since 10-01 changed a tool or a hook and merged unattended. A fixture page with text addressed to the agent passed the extractor word for word, and the only control is a prompt sentence (ADR 0038 says so openly). 39 of 139 entries have a primary host that is not a registered source. What holds: HTML and script injection through an entry is neutralised, every fire runs the gate before its push, and no run record shows a page that addressed an agent.
- **Measured against.** OWASP LLM01 and LLM06, the OpenSSF Scorecard check for branch protection. **Alternatives:** a gate at the merge (cut: in a trial, v4.159 and v4.161 fail their parent's gate, so legitimate releases would stop). Holding tool changes for review (rejected in ADR 0038, repairs would wait). Two header marks on fetched pages, `host_known` and `addresses_ai` (cheap, easy to evade, optional).
- **Cost and test.** Two lines in two documents. Whether `main` gets a real rule is question Q4.

### F6. The platform's latency figure is an artefact. Recommendation: change

- **What is.** The printed 28.8 h (`tools/fire_review.py:262`) rests on `event_date`, which has no time in any of 1,315 entries. It can only say "the day after". From CVE record timestamps the median is 12.8 h. Yesterday's cadence question to the operator rests on the wrong figure (`docs/audits/2026-12-25-platform-review.md:346`). The error count of the audits (32 of 434 entries) exists only in report prose.
- **Measured against.** CTI-CMM 1.3 § 3.5. **Alternatives:** outcome tiles in place of activity tiles, a cap on suggestions, an issue link on each entry (all cut: nothing piles up, and an issue link is hostile input on every entry).
- **Cost and test.** About 45 CVE API calls per audit and one field. Test: the replay gives 12.8 h and 32 of 434.

### F7. The labelled lines do not show whose word they are. Recommendation: measure, then try in one fire

- **What is.** In 290 sentences of 20 entries, a reader cannot tell source from inference in 12%. In the labelled lines it is 37%, in the narrative 1%. Of 10 cited pages, 2 lack the advice cited to them and 2 lack part. 72% of 90 sampled corrections were the entry saying what its page does not, 3% a wrong source. So the two-source rule is not the weak point. Paraphrase is.
- **Measured against.** ICD 203 (judgment apart from fact) and ICD 206. **Alternatives:** a "Derived:" marker now (the rule it would replace, `prompts/cti-run.md:557`, is one day old). A check on likelihood words (cut: it failed twice, 1 of 67 and 2 of 20).
- **Cost and test.** Two readers mark 20 entries written under v4.159 or later. Above 10% unclear, one fire tries the marker. About 40 prompt tokens if adopted.

### F8. Two trust labels contradict each other. Recommendation: change

- **What is.** 85 of 108 `multi-source` entries carry credibility 2, which means "not independently confirmed". B2 and A2 are 86% of 264 entries. `confidence` has no definition (`docs/pipeline.md:214`). The rating itself does what ADR 0010 asks: it rates the reporting.
- **Measured against.** The Admiralty system. **Alternatives:** one new basis value in place of two fields (cut: 1.93 against 1.73 bits, and it breaks consumers). A hard FAIL (cut: it pushes composers to credibility 1, which the audit of 08-02 had to correct).
- **Cost and test.** One WARN on new entries, one definition. Test: five fires without a new pair.

### F9. Defects found on the way. Recommendation: change, as bug fixes

- **Live:** the STIX export has been invalid since 12-22. Two rows of `state/cves_seen.json` hold an entry id where a URL belongs (`tools/state_edit.py:128` accepts any string). Test: `stix2-validator` passes.
- **Computed layer, seen in a fixture trial:** an open range is read as every later version, so 41 of 103 BIG-IP "affected" rows are false by the record itself. An exact platform compare leaves 29 of 52 .NET Framework CVEs without a row. `vuln.py explain` gives a false reason for one group (`tools/vuln.py:883`). `tools/threat_model.py:174` counts a question as asked when it was printed.
- **With the first instance, not before:** regions on sources, the home-region tag (`site/threat_landscape.py:320`), a truthful sharing label on exports (Q6).

### F10. Outside code beside the publish chain. Recommendation: change

- **What is.** `cloud.umami.is/script.js` runs on every page without an integrity hash. `.github/workflows/source-health.yml:67` installs an unpinned package beside a write token, against ADR 0039.
- **Cost and test.** One line in a workflow patch. For the script the operator chooses: self-host with a hash, or switch analytics off.

### F11. The site reaches its host's limit in 11 to 16 months. Recommendation: change, a warning only

- **What is.** 382 MiB in 20,143 files, plus 41 to 56 MiB a month (one slope, two builds). The repeated markup before `<main>` is 98 MB.
- **Cost and test.** The build prints the size and warns at 700 MiB. No page is removed now.

@@BATCH2@@

### What holds. Recommendation: keep

- **The verifier loop and its confirmation pass** (ADR 0025, 0033). First pass 0.31 USD per truth defect, confirmation 2.90. A flat cap at four passes would save 85 USD over 20 fires and miss up to 21 truth findings. The late-pass cut waits for the 1,000 once-read claims ADR 0024 names (325 so far).
- **The two-source rule** (ADR 0002). 3 of 90 corrections came from a wrong source.
- **One entry per finding** (ADR 0016). For the IIS flaw the entry joined 58 sources into 520 words and carried a gap that none of seven comparator pages had.
- **No score admits an entry** (ADR 0028, 0046). A pure exploitation and score rule would have dropped 5 high entries.
- **The incident floor** (v4.79). It was decided on a real miss. Five incidents and one judge do not overturn it.
- **The rendered brief, no server, no TAXII** (ADR 0006, 0040). The first screen gives the worst item and its fix in about ten seconds (judged).
- **The computed layer's honesty.** Exact names matched 44 of 44, and "cannot tell" is said where it is true.
- **The learning loop.** 195 suggestions since 12-02, 139 adopted, median 1.7 h to a decision.
